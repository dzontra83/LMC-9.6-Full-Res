#!/usr/bin/env python3
"""X96_344. Exact parent: X96_343. Fixes the double restart on XML load (owner 2026-12-13 09:03, x96.txt).

343's log: every XML load that changes 12 MP <-> 50 MP restarted the app twice. 343 reloads the copied XML into the
old process's preferences (to put stream / HDR mode back); the old process's X96_076 check (acquire.chk) then saw
the new Resolution and started its own restart ("X96_076 Resolution toggled ... restarting") next to LMC's restart.

- classes4 ModeButton.applyConfigFromPath (343 block, before the reload): reflection
  Class.forName("acquire").newInstance().apply("installed_config", null), inside its own catch-all (a failure only
  skips it). All strings / ids already exist in classes4.
- classes5 acquire.apply: new event "installed_config" -> System property installed_config set, return null.
- classes5 acquire.chk (X96_076): returns at once while that property is set (only in the process that is about to
  exit; the new process starts without it).
- marker string updated.

Usage: python3 build344.py XENIUS_X96_343_UNSIGNED.apk XENIUS_X96_344_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'bfee1b181d88aec68022d2adc6fa19e1ca27ecb6e6f5fd9d406bd85f3680e151', 'parent is not exact X96_343'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
C4 = z.read('classes4.dex')
sys.path.insert(0, str(D))
sys.path.insert(0, str(D.parent.parent / 'tools' / 'dex'))
import dexinfo as d, reloc306 as p   # noqa: E402
import dex as dx, dexpatch as dp     # noqa: E402

KEY = 'installed_config'
# ---------------------------------------------------------------- classes5
assert hashlib.sha256(d.b).hexdigest() == '5f663b548930be9516416d8b51df4b95b8b1d2f357595dd3bfcce52169155124'
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def code_of(mi): co = d.codes[mi]; return list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
APPLY5, CHK = M('Lacquire;', 'apply'), M('Lacquire;', 'chk')
GETP, MGET, MPUT, EQ = M('Ljava/lang/System;', 'getProperties'), M('Ljava/util/Map;', 'get'), M('Ljava/util/Map;', 'put'), M('Ljava/lang/Object;', 'equals')
OLDMSG = {d.strings[x[1]] for mi in d.codes for j, x in d.ins(code_of(mi))
          if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
assert len(OLDMSG) == 1 and 'X96_343' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_344 no double restart on XML load; NO WARMUP')
assert KEY not in d.strings
p.strings = sorted(set(d.strings + [NEWMSG, KEY])); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
S = d.strings.index
oa = dict(d.ins(code_of(APPLY5)))
assert oa[0] == [0x001a, S('acquire')] and oa[2] == [0x206e, EQ, 0x00d0]          # this v12, p1 v13, p2 v14
oc = dict(d.ins(code_of(CHK)))
assert oc[0] == [0x0071, GETP, 0] and oc[3] == [0x000c] and oc[10] == [0x0238, 0x0037] and oc[12] == [0x011a, S('X96RST')]
assert oc[65] == [0x000e]
a = p.A()
a.cs(0, KEY); a.inv(0x6e, EQ, 0, 13); a.mr(0); a.ifz(0, 'x')
a.inv(0x71, GETP); a.mr(1, 2); a.cs(0, KEY); a.inv(0x72, MPUT, 1, 0, 0); a.c(0, 0); a.e(0x0011)
a.label('x')
c = p.A()                                                          # v0 = System properties
c.cs(3, KEY); c.inv(0x72, MGET, 0, 3); c.mr(3, 2); c.ifz(3, 65, 0x39)
p.IN = {APPLY5: {0: a}, CHK: {12: c}}
users = {mi for mi in d.codes for j, x in d.ins(code_of(mi)) if x[0] & 255 == 0x1a and x[1] == S(OLDMSG)}
assert len(users) == 1
CHANGED = {APPLY5, CHK} | users
helper = bytes(p.build())
assert helper[12:32] == hashlib.sha1(helper[32:]).digest() and s.unpack_from('<I', helper, 8)[0] == zlib.adler32(helper[12:]) & 0xffffffff
(D / 'classes5.dex').write_bytes(helper)
hctx = {'data': helper, '__name__': 'scan'}
exec((D / 'dexinfo.py').read_text().replace("Path(__file__).resolve().with_name('base.dex').read_bytes()", 'data')
     .split("if __name__=='__main__':")[0], hctx)
assert hctx['methods'] == d.methods
for i, oo in hctx['codes'].items():
    if i in CHANGED: continue
    n = s.unpack_from('<I', helper, oo + 12)[0]; ww = list(s.unpack_from('<%dH' % n, helper, oo + 16))
    mapped = []
    for j, x in d.ins(code_of(i)):
        x = list(x)
        if x[0] & 255 == 0x1a: x[1] = p.remap[x[1]]
        elif x[0] & 255 == 0x1b: st = p.remap[x[1] | x[2] << 16]; x[1] = st & 65535; x[2] = st >> 16
        mapped += x
    assert ww == mapped, hex(i)
print('PASS classes5: only apply, chk (+ marker user) changed')

# ---------------------------------------------------------------- classes4
tmp4 = D / 'base4.dex'; tmp4.write_bytes(C4)
assert hashlib.sha256(C4).hexdigest() == '3f3ba808cfb4c97e89f578e87dc5a953159700c1877ee8c47c28bb5e8450a50e'
X = dx.Dex(str(tmp4))
def MI(full):
    r = [i for i in range(len(X.methods)) if X.mname(i) == full]; assert len(r) == 1, full; return r[0]
SI4 = {v: i for i, v in enumerate(X.strings)}
APPLY = MI('Lmod/custom/ModeButton;->applyConfigFromPath(Ljava/lang/String;)V')
FN = MI('Ljava/lang/Class;->forName(Ljava/lang/String;)Ljava/lang/Class;')
NI = MI('Ljava/lang/Class;->newInstance()Ljava/lang/Object;')
GM = MI('Ljava/lang/Class;->getMethod(Ljava/lang/String;[Ljava/lang/Class;)Ljava/lang/reflect/Method;')
INV = MI('Ljava/lang/reflect/Method;->invoke(Ljava/lang/Object;[Ljava/lang/Object;)Ljava/lang/Object;')
CGSP = MI('Landroid/content/Context;->getSharedPreferences(Ljava/lang/String;I)Landroid/content/SharedPreferences;')
TCA, TOA, TOBJ = X.types.index('[Ljava/lang/Class;'), X.types.index('[Ljava/lang/Object;'), X.types.index('Ljava/lang/Object;')
for k in ('acquire', 'apply', KEY): assert k in SI4, k
code = dp.Code(X.b, X.code[APPLY])
assert (code.regs, code.ins, code.outs) == (16, 2, 4) and code.tries == [[17, 233, 0]]
w0 = list(code.w); oc4 = {pc: w0[pc:pc + ln] for pc, ln, pay in dp.walk(w0) if not pay}
assert oc4[175] == [0x0b39, 4] and oc4[177] == [0x0c38, 26]
assert oc4[179] == [0x4e12] and oc4[180] == [0x306e, CGSP, 0x0e30]
def iv(op, mid, *r): return [op | len(r) << 12, mid, sum(x << (4 * k) for k, x in enumerate(r))]
def cs(r, st): return [0x1a | r << 8, SI4[st]]
def c4(r, v): return [0x12 | r << 8 | (v & 15) << 12]
def mr(r): return [0x0c | r << 8]
def blk(base, na):            # free here: v1, v5, v6, v7, v13, v14 (v3 name, v10 key, v11 / v12 values, v0 context)
    b = cs(14, 'acquire') + iv(0x71, FN, 14) + mr(13) + iv(0x6e, NI, 13) + mr(5)
    b += cs(14, 'apply') + c4(1, 2) + [0x23 | 1 << 8 | 1 << 12, TCA] + [0x1c | 6 << 8, TOBJ]
    b += c4(7, 0) + [0x4d | 6 << 8, 1 | 7 << 8] + c4(7, 1) + [0x4d | 6 << 8, 1 | 7 << 8]
    b += iv(0x6e, GM, 13, 14, 1) + mr(13)
    b += c4(1, 2) + [0x23 | 1 << 8 | 1 << 12, TOA] + cs(6, KEY) + c4(7, 0) + [0x4d | 6 << 8, 1 | 7 << 8]
    b += iv(0x6e, INV, 13, 5, 1)
    return b
L = dp.insert(code, 179, blk)
# own catch-all for [179, 179 + L): continue at the old 179 (now 179 + L); split the method's IOException range
assert code.tries == [[17, 233 + L, 0]]
code.handlers.append([[], 179 + L])
code.tries = [[17, 179 - 17, 0], [179, L, 1], [179 + L, 17 + 233 + L - (179 + L), 0]]
dp.check(code)
new4 = dp.relocate(X.b, {APPLY: code.build()})
assert new4[12:32] == hashlib.sha1(new4[32:]).digest()
(D / 'classes4.dex').write_bytes(new4)
Y = dx.Dex(str(D / 'classes4.dex'))
assert Y.methods == X.methods and Y.strings == X.strings
for mi in X.code:
    if mi != APPLY: assert X.insns(mi) == Y.insns(mi), mi
assert list(Y.insns(APPLY)[1]) == code.w
print('PASS classes4: only applyConfigFromPath changed (+%d code units)' % L)
tmp4.unlink()

exec('def header(z,i):' + (D / 'build_x96_284.py').read_text().split('def header(z,i):', 1)[1].split('with zipfile.ZipFile(BASE) as a:', 1)[0])
NEW = {'classes5.dex': helper, 'classes4.dex': new4}
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT, 'w', allowZip64=False, compresslevel=6) as dst:
    for entry in src.infolist():
        i = copy.copy(entry); i._compresslevel = 6
        if i.filename in NEW: header(dst, i); dst.writestr(i, NEW[i.filename])
        else: copyraw(dst, src, i, entry)
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT) as dst, OUT.open('rb') as f:
    assert dst.testzip() is None and src.namelist() == dst.namelist()
    for i in dst.infolist():
        assert dst.read(i.filename) == NEW.get(i.filename, src.read(i.filename)), i.filename
        if i.compress_type == 0:
            f.seek(i.header_offset + 26); nn, e = s.unpack('<HH', f.read(4))
            assert (i.header_offset + 30 + nn + e) % (16384 if i.filename.startswith('lib/') else 4) == 0, i.filename
    print('APK CRC, byte equality, alignment PASS', len(dst.infolist()))
print('classes4 SHA256', hashlib.sha256(new4).hexdigest())
print('classes5 SHA256', hashlib.sha256(helper).hexdigest())
print('APK SHA256', hashlib.file_digest(OUT.open('rb'), 'sha256').hexdigest())
