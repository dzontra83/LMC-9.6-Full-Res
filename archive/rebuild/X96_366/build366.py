#!/usr/bin/env python3
"""X96_366. Exact parent: X96_365. Only classes5 changes. All three changes are on by default, each with an off file.

Owner 2026-12-15 00:33 ("make all default, and only put txt to disable them"), from docs/X300U_AUDIT_2026-12-15.md:

1. Stall recovery (fixes the frozen first HDR+e shot at night; two in the 14 Dec log). The 324 watchdog runs 6 s after
   the burst (was 5 s). It acts only when our burst got no answer at all AND the camera delivered no result of any kind
   for 4 s ("total silence": X96V.vf, called for every camera result, now stamps X96HB366 = elapsedRealtime).
   Stage 1 (burst handler thread): log, post the same watchdog instance to the main looper for 2.5 s, then
   CameraCaptureSession.abortCaptures() by reflection and X96V.ri() (viewfinder re-sent). The risky calls run inside
   run()'s existing try range (handler: the 310 "AE guard reflection failure" line), after stage 2 is already posted.
   Stage 2 (main thread): if our burst got an answer or a camera result arrived in the last 2 s -> log "answered again";
   otherwise the 324 restart (mod.add.camera_fast_restart = 1; onRestart()). Camera alive but no 50 MP answer -> log only.
   Off: Download/x96_stall366_off.txt (then 324/340 as before: log only unless x96_wd324_on.txt).
2. HDR+e: GCam's own stills first. fire150 holds the 50 MP burst (first frame alone or whole list) for 150 ms on the
   burst handler (a fresh acquire with the list in ae309Session; acquire.run sends it with vparm191 + captureBurst), so
   GCam's 12-20 stills reach the driver first and the cold switch to 50 MP has only our own requests behind it.
   X96GF366G = the shot's generation; next150 then waits 2 s longer for those shots (start150 2.1 s, retry272 4 s,
   give-up 6 s instead of 0.1 / 2 / 4 s). 358's x96_gfirst358 (HDR+, opt-in) unchanged. Off: x96_gfirst366_off.txt.
3. The 326 "quick re-create" logcat dump (force=1, bypassing dump258's 5 s limit; 67 dumps in 9 s while scrolling the
   manual shutter dial) and its log line: at most once per 60 s. Off: x96_qr366_off.txt.

Usage: python3 build366.py XENIUS_X96_365_UNSIGNED.apk XENIUS_X96_366_UNSIGNED.apk
"""

import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'd36bd825cb7ba7352af119b2ff80ef5e49bd4773cc479a9ed3206ec8d630b851', 'parent is not exact X96_365'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

