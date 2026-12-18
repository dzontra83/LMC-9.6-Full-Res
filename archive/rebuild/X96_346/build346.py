#!/usr/bin/env python3
"""X96_346. Exact parent: X96_345. Only classes5 changes.

Owner 2026-12-13 10:30-10:40 (345 tests): main camera GR1 better with both 345 fixes (HDR+e clearly, ZSL a bit:
same grain, ~9 % more fine detail); tele GR1 worse (~10 % more grain, less detail). "Yup, build":
- Both 345 fixes ON by default, main camera (X96ID "3") only. Tele / TC / UW GR1 as before 345.
- Experimental items 5 / 6 become OFF switches for the main camera:
  x96_gr1sharp345_on.txt -> x96_gr1sharp346_off.txt, x96_gr1noise345_on.txt -> x96_gr1noise346_off.txt
  (strings remapped, so the menu, marker153 whitelist and the three readers all use the new names).
- sq217 / sh219 / apply("noise"): the flag branch is inverted (file / tick = skip) and a camera check
  (System property X96ID equals "3") is inserted before the change.

Usage: python3 build346.py XENIUS_X96_345_UNSIGNED.apk XENIUS_X96_346_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '74487ccd8d3d5664de73d463bb0b8847551083cc9cdf503efc31fac06230c599', 'parent is not exact X96_345'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

assert hashlib.sha256(d.b).hexdigest() == '04809dcdf9b601b0a4c84a028f37df15429e241a27a15f6aa3527909f223338b'
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig) and i in d.codes]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def MX(c, n, sig):
    r = [i for i, m in enumerate(d.methods) if m == (c, n, sig)]; assert len(r) == 1, (c, n); return r[0]
def code_of(mi): co = d.codes[mi]; return list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))
def ops(mi): return dict(d.ins(code_of(mi)))
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
SQ, SH, AP, FLAG = M('Lacquire;', 'sq217'), M('Lacquire;', 'sh219'), M('Lacquire;', 'apply'), M('Lacquire;', 'flag154')
GETP = MX('Ljava/lang/System;', 'getProperties', '()Ljava/util/Properties;')
MGET = MX('Ljava/util/Map;', 'get', '(Ljava/lang/Object;)Ljava/lang/Object;')
EQ = MX('Ljava/lang/Object;', 'equals', '(Ljava/lang/Object;)Z')
OLDMSG = {d.strings[x[1]] for mi in d.codes for j, x in d.ins(code_of(mi))
          if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
assert len(OLDMSG) == 1 and 'X96_345' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_346 GR1 345 fixes default on, main camera only; NO WARMUP')
REN = {
    'x96_gr1sharp345_on.txt': 'x96_gr1sharp346_off.txt',
    'x96_gr1noise345_on.txt': 'x96_gr1noise346_off.txt',
    'GR1 sharpening x1.05 instead of x1.10 (345)': 'GR1 main camera: OFF = sharpening back to x1.10 (346)',
    'GR1 higher noise estimate: ZSL S 0.65 O 0.60, HDR+e 0.75 (345)': 'GR1 main camera: OFF = old noise estimate (346)',
    OLDMSG: NEWMSG}
for k in REN: assert k in d.strings, k
p.strings = sorted(set(d.strings + list(REN.values()))); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]
for a, b in REN.items(): p.remap[d.strings.index(a)] = p.SI[b]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
S = d.strings.index
SHM, NZM = S('x96_gr1sharp345_on.txt'), S('x96_gr1noise345_on.txt')
oq, oh, oa = ops(SQ), ops(SH), ops(AP)
assert oq[30] == [0x001a, SHM] and oq[32][1] == FLAG and oq[35] == [0x000a] and oq[36] == [0x0038, 4] and oq[38] == [0x0413, 1050]
assert oh[68] == [0x001a, SHM] and oh[70][1] == FLAG and oh[73] == [0x000a] and oh[74] == [0x0038, 16] and oh[76] == [0x0113, 1100]
assert oa[2910] == [0x061a, NZM] and oa[2912][1] == FLAG and oa[2915] == [0x070a] and oa[2916] == [0x0738, 12]
assert oa[2918] == [0x061a, S('quick_save')]
for k in (SHM, NZM):        # the renamed markers have no other readers
    users = sum(1 for mi in d.codes for j, x in d.ins(code_of(mi)) if x[0] & 255 == 0x1a and x[1] == k)
    assert users == {SHM: 5, NZM: 4}[k], (d.strings[k], users)   # SHM: menu x2, marker153, sq217, sh219; NZM: menu x2, marker153, apply

def main_only(props_reg, a_reg, b_reg, skip_old, have_props=False):
    c = p.A()
    if not have_props: c.inv(0x71, GETP); c.mr(props_reg, 2)
    c.cs(a_reg, 'X96ID'); c.inv(0x72, MGET, props_reg, a_reg); c.mr(b_reg, 2)
    c.cs(a_reg, '3'); c.inv(0x6e, EQ, a_reg, b_reg); c.mr(b_reg); c.ifz(b_reg, skip_old)
    return c
p.REPL = {SQ: {36: [0x0039, 4]}, SH: {74: [0x0039, 16]}, AP: {2916: [0x0739, 12]}}   # flag set -> skip
p.IN = {SQ: {38: main_only(0, 3, 0, 40)},          # sq217: v0, v3 free here
        SH: {76: main_only(0, 1, 0, 90)},          # sh219: v0, v1 free here
        AP: {2918: main_only(5, 6, 7, 2928, True)}}  # apply: v5 = properties, v6 / v7 free

users = {mi for mi in d.codes for j, x in d.ins(code_of(mi)) if x[0] & 255 == 0x1a and x[1] == S(OLDMSG)}
assert len(users) == 1
CHANGED = {SQ, SH, AP} | users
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
print('PASS classes5: only sq217, sh219, apply (+ marker user) changed; menu / marker153 only string-renamed')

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
