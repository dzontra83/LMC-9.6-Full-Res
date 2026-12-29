"""Host check for X200U_V3_0: whole photos through the built classes5 on the phone model of X96_472, with the camera of the vivo X200 Ultra in place of the X300 Ultra's:
  - a session is a list of outputs; the 50 MP stream must be alone in its session (else the camera service dies), its frames only come with forceSensorMode as one number, on the session and on the request
  - it has four buffers: a fifth frame waits until one is given back
  - closing a session takes until everything on its way has come; a new session takes 200 ms; every thread of ours runs by itself (greenlets), waits and wakes as in Java
python3 verify200.py SMALI5_499 SMALI5_V3 GCAM_SMALI...      (java Asm d classes5.dex DIR; GCAM_SMALI = classes, classes2 ... as smali)     Needs the Python package greenlet"""
import sys
from pathlib import Path
import greenlet
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'X9U_016')); sys.dont_write_bytecode = True
import verify016 as v16
from verify016 import *
C2 = 'Landroid/hardware/camera2/'; CFG, DEV = C2 + 'params/SessionConfiguration;', C2 + 'CameraDevice;'; IMG = 'Landroid/media/Image;'
MODE = {'3': 4, '4': 0, '5': 1}; SIZE = {'3': (8192, 6144), '4': (8192, 6144), '5': (8160, 6144)}; KEY = 'vivo.control.forceSensorMode'


