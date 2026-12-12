#!/usr/bin/env python3
"""X200U V2.4 = V2.3 + copied tele frames report the same 8160 width as the V2.3 static metadata.
V2.3 made camera 5 report 8160x6144 (pixel array, active area, raw max), but X2CopiedImage (the copied RAW50 frame
handed to GCam HDR+) still answered getWidth() 8192 and getCropRect() 0,0,8192,6144. GCam aborts every tele shot:
`CheckPayloadBaseFrameSize: Actual size of image (8192, 6144) does not match the size of the active area (8160, 6144)`
-> FatalError, no JPEG (owner log 2026-12-12). Fix: X2Switch.snapshot() already decides w (8160 tele, 8192 main/UW);
it now also stores it as System property map entry X2w; X2CopiedImage.getWidth() returns X2w (8192 if absent) and
getCropRect() uses getWidth(). Row stride stays 16384 bytes (tele rows are padded to it, CFA phase kept), the same
8160-wide / 16384-stride layout X300 tele frames use (X96_306). Main/UW unchanged (8192).
Parent: exact X200U V2.3 unsigned APK. Only classes5.dex changes.
Usage: python3 build_x200u_v24.py XENIUS_X200U_V23_UNSIGNED.apk XENIUS_X200U_V24_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'e737ccaf97d71dd82142d21d40560002c6935e66381525aca4cafdd123991131', 'parent is not exact X200U V2.3'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402
V23DEX = '2fb1122adee6832a96443869419ab4fce8585dc53d16a6e9a787aa263e6c5fc3'
assert hashlib.sha256(d.b).hexdigest() == V23DEX
def MI(c, n, sig):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and m[2] == sig]; assert len(r) == 1, (c, n, sig); return r[0]
TI = lambda t: d.types.index(t)
GW = MI('LX2CopiedImage;', 'getWidth', '()I'); GC = MI('LX2CopiedImage;', 'getCropRect', '()Landroid/graphics/Rect;')
SNAP = MI('LX2Switch;', 'snapshot', '()Z')
PROPS = MI('Ljava/lang/System;', 'getProperties', '()Ljava/util/Properties;')
MGET = MI('Ljava/util/Map;', 'get', '(Ljava/lang/Object;)Ljava/lang/Object;')
MPUT = MI('Ljava/util/Map;', 'put', '(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;')
BOX = MI('Ljava/lang/Integer;', 'valueOf', '(I)Ljava/lang/Integer;'); IVAL = MI('Ljava/lang/Integer;', 'intValue', '()I')
TINT = TI('Ljava/lang/Integer;')
assert 'X2w' not in d.strings
p.strings = sorted(set(d.strings + ['X2w'])); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
def W(mi): co = d.codes[mi]; return dict(d.ins(list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))))
def RIO(mi): return s.unpack_from('<HHH', d.b, d.codes[mi])
# getWidth: v0 = 8192; [insert] v1 = props.get("X2w"); if Integer -> v0 = intValue; return v0.  regs 2 -> 4 (this v3)
ops = W(GW); assert ops == {0: [0x0013, 8192], 2: [0x000f]} and RIO(GW) == (2, 1, 0)
a = p.A(); a.inv(0x71, PROPS); a.mr(1, 2); a.cs(2, 'X2w'); a.inv(0x72, MGET, 1, 2); a.mr(1, 2)
a.iof(2, 1, TINT); a.ifz(2, 'end'); a.cast(1, TINT); a.inv(0x6e, IVAL, 1); a.mr(0); a.label('end')
p.IN[GW] = {2: a}; p.REGS[GW] = 4; p.OUTS[GW] = 2
# getCropRect: width from getWidth() instead of 8192 (this v5)
ops = W(GC); assert ops[4] == [0x0313, 8192] and ops[8][0] == 0x5470 and RIO(GC) == (6, 1, 5)
a = p.A(); a.inv(0x6e, GW, 5); a.mr(3); p.IN[GC] = {8: a}
# snapshot: before `iput v4, v7, w` publish props.put("X2w", Integer(v4)); v0 = System properties, v1/v3 free there
ops = W(SNAP); assert ops[192][0] == 0x7459 and ops[194][0] == 0x7559 and ops[15] == [0x0071, PROPS, 0] and ops[18] == [0x000c]
def dst(x):
    op = x[0] & 0xff
    if op in (0x0a, 0x0b, 0x0c, 0x0d, 0x13, 0x14, 0x15, 0x1a, 0x1b, 0x1c, 0x22, 0x60, 0x62): return x[0] >> 8
    if op in (0x01, 0x04, 0x07, 0x12, 0x20, 0x21, 0x23, 0x52, 0x53, 0x54): return (x[0] >> 8) & 0xf
    return None
assert [j for j, x in ops.items() if 18 < j < 192 and dst(x) == 0] == [], 'v0 rewritten before 192'
assert RIO(SNAP)[2] == 2
a = p.A(); a.inv(0x71, BOX, 4); a.mr(3, 2); a.cs(1, 'X2w'); a.inv(0x72, MPUT, 0, 1, 3)
p.IN[SNAP] = {192: a}; p.OUTS[SNAP] = 3
CHANGED = (GW, GC, SNAP)
helper = bytes(p.build())
assert helper[12:32] == hashlib.sha1(helper[32:]).digest() and s.unpack_from('<I', helper, 8)[0] == zlib.adler32(helper[12:]) & 0xffffffff
(D / 'classes5.dex').write_bytes(helper)
hctx = {'data': helper, '__name__': 'scan'}
exec((D / 'dexinfo.py').read_text().replace("Path(__file__).resolve().with_name('base.dex').read_bytes()", 'data')
     .split("if __name__=='__main__':")[0], hctx)
assert hctx['methods'] == d.methods
for i, o in hctx['codes'].items():
    if i not in CHANGED:
        oo = d.codes[i]; n = d.u4(oo + 12); mapped = []
        for j, x in d.ins(list(s.unpack_from('<%dH' % n, d.b, oo + 16))):
            x = list(x)
            if x[0] & 255 == 0x1a: x[1] = p.remap[x[1]]
            elif x[0] & 255 == 0x1b: st = p.remap[x[1] | x[2] << 16]; x[1] = st & 65535; x[2] = st >> 16
            mapped += x
        assert list(s.unpack_from('<%dH' % s.unpack_from('<I', helper, o + 12)[0], helper, o + 16)) == mapped, hex(i)
print('PASS classes5: methods equal; only X2CopiedImage.getWidth/getCropRect and X2Switch.snapshot changed')

exec('def header(z,i):' + (D / 'build_x96_284.py').read_text().split('def header(z,i):', 1)[1].split('with zipfile.ZipFile(BASE) as a:', 1)[0]
     .replace('assert entry.flag_bits==0 and i.flag_bits==0', 'assert entry.flag_bits & ~0x800 == 0 and i.flag_bits & ~0x800 == 0'))
NEWDATA = {'classes5.dex': helper}
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT, 'w', allowZip64=False, compresslevel=6) as dst:
    for entry in src.infolist():
        i = copy.copy(entry); i._compresslevel = 6
        if i.filename in NEWDATA: header(dst, i); dst.writestr(i, NEWDATA[i.filename])
        else: copyraw(dst, src, i, entry)
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT) as dst, OUT.open('rb') as f:
    assert dst.testzip() is None and src.namelist() == dst.namelist()
    for i in dst.infolist():
        assert dst.read(i.filename) == NEWDATA.get(i.filename, None) or (i.filename not in NEWDATA and dst.read(i.filename) == src.read(i.filename)), i.filename
        if i.compress_type == 0:
            f.seek(i.header_offset + 26); nn, e = s.unpack('<HH', f.read(4))
            assert (i.header_offset + 30 + nn + e) % (16384 if i.filename.startswith('lib/') else 4) == 0, i.filename
    print('APK CRC, byte equality, alignment PASS', len(dst.infolist()))
(D / 'base.dex').unlink()
print('classes5 SHA256', hashlib.sha256(helper).hexdigest())
print('APK SHA256', hashlib.file_digest(OUT.open('rb'), 'sha256').hexdigest())
