#!/usr/bin/env python3
"""X96_369. Exact parent: X96_368. Only classes5 changes. Both changes on by default, each with an off file.

Owner 2026-12-15 12:02: "Build them, and put -0.3ev on tele also" (the two Bento fixes of docs/DCG_AUDIT_2026-12-15.md,
and -0.3 EV for the tele indoors, after the two "too bright" tele shots of 10:31).

1. Bento only where it works (off: Download/x96_bento369_off.txt).
   The tester's overblown night shot: GCam's Bento (ultrashort frame + F16 finish) on a Sabre merge. Bento is only known
   to work with merge 3 (50 MP GR3, X96_193); with Sabre it blew out (tester DCG 12 MP, our X96_217 rev 2 GR1, X96_202
   ER / SR). Two fixes in bento192 (ZSL ShotParams, after GCam's and LMC's own Bento / merge settings):
   a. bento192 forced Bento in 12 MP too when the stream was GR3 (no on() check), but merge 3 is forced only in 50 MP.
      Now: forcing only in 50 MP.
   b. ZSL with a merge other than 3 -> bento_enabled = false, bento_force_apply = false (no ultrashort, no F16
      override). Merge: 50 MP GR1 = 1 (merge217); 50 MP GR3 = 3 (forced, Bento kept); else the lens' LMC
      pref_merge_key: 0 Wiener / 1 Sabre / 2 Spatial Bayer -> off; -1 Default / 3 Spatial RGB / 4 Auto -> GCam's
      own Bento kept. x96_gr1_bento217_on.txt (Bento forced on GR1) still wins. HDR+e unchanged.
      Inserted at bento192 pc 14 (inside its try: an exception keeps GCam's setting, as before).
2. Tele ZSL indoors -0.3 EV (off: the existing Download/x96_teleev231_off.txt switches the whole tele offset off).
   evt231 (233 curve): daylight <= 2e9 ns*ISO -0.1 (kept), ramp to 1e10 now -0.1 -> -0.3 (was -> 0), 1e10 ... 2.5e11
   -0.3 (indoor was 0, the 4e10 ... 6e10 ramp 0 -> -0.3 is gone), then -0.3 -> 0 at 7e11 and 0 in the dark (kept).
   The 10:31 tele shots metered 4.1e10 / 4.5e10 and got -0.02 / -0.09; now -0.3. Ramps: 0.29 and 0.67 EV per decade
   (loop gain 0.06 / 0.15 with the viewfinder's 0.22 decade per EV), no flip-flop.

Usage: python3 build369.py XENIUS_X96_368_UNSIGNED.apk XENIUS_X96_369_UNSIGNED.apk
"""

import struct as s, hashlib, zlib, zipfile, copy, sys, math
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '0020a20b00d94f013c64b35abc61b6e5fed0fc6408e1c32f971fbcf9ea2bcc85', 'parent is not exact X96_368'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

assert hashlib.sha256(d.b).hexdigest() == '7a06250e0696c0d1034a72415d0b4baa4c4c65ba0a07f664da762f4822499b07'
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
assert len(OLDMSG) == 1 and 'X96_368' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_369 Bento only with merge 3: off in ZSL with Wiener / Sabre / Spatial '
                        'Bayer, forced only in 50 MP (off: x96_bento369_off.txt), tele ZSL indoors -0.3 EV (off: '
                        'x96_teleev231_off.txt); NO WARMUP')

OFF_B = 'x96_bento369_off.txt'
L1 = 'X96_369 Bento off for this ZSL shot: merge '
L2 = " (Bento's ultrashort frame only works with merge 3; off: x96_bento369_off.txt)"
NEW = [NEWMSG, OFF_B, L1, L2]
for k in NEW: assert k not in d.strings, k
for k in ['quick_save', 'pref_merge_key', 'x96_gr1_bento217_on.txt', 'x96_bento_force_off193.txt']:
    assert k in d.strings, k
p.strings = sorted(set(d.strings + NEW)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
A = p.A
S = d.strings.index

BENTO, EVT, RUN = M('Lacquire;', 'bento192'), M('Lacquire;', 'evt231'), M('Lacquire;', 'run')
FLAG, LG, ON, HE = M('Lacquire;', 'flag154'), M('Lacquire;', 'lg'), M('Lacquire;', 'on'), M('Lacquire;', 'he')
MENU = M('Lmod/Fix/Pref;', 'MenuValue')
LENSKEY = M('Lmod/lens/LensValue;', 'SetLensKeyValue')
BEN = M('Lcom/google/googlex/gcam/GcamModuleJNI;', 'ShotParams_bento_enabled_set')
BFA = M('Lcom/google/googlex/gcam/GcamModuleJNI;', 'ShotParams_bento_force_apply_set')
IVO = M('Ljava/lang/Integer;', 'valueOf', '(I)Ljava/lang/Integer;')
SBI = M('Ljava/lang/StringBuilder;', '<init>', '()V')
SBS = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/String;)Ljava/lang/StringBuilder;')
SBO = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/Object;)Ljava/lang/StringBuilder;')
SBT = M('Ljava/lang/StringBuilder;', 'toString')
TSP, TSB = T('Lcom/google/googlex/gcam/ShotParams;'), T('Ljava/lang/StringBuilder;')
FSPA = F('Lcom/google/googlex/gcam/ShotParams;', 'a')

