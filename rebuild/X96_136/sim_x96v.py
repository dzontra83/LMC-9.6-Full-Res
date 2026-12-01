"""Host test for X96_136: runs the generated X96V bytecode (sm / ov / rs) in a tiny Dalvik interpreter with mocked
camera2 objects and feeds a night-scene viewfinder sequence (exposure pumping, AF scanning, tap, expiry).
  python3 sim_x96v.py [classes5.dex]     (default: builds the helper; HOLD=0 for the diagnosis build)"""
import sys, os, struct
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, '../../tools/dex')]
from dex import Dex, FMT, LEN, s16, s32, uleb


def f2i(x): return struct.unpack('<i', struct.pack('<f', x))[0]
def i2f(x): return struct.unpack('<f', struct.pack('<i', x & 0xffffffff))[0]
def i32(x): x &= 0xffffffff; return x - (1 << 32) if x & 0x80000000 else x
def i64(x): x &= (1 << 64) - 1; return x - (1 << 64) if x >> 63 else x


class Obj:
    def __init__(self, cls, **kw): self.cls = cls; self.f = {}; self.__dict__.update(kw)
    def __repr__(self): return '<%s %s>' % (self.cls, {k: v for k, v in self.__dict__.items() if k not in ('cls', 'f')})


class Box:          # boxed java value
    def __init__(self, cls, v): self.cls = cls; self.v = v
    def __eq__(self, o): return isinstance(o, Box) and o.cls == self.cls and o.v == self.v
    def __hash__(self): return hash((self.cls, self.v))
    def __repr__(self): return '%s(%r)' % (self.cls.split('/')[-1][:-1], self.v)


TRUE = Box('Ljava/lang/Boolean;', True); FALSE = Box('Ljava/lang/Boolean;', False)
SUB = {'Landroid/hardware/camera2/TotalCaptureResult;': 'Landroid/hardware/camera2/CaptureResult;'}


