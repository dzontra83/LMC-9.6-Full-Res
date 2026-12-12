#!/usr/bin/env python3
"""X96_332: opt-in lamp highlight AE for 12 MP (DCG) on top of exact X96_331. Switch: Download/x96_hlev332_on.txt.
In 12 MP ZSL the shot uses the viewfinder frames at the camera driver's own exposure (no X96_186 plan; X96_230/231/278/291
are 50 MP-only AeShotParams paths). So 332 lowers the driver's exposure itself while lamps clip in the RAW:
1. acquire.hp278, every 4th RAW_SENSOR 12 MP frame (frames 2, 6, 10 ...; 331 samples 0, 4, 8 ...): same 1/64 sampling as
   331, counts samples at or above the clip threshold (main / UW 8600, tele / TC 16300; 331 measured 8696 / 8666 / 16382)
   -> clipped share x1e5. State X96EV332 (AE compensation, x0.1 EV) for camera X96EVID332: share > 200 (0.2 %) -> -2
   (-0.2 EV) down to -10 (-1 EV); share < 20 -> +2 back to 0; in between hold. Camera change resets. Log on change:
   `X96_332 HL_EV id=<cam> clipped x1e5=<share> -> AE comp <n> (x0.1 EV)`.
2. acquire.apply 12 MP request branch (where camera 9 gets extLensInfo): GCam requests of that camera get
   android.control.aeExposureCompensation = state (only when non-zero). GCam's frame metadata carries the real (lower) ET /
   ISO, so it is expected to normalise brightness by TET as with X96_202/203 (ER/SR x0.6, device: nice): lamps keep detail,
   the room stays about as bright, shadows a bit noisier. If GCam does not normalise, the picture gets darker: that is the test.
Exceptions: hp278 catch-all (return), apply catch-all (logs EX, request unchanged).

Usage: python3 build332.py XENIUS_X96_331_UNSIGNED.apk XENIUS_X96_332_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '14f112b8e936560e414ed6f65859a9a917e588c7b26d2ac0d198c058be048d76', 'parent is not exact X96_331'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402  (dexinfo reads base.dex)

assert hashlib.sha256(d.b).hexdigest() == 'c969abecf9d8550b99c2554711c7e781193eeb356f23c159b5962bb406a51cb6'
A = p.A
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def T(t): return d.types.index(t)
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
def F(c, n): r = [i for i, (fc, ft, fn) in enumerate(oldfields) if d.types[fc] == c and fn == n]; assert len(r) == 1, (c, n); return r[0]
APPLY = M('Lacquire;', 'apply', '(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;')
HP = M('Lacquire;', 'hp278')
LG, FLAG, ON = M('Lacquire;', 'lg'), M('Lacquire;', 'flag154'), M('Lacquire;', 'on')
MGET, MPUT = M('Ljava/util/Map;', 'get'), M('Ljava/util/Map;', 'put')
GETP, LGET = M('Ljava/lang/System;', 'getProperties'), M('Ljava/util/List;', 'get')
IVO, IVAL = M('Ljava/lang/Integer;', 'valueOf', '(I)Ljava/lang/Integer;'), M('Ljava/lang/Integer;', 'intValue')
FORN, GETM, MINV = M('Ljava/lang/Class;', 'forName'), M('Ljava/lang/Class;', 'getMethod'), M('Ljava/lang/reflect/Method;', 'invoke')
CAP, DUP = M('Ljava/nio/Buffer;', 'capacity'), M('Ljava/nio/ByteBuffer;', 'duplicate')
WA, WB, WC, WG = M('Lprw;', 'a'), M('Lprw;', 'b'), M('Lprw;', 'c'), M('Lprw;', 'g')
VBUF, VRS = M('Lprv;', 'getBuffer'), M('Lprv;', 'getRowStride')
PROA = M('Lpro;', 'a')
ATSF = M('Ljava/util/Arrays;', 'toString', '([F)Ljava/lang/String;')
SBI = M('Ljava/lang/StringBuilder;', '<init>', '()V')
SBS = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/String;)Ljava/lang/StringBuilder;')
SBO = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/Object;)Ljava/lang/StringBuilder;')
SBII = M('Ljava/lang/StringBuilder;', 'append', '(I)Ljava/lang/StringBuilder;')
SBT = M('Ljava/lang/StringBuilder;', 'toString')
TPRW, TPRV, TINT, TSB = T('Lprw;'), T('Lprv;'), T('Ljava/lang/Integer;'), T('Ljava/lang/StringBuilder;')
TBB, TIA, TCLSA, TOBJA, TFA = T('Ljava/nio/ByteBuffer;'), T('[I'), T('[Ljava/lang/Class;'), T('[Ljava/lang/Object;'), T('[F')
ITYPE = F('Ljava/lang/Integer;', 'TYPE')
FDBL = F('Landroid/hardware/camera2/CaptureResult;', 'SENSOR_DYNAMIC_BLACK_LEVEL')
FDWL = F('Landroid/hardware/camera2/CaptureResult;', 'SENSOR_DYNAMIC_WHITE_LEVEL')
FBST = F('Landroid/hardware/camera2/CaptureResult;', 'CONTROL_POST_RAW_SENSITIVITY_BOOST')
OLD329 = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; X96_315 menu; X96_317 menu fix; X96_323 stock Photo session keys (no scenery.subfunction, uiSwitch_state 0); X96_324 stall watchdog 5 s; X96_326 window-close logging; X96_329 gentle first HDR+e per session; NO WARMUP'
OLDMSG = OLD329.replace('; NO WARMUP', '; X96_331 RAW level logging opt-in (x96_levels331_on.txt); NO WARMUP')
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_332 lamp highlight AE opt-in (x96_hlev332_on.txt); NO WARMUP')
SW = 'x96_hlev332_on.txt'
NEWS = [NEWMSG, SW, 'X96CN332', 'X96EV332', 'X96EVID332', 'X96ID', '5', '9', 'asIntBuffer', 'java.nio.IntBuffer', 'get', 'position',
        'android.control.aeExposureCompensation', 'X96_332 HL_EV id=', ' clipped x1e5=', ' -> AE comp ', ' (x0.1 EV)']
p.strings = sorted(set(d.strings + NEWS)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
def ops_of(mi): return dict(d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[mi] + 12), d.b, d.codes[mi] + 16))))

def u23(a, op, A_, B_, C_): a.e(op | A_ << 8, B_ | C_ << 8)          # 23x
def lit8(a, op, A_, B_, c): a.e(op | A_ << 8, B_ | (c & 255) << 8)    # 22b
def two(a, op, A_, B_): a.e(op | A_ << 8 | B_ << 12)                   # 12x
def newarr(a, A_, B_, t): a.e(0x23 | A_ << 8 | B_ << 12, t)
AGET, APUT, APUTO, MULI = 0x44, 0x4b, 0x4d, 0x92
ADDL, ANDL, SHLL, SHRL, USHRL = 0xd8, 0xdd, 0xe0, 0xe1, 0xe2
OR2, ADD2, MUL2 = 0xb6, 0xb0, 0xb2
IFEQ, IFNE, IFLT, IFGE, IFGT, IFLE = 0x32, 0x33, 0x34, 0x35, 0x36, 0x37

EQ = M('Ljava/lang/Object;', 'equals'); LVO = M('Ljava/lang/Long;', 'valueOf', '(J)Ljava/lang/Long;')
KEYI = M('Landroid/hardware/camera2/CaptureRequest$Key;', '<init>', '(Ljava/lang/String;Ljava/lang/Class;)V')
PICQ = M('Lpic;', 'q'); TKEY, TPIC = T('Landroid/hardware/camera2/CaptureRequest$Key;'), T('Lpic;')
DIVL, REML, MULL = 0xdb, 0xdc, 0xda
HI, LO, STEP, MIN = 200, 20, 2, -10          # clipped share x1e5: above HI -> darker, below LO -> back; 0.2 EV steps, -1 EV max

# ---------- 1. hp278: clipped share of 12 MP RAW frames -> AE comp state (every 4th frame) ----------
h = ops_of(HP)
assert h[0] == [0x001a, d.strings.index('x96_levels331_on.txt')]                 # 331 block starts at 0
r = A()
r.cs(0, SW); r.inv(0x71, FLAG, 0); r.mr(0); r.ifz(0, 'end')
r.inv(0x71, ON); r.mr(0); r.ifz(0, 'end', 0x39)                                 # 12 MP only
r.iof(0, 15, TPRW); r.ifz(0, 'end')
r.e(0xf907); r.cast(9, TPRW)
r.inv(0x71, GETP); r.mr(1, 2); r.cs(2, 'X96CN332'); r.inv(0x72, MGET, 1, 2); r.mr(3, 2)
r.c(4, 0); r.ifz(3, 'cnt'); r.cast(3, TINT); r.inv(0x6e, IVAL, 3); r.mr(4); r.label('cnt')
lit8(r, ADDL, 4, 4, 1); r.inv(0x71, IVO, 4); r.mr(3, 2); r.inv(0x72, MPUT, 1, 2, 3)
lit8(r, ANDL, 4, 4, 3); r.c(0, 2); r.if2(IFNE, 4, 0, 'end')                     # frames 2, 6, 10 ... (331 uses 0, 4, 8)
r.inv(0x72, WA, 9); r.mr(0); r.c(2, 32); r.if2(IFNE, 0, 2, 'end')
r.inv(0x72, WG, 9); r.mr(3, 2); r.c(0, 0); r.inv(0x72, LGET, 3, 0); r.mr(3, 2); r.cast(3, TPRV)
r.inv(0x72, VBUF, 3); r.mr(12, 2); r.inv(0x72, VRS, 3); r.mr(13)
r.inv(0x72, WC, 9); r.mr(6); r.inv(0x72, WB, 9); r.mr(7)
r.ifz(12, 'end'); lit8(r, ANDL, 0, 13, 3); r.ifz(0, 'end', 0x39); lit8(r, ANDL, 0, 6, 1); r.ifz(0, 'end', 0x39)
r.ifz(6, 'end', 0x3d); r.ifz(7, 'end', 0x3d); r.c(0, 16384); r.if2(IFGT, 6, 0, 'end')
lit8(r, SHRL, 13, 13, 2); lit8(r, SHRL, 6, 6, 1)
r.inv(0x6e, CAP, 12); r.mr(0); lit8(r, SHRL, 0, 0, 2)
lit8(r, ADDL, 2, 7, -1); two(r, MUL2, 2, 13); two(r, ADD2, 2, 6); r.if2(IFGT, 2, 0, 'end')
# clip threshold: tele / TC (5, 9) 16300, main / UW 8600 (X96_331: 16382 / 8696, UW 8666 seen)
r.c(5, 8600); r.cs(2, 'X96ID'); r.inv(0x72, MGET, 1, 2); r.mr(3, 2); r.ifz(3, 'end')
r.cs(2, '5'); r.inv(0x6e, EQ, 2, 3); r.mr(2); r.ifz(2, 'tc'); r.c(5, 16300); r.go('thr')
r.label('tc'); r.cs(2, '9'); r.inv(0x6e, EQ, 2, 3); r.mr(2); r.ifz(2, 'thr'); r.c(5, 16300)
r.label('thr'); two(r, 0x01, 1, 5)                                                # move v1, v5  (v1 = threshold)
r.inv(0x6e, DUP, 12); r.mr(12, 2)
r.e(0x1c | 0 << 8, TBB); r.cs(2, 'asIntBuffer'); r.c(3, 0); r.inv(0x6e, GETM, 0, 2, 3); r.mr(0, 2)
r.inv(0x6e, MINV, 0, 12, 3); r.mr(12, 2)
r.cs(0, 'java.nio.IntBuffer'); r.inv(0x71, FORN, 0); r.mr(0, 2)
r.c(2, 1); newarr(r, 3, 2, TCLSA); r.e(0x1c | 4 << 8, TIA); r.c(2, 0); u23(r, APUTO, 4, 3, 2)
r.cs(4, 'get'); r.inv(0x6e, GETM, 0, 4, 3); r.mr(8, 2)
r.c(2, 1); newarr(r, 3, 2, TCLSA); r.e(0x62 | 4 << 8, ITYPE); r.c(2, 0); u23(r, APUTO, 4, 3, 2)
r.cs(4, 'position'); r.inv(0x6e, GETM, 0, 4, 3); r.mr(10, 2)
newarr(r, 14, 6, TIA)
r.c(5, 0); r.c(4, 0)
r.label('row'); r.if2(IFGE, 4, 7, 'rows')
u23(r, MULI, 0, 4, 13); r.inv(0x71, IVO, 0); r.mr(0, 2)
r.c(2, 1); newarr(r, 3, 2, TOBJA); r.c(2, 0); u23(r, APUTO, 0, 3, 2)
r.inv(0x6e, MINV, 10, 12, 3); u23(r, APUTO, 14, 3, 2); r.inv(0x6e, MINV, 8, 12, 3)
r.c(11, 0)
r.label('col'); r.if2(IFGE, 11, 6, 'rowdone')
u23(r, AGET, 9, 14, 11)
lit8(r, USHRL, 0, 9, 24); lit8(r, SHLL, 3, 9, 8); lit8(r, USHRL, 3, 3, 24); lit8(r, SHLL, 3, 3, 8); two(r, OR2, 0, 3)
lit8(r, SHLL, 2, 9, 16); lit8(r, USHRL, 2, 2, 24); lit8(r, SHLL, 3, 9, 24); lit8(r, USHRL, 3, 3, 24); lit8(r, SHLL, 3, 3, 8); two(r, OR2, 2, 3)
r.if2(IFLT, 0, 1, 'lo'); lit8(r, ADDL, 5, 5, 1); r.label('lo')
r.if2(IFLT, 2, 1, 'hi'); lit8(r, ADDL, 5, 5, 1); r.label('hi')
lit8(r, ADDL, 11, 11, 4); r.go('col')
r.label('rowdone'); lit8(r, ANDL, 0, 4, 1); r.ifz(0, 'odd', 0x39); lit8(r, ADDL, 4, 4, 1); r.go('row')
r.label('odd'); lit8(r, ADDL, 4, 4, 15); r.go('row')
r.label('rows')
# samples = rows * cols: rows = 2 * (H / 16) + min(H % 16, 2); cols = 2 * ((W/2 + 3) / 4)
lit8(r, DIVL, 0, 7, 16); lit8(r, SHLL, 0, 0, 1); lit8(r, REML, 2, 7, 16); r.c(3, 2); r.if2(IFLE, 2, 3, 'rmin'); r.c(2, 2)
r.label('rmin'); two(r, ADD2, 0, 2)
lit8(r, ADDL, 2, 6, 3); lit8(r, DIVL, 2, 2, 4); lit8(r, SHLL, 2, 2, 1); two(r, MUL2, 0, 2)
lit8(r, DIVL, 0, 0, 100); r.ifz(0, 'end', 0x3d)                                  # samples / 100
r.e(0x13 | 2 << 8, 1000); u23(r, MULI, 5, 5, 2); u23(r, 0x93, 5, 5, 0)          # v5 = clipped * 1000 / (samples/100) = share x1e5
# state: X96EV332 (AE comp, x0.1 EV) for camera X96EVID332
r.inv(0x71, GETP); r.mr(1, 2)
r.cs(2, 'X96ID'); r.inv(0x72, MGET, 1, 2); r.mr(6, 2); r.ifz(6, 'end')
r.cs(2, 'X96EVID332'); r.inv(0x72, MGET, 1, 2); r.mr(3, 2)
r.c(4, 0); r.inv(0x6e, EQ, 6, 3); r.mr(0); r.ifz(0, 'fresh')
r.cs(2, 'X96EV332'); r.inv(0x72, MGET, 1, 2); r.mr(3, 2); r.ifz(3, 'fresh'); r.cast(3, TINT); r.inv(0x6e, IVAL, 3); r.mr(4)
r.label('fresh'); two(r, 0x01, 7, 4)                                              # v7 = old value
r.c(0, HI); r.if2(IFLE, 5, 0, 'notdark'); lit8(r, ADDL, 4, 4, -STEP); r.c(0, MIN); r.if2(IFGE, 4, 0, 'apply'); two(r, 0x01, 4, 0); r.go('apply')
r.label('notdark'); r.c(0, LO); r.if2(IFGE, 5, 0, 'apply'); lit8(r, ADDL, 4, 4, STEP); r.ifz(4, 'apply', 0x3d); r.c(4, 0)
r.label('apply')
r.cs(2, 'X96EVID332'); r.inv(0x72, MPUT, 1, 2, 6)
r.inv(0x71, IVO, 4); r.mr(3, 2); r.cs(2, 'X96EV332'); r.inv(0x72, MPUT, 1, 2, 3)
r.if2(IFEQ, 4, 7, 'end')
r.e(0x22 | 0 << 8, TSB); r.inv(0x70, SBI, 0)
r.cs(2, 'X96_332 HL_EV id='); r.inv(0x6e, SBS, 0, 2); r.inv(0x6e, SBO, 0, 6)
r.cs(2, ' clipped x1e5='); r.inv(0x6e, SBS, 0, 2); r.inv(0x6e, SBII, 0, 5)
r.cs(2, ' -> AE comp '); r.inv(0x6e, SBS, 0, 2); r.inv(0x6e, SBII, 0, 4); r.cs(2, ' (x0.1 EV)'); r.inv(0x6e, SBS, 0, 2)
r.inv(0x6e, SBT, 0); r.mr(0, 2); r.inv(0x71, LG, 0)
r.label('end')

# ---------- 2. apply, 12 MP request branch: AE compensation on GCam requests of the measured camera ----------
o = ops_of(APPLY)
ks = sorted(o)
cand = [j for j in ks if o[j] == [0x011a, d.strings.index('9')] and o.get(ks[ks.index(j) - 1], [0])[0] == 0x0139
        and o.get(ks[ks.index(j) - 3], [0, 0])[:2] == [0x0071, ON]]
assert len(cand) == 1, cand
J = cand[0]; JN = ks[ks.index(J) + 1]
assert o[JN][:2] == [0x206e, EQ] and o[JN][2] == 0x01        # equals(v1 '9', v0 camera id)
q = A()
q.cs(1, SW); q.inv(0x71, FLAG, 1); q.mr(1); q.ifz(1, 'end')
q.inv(0x71, GETP); q.mr(2, 2)
q.cs(3, 'X96EV332'); q.inv(0x72, MGET, 2, 3); q.mr(3, 2); q.ifz(3, 'end'); q.cast(3, TINT); q.inv(0x6e, IVAL, 3); q.mr(4); q.ifz(4, 'end')
q.cs(3, 'X96EVID332'); q.inv(0x72, MGET, 2, 3); q.mr(3, 2); q.ifz(3, 'end'); q.inv(0x6e, EQ, 0, 3); q.mr(1); q.ifz(1, 'end')
q.cast(14, TPIC)
q.e(0x22 | 2 << 8, TKEY); q.cs(3, 'android.control.aeExposureCompensation'); q.e(0x62 | 5 << 8, ITYPE); q.inv(0x70, KEYI, 2, 3, 5)
q.inv(0x71, IVO, 4); q.mr(3, 2); q.inv(0x6e, PICQ, 14, 2, 3)
q.label('end')
p.IN = {APPLY: {J: q}, HP: {0: r}}
print('request hook at apply CU', J)

users = set()
for mi, co in d.codes.items():
    for j, x in d.ins(list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))):
        if x[0] & 255 == 0x1a and d.strings[x[1]] in (OLDMSG,): users.add((mi, d.strings[x[1]]))
assert len(users) == 1, users
CHANGED = (APPLY, HP) + tuple(mi for mi, _ in users if mi not in (APPLY, HP))
mo = d.u4(52); maps = [s.unpack_from('<HHII', d.b, mo + 4 + i * 12) for i in range(d.u4(mo))]
assert next(x[2] for x in maps if x[0] == 0x1001) == 198
helper = bytes(p.build())
assert helper[12:32] == hashlib.sha1(helper[32:]).digest() and s.unpack_from('<I', helper, 8)[0] == zlib.adler32(helper[12:]) & 0xffffffff
(D / 'classes5.dex').write_bytes(helper)

# Validate: same methods, only bracket149 code changed, branch targets on instruction starts.
hctx = {'data': helper, '__name__': 'scan'}
exec((D / 'dexinfo.py').read_text().replace("Path(__file__).resolve().with_name('base.dex').read_bytes()", 'data')
     .split("if __name__=='__main__':")[0], hctx)
assert hctx['methods'] == d.methods
for i, o in hctx['codes'].items():
    r, ni, no, nt, dbg, n = s.unpack_from('<HHHHII', helper, o)
    ww = list(s.unpack_from('<%dH' % n, helper, o + 16)); items = list(hctx['ins'](ww)); starts = {j for j, x in items}
    for j, x in items:                                       # ART: invoke argument count must fit outs
        op = x[0] & 255
        if 0x6e <= op <= 0x72: assert (x[0] >> 12) <= no, ('outs', hex(i), j, x[0] >> 12, no)
        elif 0x74 <= op <= 0x78: assert (x[0] >> 8) <= no, ('outs/range', hex(i), j)
    for j, x in items:
        op = x[0] & 255
        if op == 0x28: off = s.unpack('b', bytes([x[0] >> 8]))[0]
        elif op == 0x29 or 0x32 <= op <= 0x3d: off = s.unpack('<h', s.pack('<H', x[1]))[0]
        elif op == 0x2a: off = s.unpack('<i', s.pack('<HH', *x[1:]))[0]
        else: off = None
        if off is not None: assert j + off in starts, (hex(i), j, off)
    if i not in CHANGED:
        oo = d.codes[i]; on = d.u4(oo + 12)
        old = list(s.unpack_from('<%dH' % on, d.b, oo + 16))
        # string indices shift (two new strings); compare after mapping old string ids
        mapped = []
        for j, x in d.ins(old):
            x = list(x)
            if x[0] & 255 == 0x1a: x[1] = p.remap[x[1]]
            elif x[0] & 255 == 0x1b: st = p.remap[x[1] | x[2] << 16]; x[1] = st & 65535; x[2] = st >> 16
            mapped += x
        assert ww == mapped, hex(i)
print('PASS classes5: methods equal; only acquire.apply, acquire.hp278 (+ marker string user) changed (332); branches land on instructions')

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
