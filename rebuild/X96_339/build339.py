#!/usr/bin/env python3
"""X96_339: DCG night ZSL gets 6 fresh frames at GCam's plan (was 2); 338's fps change switched off. Default on.
Exact parent: X96_338. Only classes5 changes (X96V.pv, acquire.apply + marker string).
Owner 2026-12-13 00:51 (337 vs 338 "same"): the 338 log shows GCam already asks aeTargetFpsRange [5, 30], so 338
never acted. Tele DCG viewfinder frames: 50 ms @ ISO 6400 with refBoost 546-583 (the driver's ~5.6x digital boost is
not in the RAW), so ZSL merges RAW frames ~2.5 stops darker than the preview. GCam already adds fresh frames at its
plan ("X96_076 GCam HDR+ max payload frames = 2": 66 ms @ 799 + 66 ms @ 5100 -> 106 ms @ 3200 via 337), but only 2.
Owner 00:52: build it.
Changes:
  X96V.pv (338 block): the fps-range code is jumped over (goto at its first instruction); instead, on rear 12 MP
    preview/ZSL requests, System property X96DCG339 = X96ID when the request carries vivo.control.forceSensorMode,
    "-" when it does not.
  acquire.apply, GCam's max_hdr_plus_burst_frame_count read (X96_076): 12 MP (!on()), X96DCG339 == X96ID, last
    viewfinder ISO (X96VISO) >= 3200 and GCam's value < 6 -> 6. 50 MP paths unchanged.
Log: `X96_076 GCam HDR+ max payload frames = 2 -> X96_339 DCG night ZSL: 6`; the 335-337 lines follow per frame.

Usage: python3 build339.py XENIUS_X96_338_UNSIGNED.apk XENIUS_X96_339_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '2f2b0efe2c634e52a1fc769f3a802374e31ea25f890f5a640f1b3cf19f12eafe', 'parent is not exact X96_338'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402  (dexinfo reads base.dex)

assert hashlib.sha256(d.b).hexdigest() == 'ee197ff1c3441194b5ad6bf3274e5d3db853073396051000f67497dae9d90aaf'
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
OLDMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; X96_315 menu; X96_317 menu fix; X96_323 stock Photo session keys (no scenery.subfunction, uiSwitch_state 0); X96_324 stall watchdog 5 s; X96_326 window-close logging; X96_329 gentle first HDR+e per session; X96_331 RAW level logging opt-in (x96_levels331_on.txt); X96_332 lamp highlight AE opt-in (x96_hlev332_on.txt); X96_333 lamp plateau RGB opt-in (x96_lamp333_on.txt); X96_334 lamp detector: bump or spike; X96_335 DCG HDR+e ISO /8; X96_336 DCG ISO floor 400; X96_337 DCG top 3200 + default on (no txt); X96_338 DCG night viewfinder 7-30 fps; NO WARMUP'
NEWMSG = OLDMSG.replace('X96_338 DCG night viewfinder 7-30 fps', 'X96_339 DCG night ZSL 6 fresh frames (338 fps off)')
NEWS = [NEWMSG, 'X96DCG339', '-', 'X96VISO', ' -> X96_339 DCG night ZSL: ']
assert NEWMSG != OLDMSG and OLDMSG in d.strings
p.strings = sorted(set(d.strings + NEWS)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
APPLY = M('Lacquire;', 'apply')
TLONG = T('Ljava/lang/Long;')
def ops_of(mi): return dict(d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[mi] + 12), d.b, d.codes[mi] + 16))))
S = d.strings.index
o = ops_of(PV)
FPS = [i for i, (c, t_, n) in enumerate(oldfields) if n == 'CONTROL_AE_TARGET_FPS_RANGE'][0]
assert o[98] == [0x206e, BGET, 0x0026] and o[101] == [0x0b0c] and o[102] == [0x0b38, 0x00b4]   # v11 = DCG key value
assert o[104] == [0x0262, FPS] and o[282] == [0x001a, S('x96_dcgiso335_on.txt')]
r = A()                                                            # before `if-eqz v11, x`: v1 props, v8 X96ID
r.cs(2, '-'); r.ifz(11, 'put'); r.e(0x07 | 2 << 8 | 8 << 12)       # v2 = v11 != null ? v8 : "-"
r.label('put'); r.cs(0, 'X96DCG339'); r.inv(0x72, MPUT, 1, 0, 2)
p.IN[PV] = {102: r}
p.REPL[PV] = {104: [0x0029, 282 - 104]}                            # 338 fps code: jump to the 335 block
oa = ops_of(APPLY)
assert oa[1887] == [0x001a, S('X96_076 GCam HDR+ max payload frames = ')] and oa[1899] == [0x0138, 0x0067]
assert oa[2002] == [0x106e, SBT, 0x000a] and oa[2009] == [0x0e11]
q = A()                                                            # v10 = log SB, v14 = GCam's value
q.inv(0x71, ON); q.mr(0); q.ifz(0, 'y', 0x39)                      # 12 MP only
q.iof(0, 14, TINT); q.ifz(0, 'y'); q.e(0x07 | 3 << 8 | 14 << 12); q.cast(3, TINT); q.inv(0x6e, IVAL, 3); q.mr(3)
q.c(0, 6); q.if2(0x35, 3, 0, 'y')                                  # already >= 6
q.inv(0x71, GETP); q.mr(1, 2)
q.cs(0, 'X96ID'); q.inv(0x72, MGET, 1, 0); q.mr(2, 2); q.ifz(2, 'y')
q.cs(0, 'X96DCG339'); q.inv(0x72, MGET, 1, 0); q.mr(4, 2); q.ifz(4, 'y')
q.inv(0x6e, EQ, 4, 2); q.mr(0); q.ifz(0, 'y')                      # DCG on this camera
q.cs(0, 'X96VISO'); q.inv(0x72, MGET, 1, 0); q.mr(5, 2); q.iof(0, 5, TINT); q.ifz(0, 'y')
q.cast(5, TINT); q.inv(0x6e, IVAL, 5); q.mr(5); q.c(0, 3200); q.if2(0x34, 5, 0, 'y')   # night: viewfinder ISO >= 3200
q.c(3, 6); q.inv(0x71, IVO, 3); q.e(0x0c | 14 << 8)                # v14 = Integer(6)
q.cs(0, ' -> X96_339 DCG night ZSL: '); q.inv(0x6e, SBS, 10, 0); q.inv(0x6e, SBO, 10, 14)
q.label('y')
p.IN[APPLY] = {2002: q}

users = set()
for mi, co in d.codes.items():
    for j, x in d.ins(list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))):
        if x[0] & 255 == 0x1a and d.strings[x[1]] in (OLDMSG,): users.add((mi, d.strings[x[1]]))
assert len(users) == 1, users
CHANGED = (PV, APPLY) + tuple(mi for mi, _ in users if mi not in (PV, APPLY))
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
print('PASS classes5: methods equal; only X96V.pv + acquire.apply (+ marker string user) changed (339); branches land on instructions')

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
