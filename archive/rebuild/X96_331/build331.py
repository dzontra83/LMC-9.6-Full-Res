#!/usr/bin/env python3
"""X96_331: opt-in RAW level logging (12 MP), to measure the real DCG black / white levels. Logging only.
Switch: Download/x96_levels331_on.txt (read once per process). Parent: exact X96_329. Only classes5.dex changes.
1. `X96 zsl exposure` line (acquire.apply 'ISO' hook, every ZSL result) gains the camera driver's per-frame
   ` dynBlack=[4] dynWhite=<n> boost=<post-RAW sensitivity boost x100>`.
2. acquire.hp278 (every ZSL raw frame) — every 4th RAW_SENSOR frame in 12 MP mode: samples every 16th row pair and
   every 4th pixel pair (1/64 of the frame, ~2.8 M bytecode steps) and logs, per CFA position c00 c01 c10 c11 (row/column parity):
   highest value, how many samples sit exactly at it (a large count = real clipping ceiling), lowest value.
   `X96_331 RAW_LEVELS id=<cam> iso=<> et=<ns> WxH=<> | max c00 c01 c10 c11 | n@max ... | min ...`
   Rows are read in bulk through IntBuffer.get(int[]) (reflection; the helper has no ByteBuffer get ids), from a
   duplicate() of the plane buffer, which is big-endian by spec: the two little-endian 16-bit pixels are rebuilt
   with shifts. Exceptions fall into hp278's existing catch (returns, nothing else changes).
Nothing is changed in the image, the metadata, requests or GCam processing.

Usage: python3 build331.py XENIUS_X96_329_UNSIGNED.apk XENIUS_X96_331_UNSIGNED.apk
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
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
def F(c, n): r = [i for i, (fc, ft, fn) in enumerate(oldfields) if d.types[fc] == c and fn == n]; assert len(r) == 1, (c, n); return r[0]
APPLY = M('Lacquire;', 'apply', '(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;')
HP = M('Lacquire;', 'hp278')
LG, FLAG, ON = M('Lacquire;', 'lg'), M('Lacquire;', 'flag154'), M('Lacquire;', 'on')
MGET, MPUT = M('Ljava/util/Map;', 'get'), M('Ljava/util/Map;', 'put')
GETP, LGET = M('Ljava/lang/System;', 'getProperties'), M('Ljava/util/List;', 'get')
IVO, IVAL = M('Ljava/lang/Integer;', 'valueOf', '(I)Ljava/lang/Integer;'), M('Ljava/lang/Integer;', 'intValue')
FORN, GETM, MINV = M('Ljava/lang/Class;', 'forName'), M('Ljava/lang/Class;', 'getMethod'), M('Ljava/lang/reflect/Method;', 'invoke')
CAP, DUP = M('Ljava/nio/Buffer;', 'capacity'), M('Ljava/nio/ByteBuffer;', 'duplicate')
WA, WB, WC, WG = M('Lprw;', 'a'), M('Lprw;', 'b'), M('Lprw;', 'c'), M('Lprw;', 'g')
VBUF, VRS = M('Lprv;', 'getBuffer'), M('Lprv;', 'getRowStride')
PROA = M('Lpro;', 'a')
ATSF = M('Ljava/util/Arrays;', 'toString', '([F)Ljava/lang/String;')
SBI = M('Ljava/lang/StringBuilder;', '<init>', '()V')
SBS = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/String;)Ljava/lang/StringBuilder;')
SBO = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/Object;)Ljava/lang/StringBuilder;')
SBII = M('Ljava/lang/StringBuilder;', 'append', '(I)Ljava/lang/StringBuilder;')
SBT = M('Ljava/lang/StringBuilder;', 'toString')
TPRW, TPRV, TINT, TSB = T('Lprw;'), T('Lprv;'), T('Ljava/lang/Integer;'), T('Ljava/lang/StringBuilder;')
TBB, TIA, TCLSA, TOBJA, TFA = T('Ljava/nio/ByteBuffer;'), T('[I'), T('[Ljava/lang/Class;'), T('[Ljava/lang/Object;'), T('[F')
ITYPE = F('Ljava/lang/Integer;', 'TYPE')
FDBL = F('Landroid/hardware/camera2/CaptureResult;', 'SENSOR_DYNAMIC_BLACK_LEVEL')
FDWL = F('Landroid/hardware/camera2/CaptureResult;', 'SENSOR_DYNAMIC_WHITE_LEVEL')
FBST = F('Landroid/hardware/camera2/CaptureResult;', 'CONTROL_POST_RAW_SENSITIVITY_BOOST')
OLDMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; X96_315 menu; X96_317 menu fix; X96_323 stock Photo session keys (no scenery.subfunction, uiSwitch_state 0); X96_324 stall watchdog 5 s; X96_326 window-close logging; X96_329 gentle first HDR+e per session; NO WARMUP'
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_331 RAW level logging opt-in (x96_levels331_on.txt); NO WARMUP')
SW = 'x96_levels331_on.txt'
NEWS = [NEWMSG, SW, 'X96LV331', 'asIntBuffer', 'java.nio.IntBuffer', 'get', 'position', ' dynBlack=', ' dynWhite=', ' boost=',
        'X96_331 RAW_LEVELS id=', ' iso=', ' et=', ' WxH=', 'x', ' | max c00 c01 c10 c11 | n@max | min:', ' ', 'X96ID', 'X96ISO', 'X96ET']
p.strings = sorted(set(d.strings + NEWS)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
def ops_of(mi): return dict(d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[mi] + 12), d.b, d.codes[mi] + 16))))

def u23(a, op, A_, B_, C_): a.e(op | A_ << 8, B_ | C_ << 8)          # 23x
def lit8(a, op, A_, B_, c): a.e(op | A_ << 8, B_ | (c & 255) << 8)    # 22b
def two(a, op, A_, B_): a.e(op | A_ << 8 | B_ << 12)                   # 12x
def newarr(a, A_, B_, t): a.e(0x23 | A_ << 8 | B_ << 12, t)
AGET, APUT, APUTO, MULI = 0x44, 0x4b, 0x4d, 0x92
ADDL, ANDL, SHLL, SHRL, USHRL = 0xd8, 0xdd, 0xe0, 0xe1, 0xe2
OR2, ADD2, MUL2 = 0xb6, 0xb0, 0xb2
IFEQ, IFNE, IFLT, IFGE, IFGT, IFLE = 0x32, 0x33, 0x34, 0x35, 0x36, 0x37

# ---------- 1. apply 'ISO' hook: driver's per-frame black / white / boost on the zsl exposure line ----------
o = ops_of(APPLY)
assert o[2692] == [0x106e, SBT, 0x000a] and o[2695] == [0x000c] and o[2696] == [0x1071, LG, 0x0000]
assert o[2689] == [0x206e, SBO, 0x007a] and o[2506] == [0x0e1f, T('Lpro;')]
z = A()
z.cs(1, SW); z.inv(0x71, FLAG, 1); z.mr(1); z.ifz(1, 'end')
z.e(0x62 | 2 << 8, FDBL); z.inv(0x72, PROA, 14, 2); z.mr(3, 2); z.cast(3, TFA); z.inv(0x71, ATSF, 3); z.mr(3, 2)
z.cs(1, ' dynBlack='); z.inv(0x6e, SBS, 10, 1); z.inv(0x6e, SBS, 10, 3)
z.e(0x62 | 2 << 8, FDWL); z.inv(0x72, PROA, 14, 2); z.mr(3, 2)
z.cs(1, ' dynWhite='); z.inv(0x6e, SBS, 10, 1); z.inv(0x6e, SBO, 10, 3)
z.e(0x62 | 2 << 8, FBST); z.inv(0x72, PROA, 14, 2); z.mr(3, 2)
z.cs(1, ' boost='); z.inv(0x6e, SBS, 10, 1); z.inv(0x6e, SBO, 10, 3)
z.label('end')

# ---------- 2. hp278: sampled RAW levels per CFA position ----------
h = ops_of(HP)
assert h[0] == [0xf907] and h[1][0] == 0x0a1a and h[353] == [0x000d]      # move-object v9,v15; ...; catch-all handler
r = A()
r.cs(0, SW); r.inv(0x71, FLAG, 0); r.mr(0); r.ifz(0, 'end')
r.inv(0x71, ON); r.mr(0); r.ifz(0, 'end', 0x39)                          # 12 MP only
r.iof(0, 15, TPRW); r.ifz(0, 'end')
r.e(0xf907); r.cast(9, TPRW)                                             # v9 = (prw) arg
r.inv(0x71, GETP); r.mr(1, 2); r.cs(2, 'X96LV331'); r.inv(0x72, MGET, 1, 2); r.mr(3, 2)
r.c(4, 0); r.ifz(3, 'cnt'); r.cast(3, TINT); r.inv(0x6e, IVAL, 3); r.mr(4); r.label('cnt')
lit8(r, ADDL, 4, 4, 1); r.inv(0x71, IVO, 4); r.mr(3, 2); r.inv(0x72, MPUT, 1, 2, 3)
lit8(r, ANDL, 4, 4, 3); r.ifz(4, 'end', 0x39)                            # every 4th frame
r.inv(0x72, WA, 9); r.mr(0); r.c(2, 32); r.if2(IFNE, 0, 2, 'end')        # RAW_SENSOR only
r.inv(0x72, WG, 9); r.mr(3, 2); r.c(0, 0); r.inv(0x72, LGET, 3, 0); r.mr(3, 2); r.cast(3, TPRV)
r.inv(0x72, VBUF, 3); r.mr(12, 2); r.inv(0x72, VRS, 3); r.mr(13)
r.inv(0x72, WC, 9); r.mr(6); r.inv(0x72, WB, 9); r.mr(7)                 # v6 = width, v7 = height
r.ifz(12, 'end'); lit8(r, ANDL, 0, 13, 3); r.ifz(0, 'end', 0x39); lit8(r, ANDL, 0, 6, 1); r.ifz(0, 'end', 0x39)
r.ifz(6, 'end', 0x3d); r.ifz(7, 'end', 0x3d); r.c(0, 16384); r.if2(IFGT, 6, 0, 'end')
lit8(r, SHRL, 13, 13, 2); lit8(r, SHRL, 6, 6, 1)                        # row stride and width in ints
r.inv(0x6e, CAP, 12); r.mr(0); lit8(r, SHRL, 0, 0, 2)                     # capacity in ints
lit8(r, ADDL, 2, 7, -1); two(r, MUL2, 2, 13); two(r, ADD2, 2, 6); r.if2(IFGT, 2, 0, 'end')
r.inv(0x6e, DUP, 12); r.mr(12, 2)                                         # big-endian view
r.e(0x1c | 0 << 8, TBB); r.cs(1, 'asIntBuffer'); r.c(2, 0); r.inv(0x6e, GETM, 0, 1, 2); r.mr(0, 2)
r.inv(0x6e, MINV, 0, 12, 2); r.mr(12, 2)                                  # v12 = IntBuffer
r.cs(0, 'java.nio.IntBuffer'); r.inv(0x71, FORN, 0); r.mr(0, 2)
r.c(2, 1); newarr(r, 3, 2, TCLSA); r.e(0x1c | 1 << 8, TIA); r.c(2, 0); u23(r, APUTO, 1, 3, 2)
r.cs(1, 'get'); r.inv(0x6e, GETM, 0, 1, 3); r.mr(8, 2)                    # v8 = IntBuffer.get(int[])
r.c(2, 1); newarr(r, 3, 2, TCLSA); r.e(0x62 | 1 << 8, ITYPE); r.c(2, 0); u23(r, APUTO, 1, 3, 2)
r.cs(1, 'position'); r.inv(0x6e, GETM, 0, 1, 3); r.mr(10, 2)              # v10 = IntBuffer.position(int)
newarr(r, 14, 6, TIA)                                                     # v14 = row buffer (width/2 ints)
r.c(0, 12); newarr(r, 5, 0, TIA)                                          # v5 = max[4] n@max[4] min[4]
r.c(0, 65535)
for k in range(8, 12): r.c(2, k); u23(r, APUT, 0, 5, 2)
r.c(4, 0)
r.label('row'); r.if2(IFGE, 4, 7, 'rows')
u23(r, MULI, 0, 4, 13); r.inv(0x71, IVO, 0); r.mr(0, 2)
r.c(2, 1); newarr(r, 3, 2, TOBJA); r.c(2, 0); u23(r, APUTO, 0, 3, 2)
r.inv(0x6e, MINV, 10, 12, 3); u23(r, APUTO, 14, 3, 2); r.inv(0x6e, MINV, 8, 12, 3)
lit8(r, ANDL, 1, 4, 1); lit8(r, SHLL, 1, 1, 1)                            # v1 = CFA base (row parity * 2)
r.c(11, 0)
r.label('col'); r.if2(IFGE, 11, 6, 'rowdone')
u23(r, AGET, 9, 14, 11)                                                   # v9 = big-endian int (2 pixels)
lit8(r, USHRL, 0, 9, 24); lit8(r, SHLL, 3, 9, 8); lit8(r, USHRL, 3, 3, 24); lit8(r, SHLL, 3, 3, 8); two(r, OR2, 0, 3)
lit8(r, SHLL, 2, 9, 16); lit8(r, USHRL, 2, 2, 24); lit8(r, SHLL, 3, 9, 24); lit8(r, USHRL, 3, 3, 24); lit8(r, SHLL, 3, 3, 8); two(r, OR2, 2, 3)
def proc(x, tag):                                                         # channel in v1; temps v3, v9
    u23(r, AGET, 3, 5, 1); r.if2(IFLE, x, 3, tag + 'eq')
    u23(r, APUT, x, 5, 1); lit8(r, ADDL, 9, 1, 4); r.c(3, 1); u23(r, APUT, 3, 5, 9); r.go(tag + 'min')
    r.label(tag + 'eq'); r.if2(IFNE, x, 3, tag + 'min'); lit8(r, ADDL, 9, 1, 4); u23(r, AGET, 3, 5, 9); lit8(r, ADDL, 3, 3, 1); u23(r, APUT, 3, 5, 9)
    r.label(tag + 'min'); lit8(r, ADDL, 9, 1, 8); u23(r, AGET, 3, 5, 9); r.if2(IFGE, x, 3, tag + 'done'); u23(r, APUT, x, 5, 9)
    r.label(tag + 'done')
proc(0, 'lo'); lit8(r, ADDL, 1, 1, 1); proc(2, 'hi'); lit8(r, ADDL, 1, 1, -1)
lit8(r, ADDL, 11, 11, 4); r.go('col')
r.label('rowdone'); lit8(r, ANDL, 0, 4, 1); r.ifz(0, 'odd', 0x39); lit8(r, ADDL, 4, 4, 1); r.go('row')
r.label('odd'); lit8(r, ADDL, 4, 4, 15); r.go('row')
r.label('rows')
r.e(0x22 | 0 << 8, TSB); r.inv(0x70, SBI, 0)
r.inv(0x71, GETP); r.mr(1, 2)
r.cs(2, 'X96_331 RAW_LEVELS id='); r.inv(0x6e, SBS, 0, 2); r.cs(2, 'X96ID'); r.inv(0x72, MGET, 1, 2); r.mr(3, 2); r.inv(0x6e, SBO, 0, 3)
r.cs(2, ' iso='); r.inv(0x6e, SBS, 0, 2); r.cs(2, 'X96ISO'); r.inv(0x72, MGET, 1, 2); r.mr(3, 2); r.inv(0x6e, SBO, 0, 3)
r.cs(2, ' et='); r.inv(0x6e, SBS, 0, 2); r.cs(2, 'X96ET'); r.inv(0x72, MGET, 1, 2); r.mr(3, 2); r.inv(0x6e, SBO, 0, 3)
lit8(r, SHLL, 6, 6, 1)
r.cs(2, ' WxH='); r.inv(0x6e, SBS, 0, 2); r.inv(0x6e, SBII, 0, 6); r.cs(2, 'x'); r.inv(0x6e, SBS, 0, 2); r.inv(0x6e, SBII, 0, 7)
r.cs(2, ' | max c00 c01 c10 c11 | n@max | min:'); r.inv(0x6e, SBS, 0, 2)
r.c(4, 0); r.label('out'); r.c(2, 12); r.if2(IFGE, 4, 2, 'outdone')
r.cs(2, ' '); r.inv(0x6e, SBS, 0, 2); u23(r, AGET, 2, 5, 4); r.inv(0x6e, SBII, 0, 2); lit8(r, ADDL, 4, 4, 1); r.go('out')
r.label('outdone'); r.inv(0x6e, SBT, 0); r.mr(0, 2); r.inv(0x71, LG, 0)
r.label('end')
p.IN = {APPLY: {2692: z}, HP: {0: r}}

users = set()
for mi, co in d.codes.items():
    for j, x in d.ins(list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))):
        if x[0] & 255 == 0x1a and d.strings[x[1]] in (OLDMSG,): users.add((mi, d.strings[x[1]]))
assert len(users) == 1, users
CHANGED = (APPLY, HP) + tuple(mi for mi, _ in users if mi not in (APPLY, HP))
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
print('PASS classes5: methods equal; only acquire.apply, acquire.hp278 (+ marker string user) changed; branches land on instructions')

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