def twin(d, gcam):
    V = vivo(d, gcam)

    class T(V):
        CLOSE, OPEN = 40, 200                                               # ms after the last frame until a session is closed / until a new one is there
        def __init__(s, lens='3', **k):
            s.w_, s.waits, s.vkeys, s.ev_, s.mem_, s.refuse, s.killed, s.nsess, s.restarts, s.told = {}, {}, {}, [], {}, [], None, 0, 0, []; s.main_ = greenlet.getcurrent(); s.muted, s.dead_ = [], 0; s.live50 = 0; s.maxmem = 0; s.addr = 1 << 32; s.copies = []
            super().__init__(lens=lens, **k)
        # ---- threads: each one is a greenlet, a sleep or a wait gives the clock back
        def spawn(s, r):
            def go():
                try: l, s.looper = s.looper, 'own'; s.invoke('interface', 'Ljava/lang/Runnable;', 'run()V', 'run', [], 'V', [r]); s.looper = l
                except (JThrow, Raise) as e: s.faults.append('thread %s ended with %s' % (r.cls, jstr(e.obj)))
                s.w_[g] = 0
            g = greenlet.greenlet(go, parent=s.main_); s.w_[g] = 1; return g
        def advance(s, dt):
            g = greenlet.getcurrent()
            if s.w_.get(g): s.at(dt, g.switch); s.main_.switch()
            else: super().advance(dt)
        def wait_(s, o, ms):
            g = greenlet.getcurrent()
            if not s.w_.get(g): super().advance(ms); return
            t = [0]
            def wake():
                if not t[0]: t[0] = 1; g.switch()
            s.waits.setdefault(id(o), []).append(wake); s.at(ms, wake); s.main_.switch()
        # ---- sessions
        def newsession(s):
            super().newsession(); s.call('LX96Phone;->put(Ljava/util/Map;Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;', s.props, 'X96CAM', s.lens); s.dev = Obj(DEV, id=s.lens)
            cfg = Obj(CFG, type=0, outs=s.lst([Obj('Lout;', sf=Obj('Lsurf;', view=1)), Obj('Lout;', sf=Obj('Lsurf;', view=1))]), exec=Obj('Lgexec;'), cb=Obj('Lpnestub;'), params=Obj(REQ, keys={'gcam': 1}), input=None)
            s.vkeys.clear(); s.vkeys[40] = 1; s.call('LX96Phone;->session(%s%s)V' % (CFG, DEV), cfg, s.dev); s.ses.f.update(cfg=cfg, end=0); s.gcfg = cfg
            if s.vkeys != {1: 1, 33: 2, 40: 1}: s.faults.append('vivo keys before the viewfinder %s' % s.vkeys)
        def photosession(s, o): return any(not x.f['sf'].f.get('view') for x in o.f['cfg'].f['outs'].f['d'])
        def on(s, ex, f, dt=.4):
            if ex.cls == 'LX96Twin;': s.at(dt, lambda: s.call('LX96Twin;->execute(Ljava/lang/Runnable;)V', ex, Obj('Lpyrun;', f=f)))
            else: s.at(dt, f)
        def cb(s, o, name): c = o.f['cfg']; s.on(c.f['exec'], lambda: s.invoke('virtual', SES[:-1] + '$StateCallback;', name + '(' + SES + ')V', name, [SES], 'V', [c.f['cb'], o]))
        def shutses(s, o):
            if o.f['closed']: return
            o.f['closed'] = 1; s.ev_.append((round(s.t), 'close ' + ('50' if s.photosession(o) else 'view')))
            if o is s.ses: s.rep = None
            def idle():
                if o is s.ses and (s.hq or s.busy or s.t < s.last_end + 70) and not s.dead: s.at(5, idle); return
                o.f['end'] = 1; s.cb(o, 'onClosed')
            s.at(s.CLOSE, idle)
        def create(s, c):
            if s.killed: raise JThrow('Ljava/lang/IllegalStateException;', 'camera closed')
            old = s.ses; s.shutses(old); s.nsess += 1; o = Obj(SES, id=100 + s.nsess, closed=0, cfg=c, end=0); ph = s.photosession(o); outs = c.f['outs'].f['d']
            if s.vkeys != {1: 1, 33: 2, 40: 1}: s.faults.append('vivo keys before a session %s' % s.vkeys)
            if ph:
                if len(outs) != 1: s.faults.append('the 50 MP stream is not alone: the camera service would die')
                r = outs[0].f['sf'].f['reader'].f; k = (c.f['params'] or Obj('', keys={})).f['keys'].get(KEY)
                if (r['w'], r['h']) != SIZE[s.lens] or r['fmt'] != 32 or r['usage'] != 1 << 24 or r['n'] != 4: s.faults.append('reader %s' % {x: r[x] for x in ('w', 'h', 'fmt', 'usage', 'n')})
                if not isinstance(k, Box) or k.k != 'Integer' or k.v != s.sensor(): s.faults.append('session with mode %s' % k)
            elif c.f['params'] is not s.gcfg.f['params'] or c.f['outs'] is not s.gcfg.f['outs']: s.faults.append('viewfinder session is not as GCam made it')
            no = s.refuse.pop(0) if s.refuse else 0
            def go():
                if not old.f['end']: s.at(5, go); return
                if s.killed: return
                if no: s.ev_.append((round(s.t), 'refused')); s.cb(o, 'onConfigureFailed'); return
                s.ses = o; s.hq, s.rep, s.busy = [], None, 0; s.free = s.last_end = s.t; s.sig = 'S' if ph else 'P'; s.ev_.append((round(s.t), 'open ' + ('50' if ph else 'view'))); s.trace.append((round(s.t), '(' if ph else ')')); s.cb(o, 'onConfigured')
            s.at(s.OPEN, go)
        def sensor(s): m = s.pref['quick_save']; return 0 if s.lens == '3' and m == 1 else 4 if s.lens == '4' and 'x2_uwquad_on.txt' in s.files else MODE[s.lens]
        def gone(s, ses): return ses.f['end'] or s.dead or bool(s.killed)
        moves = ()                                                          # 50 MP frames of a photo taken with the lens on its way (1 = the first)
        def tcr(s, *a): o = super().tcr(*a); o.f['nS'] = s.nS; return o
        def session(s, name, o, v):
            if name == 'getDevice': return s.dev
            if name == 'abortCaptures' and s.photosession(o) and not o.f['closed'] and not s.dead_:
                for q, cb, h in [x for x in s.hq if s.kind(x[0]) == 'S'] + s.muted: s.at(3, lambda q=q, cb=cb: s.call('LX96C;->onCaptureFailed(%s%sLandroid/hardware/camera2/CaptureFailure;)V' % (SES, REQ), cb, o, q, Obj('Lcfail;', n=0, reason=1)))
                s.hq, s.muted, s.last_end = [], [], s.t; return
            if name == 'close': s.shutses(o); return
            if o is not s.ses and not o.f['closed']: raise JThrow('Ljava/lang/IllegalStateException;', 'session is not the current one')
            return super().session(name, o, v)
        def take(s):
            if s.stalled: s.busy = 0; return
            if s.hq and s.kind(s.hq[0][0]) == 'S':                             # one 50 MP frame
                q, cb, h = s.hq[0]; ses = s.ses; k = q.f['keys'].get(KEY)
                if not s.photosession(ses): s.faults.append('50 MP request on the viewfinder session'); s.hq.pop(0); s.busy = 0; s.kick(); return
                rd = q.f['tg'][0].f['reader'].f
                if rd['used'] >= rd['n']: s.at(2, s.take); return
                s.busy = 0; s.hq.pop(0); rd['used'] += 1
                if rd is not ses.f['cfg'].f['outs'].f['d'][0].f['sf'].f['reader'].f: s.faults.append('50 MP request for another reader')
                if not isinstance(k, Box) or k.v != s.sensor(): s.faults.append('50 MP request with mode %s, wanted %d' % (k, s.sensor()))
                e = s.keyms(q); fd = q.f['keys'].get('SENSOR_FRAME_DURATION')
                if fd is None or fd.v < e * 1e6 - 1 or fd.v < 33333333: s.faults.append('frame duration %s, shutter %g ms' % (fd, e))
                start = max(s.free, s.t + 25); s.free = start + max(e, 33.3); s.last_end = start + e; s.fno += 1; n = s.fno; s.trace.append((round(start), 'S')); ts = int(start * 1e6); s.nS += 1; lost = s.nS in s.dropS; mute = s.muteS and s.nS > s.muteS - 1; tcr = s.tcr(ts, n, int(e * 1e6), s.iso(q), 'S'); s.live.append((ts, q))
                if mute: s.last_end += 1e7; s.muted.append((q, cb, h)); s.kick(); return                  # the camera swallows it: the session has no end until it is told to drop it
                def res():
                    if s.gone(ses): return
                    if lost: rd['used'] -= 1; s.call('LX96C;->onCaptureBufferLost(%s%sLandroid/view/Surface;J)V' % (SES, REQ), cb, ses, q, None, n); s.call('LX96C;->onCaptureFailed(%s%sLandroid/hardware/camera2/CaptureFailure;)V' % (SES, REQ), cb, ses, q, Obj('Lcfail;', n=n)); return
                    s.call('LX96C;->onCaptureCompleted(%s%s%s)V' % (SES, REQ, TCR), cb, ses, q, tcr)
                def im():
                    if not s.gone(ses) and not lost: rd['q'].append(Obj(IMG, ts=ts, w=rd['w'], h=rd['h'], rd=rd, open=1)); s.arrived.append(s.t)
                a = start + e + s.latS - s.t; b = a + s.rnd.uniform(0, 6); s.at(a if s.rnd.random() < .6 else b, res); s.at(b, im); s.kick(); return
            super().take()
        # ---- Android
        def invoke(s, kind, cls, sig, name, params, ret, v):
            o = v[0] if v and kind != 'static' else None
            if isinstance(o, Obj):
                if o.cls == 'Lpyrun;': return o.f['f']()
                if o.cls == 'Lgexec;': s.at(.4, lambda: s.invoke('interface', 'Ljava/lang/Runnable;', 'run()V', 'run', [], 'V', [v[1]])); return
                if o.cls == 'Lpnestub;':                                       # pne with the patch of x200_2
                    if name == 'onClosed' and s.call('LX96Twin;->own(%s)Z' % SES, v[1]): return
                    s.told.append((round(s.t), name)); return
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def stubcall(s, o, name, sig, v):
            if o.cls == 'Lpnfstub;' and v[1].cls == 'LX96Twin$Frame;': return s.call('LX96Twin$Frame;->close()V', v[1])       # pnf: Image.close
            return super().stubcall(o, name, sig, v)
        def isa(s, x, t, cast): return True if getattr(x, 'cls', '') == 'LX96Twin$Frame;' and t == IMG else super().isa(x, t, cast)
        def android(s, c, name, params, ret, v, sig):
            o = v[0] if v else None; k = c.split('/')[-1] + '.' + name
            if k == 'Thread.<init>': o.f['r'] = v[1]; return
            if k == 'Thread.start': g = o.f['g'] = s.spawn(o.f['r']); s.at(.05, g.switch); return
            if k == 'Thread.join':
                while s.w_.get(o.f['g']): s.advance(.2)
                return
            if k == 'Object.wait': s.wait_(o, v[1]); return
            if k == 'Object.notifyAll':
                for w in s.waits.pop(id(o), []): s.at(.01, w)
                return
            if k in ('Process.setThreadPriority', 'System.loadLibrary'): return
            if c == 'X96Twin':
                if name == 'make': s.addr += 1 << 28; s.mem_[s.addr] = v[0]; s.live50 += 1; s.maxmem = max(s.maxmem, s.live50); return s.addr
                if name == 'drop': assert s.mem_.pop(v[0]) == v[1]; s.live50 -= 1; return
                if name == 'wrap': return Obj('Ljava/nio/ByteBuffer;', at=v[0], n=v[1])
                if name == 'at': return 77 if o else 0
                if name == 'copy': s.copies.append(tuple(v[2:])); s.advance(9); return
            if k == 'ByteBuffer.order' and o.cls == 'Ljava/nio/ByteBuffer;': return o
            if k == 'ByteOrder.nativeOrder': return Obj('Lorder;')
            if k == 'ByteBuffer.capacity' and 'n' in o.f: return o.f['n']
            if c == 'android/media/Image':
                if name == '<init>': return
                if name == 'getWidth': return o.f['w'] if 'w' in o.f else 8192
                if name == 'getHeight': return o.f['h'] if 'h' in o.f else 6144
                if name == 'getPlanes' and 'rd' in o.f: return s.arr('Lplane;', [Obj('Lplane;', row=16320 if o.f['w'] == 8160 else 16384, h=o.f['h'])])
                if name == 'close' and 'rd' in o.f:
                    if o.f['open']: o.f['open'] = 0; o.f['rd']['used'] -= 1
                    return
            if c == 'android/media/Image$Plane' and 'row' in o.f: return Obj('Ljava/nio/ByteBuffer;', n=o.f['row'] * o.f['h']) if name == 'getBuffer' else o.f['row']
            if k == 'Image$Plane.<init>': return
            if k == 'ImageReader.newInstance': r = Obj('Landroid/media/ImageReader;', w=v[0], h=v[1], fmt=v[2], n=v[3], usage=v[4], q=[], used=0, shut=0); r.f['sf'] = Obj('Lsurf;', reader=r); return r
            if c == 'android/media/ImageReader' and 'q' in o.f:
                if name == 'getSurface': return o.f['sf']
                if name == 'acquireNextImage':
                    if o.f['shut']: raise JThrow('Ljava/lang/IllegalStateException;', 'reader closed')
                    return o.f['q'].pop(0) if o.f['q'] else None
                if name == 'close': o.f['shut'] = 1; return
            if k == 'OutputConfiguration.<init>': o.f['sf'] = v[1]; return
            if c.endswith('/SessionConfiguration'):
                f = {'getSessionType': 'type', 'getOutputConfigurations': 'outs', 'getExecutor': 'exec', 'getStateCallback': 'cb', 'getSessionParameters': 'params', 'getInputConfiguration': 'input'}
                if name == '<init>': o.f.update(type=v[1], outs=v[2], exec=v[3], cb=v[4], params=None, input=None); return
                if name in f: return o.f[f[name]]
                if name == 'setSessionParameters': o.f['params'] = v[1]; return
            if c == 'android/hardware/camera2/CameraDevice':
                if name == 'getId': return s.lens
                if name == 'createCaptureSession': s.create(v[1]); return
            if k == 'CaptureFailure.getReason' and 'reason' in o.f: return o.f['reason']
            if c in ('android/hardware/camera2/CaptureResult', 'android/hardware/camera2/TotalCaptureResult') and name == 'get' and o.f['kind'] == 'S' and v[1].f['msg'] == 'LENS_STATE': return Box('Integer', int(o.f['nS'] in s.moves))
            if k == 'Collections.singletonList': return s.lst([v[0]])
            if c == 'android/hardware/camera2/CaptureRequest$Builder' and name == 'build': q = super().android(c, name, params, ret, v, sig); q.f['tg'] = list(o.f['tg']); return q
            if k == 'add.onRestart' or k == 'camera_fast_restart.onRestart': s.restarts += 1; return 0
            if name == '<init>' and c.endswith('StateCallback'): return
            return super().android(c, name, params, ret, v, sig)
        def reflect(s, c, n, o, a):
            if c.endswith('VivoCameraManager;') and n == 'setValue': s.vkeys[a[0].v] = a[1].v; return
            return super().reflect(c, n, o, a)
        # ---- GCam leaves: its session and the camera are closed
        def leave(s):
            h = s.pmw.f['a']; s.call('LX96Hold;->stopRepeating()V', h); s.call('LX96Hold;->abortCaptures()V', h); s.call('LX96Hold;->close()V', h); s.killed = s.t
    return T


