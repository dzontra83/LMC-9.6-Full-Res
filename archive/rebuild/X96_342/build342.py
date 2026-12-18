#!/usr/bin/env python3
"""X96_342: before a 50 MP burst, wait (up to 15 s) until there is memory for it. Exact parent: X96_341.
Only classes5 changes (acquire.fire150 + marker string).
Owner log 2026-12-13 08:17 (341): 341 worked (cold first HDR+e bursts: 0 frames lost, was 22; JPEG 14.3 s vs 19 s).
Crash: a 2nd 50 MP HDR+e shot 8.6 s after the cold 1st one while GCam still held its 20 frames: MemAvailable
3703 -> 1028 MB at the 2nd shot, then `maxImages (32) has already been acquired` and 83 MB, app killed (LOW_MEMORY).
MSL drains the previous group before queuing the next. Owner 08:18: do it.
fire150 at `x145burstready` (before mem259 "shot"), only off the main thread:
  need = (frames at once + paced X96N) * 96 MB + 300 MB; MemAvailable from /proc/meminfo (as mem259);
  while avail < need and waited < 15 s: Thread.sleep(250 ms).
Logs: `X96_342 WAIT avail=<a> MB need=<n> MB (previous shot still holds frames)`, then
`X96_342 OK after <ms> ms avail=<a> MB` or `X96_342 still short after 15 s avail=<a> MB: sending anyway`.
No change when there is enough memory (the usual case).

Usage: python3 build342.py XENIUS_X96_341_UNSIGNED.apk XENIUS_X96_342_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '202f90ff5d21f07f8f887aae6dd5dbc2145145ff5a25381b3b5fa7104e9fc5d2', 'parent is not exact X96_341'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402  (dexinfo reads base.dex)

assert hashlib.sha256(d.b).hexdigest() == '6236749985b76121d1b25b0e4d4099847c68e06aa5221f3c605885c50353ce51'
A = p.A
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def T(t): return d.types.index(t)
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
def F(c, n): r = [i for i, (fc, ft, fn) in enumerate(oldfields) if d.types[fc] == c and fn == n]; assert len(r) == 1, (c, n); return r[0]
PV = M('LX96V;', 'pv', '(Ljava/lang/Object;Ljava/lang/Object;)V')
LG, FLAG, ON = M('Lacquire;', 'lg'), M('Lacquire;', 'flag154'), M('Lacquire;', 'on')
MGET, MPUT, GETP, EQ = M('Ljava/util/Map;', 'get'), M('Ljava/util/Map;', 'put'), M('Ljava/lang/System;', 'getProperties'), M('Ljava/lang/Object;', 'equals')
BGET, BSET = M('Landroid/hardware/camera2/CaptureRequest$Builder;', 'get'), M('Landroid/hardware/camera2/CaptureRequest$Builder;', 'set')
KEYI = M('Landroid/hardware/camera2/CaptureRequest$Key;', '<init>', '(Ljava/lang/String;Ljava/lang/Class;)V')
IVO, IVAL = M('Ljava/lang/Integer;', 'valueOf', '(I)Ljava/lang/Integer;'), M('Ljava/lang/Integer;', 'intValue')
SBI = M('Ljava/lang/StringBuilder;', '<init>', '()V')
SBS = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/String;)Ljava/lang/StringBuilder;')
SBO = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/Object;)Ljava/lang/StringBuilder;')
SBII = M('Ljava/lang/StringBuilder;', 'append', '(I)Ljava/lang/StringBuilder;')
SBT = M('Ljava/lang/StringBuilder;', 'toString')
TPIC, TB, TINT, TSB, TKEY = T('Lpic;'), T('Landroid/hardware/camera2/CaptureRequest$Builder;'), T('Ljava/lang/Integer;'), T('Ljava/lang/StringBuilder;'), T('Landroid/hardware/camera2/CaptureRequest$Key;')
PICA, ITYPE = F('Lpic;', 'a'), F('Ljava/lang/Integer;', 'TYPE')
FINT, FISO, FET = (F('Landroid/hardware/camera2/CaptureRequest;', k) for k in ('CONTROL_CAPTURE_INTENT', 'SENSOR_SENSITIVITY', 'SENSOR_EXPOSURE_TIME'))
OLDMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; X96_315 menu; X96_317 menu fix; X96_323 stock Photo session keys (no scenery.subfunction, uiSwitch_state 0); X96_324 stall watchdog 5 s (X96_340: off by default, x96_wd324_on.txt); X96_326 window-close logging; X96_329 gentle first HDR+e per session; X96_331 RAW level logging opt-in (x96_levels331_on.txt); X96_332 lamp highlight AE opt-in (x96_hlev332_on.txt); X96_333 lamp plateau RGB opt-in (x96_lamp333_on.txt); X96_334 lamp detector: bump or spike; X96_335 DCG HDR+e ISO /8; X96_336 DCG ISO floor 400; X96_337 DCG top 3200 + default on (no txt); X96_339 DCG night ZSL 6 fresh frames (338 fps off); X96_341 cold first HDR+e burst 6 at once; NO WARMUP'
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_342 wait for memory before 50 MP burst; NO WARMUP')
NEWS = [NEWMSG, 'X96_342 WAIT avail=', ' MB need=', ' MB (previous shot still holds frames)', 'X96_342 OK after ',
        ' ms avail=', ' MB', 'X96_342 still short after 15 s avail=', ' MB: sending anyway']
assert NEWMSG != OLDMSG and OLDMSG in d.strings
p.strings = sorted(set(d.strings + NEWS)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
FIRE = M('Lacquire;', 'fire150')
MYL, MAINL = M('Landroid/os/Looper;', 'myLooper'), M('Landroid/os/Looper;', 'getMainLooper')
SLEEP = M('Ljava/lang/Thread;', 'sleep', '(J)V')
TFR, TBR = T('Ljava/io/FileReader;'), T('Ljava/io/BufferedReader;')
FRI = M('Ljava/io/FileReader;', '<init>', '(Ljava/lang/String;)V'); BRI = M('Ljava/io/BufferedReader;', '<init>', '(Ljava/io/Reader;)V')
RL, BRC = M('Ljava/io/BufferedReader;', 'readLine'), M('Ljava/io/BufferedReader;', 'close')
SW, RA = M('Ljava/lang/String;', 'startsWith', '(Ljava/lang/String;)Z'), M('Ljava/lang/String;', 'replaceAll')
PI = M('Ljava/lang/Integer;', 'parseInt', '(Ljava/lang/String;)I')
def ops_of(mi): return dict(d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[mi] + 12), d.b, d.codes[mi] + 16))))
S = d.strings.index
o = ops_of(FIRE)
assert o[2291] == [0x001a, S('shot')] and o[2271] == [0x4101] and o[2266] == [0x001a, S('X96N')]
r = A()                                                            # live: v1 = frames at once, v9 props, v10, v13, v14, v15
r.inv(0x71, MYL); r.mr(0, 2); r.inv(0x71, MAINL); r.mr(2, 2); r.if2(0x32, 0, 2, 'x')   # never block the main thread
r.cs(0, 'X96N'); r.inv(0x72, MGET, 9, 0); r.mr(3, 2); r.iof(0, 3, TINT); r.ifz(0, 'x')
r.cast(3, TINT); r.inv(0x6e, IVAL, 3); r.mr(3); r.e(0xb0 | 3 << 8 | 1 << 12)          # v3 = paced + at once
r.e(0xd2 | 3 << 8 | 3 << 12, 96); r.e(0xd0 | 3 << 8 | 3 << 12, 300)                    # need MB
r.c(8, 0)
r.label('loop')
r.e(0x22 | 0 << 8, TFR); r.cs(2, '/proc/meminfo'); r.inv(0x70, FRI, 0, 2)
r.e(0x22 | 2 << 8, TBR); r.inv(0x70, BRI, 2, 0); r.c(5, 0)
r.label('rl'); r.inv(0x6e, RL, 2); r.mr(0, 2); r.ifz(0, 'cl')
r.cs(6, 'MemAvailable:'); r.inv(0x6e, SW, 0, 6); r.mr(6); r.ifz(6, 'rl')
r.cs(6, '[^0-9]'); r.cs(7, ''); r.inv(0x6e, RA, 0, 6, 7); r.mr(0, 2); r.inv(0x71, PI, 0); r.mr(5)
r.e(0xd3 | 5 << 8 | 5 << 12, 1024)                                 # kB -> MB
r.label('cl'); r.inv(0x6e, BRC, 2)
r.if2(0x35, 5, 3, 'ok')                                            # avail >= need
r.ifz(8, 'w1', 0x39)
r.e(0x22 | 0 << 8, TSB); r.inv(0x70, SBI, 0)
r.cs(2, 'X96_342 WAIT avail='); r.inv(0x6e, SBS, 0, 2); r.inv(0x6e, SBII, 0, 5)
r.cs(2, ' MB need='); r.inv(0x6e, SBS, 0, 2); r.inv(0x6e, SBII, 0, 3)
r.cs(2, ' MB (previous shot still holds frames)'); r.inv(0x6e, SBS, 0, 2); r.inv(0x6e, SBT, 0); r.mr(0, 2); r.inv(0x71, LG, 0)
r.label('w1')
r.c(0, 60); r.if2(0x34, 8, 0, 'sl')                                # waited < 15 s
r.e(0x22 | 0 << 8, TSB); r.inv(0x70, SBI, 0)
r.cs(2, 'X96_342 still short after 15 s avail='); r.inv(0x6e, SBS, 0, 2); r.inv(0x6e, SBII, 0, 5)
r.cs(2, ' MB: sending anyway'); r.inv(0x6e, SBS, 0, 2); r.inv(0x6e, SBT, 0); r.mr(0, 2); r.inv(0x71, LG, 0); r.go('x')
r.label('sl')
r.e(0x16 | 6 << 8, 250); r.inv(0x71, SLEEP, 6, 7)
r.e(0xd8 | 8 << 8, 8 | 1 << 8); r.go('loop')
r.label('ok')
r.ifz(8, 'x')
r.e(0x22 | 0 << 8, TSB); r.inv(0x70, SBI, 0)
r.cs(2, 'X96_342 OK after '); r.inv(0x6e, SBS, 0, 2); r.e(0xd2 | 6 << 8 | 8 << 12, 250); r.inv(0x6e, SBII, 0, 6)
r.cs(2, ' ms avail='); r.inv(0x6e, SBS, 0, 2); r.inv(0x6e, SBII, 0, 5); r.cs(2, ' MB'); r.inv(0x6e, SBS, 0, 2)
r.inv(0x6e, SBT, 0); r.mr(0, 2); r.inv(0x71, LG, 0)
r.label('x')
p.IN = {FIRE: {2291: r}}

users = set()
for mi, co in d.codes.items():
    for j, x in d.ins(list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))):
        if x[0] & 255 == 0x1a and d.strings[x[1]] in (OLDMSG,): users.add((mi, d.strings[x[1]]))
assert len(users) == 1, users
CHANGED = (FIRE,) + tuple(mi for mi, _ in users if mi != FIRE)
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
    for j, x in items:                                       # ART: invoke argument count must fit outs
        op = x[0] & 255
        if 0x6e <= op <= 0x72: assert (x[0] >> 12) <= no, ('outs', hex(i), j, x[0] >> 12, no)
        elif 0x74 <= op <= 0x78: assert (x[0] >> 8) <= no, ('outs/range', hex(i), j)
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
            if 0x52 <= x[0] & 255 <= 0x6d: x[1] = p.FREMAP[x[1]]
            if x[0] & 255 == 0x1a: x[1] = p.remap[x[1]]
            elif x[0] & 255 == 0x1b: st = p.remap[x[1] | x[2] << 16]; x[1] = st & 65535; x[2] = st >> 16
            mapped += x
        assert ww == mapped, hex(i)
print('PASS classes5: methods equal; only acquire.fire150 (+ marker string user) changed (342); branches land on instructions')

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
