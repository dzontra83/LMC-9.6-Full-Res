#!/usr/bin/env python3
"""X96_370. Exact parent: X96_369. Only classes5 changes. A crash fix, no switch.

Owner 2026-12-15 13:28 crash report: NullPointerException "Can't toast on a thread that has not called Looper.prepare()"
in acquire.run (pc 35, X96_365's "Captured - you can move the phone" toast), called from LMC's MC.c2a.getC2apiPref on a
camera thread while the camera was closing. next150 puts the toast text in X96TOAST365 and posts a fresh acquire to the
main looper; but getC2apiPref also builds `new acquire().run()` on whatever thread builds a request. When that came
first, it took the text and made the Toast off the main thread -> app crash (shot already saved).
Fix: run() pc 16 takes the toast text only on the main thread (Looper.myLooper() == Looper.getMainLooper());
elsewhere it goes on as when no toast is pending (pc 43), and the posted main-thread run shows it.



Usage: python3 build370.py XENIUS_X96_369_UNSIGNED.apk XENIUS_X96_370_UNSIGNED.apk
"""

import struct as s, hashlib, zlib, zipfile, copy, sys, math
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '220466f7dc26b848281014537871fd9062fb9dea430e5488d0a1e06b93488272', 'parent is not exact X96_369'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

assert hashlib.sha256(d.b).hexdigest() == '2cab020db5db13ffc8e0183b14e221b169bc5cacda68318371a4de76d292447f'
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
assert len(OLDMSG) == 1 and 'X96_369' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_370 done toast only on the main thread; NO WARMUP')


NEW = [NEWMSG]
for k in NEW: assert k not in d.strings, k
p.strings = sorted(set(d.strings + NEW)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
A = p.A
S = d.strings.index
RUN = M('Lacquire;', 'run')
MYL, MAINL = M('Landroid/os/Looper;', 'myLooper'), M('Landroid/os/Looper;', 'getMainLooper')
GETP = M('Ljava/lang/System;', 'getProperties')
MAKE = M('Landroid/widget/Toast;', 'makeText')
o = ops(RUN)
assert o[12][0] & 255 == 0x54 and o[14] == [0x0139, 29]                       # ae309View == null -> toast branch
assert o[16] == [0x0071, GETP, 0] and o[19] == [0x000c] and o[20] == [0x021a, S('X96TOAST365')]
assert o[35][0] == 0x3071 and o[35][1] == MAKE and o[43][0] & 255 == 0x54      # 43: iget-object v1, ae309View
# run pc 16: v0 / v1 free (v0 written at 19, v1 at 43). Off the main thread: leave the toast for the posted run.
t = A(); t.inv(0x71, MYL); t.mr(0, 2); t.inv(0x71, MAINL); t.mr(1, 2); t.if2(0x33, 0, 1, 43)
p.IN[RUN] = {16: t}

users = {mi for mi in d.codes for j, x in d.ins(code_of(mi)) if x[0] & 255 == 0x1a and x[1] == S(OLDMSG)}
assert users == {RUN}
CHANGED = {RUN}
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
print('PASS classes5: only run changed; branches on instructions')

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