def show2(p, r, name, frames=None, **k):
    """frames got, order, times; everything of ours has to be free again and the viewfinder running"""
    f = list(p.faults) + ['library: ' + x for x in p.refusal] + ['crash %s' % (x,) for x in p.crash]; w = [x for x in r['log'] if 'X200U_V3_0 50 MP photo:' in x]
    fine = k.get('fine', ()) + ('X96_166',) + (('CAPTURE_FAILED',) if p.dropS or p.muteS else ()); bad = [x for x in r['log'] if (' EX ' in x or 'xception' in x or 'fail' in x.lower()) and not any(y in x for y in fine)]; f += ['log: ' + x[:170] for x in bad]
    if frames is not None and r['frames'] != frames: f.append('%d frames, wanted %d' % (r['frames'], frames))
    if not k.get('left'):
        if s_ := p.p.get('X96S'):
            if s_ is not p.ses or p.photosession(p.ses) or p.ses.f['closed']: f.append('no viewfinder session')
        if p.rep is None: f.append('viewfinder does not run')
    if p.static.get('LX96Twin;->cur:LX96Twin;'): f.append('photo thread still at work')
    if p.live50 > k.get('kept', 0): f.append('%d frames not freed' % p.live50)
    print('%-52s %-34s frames %2d late %d missing %d first %5s back %6s  %s  %s' % (name, short(r['order'])[:34], r['frames'], r['late'], r['none'], r['first'], r['back'], w[0][24:150] if w else '-', '; '.join(f) or 'ok')); return not f


