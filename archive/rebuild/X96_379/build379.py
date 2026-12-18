#!/usr/bin/env python3
"""X96_379. Exact parent: X96_378. Only classes5 changes (acquire.apply, X96V.pv + startup marker).

Owner 2026-12-16 08:54 (log x96 (5), zip 08:02-08:04): tele 50 MP too dark, DCG tele a bit dark.
1. Tele 50 MP HDR+e in low light. GCam's report: "Desired short TET 14897 ms ... clamped to 8160 ms, image may look 45%
   darker than intended". Our 50 MP frames are 200 ms ISO 800, but GCam's frame metadata keeps its own still's 80 ms and
   gets the gain x ratio (X96_148 / X96_103), so GCam's brightening limit is 80 ms x max_overall_gain 102 = 8160 ms.
   acquire.apply, FM_MATCH branch, before pc 2023 (ratio in v6): HDR+e (he()), raw ISO (Pair.second) >= 800, X96ID 5 / 9,
   no x96_tele50379_off.txt -> ratio x 0.55: GCam sees 0.55x the gain, brightens up to 1.8x more (about +0.85 EV in
   that shot). Same RAW, nothing changes in the capture. Log 'X96_379 TELE50 ... ratio -> ..'.
2. DCG tele / TC Sabre Brightness (X96_350): n = 8 (1.5) -> 12 (1.75) at viewfinder ISO >= 3200 (scaled below).
   X96V.pv pc 924 const/16 v3, 8 -> 12, chosen only without x96_dcgtele379_off.txt: the REPL loads 12, an inserted block
   before pc 943 puts 8 back when the off file exists (only for 5 / 9). Main stays 1.25.

Usage: python3 build379.py XENIUS_X96_378_UNSIGNED.apk XENIUS_X96_379_UNSIGNED.apk
"""



import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '4c3021b3fd98127aa18c1e8c2e0c745a4ff9dda5dce55e9519ed218b1c0b6ce3', 'parent is not exact X96_378'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

