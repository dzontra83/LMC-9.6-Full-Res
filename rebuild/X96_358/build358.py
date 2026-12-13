#!/usr/bin/env python3
"""X96_358: taking 50 MP pictures. Parent: X96_356 (recognised by its classes5.dex). Changes classes5 and classes2, adds
classes6 (java/src/set_progress.java). 12 MP / DCG unchanged. No change to brightness, colour, noise or merge.

1. fire150: the burst goes out in one piece. 6 requests are queued at once (the driver keeps 6 full-size buffers ready:
   RDI_READY_QUEUE_MIN), each arriving frame sends the next one, and it stops at what GCam really merges (HDR+: LMC's ZSL
   frames + 2; HDR+e: the plan + 3 spare) instead of always capturing 28 and dropping the rest. GCam merges exactly as many
   frames as before. The first frame of every such burst goes alone (329; before: HDR+e, first burst of a session): measured, the
   rest then comes in one row (HDR+ 11, HDR+e 21-22 frames); without it the HDR+e burst broke into 3-4 pieces.
   x96_gfirst358_on.txt (test, off): an HDR+ burst goes out 60 ms later, after GCam's own two stills (set_progress.Order).
   apply (shutter press): held back until the previous shot has handed its frames to GCam (set_progress.Gate);
   x96_wait358_off.txt = off.
   x96_novf358_on.txt (test, off): the viewfinder request is stopped while the burst is out (set_progress.Vf). x96_burst358_off.txt = the bursts of 355.
2. sb273: the 12 MP stand-in after a camera-driver crash has the right colours (set_progress.unmeter, toStandard).
3. Progress on GCam's own ring from the first 50 MP frame. x96_ring358_off.txt = off. classes2 ldp.c hands over the shot's
   progress object; the 15 code units come from the Pixel-only hybrid AE key (nyj.a, null on every other phone), same
   method size, every other byte of classes2 unchanged.
4. The viewfinder comes back by itself after a driver crash (set_progress.Watch). x96_revive358_off.txt = off.
5. Test switch x96_keys310_on.txt (apply), off by default: viewfinder and session send the two session keys of the still
   request again (scenery.subfunction 5, uiSwitch_state 2), as in 310-322. 323 took them out for the landscape AF.

Usage: java/build.sh; python3 build358.py XENIUS_X96_356_UNSIGNED.apk XENIUS_X96_358_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
sha = lambda b: hashlib.sha256(b).hexdigest()
z = zipfile.ZipFile(BASE)
assert sha(z.read('classes5.dex')) == '2e2f212985f04d944aa61b72f052944f0c449b1108bc76bddb24ac036ea8861b', 'parent is not X96_356'
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def T(t): return d.types.index(t)
def code_of(mi): co = d.codes[mi]; return list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))
def ops(mi): return dict(d.ins(code_of(mi)))
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
FIRE, ACC, SB, APPLY = (M('Lacquire;', n) for n in ('fire150', 'accept150', 'sb273', 'apply'))
LG, HE, FLAG = M('Lacquire;', 'lg'), M('Lacquire;', 'he'), M('Lacquire;', 'flag154')
ZSLF = M('Lmod/add;', 'setZSLFrames')
MGET, MPUT, MREM = (M('Ljava/util/Map;', n) for n in ('get', 'put', 'remove'))
LONGV, SIZE = M('Ljava/lang/Long;', 'longValue'), M('Ljava/util/List;', 'size')
IVO = M('Ljava/lang/Integer;', 'valueOf', '(I)Ljava/lang/Integer;')
SBC, SBTO = M('Ljava/lang/StringBuilder;', '<init>'), M('Ljava/lang/StringBuilder;', 'toString')
SBS = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/String;)Ljava/lang/StringBuilder;')
SBI = M('Ljava/lang/StringBuilder;', 'append', '(I)Ljava/lang/StringBuilder;')
MAP, LONG, SBT = T('Ljava/util/Map;'), T('Ljava/lang/Long;'), T('Ljava/lang/StringBuilder;')
OLDMSG = {d.strings[x[1]] for mi in d.codes for j, x in d.ins(code_of(mi))
          if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
assert len(OLDMSG) == 1 and 'X96_356' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_358 50 MP burst in one piece, progress ring, stand-in colours, viewfinder recovery; NO WARMUP')
assert NEWMSG != OLDMSG
KEYS, KLOG = 'x96_keys310_on.txt', 'X96_358 TEST viewfinder sends the still keys (scenery.subfunction 5, uiSwitch_state 2), as in 310-322'
BURST = ('X96_358 burst: total ', ', at once ', ', then one per frame: ', ', GCam needs ')
p.strings = sorted(set(d.strings + [NEWMSG, KEYS, KLOG, *BURST, 'X96P358', 'X96M358', 'fire', 'step', 'ses', 'click', 'burst', 'src', 'std', 'x96_burst358_off.txt']))
p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
S = d.strings.index

# ---- fire150 --------------------------------------------------------------------------------------------------------------
o = ops(FIRE)
assert o[0x8d6] == [0x0071 | 1 << 12, IVO, 1] and o[0x8da] == [0x1a, S('X96N')] and o[0x8df][0] == 0x4101          # v1 paced, v4 at once
assert o[0xa8e] == [0x013c, 0xfffb] and o[0xa90] == [0x031a, S('X96R329')]
assert o[0xa9d] == [0x0071, HE, 0] and o[0xaa1] == [0x0338, 0x48] and o[0xaa3] == [0x031a, S('X96G329')]
clr = p.A(); clr.cs(0, 'X96M358'); clr.inv(0x72, MREM, 9, 0)                                          # every burst starts without it
assert o[0x1af] == [0x001a, S('X96SHORT149')] and o[0x1b1] == [0x2072, MREM, 0x09]
a = p.A()                                        # free: v0 v2 v3 v5-v8; v9 System properties
a.cs(3, 'x96_burst358_off.txt'); a.inv(0x71, FLAG, 3); a.mr(3); a.ifz(3, 'old', 0x39)
a.inv(0x71, HE); a.mr(3); a.ifz(3, 'zsl')
a.cs(3, 'X96PSZ'); a.inv(0x72, MGET, 9, 3); a.mr(3, 2); a.iof(0, 3, LONG); a.ifz(0, 'old')      # HDR+e: GCam's plan
a.cast(3, LONG); a.inv(0x6e, LONGV, 3); a.mr(6, 1); a.e(0x84 | 6 << 8 | 6 << 12)               # v6 = plan
a.ifz(6, 'old', 0x3d)
a.e(0x90 | 5 << 8, 1 | 4 << 8)                                                                  # v5 = 355's total
a.e(0xd8 | 7 << 8, 6 | 3 << 8)                                                                  # plan + 3 spare
a.if2(0x37, 5, 7, 'set'); a.e(0x01 | 5 << 8 | 7 << 12); a.go('set')
a.label('zsl')
a.inv(0x71, ZSLF); a.mr(3); a.ifz(3, 'old', 0x3d)                                               # HDR+: LMC's ZSL frames + 2
a.e(0xd8 | 5 << 8, 3 | 2 << 8)
a.c(7, 28); a.if2(0x37, 5, 7, 'cap'); a.e(0x01 | 5 << 8 | 7 << 12); a.label('cap')               # the frame queue holds 28
a.e(0x01 | 6 << 8 | 5 << 12)
a.label('set')                                                                                  # v5 total, v6 = frames GCam uses
a.if2(0x37, 6, 5, 'use'); a.e(0x01 | 6 << 8 | 5 << 12); a.label('use')
a.c(4, 6); a.if2(0x35, 5, 4, 'six'); a.e(0x01 | 4 << 8 | 5 << 12); a.label('six')
a.e(0x91 | 1 << 8, 5 | 4 << 8)                                                                  # paced = total - at once
a.c(3, 1); a.inv(0x71, IVO, 3); a.mr(3, 2); a.cs(0, 'X96ZP222'); a.inv(0x72, MPUT, 9, 0, 3)     # HDR+ paces every frame too
a.inv(0x71, IVO, 6); a.mr(3, 2); a.cs(0, 'X96M358'); a.inv(0x72, MPUT, 9, 0, 3)
a.e(0x22 | 3 << 8, SBT); a.inv(0x70, SBC, 3)
for text, r in zip(BURST, (5, 4, 1, 6)):
    a.cs(0, text); a.inv(0x6e, SBS, 3, 0); a.inv(0x6e, SBI, 3, r)
a.inv(0x6e, SBTO, 3); a.mr(0, 2); a.inv(0x71, LG, 0)
a.label('old')
b = p.A()                                        # ring and recovery: free v3 v4 v6-v8; v2 = first requests
b.cs(3, 'X96P358'); b.inv(0x72, MGET, 9, 3); b.mr(3, 2); b.ifz(3, 'no'); b.cast(3, MAP)
b.cs(4, 'ses'); b.inv(0x72, MPUT, 3, 4, 10)                                                      # v10 = the session
assert o[0x1b4] == [0x0a1f, T('Landroid/hardware/camera2/CameraCaptureSession;')] and o[0xae1][2] == 0x000a
b.cs(4, 'X96M358'); b.inv(0x72, MGET, 9, 4); b.mr(6, 2); b.ifz(6, 'have', 0x39)
b.inv(0x72, SIZE, 2); b.mr(6); b.inv(0x71, IVO, 6); b.mr(6, 2)
b.label('have'); b.cs(4, 'fire'); b.inv(0x72, MPUT, 3, 4, 6)
b.label('no')
g = p.A()                                        # how the burst goes out. v2 the requests, v3 = he(), v9 props; v4 v6 free
g.cs(4, 'X96M358'); g.inv(0x72, MGET, 9, 4); g.mr(4, 2); g.ifz(4, 'keep')                        # 355's burst: as before
g.cs(4, 'X96P358'); g.inv(0x72, MGET, 9, 4); g.mr(6, 2); g.ifz(6, 'lone'); g.iof(4, 6, MAP); g.ifz(4, 'lone'); g.cast(6, MAP)
g.cs(4, 'burst'); g.inv(0x72, MPUT, 6, 4, 2); g.mr(4, 2); g.ifz(4, 'lone'); g.go(0xaef)            # classes6 sends it (Order)
g.label('lone'); g.c(3, 1); g.cs(4, 'X96G329'); g.inv(0x72, MREM, 9, 4)                          # first frame alone, every burst
g.label('keep')
assert o[0xab7] == [0x0412] and o[0xad2][0] == 0x041a and o[0xb0a][0] == 0x0422                  # v4, v6 are written again
assert o[0xac4] == [0x1612] and o[0xb14] == [0x060c] and o[0xaef] == [0x031a, S('X96BL272')]     # before they are read
p.IN[FIRE] = {0x1af: clr, 0x8d6: a, 0xa90: b, 0xaa1: g}

# ---- accept150: one 50 MP frame arrived -------------------------------------------------------------------------------------
o = ops(ACC)
assert o[0xbc] == [0x051a, S('X96N')] and o[0xbe] == [0x2072 , MGET, 0x54] and o[0xc1] == [0x080c]   # v4 = System properties
a = p.A()
a.cs(5, 'X96P358'); a.inv(0x72, MGET, 4, 5); a.mr(8, 2); a.ifz(8, 'no'); a.cast(8, MAP)
a.cs(5, 'step'); a.inv(0x72, MPUT, 8, 5, 5)
a.label('no')
p.IN[ACC] = {0xbc: a}

# ---- sb273: the 12 MP stand-in ------------------------------------------------------------------------------------------------
o = ops(SB)
assert o[0xa] == [0x0239, 0x32] and o[0xc][0] & 255 == 0x72 and o[0xc][2] == 9                     # v9 = the 12 MP frame
assert o[0x32] == [0x0839, 0x12] and o[0x34] == [0x3072, MPUT, 0x210]                            # v2 = the 50 MP buffer
a = p.A()
a.cs(2, 'X96P358'); a.inv(0x72, MGET, 0, 2); a.mr(2, 2); a.ifz(2, 'no'); a.cast(2, MAP)
a.cs(3, 'src'); a.inv(0x72, MPUT, 2, 3, 9)
a.label('no')
b = p.A()
b.cs(3, 'X96P358'); b.inv(0x72, MGET, 0, 3); b.mr(3, 2); b.ifz(3, 'no'); b.cast(3, MAP)
b.cs(4, 'std'); b.inv(0x72, MPUT, 3, 4, 2)
b.label('no')
p.IN[SB] = {0xc: a, 0x34: b}

# ---- apply: session keys of the viewfinder, test switch. v2 / v3 = "stock Photo value" (323, constants) -------------------------
o = ops(APPLY)
assert o[0x1142] == [0x1212] and o[0x1143] == [0x0238, 9] and o[0x1145][1] == S('X96_323 session: stock Photo keys (no scenery.subfunction, uiSwitch_state 0)')
assert o[0x114e] == [0x031a, S('vivo.control.scenery.subfunction')] and o[0x1155] == [0x5312]
assert o[0x115f] == [0x031a, S('vivo.control.session.uiSwitch_state')] and o[0x116b] == [0x1312] and o[0x116c] == [0x0338, 5] and o[0x1171] == [0x2312]
a = p.A()
a.cs(2, KEYS); a.inv(0x71, FLAG, 2); a.mr(2); a.ifz(2, 'off'); a.cs(3, KLOG); a.inv(0x71, LG, 3); a.label('off')
a.e(0xdf | 2 << 8, 2 | 1 << 8)                                                                  # v2 = !switch
b = p.A()
b.cs(3, KEYS); b.inv(0x71, FLAG, 3); b.mr(3); b.e(0xdf | 3 << 8, 3 | 1 << 8)                     # v3 = !switch
w = p.A()                                        # shutter press ("acquire", view): v0 props, v14 the view, v1 v2 free
assert o[0x25] == [0xe133, 9] and o[0x2e] == [0x0071, M('Lacquire;', 'on'), 0] and o[0xd1] == [0x1012] and o[0xd4] == [0x0012]
w.cs(2, 'X96P358'); w.inv(0x72, MGET, 0, 2); w.mr(1, 2); w.ifz(1, 'pass'); w.iof(2, 1, MAP); w.ifz(2, 'pass'); w.cast(1, MAP)
w.cs(2, 'click'); w.inv(0x72, MPUT, 1, 2, 14); w.mr(1, 2); w.ifz(1, 'pass'); w.go(0xd1)             # not null: press held back
w.label('pass')
p.IN[APPLY] = {0x2e: w, 0x1143: a, 0x116c: b}

# ==== classes5 =============================================================================================================
users = {mi for mi in d.codes for j, x in d.ins(code_of(mi)) if x[0] & 255 == 0x1a and x[1] == S(OLDMSG)}
assert len(users) == 1
CHANGED = {FIRE, ACC, SB, APPLY} | users
helper = bytes(p.build())
assert helper[12:32] == hashlib.sha1(helper[32:]).digest() and s.unpack_from('<I', helper, 8)[0] == zlib.adler32(helper[12:]) & 0xffffffff
(D / 'classes5.dex').write_bytes(helper)
hctx = {'data': helper, '__name__': 'scan'}
exec((D / 'dexinfo.py').read_text().replace("Path(__file__).resolve().with_name('base.dex').read_bytes()", 'data')
     .split("if __name__=='__main__':")[0], hctx)
assert hctx['methods'] == d.methods
for i, oo in hctx['codes'].items():
    n_ = s.unpack_from('<I', helper, oo + 12)[0]; ww = list(s.unpack_from('<%dH' % n_, helper, oo + 16))
    items = list(hctx['ins'](ww)); starts = {j for j, x in items}; outs = s.unpack_from('<H', helper, oo + 4)[0]
    for j, x in items:
        op = x[0] & 255
        if op == 0x28: off = s.unpack('b', bytes([x[0] >> 8]))[0]
        elif op == 0x29 or 0x32 <= op <= 0x3d: off = s.unpack('<h', s.pack('<H', x[1]))[0]
        elif op == 0x2a: off = s.unpack('<i', s.pack('<HH', *x[1:]))[0]
        else: off = None
        if off is not None: assert j + off in starts, (hex(i), j, off)
        if 0x6e <= op <= 0x72: assert x[0] >> 12 <= outs, (hex(i), j)
    if i in CHANGED: continue
    mapped = []
    for j, x in d.ins(code_of(i)):
        x = list(x)
        if x[0] & 255 == 0x1a: x[1] = p.remap[x[1]]
        elif x[0] & 255 == 0x1b: st = p.remap[x[1] | x[2] << 16]; x[1] = st & 65535; x[2] = st >> 16
        mapped += x
    assert ww == mapped, hex(i)
print('PASS classes5: only fire150, accept150, sb273, apply (+ marker user) changed')

# ==== classes2 ldp.c: hand the shot's progress object over ====================================================================
sys.path.insert(0, str(D.parents[1] / 'tools/dex'))
(D / 'base2.dex').write_bytes(z.read('classes2.dex'))
from dex import Dex   # noqa: E402
c2 = Dex(str(D / 'base2.dex')); b2 = bytearray(c2.b)
def one(name): r = [i for i in range(len(c2.methods)) if c2.mname(i) == name]; assert len(r) == 1, (name, r); return r[0]
def words(mi): co = c2.code[mi]; n_ = s.unpack_from('<I', b2, co + 12)[0]; return co, list(s.unpack_from('<%dH' % n_, b2, co + 16))
LDPC = one('Lldp;->c(Lqgk;Lktp;Lpgo;IILkqa;)V')
co, w = words(LDPC); assert s.unpack_from('<HHHH', b2, co) == (7, 7, 3, 0) and len(w) == 0x51
BF = c2.types.index('Ljava/util/function/BiFunction;')
NAME, FOR = c2.strings.index('set_progress'), one('Ljava/lang/Class;->forName(Ljava/lang/String;)Ljava/lang/Class;')
NEWI = one('Ljava/lang/Class;->newInstance()Ljava/lang/Object;')
APP = one('Ljava/util/function/BiFunction;->apply(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;')
ETOT, HYB = one('Lktp;->e(I)V'), [i for i in range(len(c2.fields)) if c2.fname(i).startswith('Lnyj;->a:')]
assert len(HYB) == 1 and NAME < 65536 and 'Lset_progress;' not in c2.types
assert w[4:7] == [0x2072, ETOT, 0x42] and w[0x23:0x25] == [0x0262, HYB[0]] and w[0x25:0x27] == [0x0238, 0xf]
assert w[0x1c:0x1e] == [0x0239, 7] and w[0x27:0x29] == [0x0262, HYB[0]] and w[0x34] & 255 == 0x54
hook = [0x031a, NAME, 0x1071, FOR, 3, 0x030c, 0x106e, NEWI, 3, 0x030c, 0x031f, BF, 0x3072, APP, 0x223]  # v3 free, v2 = progress
assert len(hook) == 15
new = w[:7] + hook + w[7:0x23] + [0, 0] + w[0x34:]
assert len(new) == len(w) and new[0x2b:0x2d] == [0x0239, 7]                                     # its target is now the first nop
s.pack_into('<%dH' % len(new), b2, co + 16, *new)
b2[12:32] = hashlib.sha1(b2[32:]).digest(); s.pack_into('<I', b2, 8, zlib.adler32(b2[12:]) & 0xffffffff)
c2new = bytes(b2); diff = [i for i in range(32, len(c2new)) if c2new[i] != c2.b[i]]
assert co + 16 + 14 <= diff[0] and diff[-1] < co + 16 + 0x34 * 2 and len(c2new) == len(c2.b)
(D / 'classes2.dex').write_bytes(c2new)
print('PASS classes2: only ldp.c changed, same size')
c6 = (D / 'classes6.dex').read_bytes()

# ==== APK ====================================================================================================================
NEW = {'classes2.dex': c2new, 'classes5.dex': helper}
exec('def header(z,i):' + (D / 'build_x96_284.py').read_text().split('def header(z,i):', 1)[1].split('with zipfile.ZipFile(BASE) as a:', 1)[0])
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT, 'w', allowZip64=False, compresslevel=6) as dst:
    assert 'classes6.dex' not in src.namelist() and 'META-INF/MANIFEST.MF' not in src.namelist()
    for entry in src.infolist():
        i = copy.copy(entry); i._compresslevel = 6
        if i.filename in NEW: header(dst, i); dst.writestr(i, NEW[i.filename])
        else: copyraw(dst, src, i, entry)
        if i.filename == 'classes5.dex':
            j = zipfile.ZipInfo('classes6.dex', entry.date_time); j.compress_type = entry.compress_type; j.external_attr = entry.external_attr
            j._compresslevel = 6; dst.writestr(j, c6)
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT) as dst, OUT.open('rb') as f:
    assert dst.testzip() is None
    assert src.namelist() == [n for n in dst.namelist() if n != 'classes6.dex'] and len(set(dst.namelist())) == len(dst.namelist())
    for i in dst.infolist():
        assert dst.read(i.filename) == (c6 if i.filename == 'classes6.dex' else NEW.get(i.filename) or src.read(i.filename)), i.filename
        if i.compress_type == 0:
            f.seek(i.header_offset + 26); nn, e = s.unpack('<HH', f.read(4))
            assert (i.header_offset + 30 + nn + e) % (16384 if i.filename.startswith('lib/') else 4) == 0, i.filename
    print('APK CRC, byte equality, alignment PASS', len(dst.infolist()))
for n in ('classes2.dex', 'classes5.dex', 'classes6.dex'): print(n, 'SHA256', sha((D / n).read_bytes()))
print('APK SHA256', hashlib.file_digest(OUT.open('rb'), 'sha256').hexdigest())
