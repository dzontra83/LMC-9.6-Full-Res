#!/usr/bin/env python3
"""X96_347. Exact parent: X96_346. Only classes5 changes (acquire.fire150 + marker).

Owner 2026-12-13 10:45 ("this first shot will kill us"), log 56ec8852: the first 50 MP GR1 ZSL shot of the session
waited 15 s in the 342 memory check: `X96_342 WAIT avail=2939 MB need=2988 MB`. 342 counted every frame of the
burst (PACE 20 at once + 8 paced = 28 x 96 MB + 300), but paced frames only come one per arriving RAW. After 15 s
GCam had timed out (272 retry, NO_MATCH, BUFFER_LOST) and the shot took ~26 s.

347 replaces the wait (new block before the 342 code, which is now skipped):
- need = frames AT ONCE x 96 MB + 300 MB (paced frames not counted).
- avail >= need: send at once, as before 342 (no wait, no log).
- avail <  need: no waiting either. The at-once count is cut to what fits ((avail - 300) / 96, at least 6) and the
  difference moves to the paced frames (X96N), like 341's cold first burst. Log:
  `X96_347 low memory: avail=… MB need=… MB, at once A -> B, paced +C`.
- Main-thread guard and the X96N type check kept from 342.

Usage: python3 build347.py XENIUS_X96_346_UNSIGNED.apk XENIUS_X96_347_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'e0ed8567a08b48d6fd150031c395f0e3aac4045080c835802d6fc88dc9e83f59', 'parent is not exact X96_346'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

assert hashlib.sha256(d.b).hexdigest() == '279b45be37241558fbdf3fbb62f3539786e8278d87b22bf8efcbb14daf14e85d'
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def T(t): return d.types.index(t)
def code_of(mi): co = d.codes[mi]; return list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
FIRE, LG = M('Lacquire;', 'fire150'), M('Lacquire;', 'lg')
MGET, MPUT = M('Ljava/util/Map;', 'get'), M('Ljava/util/Map;', 'put')
IVO, IVAL = M('Ljava/lang/Integer;', 'valueOf', '(I)Ljava/lang/Integer;'), M('Ljava/lang/Integer;', 'intValue')
SBI = M('Ljava/lang/StringBuilder;', '<init>', '()V')
SBS = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/String;)Ljava/lang/StringBuilder;')
SBII = M('Ljava/lang/StringBuilder;', 'append', '(I)Ljava/lang/StringBuilder;')
SBT = M('Ljava/lang/StringBuilder;', 'toString')
MYL, MAINL = M('Landroid/os/Looper;', 'myLooper'), M('Landroid/os/Looper;', 'getMainLooper')
TFR, TBR, TINT, TSB = T('Ljava/io/FileReader;'), T('Ljava/io/BufferedReader;'), T('Ljava/lang/Integer;'), T('Ljava/lang/StringBuilder;')
FRI = M('Ljava/io/FileReader;', '<init>', '(Ljava/lang/String;)V'); BRI = M('Ljava/io/BufferedReader;', '<init>', '(Ljava/io/Reader;)V')
RL, BRC = M('Ljava/io/BufferedReader;', 'readLine'), M('Ljava/io/BufferedReader;', 'close')
SW, RA = M('Ljava/lang/String;', 'startsWith', '(Ljava/lang/String;)Z'), M('Ljava/lang/String;', 'replaceAll')
PI = M('Ljava/lang/Integer;', 'parseInt', '(Ljava/lang/String;)I')
OLDMSG = {d.strings[x[1]] for mi in d.codes for j, x in d.ins(code_of(mi))
          if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
assert len(OLDMSG) == 1 and 'X96_346' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_347 no memory wait: at-once frames cut to fit; NO WARMUP')
NEWS = [NEWMSG, 'X96_347 low memory: avail=', ' MB need=', ' MB, at once ', ' -> ', ', paced +']
p.strings = sorted(set(d.strings + NEWS)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
S = d.strings.index
o = dict(d.ins(code_of(FIRE)))
assert o[2291] == [0x0071, MYL, 0] and o[2301] == [0x001a, S('X96N')] and o[2376] == [0x021a, S('X96_342 WAIT avail=')]
assert o[2481] == [0x001a, S('shot')] and o[2271] == [0x4101] and o[2266] == [0x001a, S('X96N')]

r = p.A()                                     # live: v1 = frames at once, v9 = properties; free: v0 v2 v3 v5 v6 v7 v8
r.inv(0x71, MYL); r.mr(0, 2); r.inv(0x71, MAINL); r.mr(2, 2); r.if2(0x32, 0, 2, 2481)
r.cs(0, 'X96N'); r.inv(0x72, MGET, 9, 0); r.mr(3, 2); r.iof(0, 3, TINT); r.ifz(0, 2481)
r.cast(3, TINT); r.inv(0x6e, IVAL, 3); r.mr(3)                     # v3 = paced
r.e(0x22 | 0 << 8, TFR); r.cs(2, '/proc/meminfo'); r.inv(0x70, FRI, 0, 2)
r.e(0x22 | 2 << 8, TBR); r.inv(0x70, BRI, 2, 0); r.c(5, -1)
r.label('rl'); r.inv(0x6e, RL, 2); r.mr(0, 2); r.ifz(0, 'cl')
r.cs(6, 'MemAvailable:'); r.inv(0x6e, SW, 0, 6); r.mr(6); r.ifz(6, 'rl')
r.cs(6, '[^0-9]'); r.cs(7, ''); r.inv(0x6e, RA, 0, 6, 7); r.mr(0, 2); r.inv(0x71, PI, 0); r.mr(5)
r.e(0xd3 | 5 << 8 | 5 << 12, 1024)                                 # kB -> MB
r.label('cl'); r.inv(0x6e, BRC, 2)
r.ifz(5, 2481, 0x3a)                                               # no MemAvailable read -> as before
r.e(0xd2 | 8 << 8 | 1 << 12, 96); r.e(0xd0 | 8 << 8 | 8 << 12, 300)   # v8 = need = at once * 96 + 300
r.if2(0x35, 5, 8, 2481)                                            # avail >= need -> send
r.e(0xd0 | 6 << 8 | 5 << 12, (-300) & 0xffff); r.e(0xd3 | 6 << 8 | 6 << 12, 96)   # v6 = (avail - 300) / 96
r.c(7, 6); r.if2(0x35, 6, 7, 'f'); r.c(6, 6); r.label('f')         # at least 6
r.if2(0x35, 6, 1, 2481)                                            # fits already
r.e(0x91 | 7 << 8, 1 | 6 << 8)                                     # v7 = v1 - v6 (moved to paced)
r.e(0xb0 | 3 << 8 | 7 << 12)                                       # v3 += v7
r.inv(0x71, IVO, 3); r.mr(0, 2); r.cs(2, 'X96N'); r.inv(0x72, MPUT, 9, 2, 0)
r.e(0x22 | 0 << 8, TSB); r.inv(0x70, SBI, 0)
r.cs(2, 'X96_347 low memory: avail='); r.inv(0x6e, SBS, 0, 2); r.inv(0x6e, SBII, 0, 5)
r.cs(2, ' MB need='); r.inv(0x6e, SBS, 0, 2); r.inv(0x6e, SBII, 0, 8)
r.cs(2, ' MB, at once '); r.inv(0x6e, SBS, 0, 2); r.inv(0x6e, SBII, 0, 1)
r.cs(2, ' -> '); r.inv(0x6e, SBS, 0, 2); r.inv(0x6e, SBII, 0, 6)
r.cs(2, ', paced +'); r.inv(0x6e, SBS, 0, 2); r.inv(0x6e, SBII, 0, 7)
r.inv(0x6e, SBT, 0); r.mr(0, 2); r.inv(0x71, LG, 0)
r.e(0x01 | 1 << 8 | 6 << 12)                                       # move v1, v6
r.go(2481)
p.IN = {FIRE: {2291: r}}

users = {mi for mi in d.codes for j, x in d.ins(code_of(mi)) if x[0] & 255 == 0x1a and x[1] == S(OLDMSG)}
assert len(users) == 1
CHANGED = {FIRE} | users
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
print('PASS classes5: only fire150 (+ marker user) changed')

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