assert hashlib.sha256(d.b).hexdigest() == 'e93d5fdf2191032f0768654f63699ac1d0ddf8c93fbbb20dcfa304b9d5413a22'
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def T(t): return d.types.index(t)
def code_of(mi): co = d.codes[mi]; return list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))
def ops(mi): return dict(d.ins(code_of(mi)))
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
def F(c, n): r = [i for i, (fc, ft, fn) in enumerate(oldfields) if d.types[fc] == c and fn == n]; assert len(r) == 1, (c, n); return r[0]
S = d.strings.index
OLDMSG = {d.strings[x[1]] for mi in d.codes for j, x in d.ins(code_of(mi))
          if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
assert len(OLDMSG) == 1 and 'X96_365' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_366 stall recovery on: soft reset, then camera restart (off: '
                        'x96_stall366_off.txt), HDR+e GCam stills before the 50 MP burst (off: x96_gfirst366_off.txt), '
                        'quick re-create logcat at most once a minute (off: x96_qr366_off.txt); NO WARMUP')

# ---- strings
OFF_STALL, OFF_GF, OFF_QR = 'x96_stall366_off.txt', 'x96_gfirst366_off.txt', 'x96_qr366_off.txt'
HB, ST, GFG, QR = 'X96HB366', 'X96ST366', 'X96GF366G', 'X96QR366'
HELD = "X96_366 HDR+e: 50 MP burst held 150 ms so GCam's own stills go first"
SENT = "X96_366 HDR+e: 50 MP burst sent after GCam's own stills"
STALE = 'X96_366 held 50 MP burst dropped (shot or session changed)'
ALIVE = 'X96_366 no 50 MP answer 6 s after the burst, but the camera still delivers frames: no reset'
RESET = 'X96_366 STALL: no answer 6 s after the burst and no camera frame for 4 s -> soft reset (abortCaptures + viewfinder)'
RSENT = 'X96_366 soft reset sent; camera restart in 2.5 s if it stays silent'
BACK = 'X96_366 soft reset: the camera answered again (this shot is lost, no restart)'
DEAD = 'X96_366 STALL: camera still silent 2.5 s after the soft reset -> restarting the camera (shot lost)'
ABORT = 'abortCaptures'
NEW = [NEWMSG, OFF_STALL, OFF_GF, OFF_QR, HB, ST, GFG, QR, HELD, SENT, STALE, ALIVE, RESET, RSENT, BACK, DEAD, ABORT]
for k in NEW: assert k not in d.strings, k
for k in ['postDelayed', 'X96GEN150', 'X96SES272', 'X96CB148', 'X96H', 'X96WD324', 'X96AE309Pending',
          'x96_wd324_on.txt', 'X96BL272']:
    assert k in d.strings, k
p.strings = sorted(set(d.strings + NEW)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
A = p.A

# ---- ids
RUN, FIRE, NEXT, VF, APPLY = (M('Lacquire;', 'run'), M('Lacquire;', 'fire150'), M('Lacquire;', 'next150'),
                              M('LX96V;', 'vf'), M('Lacquire;', 'apply'))
AEV, AES, LTYPE = F('Lacquire;', 'ae309View'), F('Lacquire;', 'ae309Session'), F('Ljava/lang/Long;', 'TYPE')
HE, FLAG, LG, AINIT = M('Lacquire;', 'he'), M('Lacquire;', 'flag154'), M('Lacquire;', 'lg'), M('Lacquire;', '<init>', '()V')
MGET, MPUT, MREM = M('Ljava/util/Map;', 'get'), M('Ljava/util/Map;', 'put'), M('Ljava/util/Map;', 'remove')
GETP, GCLS = M('Ljava/lang/System;', 'getProperties'), M('Ljava/lang/Object;', 'getClass')
GMETH, MINV = M('Ljava/lang/Class;', 'getMethod'), M('Ljava/lang/reflect/Method;', 'invoke')
LVO, LONGV = M('Ljava/lang/Long;', 'valueOf', '(J)Ljava/lang/Long;'), M('Ljava/lang/Long;', 'longValue')
ELAP = M('Landroid/os/SystemClock;', 'elapsedRealtime')
HINIT, MAINL = M('Landroid/os/Handler;', '<init>', '(Landroid/os/Looper;)V'), M('Landroid/os/Looper;', 'getMainLooper')
VG, VRI, RR = M('LX96V;', 'g'), M('LX96V;', 'ri'), M('LX96V;', 'rr')
VPARM = M('Lacquire;', 'vparm191')
CBURST = M('Landroid/hardware/camera2/CameraCaptureSession;', 'captureBurst')
TACQ, TLIST, THND, TLNG = T('Lacquire;'), T('Ljava/util/List;'), T('Landroid/os/Handler;'), T('Ljava/lang/Long;')
TCLSA, TOBJA, TRUN = T('[Ljava/lang/Class;'), T('[Ljava/lang/Object;'), T('Ljava/lang/Runnable;')
TSES = T('Landroid/hardware/camera2/CameraCaptureSession;')
TCB = T('Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;')

# ---- original instructions at every insertion point
orr, ofi, onx, ovf, oap = ops(RUN), ops(FIRE), ops(NEXT), ops(VF), ops(APPLY)
assert orr[0] == [0xf154, AEV]                                                    # iget-object v1, v15, ae309View (365 toast)
assert orr[325] == [0x021a, S('X96AE309Pending')]                                 # AE guard cancelled (inside try 35..336)
assert orr[357] == [0xf254, AES] and orr[359][0] == 0x0238                         # watchdog: v2 = ae309Session
assert orr[361][1] == GETP and orr[364] == [0x000c] and orr[365] == [0x011a, S('X96GEN150')] and orr[371][0] & 0xff == 0x33
assert orr[373] == [0x011a, S('X96WD324')]
assert orr[397] == [0x011a, S('x96_wd324_on.txt')]
assert orr[418][0] & 0xff == 0x67 and orr[420][0] & 0xff == 0x71 and orr[423] == [0x000e]
SPUT_FAST, CALL_RESTART = orr[418], orr[420]
assert ofi[2992] == [0x1071, VPARM, 0x000a] and ofi[2995] == [0x406e, CBURST, 0x503a]   # gentle: [S1] in v3
assert ofi[3000] == [0x1071, VPARM, 0x000a] and ofi[3003] == [0x406e, CBURST, 0x502a]   # whole list in v2
assert ofi[2998][0] & 0xff == 0x29 and ofi[3006] == [0x031a, S('X96BL272')]
assert ofi[3077] == [0x0216, 5000]                                                # watchdog delay
assert onx[77] == [0x0071, ELAP, 0] and onx[81] == [0x059c, 0x0305] and onx[83] == [0x0716, 100]
assert onx[100] == [0x0716, 2000] and onx[109] == [0x0716, 4000]
assert ovf[0] == [0x0071, RR, 0]
assert oap[348] == [0x041a, S('X96_326 UI built again within 4 s of the previous build (the previous window closed early) - logcat follows')]
assert oap[353] == [0x041a, S('quick re-create (X96_326)')] and oap[355] == [0x1512] and oap[359][0] & 0xff == 0x22
assert oap[294][1] == M('Ljava/lang/System;', 'currentTimeMillis') and oap[297] == [0x020b]
assert oap[291][1] == MPUT and oap[291][2] & 0xf == 1                             # v1 is the properties map here

# ===================================================================================================== run()
# pc 0: a held burst (ae309Session is a List) goes straight to the block at 325 (before the 365 toast block, so it
# can never take a pending done-toast by mistake). v0 = properties: the original 325 code reads v0.
r0 = A()
r0.e(0x54 | 2 << 8 | 15 << 12, AES); r0.iof(3, 2, TLIST); r0.ifz(3, 'orig')
r0.inv(0x71, GETP); r0.mr(0, 2); r0.go(325)
r0.label('orig')

# pc 325 (inside try 35..336): AE guard instances (view set) run the original code. Otherwise: send a held burst, or
# watchdog stage 1 (soft reset). Only v15 and freshly written registers are read here (merge point of many paths).
b = A()
b.e(0x54 | 1 << 8 | 15 << 12, AEV); b.ifz(1, 'orig', 0x39)
b.inv(0x71, GETP); b.mr(0, 2)
b.e(0x54 | 2 << 8 | 15 << 12, AES); b.iof(3, 2, TLIST); b.ifz(3, 'reset')
b.cast(2, TLIST)
b.cs(1, GFG); b.inv(0x72, MGET, 0, 1); b.mr(6, 2)
b.cs(1, 'X96GEN150'); b.inv(0x72, MGET, 0, 1); b.mr(7, 2); b.if2(0x33, 6, 7, 'stale')
b.cs(1, 'X96SES272'); b.inv(0x72, MGET, 0, 1); b.mr(3, 2); b.ifz(3, 'stale'); b.cast(3, TSES)
b.cs(1, 'X96CB148'); b.inv(0x72, MGET, 0, 1); b.mr(4, 2); b.ifz(4, 'stale'); b.cast(4, TCB)
b.cs(1, 'X96H'); b.inv(0x72, MGET, 0, 1); b.mr(5, 2); b.ifz(5, 'stale'); b.cast(5, THND)
b.inv(0x71, VPARM, 3); b.inv(0x6e, CBURST, 3, 2, 4, 5)
b.cs(1, SENT); b.inv(0x71, LG, 1); b.e(0x0e)
b.label('stale'); b.cs(1, STALE); b.inv(0x71, LG, 1); b.e(0x0e)
b.label('reset')
b.cs(1, RESET); b.inv(0x71, LG, 1)
b.cs(1, ST); b.inv(0x72, MPUT, 0, 1, 2)                                            # stage-2 marker = generation
b.e(0x22 | 4 << 8, THND); b.inv(0x71, MAINL); b.mr(5, 2); b.inv(0x70, HINIT, 4, 5)  # v4 = main-looper handler
b.inv(0x6e, GCLS, 4); b.mr(5, 2)
b.c(8, 2); b.e(0x23 | 7 << 8 | 8 << 12, TCLSA)
b.e(0x1c | 8 << 8, TRUN); b.c(9, 0); b.e(0x4d | 8 << 8, 7 | 9 << 8)
b.e(0x62 | 8 << 8, LTYPE); b.c(9, 1); b.e(0x4d | 8 << 8, 7 | 9 << 8)
b.cs(6, 'postDelayed'); b.inv(0x6e, GMETH, 5, 6, 7); b.mr(5, 2)
b.c(8, 2); b.e(0x23 | 7 << 8 | 8 << 12, TOBJA)
b.c(9, 0); b.e(0x4d | 15 << 8, 7 | 9 << 8)                                         # this watchdog -> stage 2
b.e(0x16 | 10 << 8, 2500); b.inv(0x71, LVO, 10, 11); b.mr(8, 2); b.c(9, 1); b.e(0x4d | 8 << 8, 7 | 9 << 8)
b.inv(0x6e, MINV, 5, 4, 7)                                                         # stage 2 posted first
b.cs(1, 'X96SES272'); b.inv(0x72, MGET, 0, 1); b.mr(3, 2); b.ifz(3, 'vf')
b.inv(0x6e, GCLS, 3); b.mr(5, 2)
b.c(8, 0); b.e(0x23 | 7 << 8 | 8 << 12, TCLSA)
b.cs(6, ABORT); b.inv(0x6e, GMETH, 5, 6, 7); b.mr(5, 2)
b.c(8, 0); b.e(0x23 | 7 << 8 | 8 << 12, TOBJA)
b.inv(0x6e, MINV, 5, 3, 7)                                                         # session.abortCaptures()
b.label('vf')
b.inv(0x71, VG); b.mr(3, 2); b.inv(0x6e, VRI, 3)                                    # viewfinder request again
b.cs(1, RSENT); b.inv(0x71, LG, 1); b.e(0x0e)
b.label('orig')

# pc 373 (gen unchanged; v0 = properties, v2 = generation): watchdog stage 2 on the main thread.
w = A()
w.cs(1, ST); w.inv(0x72, MGET, 0, 1); w.mr(3, 2); w.if2(0x33, 3, 2, 'orig')
w.inv(0x72, MREM, 0, 1)
w.cs(1, 'X96WD324'); w.inv(0x72, MGET, 0, 1); w.mr(3, 2); w.ifz(3, 'back', 0x39)
w.cs(1, HB); w.inv(0x72, MGET, 0, 1); w.mr(3, 2); w.ifz(3, 'dead')
w.cast(3, TLNG); w.inv(0x6e, LONGV, 3); w.mr(4, 1)
w.inv(0x71, ELAP); w.mr(6, 1); w.e(0x9c | 6 << 8, 6 | 4 << 8)                      # v6 = age of the last result
w.e(0x16 | 4 << 8, 2000); w.e(0x31 | 8 << 8, 6 | 4 << 8); w.ifz(8, 'dead', 0x3b)
w.label('back'); w.cs(1, BACK); w.inv(0x71, LG, 1); w.e(0x0e)
w.label('dead'); w.cs(1, DEAD); w.inv(0x71, LG, 1)
w.c(1, 1); w.e(*SPUT_FAST); w.e(*CALL_RESTART); w.e(0x0e)
w.label('orig')

# pc 397 (our burst got no answer within 6 s, session there, not manual): total silence -> stage 1, else log only.
t = A()
t.cs(1, OFF_STALL); t.inv(0x71, FLAG, 1); t.mr(1); t.ifz(1, 'orig', 0x39)          # off: 324 / 340 as before
t.cs(1, HB); t.inv(0x72, MGET, 0, 1); t.mr(3, 2); t.ifz(3, 'silent')
t.cast(3, TLNG); t.inv(0x6e, LONGV, 3); t.mr(4, 1)
t.inv(0x71, ELAP); t.mr(6, 1); t.e(0x9c | 6 << 8, 6 | 4 << 8)
t.e(0x16 | 4 << 8, 4000); t.e(0x31 | 8 << 8, 6 | 4 << 8); t.ifz(8, 'silent', 0x3b)
t.cs(1, ALIVE); t.inv(0x71, LG, 1); t.go(423)
t.label('silent'); t.go(325)
t.label('orig')
p.IN[RUN] = {0: r0, 325: b, 373: w, 397: t}

# ===================================================================================================== fire150
def defer(lst):
    f = A()
    f.inv(0x71, HE); f.mr(4); f.ifz(4, 'orig')
    f.cs(4, OFF_GF); f.inv(0x71, FLAG, 4); f.mr(4); f.ifz(4, 'orig', 0x39)
    f.ifz(5, 'orig')                                                               # v5 = burst handler
    f.cs(4, 'X96GEN150'); f.inv(0x72, MGET, 9, 4); f.mr(6, 2)
    f.cs(4, GFG); f.inv(0x72, MPUT, 9, 4, 6)
    f.e(0x22 | 6 << 8, TACQ); f.inv(0x70, AINIT, 6)
    f.e(0x5b | lst << 8 | 6 << 12, AES)                                            # held list -> ae309Session
    f.inv(0x6e, GCLS, 5); f.mr(7, 2)
    f.c(4, 2); f.e(0x23 | 8 << 8 | 4 << 12, TCLSA)
    f.e(0x1c | 1 << 8, TRUN); f.c(4, 0); f.e(0x4d | 1 << 8, 8 | 4 << 8)
    f.e(0x62 | 1 << 8, LTYPE); f.c(4, 1); f.e(0x4d | 1 << 8, 8 | 4 << 8)
    f.cs(4, 'postDelayed'); f.inv(0x6e, GMETH, 7, 4, 8); f.mr(7, 2)
    f.c(4, 2); f.e(0x23 | 8 << 8 | 4 << 12, TOBJA)
    f.c(4, 0); f.e(0x4d | 6 << 8, 8 | 4 << 8)
    f.e(0x16 | 0 << 8, 150); f.inv(0x71, LVO, 0, 1); f.mr(1, 2); f.c(4, 1); f.e(0x4d | 1 << 8, 8 | 4 << 8)
    f.inv(0x6e, MINV, 7, 5, 8)
    f.cs(4, HELD); f.inv(0x71, LG, 4)
    f.go(3006)
    f.label('orig')
    return f
p.IN[FIRE] = {2992: defer(3), 3000: defer(2)}
p.REPL[FIRE] = {3077: [0x0216, 6000]}

# ===================================================================================================== next150
n = A()
n.cs(1, GFG); n.inv(0x72, MGET, 0, 1); n.mr(1, 2); n.if2(0x33, 1, 2, 'orig')
n.e(0x16 | 7 << 8, 2000); n.e(0xbc | 5 << 8 | 7 << 12)                              # elapsed -= 2000 (held burst)
n.label('orig')
p.IN[NEXT] = {83: n}

# ===================================================================================================== X96V.vf
v = A()
v.inv(0x71, ELAP); v.mr(0, 1); v.inv(0x71, LVO, 0, 1); v.mr(2, 2)
v.inv(0x71, GETP); v.mr(3, 2); v.cs(4, HB); v.inv(0x72, MPUT, 3, 4, 2)
p.IN[VF] = {0: v}

# ===================================================================================================== apply (326)
q = A()
q.cs(4, OFF_QR); q.inv(0x71, FLAG, 4); q.mr(5); q.ifz(5, 'orig', 0x39)
q.cs(4, QR); q.inv(0x72, MGET, 1, 4); q.mr(5, 2); q.ifz(5, 'first')
q.cast(5, TLNG); q.inv(0x6e, LONGV, 5); q.mr(9, 1); q.e(0x9c | 9 << 8, 2 | 9 << 8)    # v9 = now - last dump
q.e(0x17 | 11 << 8, 60000 & 0xffff, 60000 >> 16); q.e(0x31 | 11 << 8, 9 | 11 << 8)
q.ifz(11, 359, 0x3a)                                                                 # < 60 s: skip line + dump
q.label('first'); q.inv(0x71, LVO, 2, 3); q.mr(5, 2); q.cs(4, QR); q.inv(0x72, MPUT, 1, 4, 5)
q.label('orig')
p.IN[APPLY] = {348: q}

users = {mi for mi in d.codes for j, x in d.ins(code_of(mi)) if x[0] & 255 == 0x1a and x[1] == S(OLDMSG)}
assert users == {RUN}
CHANGED = {RUN, FIRE, NEXT, VF, APPLY}
helper = bytes(p.build())
assert helper[12:32] == hashlib.sha1(helper[32:]).digest() and s.unpack_from('<I', helper, 8)[0] == zlib.adler32(helper[12:]) & 0xffffffff
(D / 'classes5.dex').write_bytes(helper)
hctx = {'data': helper, '__name__': 'scan'}
exec((D / 'dexinfo.py').read_text().replace("Path(__file__).resolve().with_name('base.dex').read_bytes()", 'data')
     .split("if __name__=='__main__':")[0], hctx)
assert hctx['methods'] == d.methods
for i, oo in hctx['codes'].items():
    n_ = s.unpack_from('<I', helper, oo + 12)[0]; ww = list(s.unpack_from('<%dH' % n_, helper, oo + 16))
    items = list(hctx['ins'](ww)); starts = {j for j, x in items}
    for j, x in items:
        op = x[0] & 255
        if op == 0x28: off = s.unpack('b', bytes([x[0] >> 8]))[0]
        elif op == 0x29 or 0x32 <= op <= 0x3d: off = s.unpack('<h', s.pack('<H', x[1]))[0]
        elif op == 0x2a: off = s.unpack('<i', s.pack('<HH', *x[1:]))[0]
        else: off = None
        if off is not None: assert j + off in starts, (hex(i), j, off)
    if i in CHANGED: continue
    mapped = []
    for j, x in d.ins(code_of(i)):
        x = list(x)
        if x[0] & 255 == 0x1a: x[1] = p.remap[x[1]]
        elif x[0] & 255 == 0x1b: st = p.remap[x[1] | x[2] << 16]; x[1] = st & 65535; x[2] = st >> 16
        mapped += x
    assert ww == mapped, hex(i)
print('PASS classes5: only run, fire150, next150, X96V.vf, apply changed; branches on instructions')

exec('def header(z,i):' + (D / 'build_x96_284.py').read_text().split('def header(z,i):', 1)[1].split('with zipfile.ZipFile(BASE) as a:', 1)[0])
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT, 'w', allowZip64=False, compresslevel=6) as dst:
    for entry in src.infolist():
        i = copy.copy(entry); i._compresslevel = 6
        if i.filename == 'classes5.dex': header(dst, i); dst.writestr(i, helper)
        else: copyraw(dst, src, i, entry)
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT) as dst, OUT.open('rb') as f:
    assert dst.testzip() is None and src.namelist() == dst.namelist()
    for i in dst.infolist():
        assert dst.read(i.filename) == (helper if i.filename == 'classes5.dex' else src.read(i.filename)), i.filename
        if i.compress_type == 0:
            f.seek(i.header_offset + 26); nn, e = s.unpack('<HH', f.read(4))
            assert (i.header_offset + 30 + nn + e) % (16384 if i.filename.startswith('lib/') else 4) == 0, i.filename
    print('APK CRC, byte equality, alignment PASS', len(dst.infolist()))
print('classes5 SHA256', hashlib.sha256(helper).hexdigest())
print('APK SHA256', hashlib.file_digest(OUT.open('rb'), 'sha256').hexdigest())
