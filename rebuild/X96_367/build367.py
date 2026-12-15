#!/usr/bin/env python3
"""X96_367. Exact parent: X96_366. Only classes5 changes. Both changes on by default, each with an off file.

Owner 2026-12-15 01:06 ("Build with 1 and 2"), after the tele vs main night pair of 00:52 (tele noise 6.4 % of level vs
main 1.3 % on the same wall; tele frames 100 ms ISO 1705 = -2.6 EV vs its viewfinder, main 200 ms ISO 1600 = +0.2 EV):

1. Tele HDR+e in low light: shutter kept, ISO max 800 (analog max; above it is digital gain: no more light, less
   highlight headroom). cap158 (X96_158, tele only, called from bracket149's fallbacks) replaced our request with
   GCam's FIRST plan frame whenever ours had more ET x ISO; at night that is GCam's short bracket (00:52: 100 ms ISO 1706
   instead of our 200 ms). New, inserted before the fallback: if GCam's plan frame ISO > 800 (low light) and our ET >=
   the plan frame's ET: keep our ET (X96ZET, <= 200 ms by the 209 policy), ISO = min(X96ZISO, 800), build, update
   X96ZISO / X96RISO, drop X96SHORT149 / X96BRACKET157 as cap158 does, log X96_367. Otherwise cap158 unchanged
   (daylight: GCam's plan frame still protects highlights). Inside cap158's try: an exception keeps the baseline.
   Off: Download/x96_teleiso367_off.txt.
2. Tele GR1 HDR+e noise model x0.75 like main / UW (was x0.5 = X96_131). The noise hook sets its GR1 flag (v12) for
   ID 3 (main, 346) and ID 4 (UW); now also ID 5 in GR1 (quick_save 3). In ZSL v12 only changes a log line (both 1.0).
   Off: Download/x96_telenoise367_off.txt.

Usage: python3 build367.py XENIUS_X96_366_UNSIGNED.apk XENIUS_X96_367_UNSIGNED.apk
"""

import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'aa3719fbbc657deb81b1b6357011d441184b04694b1a66cf40e3a794325f64ca', 'parent is not exact X96_366'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

assert hashlib.sha256(d.b).hexdigest() == 'c877dfb0317d33b2286f2daaaa0404ce86fb14c9207b62722ee46c4e685f7041'
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def T(t): return d.types.index(t)
def code_of(mi): co = d.codes[mi]; return list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))
def ops(mi): return dict(d.ins(code_of(mi)))
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
def F(c, n): r = [i for i, (fc, ft, fn) in enumerate(oldfields) if d.types[fc] == c and fn == n]; assert len(r) == 1, (c, n); return r[0]
S = d.strings.index
OLDMSG = {d.strings[x[1]] for mi in d.codes for j, x in d.ins(code_of(mi))
          if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
assert len(OLDMSG) == 1 and 'X96_366' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_367 tele HDR+e low light: shutter kept, ISO max 800 (off: '
                        'x96_teleiso367_off.txt), tele GR1 HDR+e noise model x0.75 like main (off: '
                        'x96_telenoise367_off.txt); NO WARMUP')

OFF_ISO, OFF_NZ = 'x96_teleiso367_off.txt', 'x96_telenoise367_off.txt'
L1 = 'X96_367 tele HDR+e low light: shutter kept ET='
L2 = ' ISO='
L3 = " (ISO max 800 instead of GCam's plan frame)"
NEW = [NEWMSG, OFF_ISO, OFF_NZ, L1, L3]
for k in NEW: assert k not in d.strings, k
for k in [L2, 'X96ZET', 'X96ZISO', 'X96RISO', 'X96SHORT149', 'X96BRACKET157', 'X96ID', '5', 'quick_save']:
    assert k in d.strings, k
p.strings = sorted(set(d.strings + NEW)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
A = p.A

CAP, APPLY, RUN = M('Lacquire;', 'cap158'), M('Lacquire;', 'apply'), M('Lacquire;', 'run')
FLAG, LG, HE = M('Lacquire;', 'flag154'), M('Lacquire;', 'lg'), M('Lacquire;', 'he')
MGET, MPUT, MREM = M('Ljava/util/Map;', 'get'), M('Ljava/util/Map;', 'put'), M('Ljava/util/Map;', 'remove')
IVO, NRI = M('Ljava/lang/Integer;', 'valueOf', '(I)Ljava/lang/Integer;'), M('Ljava/lang/Integer;', 'intValue')
LONGV = M('Ljava/lang/Long;', 'longValue')
BSET = M('Landroid/hardware/camera2/CaptureRequest$Builder;', 'set')
BBUILD = M('Landroid/hardware/camera2/CaptureRequest$Builder;', 'build')
SBI = M('Ljava/lang/StringBuilder;', '<init>', '()V')
SBS = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/String;)Ljava/lang/StringBuilder;')
SBO = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/Object;)Ljava/lang/StringBuilder;')
SBT = M('Ljava/lang/StringBuilder;', 'toString')
EQ = M('Ljava/lang/Object;', 'equals')
MENU = M('Lmod/Fix/Pref;', 'MenuValue')
FET = F('Landroid/hardware/camera2/CaptureRequest;', 'SENSOR_EXPOSURE_TIME')
FISO = F('Landroid/hardware/camera2/CaptureRequest;', 'SENSOR_SENSITIVITY')
TINT, TLNG, TSB = T('Ljava/lang/Integer;'), T('Ljava/lang/Long;'), T('Ljava/lang/StringBuilder;')

