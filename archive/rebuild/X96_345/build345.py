#!/usr/bin/env python3
"""X96_345. Exact parent: X96_344. Two GR1 switches in the Experimental menu (items 5 and 6). Only classes5 changes.

Owner 2026-12-13 10:21 (user's GR1 / GR3 / ER sky comparison: GR1 ~75 % more fine grain than GR3, same 17 frames):
"tune it down to 1.05, and set the noise estimate higher, and add to experimental".

Item 5 "GR1 sharpening x1.05 instead of x1.10 (345)"  -> x96_gr1sharp345_on.txt
  - sq217 (open / per shot): GR1 factor 1100 -> 1050 (UW stays 1000).
  - sh219 (per-ISO, per shot): 1100 (ISO < 800) -> 1050, 1050 (800-1599) -> 1025, 1000 unchanged.
Item 6 "GR1 higher noise estimate: ZSL S 0.65 O 0.60, HDR+e 0.75 (345)" -> x96_gr1noise345_on.txt
  - acquire.apply "noise" event: GR1 on every camera takes the existing UW GR1 path (v12 = 1):
    ZSL S x0.65 O x0.60 (was 0.38 / 0.22), HDR+e S/O x0.75 (was 0.5; 243 daylight 0.40 / 0.25 skipped).
    Log: "GR1 noise 0.65 O x0.6" / "GR1 noise 0.75 O x0.75".
Both: menu items + marker153 whitelist, so the tick (pref x96x_<name>) or the Download txt turns them on.

Usage: python3 build345.py XENIUS_X96_344_UNSIGNED.apk XENIUS_X96_345_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'f9ef15306b8984083f6dc717dfc4e9b19990fdf417e94323f64008607eca95fc', 'parent is not exact X96_344'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

assert hashlib.sha256(d.b).hexdigest() == 'ce9dd93caceaece67d5daf622b59b66e65265728c6d05311b6699d210337ea4d'
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig) and i in d.codes]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def code_of(mi): co = d.codes[mi]; return list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))
def ops(mi): return dict(d.ins(code_of(mi)))
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
DLG = M('LX96E;', 'onClick', '(Landroid/content/DialogInterface;I)V')
TOG = M('LX96E;', 'onClick', '(Landroid/content/DialogInterface;IZ)V')
MK153, SH219, SQ217, APPLY = M('Lacquire;', 'marker153'), M('Lacquire;', 'sh219'), M('Lacquire;', 'sq217'), M('Lacquire;', 'apply')
FLAG = M('Lacquire;', 'flag154')
MV = [i for i, m in enumerate(d.methods) if m[0] == 'Lmod/Fix/Pref;' and m[1] == 'MenuValue'][0]
EQ = [i for i, m in enumerate(d.methods) if m == ('Ljava/lang/String;', 'equals', '(Ljava/lang/Object;)Z')]
OLDMSG = {d.strings[x[1]] for mi in d.codes for j, x in d.ins(code_of(mi))
          if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
assert len(OLDMSG) == 1 and 'X96_344' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_345 menu: GR1 sharpening x1.05, GR1 higher noise estimate; NO WARMUP')
SHM, NZM = 'x96_gr1sharp345_on.txt', 'x96_gr1noise345_on.txt'
SHL = 'GR1 sharpening x1.05 instead of x1.10 (345)'
NZL = 'GR1 higher noise estimate: ZSL S 0.65 O 0.60, HDR+e 0.75 (345)'
NEW = [NEWMSG, SHM, NZM, SHL, NZL]
for k in NEW: assert k not in d.strings, k
p.strings = sorted(set(d.strings + NEW)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
S = d.strings.index
A = p.A

# --- asserts on the stock instructions
od, ot, om = ops(DLG), ops(TOG), ops(MK153)
assert od[51] == [0x0313, 4] and od[109] == [0] and od[107] == [0x074e, 0x0605]
assert ot[0] == [0x0013, 4] and ot[24] == [0] and ot[19] == [0x3212] and ot[22] == [0x034d, 0x0201]
assert om[105] == [0x011a, S('x96_ui0322_on.txt')] and om[111] == [0x0039, 4] and om[113] == [0x0029, 15] and om[115] == [0x011a, S('x96x_')]
EQM = om[107][1]
osh, osq, oa = ops(SH219), ops(SQ217), ops(APPLY)
assert osh[54] == [0x0213, 1100] and osh[60] == [0x0213, 1050] and osh[66] == [0x0213, 1000] and osh[68] == [0x3112]
assert osq[28] == [0x0413, 1100] and osq[30] == [0x0138, 22] and osq[48] == [0x0038, 4] and osq[50] == [0x0413, 1000]
assert oa[2883] == [0x0c12] and oa[2905] == [0x6733, 3] and oa[2907] == [0x1c12] and oa[2908][0:2] == [0x0071, oa[2908][1]]
assert d.methods[oa[2908][1]][1] == 'he' and oa[2900][1] == MV

# --- menu: items 4 / 5 (shown as 5th / 6th)
b = A()
for idx, lab, mk in ((4, SHL, SHM), (5, NZL, NZM)):
    b.c(6, idx); b.cs(7, lab); b.e(0x074d, 0x0604); b.cs(7, mk); b.inv(0x71, FLAG, 7); b.mr(8); b.e(0x084e, 0x0605)
t = A()
for idx, mk in ((4, SHM), (5, NZM)):
    t.c(2, idx); t.cs(3, mk); t.e(0x034d, 0x0201)
p.REPL[DLG] = {51: [0x0313, 6]}
p.REPL[TOG] = {0: [0x0013, 6]}
p.IN[DLG] = {109: b}
p.IN[TOG] = {24: t}
# --- marker153 whitelist
m = A()
for mk in (SHM, NZM):
    m.cs(1, mk); m.inv(0x6e, EQM, 1, 5); m.mr(0); m.ifz(0, 115, 0x39)
p.IN[MK153] = {113: m}
# --- sharpening
q = A()                                                            # sq217 before `if-eqz v1` at 30: v4 = factor
q.cs(0, SHM); q.inv(0x71, FLAG, 0); q.mr(0); q.ifz(0, 'x'); q.c(4, 1050); q.label('x')
p.IN[SQ217] = {30: q}
h = A()                                                            # sh219 at 68: v2 = factor (1100 / 1050 / 1000)
h.cs(0, SHM); h.inv(0x71, FLAG, 0); h.mr(0); h.ifz(0, 'x')
h.c(1, 1100); h.if2(0x33, 2, 1, 'y'); h.c(2, 1050); h.go('x')
h.label('y'); h.c(1, 1050); h.if2(0x33, 2, 1, 'x'); h.c(2, 1025)
h.label('x')
p.IN[SH219] = {68: h}
# --- noise: GR1 on any camera takes the v12 = 1 path when switched on
n = A()                                                            # apply at 2908: v12 0/1, v5 props, v6 / v7 free
n.ifz(12, 'x', 0x39)
n.cs(6, NZM); n.inv(0x71, FLAG, 6); n.mr(7); n.ifz(7, 'x')
n.cs(6, 'quick_save'); n.inv(0x71, MV, 6); n.mr(7); n.c(6, 3); n.if2(0x33, 7, 6, 'x'); n.c(12, 1)
n.label('x')
p.IN[APPLY] = {2908: n}

users = {mi for mi in d.codes for j, x in d.ins(code_of(mi)) if x[0] & 255 == 0x1a and x[1] == S(OLDMSG)}
assert len(users) == 1
CHANGED = {DLG, TOG, MK153, SH219, SQ217, APPLY} | users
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
print('PASS classes5: only menu x2, marker153, sq217, sh219, apply (+ marker user) changed; branches on instructions')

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