class VM:
    def __init__(self, d):
        self.d = d; self.clock = 0; self.logs = []; self.calls = []
        self.props = {}

    def isinst(self, o, t):
        if o is None: return False
        c = o.cls
        if t.startswith('['): return c == t
        while c:
            if c == t: return True
            c = SUB.get(c)
        return t == 'Ljava/lang/Object;'

    def call(self, mname, args):
        if mname.startswith('LX96V;->ri(') and getattr(self, 'real_ri', False):
            mi = [i for i in self.d.code if self.d.mname(i) == mname]; return self.run(mi[0], args)
        cls, rest = mname.split('->'); nm = rest[:rest.index('(')]
        mi = [i for i in self.d.code if self.d.mname(i) == mname]
        if mi and not mname.startswith(('Lacquire;->lg(', 'LX96V;->ri(')): return self.run(mi[0], args)
        return self.native(cls, nm, rest, args)

    def native(self, cls, nm, sig, a):
        key = cls + '->' + nm
        if key == 'Ljava/lang/System;->currentTimeMillis': return self.clock
        if key == 'Ljava/lang/System;->getProperties': return self.props
        if key in ('Ljava/util/Map;->get',): return a[0].get(a[1])
        if key in ('Ljava/util/Map;->put',): a[0][a[1]] = a[2]; return None
        if key == 'Ljava/lang/Object;->equals': return int(a[0] == a[1])
        if key == 'Ljava/lang/Object;-><init>': return None
        if key == 'Ljava/lang/Integer;->valueOf': return Box('Ljava/lang/Integer;', a[0])
        if key in ('Ljava/lang/Integer;->intValue', 'Ljava/lang/Long;->longValue', 'Ljava/lang/Float;->floatValue'):
            return a[0].v if nm != 'floatValue' else f2i(a[0].v)
        if key == 'Ljava/lang/StringBuilder;-><init>': a[0].s = ''; return None
        if key == 'Ljava/lang/StringBuilder;->append':
            v = a[1]
            if '(F)' in sig: v = round(i2f(v), 3)
            a[0].s += str(v); return a[0]
        if key == 'Ljava/lang/StringBuilder;->toString': return a[0].s
        if key == 'Lacquire;->lg': self.logs.append((self.clock, a[0])); return None
        if key == 'Landroid/hardware/camera2/CaptureRequest$Builder;->get': return a[0].kv.get(a[1].v)
        if key == 'Landroid/hardware/camera2/CaptureRequest$Builder;->set': a[0].kv[a[1].v] = a[2]; return None
        if key in ('Landroid/hardware/camera2/CaptureRequest;->get', 'Landroid/hardware/camera2/CaptureResult;->get'): return a[0].kv.get(a[1].v)
        if key == 'Landroid/graphics/Rect;-><init>': a[0].l, a[0].t, a[0].r, a[0].b = a[1:5]; return None
        if key == 'Landroid/graphics/Rect;->width': return a[0].r - a[0].l
        if key == 'Landroid/graphics/Rect;->height': return a[0].b - a[0].t
        if key == 'Landroid/hardware/camera2/params/MeteringRectangle;-><init>': a[0].rect = a[1]; a[0].w = a[2]; return None
        if key == 'Landroid/hardware/camera2/params/MeteringRectangle;->getMeteringWeight': return a[0].w
        if key == 'LX96V;->ri': self.calls.append(('ri', self.clock)); return None
        if key == 'Lprj;->b': return a[0].tag
        if key == 'Ljava/util/Arrays;->deepToString': return repr(a[0])
        if key == 'Lpic;->p': return Obj('Lprj;', tag=a[0].a.kv.get('TAG'), snap=dict(a[0].a.kv))
        if key == 'Lpmw;->h': self.calls.append(('h', a[1].snap, a[2], a[3])); return 0
        raise NotImplementedError(key + sig)

    def run(self, mi, args):
        d = self.d; co = d.code[mi]
        regs, ins, outs, ntries, _, n = struct.unpack_from('<HHHHII', d.b, co + 16 - 16)
        w = list(struct.unpack_from('<%dH' % n, d.b, co + 16))
        r = [None] * regs; r[regs - ins:regs - ins + len(args)] = args
        # wide args: caller passes split already
        pc = 0; res = None
        while True:
            x = w[pc]; o = x & 0xff; A4 = x >> 8 & 15; B4 = x >> 12; AA = x >> 8; ln = LEN[FMT[o]]; npc = pc + ln
            if o == 0x00: pass
            elif o in (0x05,): r[AA] = r[w[pc + 1]]; r[AA + 1] = r[w[pc + 1] + 1]
            elif o in (0x08,): r[AA] = r[w[pc + 1]]
            elif o in (0x0a, 0x0c): r[AA] = res
            elif o == 0x0b: r[AA] = res; r[AA + 1] = None
            elif o == 0x0e: return None
            elif o in (0x0f, 0x11): return r[AA]
            elif o == 0x12: r[A4] = (B4 ^ 8) - 8
            elif o == 0x13: r[AA] = s16(w[pc + 1])
            elif o == 0x14: r[AA] = i32(w[pc + 1] | w[pc + 2] << 16)
            elif o == 0x15: r[AA] = i32(w[pc + 1] << 16)
            elif o == 0x16: r[AA] = s16(w[pc + 1])
            elif o == 0x17: r[AA] = i32(w[pc + 1] | w[pc + 2] << 16)
            elif o == 0x1a: r[AA] = d.strings[w[pc + 1]]
            elif o == 0x1f:
                t = d.types[w[pc + 1]]
                assert r[AA] is None or isinstance(r[AA], (str, dict, list)) or self.isinst(r[AA], t) or t.startswith('['), ('CCE', t, r[AA])
            elif o == 0x20:
                t = d.types[w[pc + 1]]; v = r[B4]
                r[A4] = int(isinstance(v, (Obj, Box)) and self.isinst(v, t) or (isinstance(v, list) and t == '[Ljava/lang/Object;')
                            or (isinstance(v, Obj) and v.cls == t))
            elif o == 0x21: r[A4] = len(r[B4].a)
            elif o == 0x22: r[AA] = Obj(d.types[w[pc + 1]])
            elif o == 0x23: t = d.types[w[pc + 1]]; r[A4] = Obj(t, a=[None] * r[B4]) if t != '[Ljava/lang/Object;' else [None] * r[B4]
            elif o in (0x28, 0x29): npc = pc + (((x >> 8) ^ 0x80) - 0x80 if o == 0x28 else s16(w[pc + 1]))
            elif o in (0x2d, 0x2e):
                a_, b_ = i2f(r[w[pc + 1] & 0xff]), i2f(r[w[pc + 1] >> 8]); r[AA] = (a_ > b_) - (a_ < b_)
            elif o == 0x31: a_, b_ = r[w[pc + 1] & 0xff], r[w[pc + 1] >> 8]; r[AA] = (a_ > b_) - (a_ < b_)
            elif 0x32 <= o <= 0x37:
                a_, b_ = r[A4], r[B4]
                c = {0x32: a_ is b_ if not isinstance(a_, int) else a_ == b_, 0x33: (a_ is not b_) if not isinstance(a_, int) else a_ != b_,
                     0x34: a_ < b_ if isinstance(a_, int) else 0, 0x35: a_ >= b_ if isinstance(a_, int) else 0,
                     0x36: a_ > b_ if isinstance(a_, int) else 0, 0x37: a_ <= b_ if isinstance(a_, int) else 0}[o]
                if c: npc = pc + s16(w[pc + 1])
            elif 0x38 <= o <= 0x3d:
                v = r[AA]; z = v is None or v == 0
                iv = v if isinstance(v, int) else (0 if v is None else 1)
                c = {0x38: z, 0x39: not z, 0x3a: iv < 0, 0x3b: iv >= 0, 0x3c: iv > 0, 0x3d: iv <= 0}[o]
                if c: npc = pc + s16(w[pc + 1])
            elif o == 0x46:
                arr = r[w[pc + 1] & 0xff]; arr = arr.a if isinstance(arr, Obj) else arr; r[AA] = arr[r[w[pc + 1] >> 8]]
            elif o == 0x4d:
                arr = r[w[pc + 1] & 0xff]; arr = arr.a if isinstance(arr, Obj) else arr; arr[r[w[pc + 1] >> 8]] = r[AA]
            elif 0x52 <= o <= 0x58:
                fc, ft, fn = d.fields[w[pc + 1]]; ob = r[B4]
                v = getattr(ob, fn) if ob.cls == 'Landroid/graphics/Rect;' and fn in ('left', 'top') and False else None
                if ob.cls == 'Landroid/graphics/Rect;': v = {'left': ob.l, 'top': ob.t}[fn]
                elif ob.cls == 'Lpic;': v = ob.a
                else: v = ob.f.get(fn, None if ft.startswith(('L', '[')) else 0)
                r[A4] = v
                if o == 0x53: r[A4 + 1] = None
            elif 0x59 <= o <= 0x5f: fc, ft, fn = d.fields[w[pc + 1]]; r[B4].f[fn] = r[A4]
            elif o == 0x62:
                fc, ft, fn = d.fields[w[pc + 1]]
                r[AA] = {'TRUE': TRUE, 'FALSE': FALSE}.get(fn, Box('KEY', fn))
            elif 0x6e <= o <= 0x72:
                cnt = x >> 12; rl = [w[pc + 2] & 15, w[pc + 2] >> 4 & 15, w[pc + 2] >> 8 & 15, w[pc + 2] >> 12, A4][:cnt]
                mn = d.mname(w[pc + 1]); ps = mn[mn.index('(') + 1:mn.index(')')]
                args_ = []; i = 0
                if o != 0x71: args_.append(r[rl[0]]); i = 1
                j = 0
                while j < len(ps):
                    t = ps[j]
                    if t in 'JD': args_.append(r[rl[i]]); i += 2; j += 1; continue
                    if t == '[':
                        while ps[j] == '[': j += 1
                    if ps[j] == 'L': j = ps.index(';', j)
                    args_.append(r[rl[i]]); i += 1; j += 1
                res = self.call(mn, args_)
            elif o in (0x9c, 0x9d, 0x9e):
                a_, b_ = r[w[pc + 1] & 0xff], r[w[pc + 1] >> 8]
                r[AA] = i64(a_ - b_ if o == 0x9c else a_ * b_ if o == 0x9d else int(a_ / b_)); r[AA + 1] = None
            elif o == 0xa7: r[AA] = f2i(i2f(r[w[pc + 1] & 0xff]) - i2f(r[w[pc + 1] >> 8]))
            elif o == 0x90: r[AA] = i32(r[w[pc + 1] & 0xff] + r[w[pc + 1] >> 8])
            elif o == 0xb0: r[A4] = i32(r[A4] + r[B4])
            elif o == 0xb1: r[A4] = i32(r[A4] - r[B4])
            elif o == 0x7f: r[A4] = f2i(-i2f(r[B4]))
            elif o in (0xd8, 0xda, 0xdb):
                lit = ((w[pc + 1] >> 8) ^ 0x80) - 0x80; a_ = r[w[pc + 1] & 0xff]
                r[AA] = i32(a_ + lit if o == 0xd8 else a_ * lit if o == 0xda else int(a_ / lit))
            else: raise NotImplementedError(hex(o))
            pc = npc


