#!/usr/bin/env python3
"""X96_324: burst stall watchdog.
Pre-existing intermittent HAL stall (logs 8771d236 on 313/315, 96e0b382 on 323): after a night HDR+e burst
(~120-200 ms x 28 full-size frames) the HAL answers nothing at all — no RAW frames, no failures, even preview results
stop — until the app is left; reopening works. 2 of 9 such bursts; no common factor found in our logs.

- acquire.fire150, right after captureBurst (before dg()): clear X96WD324, create a watchdog `acquire` instance
  (ae309View null, ae309Session = this burst's generation object) and post it on the burst handler with
  postDelayed(…, 5000) via reflection (same mechanism as the 310 AE guard).
- LX96C.onCaptureCompleted / onCaptureFailed / onCaptureBufferLost: heartbeat X96WD324 (any answer for the burst).
- acquire.run (view-null path): if ae309Session != null it is the watchdog: return if the generation changed, a
  heartbeat arrived, the camera session is gone (X96S), the shot uses manual exposure (X96MANUALNS) or
  Download/x96_wd324_off.txt exists. Otherwise log `X96_324 STALL ...` and restart the camera the way the LMC menu
  does (mod.add.camera_fast_restart = 1; mod.add.onRestart(): relaunch CameraActivity + process exit). The shot is lost;
  the app comes back by itself. Not a warm-up; nothing changes for answered bursts.
Parent: exact X96_323. Only classes5.dex changes.

Usage: python3 build324.py XENIUS_X96_323_UNSIGNED.apk XENIUS_X96_324_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '3dcb293579afbab2608f83b52cc08ebd773fae32c1cf78554c6b5229062942ea', 'parent is not exact X96_323'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402  (dexinfo reads base.dex)

assert hashlib.sha256(d.b).hexdigest() == 'd42dc408664a3bd76d93e24cb6a94bb9716cad28a6371dbf0a8ec2c062bfccc5'
A = p.A
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def T(t): return d.types.index(t)
def F(c, n):
    r = [i for i, (cc, t, nn) in enumerate(oldfields) if cc == T(c) and nn == n]; assert len(r) == 1, (c, n); return r[0]
FIRE, RUN = M('Lacquire;', 'fire150'), M('Lacquire;', 'run', '()V')
CC = M('LX96C;', 'onCaptureCompleted'); CF = M('LX96C;', 'onCaptureFailed'); CB = M('LX96C;', 'onCaptureBufferLost')
LG, FLAG, DG, INIT = M('Lacquire;', 'lg'), M('Lacquire;', 'flag154'), M('Lacquire;', 'dg'), M('Lacquire;', '<init>', '()V')
GETPROPS = M('Ljava/lang/System;', 'getProperties'); MGET = M('Ljava/util/Map;', 'get'); MPUT = M('Ljava/util/Map;', 'put'); MREM = M('Ljava/util/Map;', 'remove')
GETCLASS = M('Ljava/lang/Object;', 'getClass'); GETMETHOD = M('Ljava/lang/Class;', 'getMethod'); INVOKE = M('Ljava/lang/reflect/Method;', 'invoke')
LVALUEOF = M('Ljava/lang/Long;', 'valueOf', '(J)Ljava/lang/Long;'); ONRESTART = M('Lmod/add;', 'onRestart')
OLDMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; X96_315 menu; X96_317 menu fix; X96_323 stock Photo session keys (no scenery.subfunction, uiSwitch_state 0); NO WARMUP'
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_324 stall watchdog 5 s; NO WARMUP')
STALL = 'X96_324 STALL: no answer from the camera 5 s after the burst was sent -> restarting the camera (shot lost)'
OFF = 'X96_324 STALL detected, watchdog off (x96_wd324_off.txt): no restart'
NEWS = [NEWMSG, 'X96WD324', 'postDelayed', 'x96_wd324_off.txt', STALL, OFF]
p.strings = sorted(set(d.strings + NEWS)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
F_SES, F_VIEW = F('Lacquire;', 'ae309Session'), F('Lacquire;', 'ae309View')
F_LTYPE, F_FAST = F('Ljava/lang/Long;', 'TYPE'), F('Lmod/add;', 'camera_fast_restart')
def ops_of(mi): return dict(d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[mi] + 12), d.b, d.codes[mi] + 16))))
def newarr(a, dst, size_reg, t): a.e(0x23 | dst << 8 | size_reg << 12, t)
def aput_o(a, v, arr, idx): a.e(0x4d | v << 8, arr | idx << 8)

# A. fire150: arm after captureBurst. v5 = burst Handler, v9 = System properties, v0..v4, v6..v8 free here.
of = ops_of(FIRE)
DGAT = [j for j, x in of.items() if x[0] == 0x0071 and x[1] == DG]; assert len(DGAT) == 1; DGAT = DGAT[0]
assert of[DGAT - 3][1] == LG and of[DGAT - 5][0] == 0x001a and d.strings[of[DGAT - 5][1]].startswith('X96_155 RAW50 initial captureBurst')
CB_AT = [j for j, x in of.items() if x[0] & 0xff == 0x6e and x[1] == M('Landroid/hardware/camera2/CameraCaptureSession;', 'captureBurst')]
assert len(CB_AT) == 1 and of[CB_AT[0]][2] == 0x502a   # captureBurst {v10, v2, v0, v5}: handler is v5
a = A()
a.cs(3, 'X96WD324'); a.inv(0x72, MREM, 9, 3)
a.br(0x38 | 5 << 8, 'skip')                                   # no handler -> no watchdog
a.e(0x22 | 4 << 8, T('Lacquire;')); a.inv(0x70, INIT, 4)
a.cs(3, 'X96GEN150'); a.inv(0x72, MGET, 9, 3); a.mr(6, 2); a.br(0x38 | 6 << 8, 'skip')
a.e(0x5b | 6 << 8 | 4 << 12, F_SES)                           # iput-object v6, v4, ae309Session
a.inv(0x6e, GETCLASS, 5); a.mr(7, 2)
a.c(8, 2); newarr(a, 8, 8, T('[Ljava/lang/Class;'))
a.e(0x1c | 0 << 8, T('Ljava/lang/Runnable;')); a.c(1, 0); aput_o(a, 0, 8, 1)
a.e(0x62 | 0 << 8, F_LTYPE); a.c(1, 1); aput_o(a, 0, 8, 1)
a.cs(0, 'postDelayed'); a.inv(0x6e, GETMETHOD, 7, 0, 8); a.mr(7, 2)
a.c(8, 2); newarr(a, 8, 8, T('[Ljava/lang/Object;')); a.c(1, 0); aput_o(a, 4, 8, 1)
a.e(0x16 | 2 << 8, 5000); a.inv(0x71, LVALUEOF, 2, 3); a.mr(0, 2); a.c(1, 1); aput_o(a, 0, 8, 1)
a.inv(0x6e, INVOKE, 7, 5, 8)
a.label('skip')
p.IN[FIRE] = {DGAT: a}

# B. heartbeats (v0, v1 are scratch at entry of each callback).
for mi in (CC, CF, CB):
    h = A(); h.inv(0x71, GETPROPS); h.mr(0, 2); h.cs(1, 'X96WD324'); h.inv(0x72, MPUT, 0, 1, 1)
    p.IN[mi] = {0: h}
assert ops_of(CC)[0][0] == 0x001c and ops_of(CF)[0][0] == 0x0022 and ops_of(CB)[0][0] == 0x0022

# C. run(): watchdog branch before the view-null startup path.
orun = ops_of(RUN)
assert orun[0] == [0xf154, F_VIEW] and orun[2] == [0x0138, 324]          # iget-object v1, v15, ae309View ; if-eqz v1 -> 326
assert orun[326][1] == GETPROPS
w = A()
w.e(0x54 | 2 << 8 | 15 << 12, F_SES); w.br(0x38 | 2 << 8, 'old')     # not a watchdog -> old startup path (after this block)
w.inv(0x71, GETPROPS); w.mr(0, 2)
w.cs(1, 'X96GEN150'); w.inv(0x72, MGET, 0, 1); w.mr(1, 2); w.if2(0x33, 1, 2, 'ret')     # generation changed
w.cs(1, 'X96WD324'); w.inv(0x72, MGET, 0, 1); w.mr(1, 2); w.br(0x39 | 1 << 8, 'ret')    # an answer arrived
w.cs(1, 'X96S'); w.inv(0x72, MGET, 0, 1); w.mr(1, 2); w.br(0x38 | 1 << 8, 'ret')       # camera session gone
w.cs(1, 'X96MANUALNS'); w.inv(0x72, MGET, 0, 1); w.mr(1, 2); w.br(0x39 | 1 << 8, 'ret')  # manual exposure: may be long
w.cs(1, 'x96_wd324_off.txt'); w.inv(0x71, FLAG, 1); w.mr(1); w.br(0x38 | 1 << 8, 'act')
w.cs(1, OFF); w.inv(0x71, LG, 1); w.go('ret')
w.label('act')
w.cs(1, STALL); w.inv(0x71, LG, 1)
w.c(1, 1); w.e(0x67 | 1 << 8, F_FAST); w.inv(0x71, ONRESTART)
w.label('ret'); w.e(0x000e)
w.label('old')
p.IN[RUN] = {326: w}
users = set()
for mi, co in d.codes.items():
    for j, x in d.ins(list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))):
        if x[0] & 255 == 0x1a and d.strings[x[1]] in (OLDMSG,): users.add((mi, d.strings[x[1]]))
assert len(users) == 1, users
CHANGED = (FIRE, RUN, CC, CF, CB)
mo = d.u4(52); maps = [s.unpack_from('<HHII', d.b, mo + 4 + i * 12) for i in range(d.u4(mo))]
assert next(x[2] for x in maps if x[0] == 0x1001) == 198
helper = bytes(p.build())
assert helper[12:32] == hashlib.sha1(helper[32:]).digest() and s.unpack_from('<I', helper, 8)[0] == zlib.adler32(helper[12:]) & 0xffffffff
(D / 'classes5.dex').write_bytes(helper)

# Validate: same methods, only bracket149 code changed, branch targets on instruction starts.
hctx = {'data': helper, '__name__': 'scan'}
exec((D / 'dexinfo.py').read_text().replace("Path(__file__).resolve().with_name('base.dex').read_bytes()", 'data')
     .split("if __name__=='__main__':")[0], hctx)
assert hctx['methods'] == d.methods
for i, o in hctx['codes'].items():
    r, ni, no, nt, dbg, n = s.unpack_from('<HHHHII', helper, o)
    ww = list(s.unpack_from('<%dH' % n, helper, o + 16)); items = list(hctx['ins'](ww)); starts = {j for j, x in items}
    for j, x in items:
        op = x[0] & 255
        if op == 0x28: off = s.unpack('b', bytes([x[0] >> 8]))[0]
        elif op == 0x29 or 0x32 <= op <= 0x3d: off = s.unpack('<h', s.pack('<H', x[1]))[0]
        elif op == 0x2a: off = s.unpack('<i', s.pack('<HH', *x[1:]))[0]
        else: off = None
        if off is not None: assert j + off in starts, (hex(i), j, off)
    if i not in CHANGED:
        oo = d.codes[i]; on = d.u4(oo + 12)
        old = list(s.unpack_from('<%dH' % on, d.b, oo + 16))
        # string indices shift (two new strings); compare after mapping old string ids
        mapped = []
        for j, x in d.ins(old):
            x = list(x)
            if x[0] & 255 == 0x1a: x[1] = p.remap[x[1]]
            elif x[0] & 255 == 0x1b: st = p.remap[x[1] | x[2] << 16]; x[1] = st & 65535; x[2] = st >> 16
            mapped += x
        assert ww == mapped, hex(i)
print('PASS classes5: methods equal; only fire150, run, and the three X96C callbacks changed; branches land on instructions')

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