assert hashlib.sha256(d.b).hexdigest() == '0c9327d45e8d28bdd3750eb91acbfb42f4b874ee44db5d1c736f2f62521341cb'
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def code_of(mi): co = d.codes[mi]; return list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))
def ops(mi): return dict(d.ins(code_of(mi)))
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
OLDMSG = {d.strings[x[1]] for mi in d.codes for j, x in d.ins(code_of(mi))
          if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
assert len(OLDMSG) == 1 and 'X96_378' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_379 tele 50 MP HDR+e low light: GCam may brighten to its target (frame gain x0.55, off: x96_tele50379_off.txt), DCG tele Sabre Brightness up to 1.75 (back to 1.5: x96_dcgtele379_off.txt); NO WARMUP')
assert NEWMSG != OLDMSG


OFF1, OFF2 = 'x96_tele50379_off.txt', 'x96_dcgtele379_off.txt'
L1 = 'X96_379 TELE50 low light: frame gain x0.55 for GCam (brightening limit), ratio -> '
NEW = [NEWMSG, OFF1, OFF2, L1]
for k in NEW: assert k not in d.strings, k
for k in ('X96ID', '5', '9'): assert k in d.strings, k
p.strings = sorted(set(d.strings + NEW)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
S = d.strings.index
def T(t): return d.types.index(t)
APPLY = M('Lacquire;', 'apply', None) if False else [i for i, m in enumerate(d.methods) if m[0] == 'Lacquire;' and m[1] == 'apply'][0]
PV, FLAG, LG, HE = M('LX96V;', 'pv'), M('Lacquire;', 'flag154'), M('Lacquire;', 'lg'), M('Lacquire;', 'he')
EQ = M('Ljava/lang/Object;', 'equals'); INTV = M('Ljava/lang/Integer;', 'intValue')
GETP = M('Ljava/lang/System;', 'getProperties'); MGET = M('Ljava/util/Map;', 'get')
SBI = M('Ljava/lang/StringBuilder;', '<init>', '()V'); SBS = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/String;)Ljava/lang/StringBuilder;')
SBF = M('Ljava/lang/StringBuilder;', 'append', '(F)Ljava/lang/StringBuilder;'); SBT = M('Ljava/lang/StringBuilder;', 'toString', '()Ljava/lang/String;')
TSB, TINT = T('Ljava/lang/StringBuilder;'), T('Ljava/lang/Integer;')
FSEC = [i for i, f in enumerate(oldfields) if d.types[f[0]] == 'Landroid/util/Pair;' and f[2] == 'second']; assert len(FSEC) == 1; FSEC = FSEC[0]
F055 = s.unpack('<I', s.pack('<f', 0.55))[0]

# 1. acquire.apply FM_MATCH: v6 = ratio (float), v10 = Pair(rawET Long, rawISO Integer); v0..v5 free here
o = ops(APPLY)
assert o[2020] == [0x1071, LG, 0x0000] and o[2023] == [0x0714, 1064849900 & 0xffff, 1064849900 >> 16], (o.get(2020), o.get(2023))
assert o[1942] == [0x468c] and o[1948] == [0x001a, S('X96_148 FM_MATCH ratio=')]
t = p.A()
t.inv(0x71, HE); t.mr(0); t.ifz(0, 'end')
t.e(0x54 | 0 << 8 | 10 << 12, FSEC); t.iof(1, 0, TINT); t.ifz(1, 'end'); t.cast(0, TINT)
t.inv(0x6e, INTV, 0); t.mr(0); t.e(0x13 | 1 << 8, 800); t.if2(0x34, 0, 1, 'end')          # raw ISO < 800 -> end
t.inv(0x71, GETP); t.mr(2, 2); t.cs(1, 'X96ID'); t.inv(0x72, MGET, 2, 1); t.mr(2, 2)
t.cs(1, '5'); t.inv(0x6e, EQ, 1, 2); t.mr(1); t.ifz(1, 'tele', 0x39)
t.cs(1, '9'); t.inv(0x6e, EQ, 1, 2); t.mr(1); t.ifz(1, 'end')
t.label('tele')
t.cs(1, OFF1); t.inv(0x71, FLAG, 1); t.mr(1); t.ifz(1, 'end', 0x39)
t.e(0x14 | 0 << 8, F055 & 0xffff, F055 >> 16); t.e(0xc8 | 6 << 8 | 0 << 12)                  # v6 *= 0.55f
t.e(0x22 | 3 << 8, TSB); t.inv(0x70, SBI, 3)
t.cs(1, L1); t.inv(0x6e, SBS, 3, 1); t.inv(0x6e, SBF, 3, 6)
t.inv(0x6e, SBT, 3); t.mr(1, 2); t.inv(0x71, LG, 1)
t.label('end')
p.IN[APPLY] = {2023: t}

# 2. X96V.pv 350: tele / TC n 8 -> 12 (v8 = camera id string, v3 = n, v5 scratch until pc 944)
o = ops(PV)
assert o[924] == [0x0313, 8] and o[926] == [0x051a, S('5')] and o[942] == [0x0312] and o[943] == [0x0412] and o[944] == [0x0513, 1600]
assert o[915] == [0x4312] and o[922][0] & 255 == 0x39 and o[932][0] & 255 == 0x39 and o[940][0] & 255 == 0x39
p.REPL[PV] = {924: [0x0313, 12]}
t = p.A()
t.e(0x13 | 5 << 8, 12); t.if2(0x33, 3, 5, 'keep')                                           # only when n == 12 (tele / TC)
t.cs(5, OFF2); t.inv(0x71, FLAG, 5); t.mr(5); t.ifz(5, 'keep')
t.e(0x13 | 3 << 8, 8)
t.label('keep')
p.IN[PV] = {943: t}
CHANGED = {PV, APPLY}
helper = bytes(p.build())
assert helper[12:32] == hashlib.sha1(helper[32:]).digest() and s.unpack_from('<I', helper, 8)[0] == zlib.adler32(helper[12:]) & 0xffffffff
(D / 'classes5.dex').write_bytes(helper)
hctx = {'data': helper, '__name__': 'scan'}
exec((D / 'dexinfo.py').read_text().replace("Path(__file__).resolve().with_name('base.dex').read_bytes()", 'data')
     .split("if __name__=='__main__':")[0], hctx)
assert hctx['methods'] == d.methods
SI = {v: i for i, v in enumerate(hctx['strings'])}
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
    assert ww == mapped, hex(i)                                   # every method: old code, remapped (gpu235: + the 4 edits)
print('PASS classes5: only acquire.apply and X96V.pv changed (+ marker); branches on instructions')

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