def cw(r, v):                                   # const-wide vAA, double v (51l)
    q = s.unpack('<4H', s.pack('<d', v)); return [0x18 | r << 8, *q]
def cf(r, v):                                   # const vAA, float v (31i)
    q = s.unpack('<2H', s.pack('<f', v)); return [0x14 | r << 8, *q]

# ---- original instructions at the insertion points
ob, oe = ops(BENTO), ops(EVT)
assert ob[0] == [0x001a, S('x96_bento_force_off193.txt')] and ob[6] == [0x0039, 48]     # off193 -> 54 (return)
assert ob[8] == [0x0071, HE, 0] and ob[11] == [0x000a] and ob[12] == [0x0039, 42]       # HDR+e -> 54
assert ob[14] == [0x001a, S('quick_save')] and ob[16] == [0x1071, MENU, 0]
assert ob[38] == [0x071f, TSP] and ob[40] == [0x7253, FSPA] and ob[43] == [0x4071, BEN, 0x4732]
assert ob[46] == [0x4071, BFA, 0x4732] and ob[54] == [0x000e]
assert oe[0] == [0x0086 | 6 << 12] and oe[5] == cw(2, math.log10(2e9)) and oe[14] == cf(4, -0.1)
assert oe[18] == cw(2, 10.0) and oe[27] == cw(2, 0.14306765580733932) and oe[34] == cw(4, -1.4306765580733933)
assert oe[43] == cw(2, math.log10(4e10)) and oe[52] == [0x0412] and oe[53] == [0x040f]
assert oe[54] == cw(2, math.log10(6e10)) and oe[63] == cw(2, -1.7036620761802708) and oe[70] == cw(4, 18.06232753661358)
assert oe[79] == cw(2, math.log10(2.5e11)) and oe[88] == cf(4, -0.3) and oe[92] == cw(2, math.log10(7e11))

# ===================================================================================================== 1. Bento
# bento192 pc 14: ZSL (he() false, off193 absent), inside the try. v0-v6 free, v7 = ShotParams.
b = A()
b.cs(0, OFF_B); b.inv(0x71, FLAG, 0); b.mr(0); b.ifz(0, 'orig', 0x39)            # off: 368 behaviour
b.cs(0, 'quick_save'); b.inv(0x71, MENU, 0); b.mr(1)                               # v1 = stream (2 GR3, 3 GR1)
b.inv(0x71, ON); b.mr(0); b.ifz(0, 'lens')                                         # 12 MP: never forced (a)
b.c(2, 2); b.if2(0x32, 1, 2, 'orig')                                               # 50 MP GR3: merge 3, forced
b.c(2, 3); b.if2(0x33, 1, 2, 'lens')                                               # 50 MP ER / SR: lens merge
b.cs(0, 'x96_gr1_bento217_on.txt'); b.inv(0x71, FLAG, 0); b.mr(0); b.ifz(0, 'orig', 0x39)   # GR1 opt-in: forced
b.c(1, 1); b.go('off')                                                             # GR1 = Sabre (merge217)
b.label('lens')
b.cs(0, 'pref_merge_key'); b.inv(0x71, LENSKEY, 0); b.mr(0, 2); b.inv(0x71, MENU, 0); b.mr(1)
b.ifz(1, 54, 0x3a)                                                                 # -1 Default: GCam's Bento
b.c(2, 3); b.if2(0x35, 1, 2, 54)                                                   # 3 / 4: GCam's Bento
b.label('off')                                                                     # merge 0 / 1 / 2: Bento off (b)
b.cast(7, TSP); b.e(0x53 | 2 << 8 | 7 << 12, FSPA); b.c(4, 0)                     # iget-wide v2, v7, ShotParams.a
b.inv(0x71, BEN, 2, 3, 7, 4); b.inv(0x71, BFA, 2, 3, 7, 4)
b.e(0x22 | 5 << 8, TSB); b.inv(0x70, SBI, 5)
b.cs(0, L1); b.inv(0x6e, SBS, 5, 0); b.inv(0x71, IVO, 1); b.mr(6, 2); b.inv(0x6e, SBO, 5, 6)
b.cs(0, L2); b.inv(0x6e, SBS, 5, 0); b.inv(0x6e, SBT, 5); b.mr(0, 2); b.inv(0x71, LG, 0)
b.go(54)
b.label('orig')
p.IN[BENTO] = {14: b}

# ===================================================================================================== 2. tele -0.3
K = (-0.3 - -0.1) / (10.0 - math.log10(2e9)); C0 = -0.1 - K * math.log10(2e9)     # -0.2861 / decade, 2.5614
p.REPL[EVT] = {27: cw(2, K), 34: cw(4, C0),                                         # 2e9 ... 1e10: -0.1 -> -0.3
               52: cf(4, -0.3),                                                     # 1e10 ... 4e10: -0.3 (was 0)
               63: cw(2, 0.0), 70: cw(4, -0.3)}                                     # 4e10 ... 6e10: -0.3 (was ramp)

users = {mi for mi in d.codes for j, x in d.ins(code_of(mi)) if x[0] & 255 == 0x1a and x[1] == S(OLDMSG)}
assert users == {RUN}
CHANGED = {BENTO, EVT, RUN}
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
print('PASS classes5: only bento192, evt231 (+ startup marker in run) changed; branches on instructions')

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