def key(n): return Box('KEY', n)


def main():
    if len(sys.argv) > 1: path = sys.argv[1]
    else:
        import helper_gen; path = '/tmp/_sim_c5.dex'; open(path, 'wb').write(helper_gen.build())
    d = Dex(path); vm = VM(d)
    V = Obj('LX96V;'); vm.props['X96CAM'] = '3'
    sm = [i for i in d.code if d.mname(i) == 'LX96V;->sm()V'][0]
    ov = [i for i in d.code if d.mname(i).startswith('LX96V;->ov(')][0]
    hold = any(d.mname(i) == 'Lacquire;->lg(Ljava/lang/String;)V' for i in d.code)
    def frame(t, af, ae, fd, et_ms, iso, afm=4, it=1):
        vm.clock = t
        V.f.update(cf=af, ce=ae, cd=f2i(fd), cx=int(et_ms * 1e6), cs=iso, ca=afm, ci=it)
        vm.run(sm, [V]); return V.f['m']
    fails = []
    def expect(c, msg):
        if not c: fails.append(msg)
    V.f['tt'] = 0
    # 1) bright scene: nothing
    for k in range(30): frame(5000 + 33 * k, 2, 2, 1.0, 8, 200)
    expect(V.f['m'] == 0, 'bright -> m 0')
    expect(not vm.logs, 'bright: no log (et < 10 ms)')
    # 2) night: et 33 ms, ISO 3200, AF scanning while exposure pumps
    t = 7000; m_hist = []
    for k in range(20):
        et = 33 if k % 6 < 3 else 25
        m_hist.append(frame(t, 1 if k < 10 else 0, 1, 1.0 + 0.1 * (k % 3), et, 3200)); t += 33
    expect(m_hist[0] == 1, 'night entry -> m 1 (dark)')
    expect(2 not in m_hist, 'no hold while AF scanning / AE searching')
    # 3) focused + AE converged 8 frames -> hold
    for k in range(10): m_hist.append(frame(t, 2, 2, 0.8, 33, 3200)); t += 33
    expect(V.f['m'] == 2, 'focused 8 frames -> m 2 (hold)')
    expect(V.f['ae'] == 1, 'AE lock on at hold')
    th = V.f['th']
    # 4) exposure would pump but AE locked: stay; after AELMS the AE lock is released, AF still held
    while t < th + 4100: frame(t, 0, 3, 0.8, 33, 3200); t += 33
    expect(V.f['m'] == 2 and V.f['ae'] == 0, 'AE lock released after 4 s, still hold')
    # 5) bright light swings AE below the exit gate while AE unlocked -> dark off
    frame(t, 0, 1, 0.8, 12, 900); t += 33
    expect(V.f['m'] == 0, 'exposure < 16 ms -> dark off')
    # 6) back to night, hold, then expiry after 10 s
    t += 3000
    for k in range(12): frame(t, 2, 2, 0.8, 40, 6400); t += 33
    expect(V.f['m'] == 2, 'hold again')
    th = V.f['th']
    while t < th + 10100: frame(t, 0, 3, 0.8, 40, 6400); t += 33
    expect(V.f['m'] == 1, 'hold expired -> m 1')
    # 7) self-heal: m 1 but the request still shows CONTINUOUS_PICTURE (4) -> ri once, not again within 1 s
    V.f['ro'] = [Box('Ljava/lang/Integer;', 4), FALSE, None, None]
    vm.calls.clear(); V.f['tr'] = 0
    for k in range(20): frame(t, 1, 1, 0.8, 40, 6400, afm=4); t += 33
    n_ri = len([c for c in vm.calls if c[0] == 'ri'])
    if 'override missing' in ' '.join(s for _, s in vm.logs): expect(n_ri == 1, 'self-heal re-send once per second (got %d)' % n_ri)
    vm.calls.clear()
    for k in range(20): frame(t, 1, 1, 0.8, 40, 6400, afm=3); t += 33
    expect(not [c for c in vm.calls if c[0] == 'ri'], 'request has VIDEO AF: no re-send')
    # 8) log rate: at most 10 lines per second outside state changes
    n0 = len(vm.logs); t0 = t
    for k in range(60): frame(t, k % 3, 1 + k % 2, 0.5 + 0.1 * (k % 4), 30 + (k % 2) * 10, 6400, afm=3); t += 33
    per_s = (len(vm.logs) - n0) / ((t - t0) / 1000)
    expect(per_s <= 11, 'log rate %.1f / s' % per_s)
    # 9) ov(): centre 30 % regions and AF / AE overrides on a GCam builder
    def builder(afm, aer_w=0, afr_w=0, ael=False):
        b = Obj('Landroid/hardware/camera2/CaptureRequest$Builder;', kv={})
        crop = Obj('Landroid/graphics/Rect;', l=0, t=0, r=4080, b=3060)
        mr = lambda wt: Obj('[Landroid/hardware/camera2/params/MeteringRectangle;', a=[Obj('Landroid/hardware/camera2/params/MeteringRectangle;', w=wt)])
        b.kv.update({'SCALER_CROP_REGION': crop, 'CONTROL_AF_MODE': Box('Ljava/lang/Integer;', afm),
                     'CONTROL_AE_LOCK': TRUE if ael else FALSE, 'CONTROL_AF_REGIONS': mr(afr_w), 'CONTROL_AE_REGIONS': mr(aer_w)})
        orig = [b.kv[k] for k in ('CONTROL_AF_MODE', 'CONTROL_AE_LOCK', 'CONTROL_AF_REGIONS', 'CONTROL_AE_REGIONS')]
        return b, orig
    for m, ae, afm, exp_afm, exp_lock in ((1, 0, 4, 3, False), (2, 1, 4, 1, True), (2, 0, 3, 1, False), (2, 1, 1, 1, True), (0, 0, 4, 4, False)):
        V.f['m'] = m; V.f['ae'] = ae
        b, orig = builder(afm, aer_w=0 if afm != 1 else 1000)
        vm.run(ov, [V, b, orig])
        got = b.kv['CONTROL_AF_MODE'].v
        expect(got == exp_afm, 'ov m=%d afm %d -> %d (got %d)' % (m, afm, exp_afm, got))
        expect((b.kv['CONTROL_AE_LOCK'] is TRUE) == exp_lock, 'ov m=%d ae=%d lock %s' % (m, ae, exp_lock))
        if m and afm != 1:
            r_ = b.kv['CONTROL_AE_REGIONS'].a[0]
            expect((r_.rect.l, r_.rect.t, r_.rect.r, r_.rect.b, r_.w) == (1428, 1071, 2652, 1989, 1000), 'centre region %r' % ((r_.rect.l, r_.rect.t, r_.rect.r, r_.rect.b, r_.w),))
        if afm == 1:
            expect(b.kv['CONTROL_AE_REGIONS'] is orig[3], 'tap AE region (weight 1000) kept')
    # 10) request path: pv (builder hook) -> hw / hc (setRepeatingRequest) -> ri (re-send with restore + overrides)
    def mk(name):
        return [i for i in d.code if d.mname(i).startswith('LX96V;->' + name + '(')][0]
    pv, hw, hc, ri = mk('pv'), mk('hw'), mk('hc'), mk('ri')
    vm.real_ri = True; vm.calls.clear(); V.f.update(m=1, ae=0, st=0, rl=None, pl=None)
    b, orig = builder(4); b.kv['CONTROL_CAPTURE_INTENT'] = Box('Ljava/lang/Integer;', 1); b.kv['TAG'] = Box('Ljava/lang/Long;', 77)
    pic = Obj('Lpic;', a=b); tag = b.kv['TAG']
    vm.run(pv, [V, pic, tag])
    expect(V.f['pl'] is pic and V.f['pt'] == tag, 'pv records the preview builder')
    expect(b.kv['CONTROL_AF_MODE'].v == (3 if os.environ.get('HOLD', '1') != '0' else 4), 'pv: dark override (VIDEO AF) / none with HOLD=0')
    prj = Obj('Lprj;', tag=tag); mw = Obj('Lpmw;'); ll = Obj('Lpll;')
    vm.run(hw, [V, mw, prj]); vm.run(hc, [V, ll, None])
    expect(V.f['rl'] is pic and V.f['rw'] is mw and V.f['rc'] is ll, 'hc: repeating request recorded')
    V.f.update(m=2, ae=1); vm.run(ri, [V])
    h = [c for c in vm.calls if c[0] == 'h']
    expect(len(h) == 1 and h[0][1]['CONTROL_AF_MODE'].v == 1 and h[0][1]['CONTROL_AE_LOCK'] is TRUE and h[0][2] is ll,
           'ri re-sends the repeating request with AF AUTO + AE lock')
    V.f.update(m=0, ae=0); vm.calls.clear(); vm.run(ri, [V])
    h = [c for c in vm.calls if c[0] == 'h']
    expect(len(h) == 1 and h[0][1]['CONTROL_AF_MODE'].v == 4 and h[0][1]['CONTROL_AE_LOCK'] is FALSE and
           h[0][1]['CONTROL_AE_REGIONS'] is orig[3], 'ri at m 0 restores GCam\'s AF mode / AE lock / regions')
    # tap: AF_TRIGGER START -> m 0, builder not recorded, not overridden
    V.f.update(m=2, ae=1)
    b2, _ = builder(1); b2.kv.update(CONTROL_CAPTURE_INTENT=Box('Ljava/lang/Integer;', 1), CONTROL_AF_TRIGGER=Box('Ljava/lang/Integer;', 1))
    vm.clock += 1000; vm.run(pv, [V, Obj('Lpic;', a=b2), Box('Ljava/lang/Long;', 78)])
    expect(V.f['m'] == 0 and V.f['pl'] is pic and b2.kv['CONTROL_AF_MODE'].v == 1, 'tap releases hold, trigger request untouched')
    # still capture (intent 2): ignored
    b3, _ = builder(4); b3.kv['CONTROL_CAPTURE_INTENT'] = Box('Ljava/lang/Integer;', 2); V.f['m'] = 1
    vm.run(pv, [V, Obj('Lpic;', a=b3), Box('Ljava/lang/Long;', 79)])
    expect(V.f['pl'] is pic and b3.kv['CONTROL_AF_MODE'].v == 4, 'still request ignored')
    # front camera: nothing
    vm.props['X96CAM'] = '1'; b4, _ = builder(4); b4.kv['CONTROL_CAPTURE_INTENT'] = Box('Ljava/lang/Integer;', 1)
    vm.run(pv, [V, Obj('Lpic;', a=b4), Box('Ljava/lang/Long;', 80)])
    expect(b4.kv['CONTROL_AF_MODE'].v == 4 and V.f['pl'] is pic, 'front camera untouched')
    for tm, s in vm.logs[:40]: print('%6d %s' % (tm, s))
    print('... %d log lines' % len(vm.logs))
    print('FAIL:' if fails else 'all checks passed', *fails, sep='\n  ')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