def ask(name, got, want): ok = got == want; print('%-6s %s: %s%s' % ('ok' if ok else 'WRONG', name, got, '' if ok else ', wanted %s' % (want,))); return ok


def more(T):
    good = True; name = ('ER', 'SR', 'GR3', 'GR1')
    for lens in '345':
        for m in 0, 1, 2: p = T(lens=lens); p.pref['quick_save'] = m; a = p.photo(he=1); good &= show2(p, a, 'camera %s %s HDR+E' % (lens, name[m]), 20)
    p = T(lens='4', files=('x2_uwquad_on.txt',)); a = p.photo(); good &= show2(p, a, 'camera 4 as quad (x2_uwquad_on.txt)', 17)
    p = T(lens='3', files=('x2_wait300_on.txt',)); a = p.photo(); good &= show2(p, a, 'camera 3 with the waits of V2.4', 17)
    for lens in '35':
        p = T(lens=lens); p.dropS = {5}; a = p.photo(); good &= show2(p, a, 'camera %s, frame 5 lost' % lens, 17); p.dropS = set(); a = p.photo(); good &= show2(p, a, 'camera %s, the photo after it' % lens, 17)
        p = T(lens=lens); p.moves = (1, 2); a = p.photo(); good &= show2(p, a, 'camera %s, lens on its way in frames 1 and 2' % lens, 17); good &= ask('asked for again', sum('lens on its way' in x for x in p.lines), 2)
        p = T(lens=lens); a = p.photo(he=1, plan=[(33000000, 800)] + [(200000000, 1200)] * 11, vf=(66000000, 3200)); good &= show2(p, a, 'camera %s, HDR+E 11 x 200 ms' % lens, 12)
    # what can go wrong
    p = T(); p.refuse = [1]; a = p.photo(); good &= show2(p, a, '50 MP session refused', 0, fine=('50 MP session:',)); b = p.photo(); good &= show2(p, b, 'the photo after it', 17)
    p = T(); p.muteS = 1; a = p.photo(); good &= show2(p, a, 'not one 50 MP frame comes', 0); p.muteS = 0; b = p.photo(); good &= show2(p, b, 'the photo after it', 17)
    p = T(); p.muteS = 17; a = p.photo(); good &= show2(p, a, 'the last frame does not come', 16); p.muteS = 0; b = p.photo(); good &= show2(p, b, 'the photo after it', 17)
    p = T(); p.muteS = 9; a = p.photo(); good &= show2(p, a, 'frames 9 to 17 do not come', 8); p.muteS = 0; b = p.photo(); good &= show2(p, b, 'the photo after it', 17)
    p = T(); p.refuse = [0, 1]; a = p.photo(); good &= show2(p, a, 'viewfinder session refused once', 17); good &= ask('camera started again', p.restarts, 0)
    p = T(); p.refuse = [0] + [1] * 99; a = p.photo(quiet=14000); good &= show2(p, a, 'viewfinder session always refused', 17, left=1, fine=('session closed',)); good &= ask('camera started again', p.restarts, 1)
    p = T(); p.CLOSE = 1800; a = p.photo(); good &= show2(p, a, 'sessions take 1.8 s to close', 17)
    p = T(); p.dead_ = 1; p.muteS = 5; a = p.photo(quiet=9000); good &= show2(p, a, 'the camera hangs after 4 frames', 4, left=1, fine=('session closed',)); good &= ask('camera started again', p.restarts, 1)
    # another press, another lens, GCam leaves
    p = T(); p.at(700, lambda: ev.append((p.call('LX96Twin;->busy()Z'), p.call('LX96Twin;->later()Z')))); ev = []; a = p.photo(); good &= show2(p, a, 'another lens is wanted after 0.7 s', 17); good &= ask('waits, then switches', (ev, p.restarts), ([(1, 1)], 1))
    p = T(); ev = []
    def press(): p.call('Lacquire;->boundary150()V'); p.plan([(36283348, 362)] * 2, (29999993, 997)); p.call('Lacquire;->start150(Ljava/lang/Object;)V', p.p.get('X96GEN150')); ev.append([x[-60:] for x in p.lines if 'no 50 MP photo' in x])
    p.at(900, press); a = p.photo(); good &= ask('a press that gets past the gate', (ev, bool(p.rep), p.live50 <= 17, not p.static.get('LX96Twin;->cur:LX96Twin;'), p.faults), ([['X200U_V3_0 no 50 MP photo: another one has the camera']], True, True, True, []))
    for ms in 60, 250, 330, 600, 1200, 1350, 1500:
        p = T(); p.at(ms, p.leave); a = p.photo(quiet=4000); good &= show2(p, a, 'GCam closes the camera after %d ms' % ms, None, left=1); good &= ask('GCam hears of the end of its session', [x[1] for x in p.told].count('onClosed'), 1)
    return good


if __name__ == '__main__':
    new, gcam = sys.argv[2], sys.argv[3:]; T = twin(new, gcam); good = True
    for lens in '345':
        for he in 0, 1:
            n = 20 if he else 17; w = 'camera %s%s ' % (lens, ' HDR+E' if he else ''); p = T(lens=lens); a = p.photo(he=he); good &= show2(p, a, w + 'first', n); b = p.photo(he=he); good &= show2(p, b, w + 'second', n)
    good &= more(T)
    print('ALL OK' if good else 'WRONG')
