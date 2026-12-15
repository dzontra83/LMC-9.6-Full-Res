#!/usr/bin/env python3
"""X96_375. Exact parent: X96_374. classes2.dex (Ltbt;->w, in place, same size) + classes5.dex (acquire.apply).

Owner 2026-12-15 (Martin's purple / blotchy 85 mm DCG night shot): "I need a permanent solution".
GCam's own report inside the JPEG: "Black levels at FinishRaw: {1024, 1024, 1024}" - the black fixed in the tester's XML
(pref_black_level_key 8 = manual 1024). The driver's per-frame black for tele DCG is 1028-1030.75 (X96_331 measurement,
main ~1021.5). The leftover ~4-7 raw levels sit in every pixel; WB (B x3.23) + CCM turn them purple-blue in everything
near black (70 % of that frame: blue ~6x green there, normal warm colour above), the night shadow lift makes it blotchy.
The owner's own XML uses black mode 1 (driver per frame), so his DCG shots don't show it.

Fix: every 14-bit (DCG) frame gets the driver's own per-frame black (SENSOR_DYNAMIC_BLACK_LEVEL), whatever the XML says.
  classes2 Ltbt;->w (GCam FrameMetadata builder), same size:
    1840  invoke-static getBlackLevel(v7, v2) / move-result-object v2    ->  goto/16 1871, nop, nop
    1871-1913 (dead code: LMC left GCam's old static-black branch unreachable; nothing branches there, same try range)
          v10 = LMC getBlackLevel(v7, v2)         (unchanged LMC result: XML mode, presets, manual, ...)
          if (v2 != null) v10 = (float[]) ((BiFunction) Class.forName("acquire").newInstance()).apply(v2, v10)
          v2 = v10; goto 1844                     (1844 on: FloatArray4 from v2 -> FrameMetadata.w, unchanged)
    The same forName / newInstance / BiFunction pattern is already used per frame by the 'noise' hook at 1745.
  classes5 acquire.apply, new prologue (the key is the driver's float[] black, the value LMC's float[]):
    key not float[]  -> old code (all existing keys are Strings);
    50 MP mode (on()), length < 4, any value outside [512, 4096) or NaN, or Download/x96_dcgblack375_off.txt -> LMC's;
    else -> the driver's array. Log at most every 2 s:
      'X96_375 DCG black from the camera driver [..] cam N (XML / LMC: [..])'
  10-bit streams (50 MP, normal 12 MP: black ~64) never pass the 512 test -> unchanged.

Usage: python3 build375.py XENIUS_X96_374_UNSIGNED.apk XENIUS_X96_375_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'aa23dfcfa0ba0f44233c7d034f3a3aa2ef7a4e70bff1e62a4877de8cd023f329', 'parent is not exact X96_374'
z = zipfile.ZipFile(BASE)
src2 = z.read('classes2.dex')
assert hashlib.sha256(src2).hexdigest() == '0e98968d25dad8e94f1a1957538ec3faeb62ee4f2d9d7d7905bfd1da2bccb3ae'
(D / 'base2.dex').write_bytes(src2)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D)); sys.path.insert(0, str(D / '../../tools/dex'))
import dexinfo as d, reloc306 as p, dex   # noqa: E402
from dex import FMT, LEN                   # noqa: E402
assert hashlib.sha256(d.b).hexdigest() == 'a0ddfa00e0457c08a03eb05307b8f43ff68e2f84af0f351679ce68ac8a6a3515'

# ---------------------------------------------------------------- classes2: Ltbt;->w in place
d2 = dex.Dex(str(D / 'base2.dex')); b2 = bytearray(src2)
def mid2(c, n, sig):
    r = [i for i in range(len(d2.methods)) if d2.mname(i) == c + '->' + n + sig]; assert len(r) == 1, (c, n, r); return r[0]
TBT = mid2('Ltbt;', 'w', '(Lpro;Lcom/google/googlex/gcam/GyroSampleVector;Ljava/util/Map;Lpnx;)Lcom/google/googlex/gcam/FrameMetadata;')
GBL = mid2('Lmod/update_data;', 'getBlackLevel', '(Lpnu;[F)[F')
FORN = mid2('Ljava/lang/Class;', 'forName', '(Ljava/lang/String;)Ljava/lang/Class;')
NEWI = mid2('Ljava/lang/Class;', 'newInstance', '()Ljava/lang/Object;')
BIAP = mid2('Ljava/util/function/BiFunction;', 'apply', '(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;')
PROA = mid2('Lpro;', 'a', '(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;')
F_DBL = [i for i, f in enumerate(d2.fields) if f == ('Landroid/hardware/camera2/CaptureResult;',
                                                     'Landroid/hardware/camera2/CaptureResult$Key;', 'SENSOR_DYNAMIC_BLACK_LEVEL')]
assert len(F_DBL) == 1; F_DBL = F_DBL[0]
S_ACQ, S_DBL = d2.strings.index('acquire'), d2.strings.index('dynamicbl')
T_BIF, T_FA = d2.types.index('Ljava/util/function/BiFunction;'), d2.types.index('[F')
assert max(GBL, FORN, NEWI, BIAP, PROA, F_DBL, S_ACQ, S_DBL, T_BIF, T_FA) < 65536
(regs, ins_, outs, tries), W = d2.insns(TBT); W = list(W)
assert (regs, ins_, outs, tries, len(W)) == (38, 5, 7, 22, 2957)
co2 = d2.code[TBT]; ins0 = co2 + 16
# the noise hook already uses the same pattern (proves ids / string / register use)
assert W[1745:1765] == [0x0a1a, S_ACQ, 0x1071, FORN, 0x000a, 0x0a0c, 0x106e, NEWI, 0x000a, 0x0a0c, 0x0a1f, T_BIF,
                        0x0b1a, d2.strings.index('noise'), 0x3072, BIAP, 0x02ba, 0x020c, 0x021f, d2.types.index('[Landroid/util/Pair;')]
assert W[1830:1844] == [0x061a, S_DBL, 0x0262, F_DBL, 0x2072, PROA, 0x0023, 0x020c, 0x021f, T_FA, 0x2071, GBL, 0x0027, 0x020c]
assert W[1844] == 0x0422 and W[1849] == 0x0a12 and W[1859:1861] == [0x0b44, 0x0a02] and W[1867] == 0x206e and W[1870] == 0x2c28
DEAD = [0x0262, 0x00c4, 0x2072, 0x6e38, 0x0027, 0x020c, 0x021f, 0x0126, 0x0238, 0x0023, 0x0422, 0x04a3, 0x1070, 0x113d,
        0x0004, 0x0a12, 0x106e, 0x1140, 0x0004, 0x0b0b, 0xad81, 0x0b31, 0x0b0d, 0x0b3b, 0x0011, 0x0bdc, 0x020a, 0x0cdb,
        0x020a, 0x306e, 0x04b4, 0x0cb2, 0x0b0a, 0xbb82, 0x306e, 0x1141, 0x0ba4, 0x0ad8, 0x010a, 0xe928, 0x206e, 0x116a, 0x0045]
assert W[1871:1914] == DEAD and len(DEAD) == 43


def payload_skip(w, pc):
    x = w[pc]
    if x == 0x100: return 4 + w[pc + 1] * 2
    if x == 0x200: return 2 + w[pc + 1] * 4
    if x == 0x300: return 4 + (w[pc + 1] * (w[pc + 2] | w[pc + 3] << 16) + 1) // 2
    return 0


def tries_of(buf, co, n, nt):
    tp = co + 16 + n * 2 + (2 if n & 1 else 0); hl = tp + nt * 8; out = []
    for j in range(nt):
        st, cnt, ho = s.unpack_from('<IHH', buf, tp + 8 * j); q = hl + ho
        def leb(q, signed=False):
            v = 0; sh = 0
            while True:
                c = buf[q]; q += 1; v |= (c & 127) << sh; sh += 7
                if c < 128: return (v - (1 << sh) if signed and c & 64 else v), q
        k, q = leb(q, True); hs = []
        for _ in range(abs(k)):
            _, q = leb(q); a, q = leb(q); hs.append(a)
        if k <= 0: a, q = leb(q); hs.append(a)
        out.append((st, st + cnt, hs))
    return out


def reach(w, tr):
    """Instruction starts reachable from pc 0 (branches, switches, every handler of a covering try)."""
    starts, pc = {}, 0
    while pc < len(w):
        k = payload_skip(w, pc)
        if k: pc += k; continue
        starts[pc] = LEN[FMT[w[pc] & 255]]; pc += starts[pc]
    seen, todo = set(), [0]
    while todo:
        pc = todo.pop()
        if pc in seen: continue
        assert pc in starts, pc
        seen.add(pc); x = w[pc]; op = x & 255; nxt = pc + starts[pc]; succ = []
        if op == 0x28: succ = [pc + s.unpack('b', bytes([x >> 8]))[0]]
        elif op == 0x29: succ = [pc + s.unpack('<h', s.pack('<H', w[pc + 1]))[0]]
        elif op == 0x2a: succ = [pc + s.unpack('<i', s.pack('<HH', w[pc + 1], w[pc + 2]))[0]]
        elif 0x32 <= op <= 0x3d: succ = [nxt, pc + s.unpack('<h', s.pack('<H', w[pc + 1]))[0]]
        elif op in (0x2b, 0x2c):
            pl = pc + s.unpack('<i', s.pack('<HH', w[pc + 1], w[pc + 2]))[0]; cnt = w[pl + 1]
            if op == 0x2b: tg = [s.unpack('<i', s.pack('<HH', w[pl + 4 + 2 * i], w[pl + 5 + 2 * i]))[0] for i in range(cnt)]
            else: tg = [s.unpack('<i', s.pack('<HH', w[pl + 2 + 2 * cnt + 2 * i], w[pl + 3 + 2 * cnt + 2 * i]))[0] for i in range(cnt)]
            succ = [nxt] + [pc + t for t in tg]
        elif op in (0x0e, 0x0f, 0x10, 0x11, 0x27): succ = []
        else: succ = [nxt]
        for a, b_, hs in tr:
            if a <= pc < b_: succ += hs
        todo += succ
    return seen


TR = tries_of(src2, co2, len(W), tries)
R0 = reach(W, TR)
assert not any(1871 <= q < 1914 for q in R0) and 1840 in R0 and 1844 in R0 and 1914 in R0
cover = [(a, b_, hs) for a, b_, hs in TR if a <= 1840 < b_]
assert cover == [(a, b_, hs) for a, b_, hs in TR if a <= 1871 < b_] == [(a, b_, hs) for a, b_, hs in TR if a <= 1913 < b_]
assert all(1871 not in hs for _, _, hs in TR)

BLK = [0x2071, GBL, 0x0027,             # 1871 invoke-static {v7, v2}, getBlackLevel   (LMC, unchanged)
       0x0a0c,                          # 1874 move-result-object v10
       0x0238, 1895 - 1875,             # 1875 if-eqz v2 -> 1895                       (driver gave no black)
       0x0b1a, S_ACQ,                   # 1877 const-string v11, 'acquire'
       0x1071, FORN, 0x000b,            # 1879 invoke-static {v11}, Class.forName
       0x0b0c,                          # 1882 move-result-object v11
       0x106e, NEWI, 0x000b,            # 1883 invoke-virtual {v11}, Class.newInstance
       0x0b0c,                          # 1886 move-result-object v11
       0x0b1f, T_BIF,                   # 1887 check-cast v11, BiFunction
       0x3072, BIAP, 0x0a2b,            # 1889 invoke-interface {v11, v2, v10}, apply(driver black, LMC black)
       0x0a0c,                          # 1892 move-result-object v10
       0x0a1f, T_FA,                    # 1893 check-cast v10, [F
       0xa207,                          # 1895 move-object v2, v10
       0x0029, (1844 - 1896) & 0xffff]  # 1896 goto/16 -> 1844
assert len(BLK) == 27
NEWW = list(W); NEWW[1840:1844] = [0x0029, 1871 - 1840, 0x0000, 0x0000]; NEWW[1871:1914] = BLK + [0x0000] * 16
assert len(NEWW) == len(W)
R1 = reach(NEWW, TR)
assert R1 - R0 == {1871, 1874, 1875, 1877, 1879, 1882, 1883, 1886, 1887, 1889, 1892, 1893, 1895, 1896}, sorted(R1 - R0)
assert R0 - R1 == {1843}                                     # old move-result-object (now a nop) ; 1842 was mid-instruction
for k, x in enumerate(NEWW): s.pack_into('<H', b2, ins0 + 2 * k, x)
b2[12:32] = hashlib.sha1(b2[32:]).digest(); s.pack_into('<I', b2, 8, zlib.adler32(b2[12:]) & 0xffffffff)
c2 = bytes(b2); (D / 'classes2.dex').write_bytes(c2)
diff = [k for k in range(len(src2)) if src2[k] != c2[k] and not 8 <= k < 32]
assert diff and all(ins0 + 2 * 1840 <= k < ins0 + 2 * 1844 or ins0 + 2 * 1871 <= k < ins0 + 2 * 1914 for k in diff), diff[:5]
print('PASS classes2: Ltbt;->w 1840-1843 + 1871-1913 only, same size;', len(diff), 'bytes changed; new block reached only from 1840')

# ---------------------------------------------------------------- classes5: acquire.apply prologue
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def T(t): r = d.types.index(t); assert d.types.count(t) == 1; return r
def code_of(mi): co = d.codes[mi]; return list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))
def ops(mi): return dict(d.ins(code_of(mi)))
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
OLDMSG = {d.strings[x[1]] for mi in d.codes for j, x in d.ins(code_of(mi))
          if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
assert len(OLDMSG) == 1 and 'X96_374' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_375 DCG black level from the camera driver per frame (off: x96_dcgblack375_off.txt); NO WARMUP')
assert NEWMSG != OLDMSG

OFF, KEY = 'x96_dcgblack375_off.txt', 'X96BL375'
L1, L2, L3 = 'X96_375 DCG black from the camera driver ', ' cam ', ' (XML / LMC: '
NEW = [NEWMSG, OFF, KEY, L1, L2, L3]
for k in NEW: assert k not in d.strings, k
assert ')' in d.strings and 'X96ID' in d.strings
p.strings = sorted(set(d.strings + NEW)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}

APPLY = M('Lacquire;', 'apply', '(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;')
ON, FLAG, LG = M('Lacquire;', 'on', '()Z'), M('Lacquire;', 'flag154'), M('Lacquire;', 'lg')
GETP = M('Ljava/lang/System;', 'getProperties'); CTM = M('Ljava/lang/System;', 'currentTimeMillis')
MGET = M('Ljava/util/Map;', 'get'); MPUT = M('Ljava/util/Map;', 'put')
LVAL, LOF = M('Ljava/lang/Long;', 'longValue'), M('Ljava/lang/Long;', 'valueOf', '(J)Ljava/lang/Long;')
SBI = M('Ljava/lang/StringBuilder;', '<init>', '()V'); SBS = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/String;)Ljava/lang/StringBuilder;')
SBO = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/Object;)Ljava/lang/StringBuilder;')
SBT = M('Ljava/lang/StringBuilder;', 'toString', '()Ljava/lang/String;'); ATS = M('Ljava/util/Arrays;', 'toString', '([F)Ljava/lang/String;')
TFA, TLONG, TSB = T('[F'), T('Ljava/lang/Long;'), T('Ljava/lang/StringBuilder;')
assert d.methods[ON][2] == '()Z' and d.methods[FLAG][2] == '(Ljava/lang/String;)Z' and d.methods[LG][2] == '(Ljava/lang/String;)V'
assert d.methods[GETP][2] == '()Ljava/util/Properties;' and d.methods[CTM][2] == '()J' and d.methods[LVAL][2] == '()J'
assert d.methods[MGET][2] == '(Ljava/lang/Object;)Ljava/lang/Object;' and d.methods[MPUT][2] == '(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;'
co5 = d.codes[APPLY]; r5, ni5, no5, nt5 = s.unpack_from('<4H', d.b, co5)
assert (r5, ni5, no5, nt5) == (15, 3, 6, 1)                  # v12 this, v13 key, v14 value; v0-v11 free at entry
o = ops(APPLY); assert o[0] == [0x001a, d.strings.index('installed_config')]
for j, x in d.ins(code_of(APPLY)):                              # nothing branches to pc 0 (the prologue goes before it)
    op = x[0] & 255
    if op == 0x28: assert j + s.unpack('b', bytes([x[0] >> 8]))[0] != 0
    elif op == 0x29 or 0x32 <= op <= 0x3d: assert j + s.unpack('<h', s.pack('<H', x[1]))[0] != 0
assert tries_of(d.b, co5, d.u4(co5 + 12), nt5)[0][0] == 560   # try starts at 560: the prologue is outside it -> must not throw

t = p.A()
t.iof(0, 13, TFA); t.ifz(0, 'orig')                           # key not a float[] -> old dispatch (all old keys are Strings)
t.inv(0x71, ON); t.mr(0); t.ifz(0, 'lmc', 0x39)                # 50 MP mode -> LMC's
t.cast(13, TFA); t.e(0x21 | 0 << 8 | 13 << 12)                 # check-cast v13 [F ; array-length v0, v13
t.c(1, 4); t.if2(0x34, 0, 1, 'lmc')                            # fewer than 4 values -> LMC's
t.c(2, 0); t.label('loop')
t.e(0x44 | 3 << 8, 13 | 2 << 8)                                # aget v3, v13, v2
t.e(0x15 | 4 << 8, 0x4400); t.e(0x2d | 5 << 8, 3 | 4 << 8); t.ifz(5, 'lmc', 0x3a)   # v3 < 512.0 or NaN -> LMC's
t.e(0x15 | 4 << 8, 0x4580); t.e(0x2e | 5 << 8, 3 | 4 << 8); t.ifz(5, 'lmc', 0x3b)   # v3 >= 4096.0 or NaN -> LMC's
t.e(0xd8 | 2 << 8, 2 | 1 << 8); t.if2(0x34, 2, 1, 'loop')     # i++ ; i < 4
t.cs(0, OFF); t.inv(0x71, FLAG, 0); t.mr(0); t.ifz(0, 'lmc', 0x39)
t.inv(0x71, GETP); t.mr(6, 2); t.cs(7, KEY); t.inv(0x72, MGET, 6, 7); t.mr(8, 2)
t.inv(0x71, CTM); t.mr(0, 1)                                   # v0:v1 = now
t.ifz(8, 'log'); t.iof(9, 8, TLONG); t.ifz(9, 'log'); t.cast(8, TLONG)
t.inv(0x6e, LVAL, 8); t.mr(2, 1); t.e(0x9c | 2 << 8, 0 | 2 << 8)   # v2:v3 = now - last
t.e(0x16 | 4 << 8, 2000); t.e(0x31 | 9 << 8, 2 | 4 << 8); t.ifz(9, 'drv', 0x3a)    # < 2 s since the last line -> no log
t.label('log')
t.inv(0x71, LOF, 0, 1); t.mr(8, 2); t.inv(0x72, MPUT, 6, 7, 8)
t.e(0x22 | 10 << 8, TSB); t.inv(0x70, SBI, 10)
t.cs(11, L1); t.inv(0x6e, SBS, 10, 11)
t.inv(0x71, ATS, 13); t.mr(11, 2); t.inv(0x6e, SBS, 10, 11)
t.cs(11, L2); t.inv(0x6e, SBS, 10, 11)
t.cs(7, 'X96ID'); t.inv(0x72, MGET, 6, 7); t.mr(11, 2); t.inv(0x6e, SBO, 10, 11)
t.cs(11, L3); t.inv(0x6e, SBS, 10, 11)
t.e(0x07 | 11 << 8 | 14 << 12); t.iof(9, 11, TFA); t.ifz(9, 'app')     # v11 = value; float[] -> Arrays.toString
t.cast(11, TFA); t.inv(0x71, ATS, 11); t.mr(11, 2)
t.label('app'); t.inv(0x6e, SBO, 10, 11)
t.cs(11, ')'); t.inv(0x6e, SBS, 10, 11)
t.inv(0x6e, SBT, 10); t.mr(11, 2); t.inv(0x71, LG, 11)
t.label('drv'); t.e(0x11 | 13 << 8)                            # return-object v13 (driver black)
t.label('lmc'); t.e(0x11 | 14 << 8)                            # return-object v14 (LMC black, unchanged)
t.label('orig')
p.IN[APPLY] = {0: t}
CHANGED = {APPLY}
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
    mapped = []
    for j, x in d.ins(code_of(i)):
        x = list(x)
        if x[0] & 255 == 0x1a: x[1] = p.remap[x[1]]
        elif x[0] & 255 == 0x1b: st = p.remap[x[1] | x[2] << 16]; x[1] = st & 65535; x[2] = st >> 16
        mapped += x
    if i in CHANGED:
        # old code after the prologue: identical (relative branches unchanged, the whole method moved by the prologue)
        assert len(ww) == len(mapped) + len(t.w) and ww[len(t.w):] == mapped, 'apply tail differs'
        continue
    assert ww == mapped, hex(i)
print('PASS classes5: only acquire.apply changed (+ marker): prologue of', len(t.w), 'units, old code unchanged after it')

# ---------------------------------------------------------------- APK
exec('def header(z,i):' + (D / 'build_x96_284.py').read_text().split('def header(z,i):', 1)[1].split('with zipfile.ZipFile(BASE) as a:', 1)[0])
NEWDEX = {'classes2.dex': c2, 'classes5.dex': helper}
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT, 'w', allowZip64=False, compresslevel=6) as dst:
    for entry in src.infolist():
        i = copy.copy(entry); i._compresslevel = 6
        if i.filename in NEWDEX: header(dst, i); dst.writestr(i, NEWDEX[i.filename])
        else: copyraw(dst, src, i, entry)
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT) as dst, OUT.open('rb') as f:
    assert dst.testzip() is None and src.namelist() == dst.namelist()
    for i in dst.infolist():
        assert dst.read(i.filename) == NEWDEX.get(i.filename, None) or (i.filename not in NEWDEX and dst.read(i.filename) == src.read(i.filename)), i.filename
        if i.compress_type == 0:
            f.seek(i.header_offset + 26); nn, e = s.unpack('<HH', f.read(4))
            assert (i.header_offset + 30 + nn + e) % (16384 if i.filename.startswith('lib/') else 4) == 0, i.filename
    print('APK CRC, byte equality, alignment PASS', len(dst.infolist()))
print('classes2 SHA256', hashlib.sha256(c2).hexdigest())
print('classes5 SHA256', hashlib.sha256(helper).hexdigest())
print('APK SHA256', hashlib.file_digest(OUT.open('rb'), 'sha256').hexdigest())
