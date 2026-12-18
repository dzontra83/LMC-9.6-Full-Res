#!/usr/bin/env python3
"""X96_330: opt-in 12 MP DCG (14-bit) for the main (camera 3) and the tele (camera 5).
Owner recipe (proven in the 8.3 P24 build, done in code there): DCG sensor mode via vivo.control.forceSensorMode
(main 17, tele 19), GCam told the RAW is 14-bit: white level 16383, black level 64 64 64 64. DCG exists in 12 MP only.
- Request hook (acquire.apply, 12 MP branch, where camera 9 gets extLensInfo): every 12 MP GCam request of camera 3/5
  gets forceSensorMode int[]{17|19} (GCam derives its session parameters from it, as for extLensInfo).
- StaticMetadata hook (acquire.apply, 12 MP branch that used to leave it stock): camera 3/5 -> white level 16383 through
  GcamModuleJNI.StaticMetadata_white_level_set (reflection; LMC forces 1023 on Snapdragon). Black level is unchanged:
  LMC takes the camera's BlackLevelPattern, 64 64 64 64. 50 MP mode is untouched (sensor modes, 1023).
- Both blocks sit inside apply's existing catch-all (logs " EX " and returns the object unchanged).
Switch: Download/x96_dcg330_on.txt (opt-in, read once per process). LMC raw format for these lenses must be RAW_SENSOR
(16-bit container); RAW10 cannot carry 14 bits.
Log: `X96_330 DCG 12 MP: white level 16383, forceSensorMode on 12 MP requests, camera <id>`.
Parent: exact X96_329. Only classes5.dex changes.

Usage: python3 build330.py XENIUS_X96_329_UNSIGNED.apk XENIUS_X96_330_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'acb48d2a3f8525f96752982438a667dc4073c3e0b387f71d23b489331cfdb366', 'parent is not exact X96_329'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402  (dexinfo reads base.dex)

assert hashlib.sha256(d.b).hexdigest() == '717f15c1107f3f591fad254243981c849d43ebfdb879340ad1a19c0b9fef6170'
A = p.A
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def T(t): return d.types.index(t)
def F(c, n): r = [i for i, (fc, ft, fn) in enumerate(oldfields) if d.types[fc] == c and fn == n]; assert len(r) == 1, (c, n); return r[0]
APPLY = M('Lacquire;', 'apply', '(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;')
LG, FLAG = M('Lacquire;', 'lg'), M('Lacquire;', 'flag154')
MGET = M('Ljava/util/Map;', 'get'); GETP = M('Ljava/lang/System;', 'getProperties')
EQ = M('Ljava/lang/Object;', 'equals'); CAT = M('Ljava/lang/String;', 'concat')
PICQ = M('Lpic;', 'q'); KEYI = M('Landroid/hardware/camera2/CaptureRequest$Key;', '<init>', '(Ljava/lang/String;Ljava/lang/Class;)V')
GETM = M('Ljava/lang/Class;', 'getMethod'); MINV = M('Ljava/lang/reflect/Method;', 'invoke')
LVO = M('Ljava/lang/Long;', 'valueOf', '(J)Ljava/lang/Long;'); IVO = M('Ljava/lang/Integer;', 'valueOf', '(I)Ljava/lang/Integer;')
OLDMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; X96_315 menu; X96_317 menu fix; X96_323 stock Photo session keys (no scenery.subfunction, uiSwitch_state 0); X96_324 stall watchdog 5 s; X96_326 window-close logging; X96_329 gentle first HDR+e per session; NO WARMUP'
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_330 DCG 12 MP opt-in (x96_dcg330_on.txt); NO WARMUP')
SW, JNI, LOGM = 'x96_dcg330_on.txt', 'StaticMetadata_white_level_set', 'X96_330 DCG 12 MP: white level 16383, forceSensorMode on 12 MP requests, camera '
p.strings = sorted(set(d.strings + [NEWMSG, SW, JNI, LOGM])); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
def ops_of(mi): return dict(d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[mi] + 12), d.b, d.codes[mi] + 16))))
LTYPE, ITYPE, SMA = F('Ljava/lang/Long;', 'TYPE'), F('Ljava/lang/Integer;', 'TYPE'), F('Lcom/google/googlex/gcam/StaticMetadata;', 'a')
TSM, TJNI = T('Lcom/google/googlex/gcam/StaticMetadata;'), T('Lcom/google/googlex/gcam/GcamModuleJNI;')
TCLSA, TOBJA, TIA, TKEY, TPIC = T('[Ljava/lang/Class;'), T('[Ljava/lang/Object;'), T('[I'), T('Landroid/hardware/camera2/CaptureRequest$Key;'), T('Lpic;')
o = ops_of(APPLY)
# anchors: 12 MP static-metadata branch and 12 MP request branch; both inside the try 477..4129 (handler 4607 uses v11, v14)
assert o[2469] == [0x001a, d.strings.index('X96_076 static metadata left stock (Resolution = 12 MP)')] and o[2471][0] == 0x1071
assert o[2287][0] == 0x0071 and o[2291] == [0x0138, 2469 - 2291]
assert o[4008][0] == 0x0071 and o[4012] == [0x0139, 4056 - 4012] and o[4014] == [0x011a, d.strings.index('9')]
assert o[4022] == [0x0e1f, TPIC] and o[4051] == [0x306e, PICQ, 0x32e]

# A. StaticMetadata, 12 MP: camera 3/5 -> white level 16383 (v1-v7 free; v11 StringBuilder and v14 untouched in type)
a = A()
a.cs(1, SW); a.inv(0x71, FLAG, 1); a.mr(1); a.ifz(1, 'end')
a.inv(0x71, GETP); a.mr(5, 2); a.cs(6, 'X96SM'); a.inv(0x72, MGET, 5, 6); a.mr(7, 2); a.ifz(7, 'end')
a.cs(1, '3'); a.inv(0x6e, EQ, 1, 7); a.mr(1); a.ifz(1, 'go', 0x39)
a.cs(1, '5'); a.inv(0x6e, EQ, 1, 7); a.mr(1); a.ifz(1, 'end')
a.label('go')
a.cast(14, TSM)
a.e(0x1c | 1 << 8, TJNI)                                            # const-class v1, GcamModuleJNI
a.c(2, 3); a.e(0x23 | 3 << 8 | 2 << 12, TCLSA)                     # v3 = new Class[3]
a.e(0x62 | 2 << 8, LTYPE); a.c(4, 0); a.e(0x4d | 2 << 8, 3 | 4 << 8)  # [0] = long.class
a.e(0x1c | 2 << 8, TSM); a.c(4, 1); a.e(0x4d | 2 << 8, 3 | 4 << 8)    # [1] = StaticMetadata.class
a.e(0x62 | 2 << 8, ITYPE); a.c(4, 2); a.e(0x4d | 2 << 8, 3 | 4 << 8)  # [2] = int.class
a.cs(2, JNI); a.inv(0x6e, GETM, 1, 2, 3); a.mr(1, 2)                  # v1 = Method
a.c(2, 3); a.e(0x23 | 3 << 8 | 2 << 12, TOBJA)                     # v3 = new Object[3]
a.e(0x53 | 4 << 8 | 14 << 12, SMA); a.inv(0x71, LVO, 4, 5); a.mr(2, 2); a.c(4, 0); a.e(0x4d | 2 << 8, 3 | 4 << 8)
a.c(4, 1); a.e(0x4d | 14 << 8, 3 | 4 << 8)
a.c(2, 16383); a.inv(0x71, IVO, 2); a.mr(2, 2); a.c(4, 2); a.e(0x4d | 2 << 8, 3 | 4 << 8)
a.c(2, 0); a.inv(0x6e, MINV, 1, 2, 3)                                # Method.invoke(null, args)
a.cast(7, T('Ljava/lang/String;')); a.cs(1, LOGM); a.inv(0x6e, CAT, 1, 7); a.mr(1, 2); a.inv(0x71, LG, 1)
a.label('end')

# B. Request, 12 MP: camera 3/5 -> forceSensorMode int[]{17|19} (v0 = camera id, v14 = request; v1-v5 free)
b = A()
b.cs(1, SW); b.inv(0x71, FLAG, 1); b.mr(1); b.ifz(1, 'end')
b.c(5, 17); b.cs(1, '3'); b.inv(0x6e, EQ, 1, 0); b.mr(1); b.ifz(1, 'set', 0x39)
b.c(5, 19); b.cs(1, '5'); b.inv(0x6e, EQ, 1, 0); b.mr(1); b.ifz(1, 'end')
b.label('set')
b.cast(14, TPIC)
b.e(0x22 | 2 << 8, TKEY); b.cs(3, 'vivo.control.forceSensorMode'); b.e(0x1c | 4 << 8, TIA); b.inv(0x70, KEYI, 2, 3, 4)
b.c(4, 1); b.e(0x23 | 3 << 8 | 4 << 12, TIA); b.c(4, 0); b.e(0x4b | 5 << 8, 3 | 4 << 8)
b.inv(0x6e, PICQ, 14, 2, 3)
b.label('end')
p.IN[APPLY] = {2469: a, 4014: b}

users = set()
for mi, co in d.codes.items():
    for j, x in d.ins(list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))):
        if x[0] & 255 == 0x1a and d.strings[x[1]] in (OLDMSG,): users.add((mi, d.strings[x[1]]))
assert len(users) == 1, users
CHANGED = (APPLY,) + tuple(mi for mi, _ in users if mi != APPLY)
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
            if x[0] & 255 == 0x1a: x[1] = p.remap[x[1]]
            elif x[0] & 255 == 0x1b: st = p.remap[x[1] | x[2] << 16]; x[1] = st & 65535; x[2] = st >> 16
            mapped += x
        assert ww == mapped, hex(i)
print('PASS classes5: methods equal; only acquire.apply (+ marker string user) changed; branches land on instructions')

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
