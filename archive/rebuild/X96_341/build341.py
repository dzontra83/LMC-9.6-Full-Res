#!/usr/bin/env python3
"""X96_341: first 50 MP HDR+e burst after an app start sends 6 frames at once, the rest paced (MSL idea, own code).
Exact parent: X96_340. Only classes5 changes (acquire.fire150 + marker string).
Owner log 2026-12-13 08:10 (340): 6 starts / 18 shots, all saved, no stall; first RAW 0.7-3.3 s after FIRE. But the
first 50 MP HDR+e burst after a start lost 22 of 28 frames twice (07:14, 08:07: BUFFER_LOST + CAPTURE_FAILED reason 0
from ~2.4 s after FIRE, after ~5 delivered), rescued by 179/185 retries (first JPEG ~19 s after FIRE vs 8-11 s).
Later bursts with the same 20-at-once start lose nothing or 7-11. MSL's notes describe the same HAL buffer errors
during cold engine setup and avoid queuing the burst before setup is ready. Owner 08:11: build.
fire150, after the pace/trim/ZSL decisions (v4 = frames sent at once, v1 = paced frames sent one per RAW arrival):
  first fire150 of the process (System property X96C341 absent; set now, also when this shot is not HDR+e)
  and he() (HDR+e) and v4 > 6  ->  v1 += v4 - 6, v4 = 6. Same requests, same total, same bracket/short frames
  (they are part of the first group); later shots unchanged. An XML switch restarts the process, so it counts as cold.
Log: `X96_341 COLD first burst: at once <n> -> 6, paced +<n-6>`.

Usage: python3 build341.py XENIUS_X96_340_UNSIGNED.apk XENIUS_X96_341_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'b15e0ff4fd3285f9d847ac2483d60287b50537f9f56f0e9b262f5b89255cabee', 'parent is not exact X96_340'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402  (dexinfo reads base.dex)

assert hashlib.sha256(d.b).hexdigest() == '4812b51fdbdcd1cc16e0eaf943073a8ca493992ff587d11d2443eedee7e82766'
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
OLDMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; X96_315 menu; X96_317 menu fix; X96_323 stock Photo session keys (no scenery.subfunction, uiSwitch_state 0); X96_324 stall watchdog 5 s (X96_340: off by default, x96_wd324_on.txt); X96_326 window-close logging; X96_329 gentle first HDR+e per session; X96_331 RAW level logging opt-in (x96_levels331_on.txt); X96_332 lamp highlight AE opt-in (x96_hlev332_on.txt); X96_333 lamp plateau RGB opt-in (x96_lamp333_on.txt); X96_334 lamp detector: bump or spike; X96_335 DCG HDR+e ISO /8; X96_336 DCG ISO floor 400; X96_337 DCG top 3200 + default on (no txt); X96_339 DCG night ZSL 6 fresh frames (338 fps off); NO WARMUP'
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_341 cold first HDR+e burst 6 at once; NO WARMUP')
NEWS = [NEWMSG, 'X96C341', '1', 'X96_341 COLD first burst: at once ', ' -> 6, paced +']
assert NEWMSG != OLDMSG and OLDMSG in d.strings
p.strings = sorted(set(d.strings + NEWS)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
FIRE = M('Lacquire;', 'fire150'); HE = M('Lacquire;', 'he')
def ops_of(mi): return dict(d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[mi] + 12), d.b, d.codes[mi] + 16))))
S = d.strings.index
o = ops_of(FIRE)
assert o[2201] == [0x031a, S('X96ZP222')] and o[2203] == [0x3072, MPUT, 0x0239]                 # put(v9, v3, v2)
assert o[2206] == [0x1071, IVO, 0x0001] and o[2209] == [0x010c] and o[2210] == [0x001a, S('X96N')]
assert o[2212] == [0x3072, MPUT, 0x0109] and o[2215] == [0x4101]                                 # v1 = v4 after
w = list(s.unpack_from('<%dH' % d.u4(d.codes[FIRE] + 12), d.b, d.codes[FIRE] + 16))              # nothing jumps to 2206
for j, x in d.ins(w):
    op = x[0] & 255
    if op in (0x28, 0x29) or 0x32 <= op <= 0x3d:
        off = s.unpack('b', bytes([x[0] >> 8]))[0] if op == 0x28 else s.unpack('<h', s.pack('<H', x[1]))[0]
        assert j + off != 2206, j
r = A()                                                            # v9 props, v4 = at once, v1 = paced (ints)
r.cs(0, 'X96C341'); r.inv(0x72, MGET, 9, 0); r.mr(3, 2); r.ifz(3, 'cold', 0x38); r.go('x')
r.label('cold'); r.cs(3, '1'); r.inv(0x72, MPUT, 9, 0, 3)
r.inv(0x71, HE); r.mr(0); r.ifz(0, 'x')
r.c(0, 6); r.if2(0x37, 4, 0, 'x')                                  # at once <= 6: nothing to do
r.e(0x91 | 5 << 8, 4 | 0 << 8)                                     # sub-int v5, v4, v0
r.e(0xb0 | 1 << 8 | 5 << 12)                                       # add-int/2addr v1, v5
r.e(0x22 | 3 << 8, TSB); r.inv(0x70, SBI, 3)
r.cs(0, 'X96_341 COLD first burst: at once '); r.inv(0x6e, SBS, 3, 0); r.inv(0x6e, SBII, 3, 4)
r.cs(0, ' -> 6, paced +'); r.inv(0x6e, SBS, 3, 0); r.inv(0x6e, SBII, 3, 5)
r.inv(0x6e, SBT, 3); r.mr(0, 2); r.inv(0x71, LG, 0)
r.c(4, 6)
r.label('x')
p.IN = {FIRE: {2206: r}}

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
print('PASS classes5: methods equal; only acquire.fire150 (+ marker string user) changed (341); branches land on instructions')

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