# ---- original instructions at the insertion points
oc, oa = ops(CAP), ops(APPLY)
assert oc[0][1] == M('Lacquire;', 'teleExp158') and oc[6][1] == M('Ljava/lang/System;', 'getProperties') and oc[9] == [0x000c]
assert oc[10] == [0x011a, S('X96PET')] and oc[15] == [0x060c] and oc[16] == [0x011a, S('X96PISO')] and oc[21] == [0x070c]
assert oc[48] == [0x0131, 0x0204] and oc[50][0] == 0x013d                          # our ET x ISO > plan frame's
assert oc[52] == [0x0162, FET] and oc[57] == [0x0162, FISO]                         # cap158's fallback starts here
assert oa[2968][1] == M('Ljava/lang/System;', 'getProperties') and oa[2971] == [0x050c]   # noise hook: v5 = properties
assert oa[2986] == [0x0c12] and oa[3044] == [0x1c12]                                # v12 = 0 ... main GR1: v12 = 1
assert oa[3045] == [0x0071, HE, 0] and oa[3048] == [0x070a] and oa[3051][0] == 0x0c39    # HDR+e: if-nez v12 -> x0.75

# ===================================================================================================== 1. cap158
# pc 52 (inside try 0..119): v0 = properties, v6 / v7 = GCam plan frame ET / ISO objects, v10 = builder, v11 = baseline.
c = A()
c.cs(1, OFF_ISO); c.inv(0x71, FLAG, 1); c.mr(1); c.ifz(1, 'orig', 0x39)
c.iof(1, 7, TINT); c.ifz(1, 'orig')
c.e(0x07 | 8 << 8 | 7 << 12); c.cast(8, TINT); c.inv(0x6e, NRI, 8); c.mr(8)          # v8 = plan ISO
c.c(9, 800); c.if2(0x37, 8, 9, 'orig')                                              # plan ISO <= 800: daylight, old cap
c.iof(1, 6, TLNG); c.ifz(1, 'orig')
c.cs(1, 'X96ZET'); c.inv(0x72, MGET, 0, 1); c.mr(8, 2); c.iof(1, 8, TLNG); c.ifz(1, 'orig')
c.cast(8, TLNG); c.inv(0x6e, LONGV, 8); c.mr(2, 1)                                  # v2 = our ET
c.e(0x07 | 9 << 8 | 6 << 12); c.cast(9, TLNG); c.inv(0x6e, LONGV, 9); c.mr(4, 1)    # v4 = plan ET
c.e(0x31 | 1 << 8, 2 | 4 << 8); c.ifz(1, 'orig', 0x3a)                               # our ET shorter: old cap
c.cs(1, 'X96ZISO'); c.inv(0x72, MGET, 0, 1); c.mr(9, 2); c.iof(1, 9, TINT); c.ifz(1, 'orig')
c.cast(9, TINT); c.inv(0x6e, NRI, 9); c.mr(1)                                       # v1 = our ISO
c.c(9, 800); c.if2(0x37, 1, 9, 'keep'); c.e(0x01 | 1 << 8 | 9 << 12)                # ISO = min(ours, 800)
c.label('keep'); c.inv(0x71, IVO, 1); c.mr(9, 2)                                     # v9 = new ISO object
c.e(0x62 | 1 << 8, FET); c.inv(0x6e, BSET, 10, 1, 8)                                 # ET = ours (v8)
c.e(0x62 | 1 << 8, FISO); c.inv(0x6e, BSET, 10, 1, 9)
c.inv(0x6e, BBUILD, 10); c.mr(6, 2)
c.cs(1, 'X96ZISO'); c.inv(0x72, MPUT, 0, 1, 9)
c.cs(1, 'X96RISO'); c.inv(0x72, MPUT, 0, 1, 9)
c.cs(1, 'X96SHORT149'); c.inv(0x72, MREM, 0, 1)
c.cs(1, 'X96BRACKET157'); c.inv(0x72, MREM, 0, 1)
c.e(0x22 | 2 << 8, TSB); c.inv(0x70, SBI, 2)
c.cs(1, L1); c.inv(0x6e, SBS, 2, 1); c.inv(0x6e, SBO, 2, 8)
c.cs(1, L2); c.inv(0x6e, SBS, 2, 1); c.inv(0x6e, SBO, 2, 9)
c.cs(1, L3); c.inv(0x6e, SBS, 2, 1)
c.inv(0x6e, SBT, 2); c.mr(1, 2); c.inv(0x71, LG, 1)
c.e(0x11 | 6 << 8)                                                                   # return-object v6
c.label('orig')
p.IN[CAP] = {52: c}

# ===================================================================================================== 2. noise hook
# pc 3045 (before he()): v5 = properties, v12 = GR1 flag (main / UW). Tele (ID 5) in GR1 gets it too.
n = A()
n.ifz(12, 'orig', 0x39)
n.cs(6, OFF_NZ); n.inv(0x71, FLAG, 6); n.mr(7); n.ifz(7, 'orig', 0x39)
n.cs(6, 'X96ID'); n.inv(0x72, MGET, 5, 6); n.mr(7, 2); n.cs(6, '5'); n.inv(0x6e, EQ, 6, 7); n.mr(7); n.ifz(7, 'orig')
n.cs(6, 'quick_save'); n.inv(0x71, MENU, 6); n.mr(7); n.c(6, 3); n.if2(0x33, 7, 6, 'orig')
n.c(12, 1)
n.label('orig')
p.IN[APPLY] = {3045: n}

users = {mi for mi in d.codes for j, x in d.ins(code_of(mi)) if x[0] & 255 == 0x1a and x[1] == S(OLDMSG)}
assert users == {RUN}
CHANGED = {CAP, APPLY, RUN}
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
print('PASS classes5: only cap158, apply (+ startup marker in run) changed; branches on instructions')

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
