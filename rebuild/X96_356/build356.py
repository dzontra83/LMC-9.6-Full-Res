#!/usr/bin/env python3
"""X96_356. Exact parent: X96_355. Only classes5 changes. Staging stage 1 (opt-in Experimental item 7).

Owner 2026-12-13 ("Start, why not..." / "Do your thing"): MSL-style frame staging. Today every 50 MP frame GCam takes
stays a camera Image (ImageReader buffer) until GCam's merge closes it, so a 30-frame GR1 / GR3 burst holds up to 30
camera buffers. Stage 1 = when GCam takes a 50 MP frame (acquire.mg160, GR3 / GR1 only), copy plane 0 into one of
libtbin's native pool buffers (N.a, the same pool ER already uses), close the camera Image at once, and hand GCam an
X96F wrapper on the copy (the RAW16 wrapper main already gets). GCam's close of the wrapper frees the pool buffer (N.r).
Same 30-frame cap, same processing (srdef / hot / hl / probe / Sabre path run on the copy).
GR3: the in-place RAW10 pack then wraps the copy in X96R exactly as before (X96R owns and frees the pool buffer).
ER / SR (quick_save 0 / 1): unchanged. No free pool buffer or a larger HAL buffer: frame kept as camera Image (logged).
Log per frame: `X96_356 staged 50 MP frame: copy N us, camera Image closed; pool buffers in use P, frames waiting Q`.
Switch: Experimental "50 MP GR1 / GR3: copy frames, free camera buffers at once (356)" -> x96_stage356_on.txt.

Usage: python3 build356.py XENIUS_X96_355_UNSIGNED.apk XENIUS_X96_356_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'f36c104bf6c0c941009426221364d734a8099513ea1d9eb0fb59980e2c6f0372', 'parent is not exact X96_355'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

assert hashlib.sha256(d.b).hexdigest() == '9c47cdc92f092bfb9c9a4426e09a4b616a0dd47ed44340381081acfb68d2d966'
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def T(t): return d.types.index(t)
def code_of(mi): co = d.codes[mi]; return list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))
def ops(mi): return dict(d.ins(code_of(mi)))
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
def F(c, n): r = [i for i, (fc, ft, fn) in enumerate(oldfields) if d.types[fc] == c and fn == n]; assert len(r) == 1, (c, n); return r[0]
OLDMSG = {d.strings[x[1]] for mi in d.codes for j, x in d.ins(code_of(mi))
          if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
assert len(OLDMSG) == 1 and 'X96_355' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_356 menu: 50 MP frame staging stage 1; NO WARMUP')
MK = 'x96_stage356_on.txt'
LAB = '50 MP GR1 / GR3: copy frames, free camera buffers at once (356)'
L1 = 'X96_356 staged 50 MP frame: copy '
L2 = ' us, camera Image closed; pool buffers in use '
L3 = ', frames waiting '
LNB = 'X96_356 no free pool buffer: frame kept as camera Image'
LBIG = 'X96_356 camera buffer larger than a pool buffer: frame kept as camera Image'
NEW = [NEWMSG, MK, LAB, L1, L2, L3, LNB, LBIG]
for k in NEW: assert k not in d.strings, k
p.strings = sorted(set(d.strings + NEW)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
S = d.strings.index
A = p.A

DLG = M('LX96E;', 'onClick', '(Landroid/content/DialogInterface;I)V')
TOG = M('LX96E;', 'onClick', '(Landroid/content/DialogInterface;IZ)V')
MK153, MG160, FLAG, LG = M('Lacquire;', 'marker153'), M('Lacquire;', 'mg160'), M('Lacquire;', 'flag154'), M('Lacquire;', 'lg')
MV = M('Lmod/Fix/Pref;', 'MenuValue')
PRWG, LGET = M('Lprw;', 'g'), M('Ljava/util/List;', 'get')
GBUF, GRS = M('Lprv;', 'getBuffer'), M('Lprv;', 'getRowStride')
NA, NR = M('LTemporalBinning$N;', 'a'), M('LTemporalBinning$N;', 'r')
CAP, CLR = M('Ljava/nio/Buffer;', 'capacity'), M('Ljava/nio/Buffer;', 'clear')
DUP, PUT = M('Ljava/nio/ByteBuffer;', 'duplicate'), M('Ljava/nio/ByteBuffer;', 'put', '(Ljava/nio/ByteBuffer;)Ljava/nio/ByteBuffer;')
NANO, PCLOSE, FINIT = M('Ljava/lang/System;', 'nanoTime'), M('Lpng;', 'close'), M('LX96F;', '<init>')
GETP, MGET = M('Ljava/lang/System;', 'getProperties'), M('Ljava/util/Map;', 'get')
QSIZE = M('Ljava/util/concurrent/ConcurrentLinkedQueue;', 'size')
SBI, SBT = M('Ljava/lang/StringBuilder;', '<init>', '()V'), M('Ljava/lang/StringBuilder;', 'toString')
SBS = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/String;)Ljava/lang/StringBuilder;')
SBN = M('Ljava/lang/StringBuilder;', 'append', '(I)Ljava/lang/StringBuilder;')
TPNG, TF, TPRV, TQ, TSB = T('Lpng;'), T('LX96F;'), T('Lprv;'), T('Ljava/util/concurrent/ConcurrentLinkedQueue;'), T('Ljava/lang/StringBuilder;')
FSTR, FI = F('LX96F;', 'geomStride306'), F('LX96F;', 'i')
assert d.methods[FINIT][2] == '(Lpng;Ljava/nio/ByteBuffer;)V' and d.methods[NA][2] == '()Ljava/nio/ByteBuffer;'
assert d.methods[NR][2] == '(Ljava/nio/ByteBuffer;)I' and d.methods[NANO][2] == '()J'

# ---- menu item 7 (index 6), toggle list, marker153 whitelist (same shape as 345)
od, ot, om = ops(DLG), ops(TOG), ops(MK153)
assert od[51] == [0x0313, 6] and od[122] == [0x5612] and od[133] == [0x084e, 0x0605] and od[135] == [0]
assert ot[0] == [0x0013, 6] and ot[29] == [0x5212] and ot[32] == [0x034d, 0x0201] and ot[34] == [0]
assert om[121] == [0x011a, S('x96_gr1noise346_off.txt')] and om[127] == [0x0039, 4] and om[129] == [0x0029, 15] and om[131] == [0x011a, S('x96x_')]
EQM = om[123][1]
b = A(); b.c(6, 6); b.cs(7, LAB); b.e(0x074d, 0x0604); b.cs(7, MK); b.inv(0x71, FLAG, 7); b.mr(8); b.e(0x084e, 0x0605)
t = A(); t.c(2, 6); t.cs(3, MK); t.e(0x034d, 0x0201)
p.REPL[DLG] = {51: [0x0313, 7]}; p.REPL[TOG] = {0: [0x0013, 7]}
p.IN[DLG] = {135: b}; p.IN[TOG] = {34: t}
m = A(); m.cs(1, MK); m.inv(0x6e, EQM, 1, 5); m.mr(0); m.ifz(0, 131, 0x39)
p.IN[MK153] = {129: m}

# ---- mg160: stage at entry (v15 = the frame GCam takes; v0-v14 free here)
og = ops(MG160)
assert og[0] == [0x011a, S('quick_save')] and og[6] == [0x0138, 453 - 6] and og[9] == [0x2135, 229 - 9]
assert og[435] == [0x0322, T('LX96R;')] and og[437] == [0x0f1f, TPNG] and og[439][1] == M('LX96R;', '<init>')
assert og[1095] == [0xf220, TPNG] and og[1105] == [0x0f1f, TPNG] and og[1122] == [0x0f11]
g = A()
g.cs(0, MK); g.inv(0x71, FLAG, 0); g.mr(0); g.ifz(0, 'x')
g.cs(1, 'quick_save'); g.inv(0x71, MV, 1); g.mr(1); g.c(2, 2); g.if2(0x34, 1, 2, 'x')          # ER / SR: unchanged
g.iof(0, 15, TPNG); g.ifz(0, 'x'); g.cast(15, TPNG)
g.inv(0x72, PRWG, 15); g.mr(2, 2); g.c(3, 0); g.inv(0x72, LGET, 2, 3); g.mr(2, 2); g.cast(2, TPRV)
g.inv(0x72, GBUF, 2); g.mr(4, 2); g.inv(0x72, GRS, 2); g.mr(5)
g.inv(0x71, NA); g.mr(6, 2); g.ifz(6, 'nobuf')
g.inv(0x6e, CAP, 6); g.mr(7); g.inv(0x6e, CAP, 4); g.mr(8); g.if2(0x36, 8, 7, 'big')
g.inv(0x71, NANO); g.mr(10, 1)
g.inv(0x6e, DUP, 6); g.mr(7, 2); g.inv(0x6e, DUP, 4); g.mr(8, 2)
g.inv(0x6e, CLR, 7); g.inv(0x6e, CLR, 8); g.inv(0x6e, PUT, 7, 8)
g.inv(0x71, NANO); g.mr(12, 1)
g.e(0x9c | 12 << 8, 12 | 10 << 8)                  # sub-long v12, v12, v10
g.e(0x16 | 10 << 8, 1000)                          # const-wide/16 v10, 1000
g.e(0x9e | 12 << 8, 12 | 10 << 8)                  # div-long v12, v12, v10
g.e(0x84 | 12 << 8 | 12 << 12)                     # long-to-int v12, v12
g.inv(0x6e, PCLOSE, 15)                            # camera Image closed now (pnf listener)
g.e(0x22 | 2 << 8, TF); g.inv(0x70, FINIT, 2, 15, 6); g.e(0x59 | 5 << 8 | 2 << 12, FSTR)
g.e(0x07 | 15 << 8 | 2 << 12)                      # move-object v15, v2: GCam gets the X96F on the copy
g.c(0, 0); g.inv(0x71, NR, 0); g.mr(1)             # N.r(null) = pool buffers in use
g.inv(0x71, GETP); g.mr(0, 2); g.cs(3, 'X96Q'); g.inv(0x72, MGET, 0, 3); g.mr(3, 2); g.c(4, -1); g.ifz(3, 'noq')
g.cast(3, TQ); g.inv(0x6e, QSIZE, 3); g.mr(4); g.label('noq')
g.e(0x22 | 7 << 8, TSB); g.inv(0x70, SBI, 7)
g.cs(8, L1); g.inv(0x6e, SBS, 7, 8); g.inv(0x6e, SBN, 7, 12)
g.cs(8, L2); g.inv(0x6e, SBS, 7, 8); g.inv(0x6e, SBN, 7, 1)
g.cs(8, L3); g.inv(0x6e, SBS, 7, 8); g.inv(0x6e, SBN, 7, 4)
g.inv(0x6e, SBT, 7); g.mr(8, 2); g.inv(0x71, LG, 8); g.go('x')
g.label('big'); g.inv(0x71, NR, 6); g.cs(0, LBIG); g.inv(0x71, LG, 0); g.go('x')
g.label('nobuf'); g.cs(0, LNB); g.inv(0x71, LG, 0)
g.label('x')
u = A()                                            # GR3 RAW10 in place: X96R takes the png (the copy stays v6)
u.iof(3, 15, TF); u.ifz(3, 'y'); u.cast(15, TF); u.e(0x54 | 15 << 8 | 15 << 12, FI); u.label('y')
p.IN[MG160] = {0: g, 435: u}

users = {mi for mi in d.codes for j, x in d.ins(code_of(mi)) if x[0] & 255 == 0x1a and x[1] == S(OLDMSG)}
assert len(users) == 1
CHANGED = {DLG, TOG, MK153, MG160} | users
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
print('PASS classes5: only menu x2, marker153, mg160 (+ marker user) changed; branches on instructions')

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
