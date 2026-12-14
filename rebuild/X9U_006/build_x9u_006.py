#!/usr/bin/env python3
"""X9U_006 = X9U_005 + X96_365 done toast (toast365.py). X9U_005 = X9U_004 + 50 MP frames taken with the lens moving / refocused are skipped (max 8 per shot). X9U_003 (from X96_357; = X9U_002 minus the mode key on GCam's still requests, plus agingtest.mode.select on the burst, as Jacob's working Oppo port does). Based on X9U_001: OPPO Find X9 Ultra (CPH2841) build. Exact parent: X96_356. Only classes5 changes. Unconditional (this
APK is for the X9U only; the vivo line stays X96_NNN).

Sources: the X9U tester's x96_2.txt from an earlier X9U port (X96_OPPO lines: com.qti.sensorbps.mode_index 13 / 8 / 25
on cameras 2 / 4 / 5 gave RAW_SENSOR 8160x6128 (2) and 8192x6144 (4, 5) through our pipeline), MSL 3.20 reports
(cameras 3 / 2 / 4 / 5 = UW / 23 mm / 70 mm / 230 mm; Oppo switch values 5 / 13 / 8 / 25), Camera2 probe.

1. Camera ID -> lens role (what the vivo code calls X96ID / X96CAM): 2 -> 3 (main), 3 -> 4 (UW), 4 -> 5, 5 -> 5 (tele).
   Applied in the onConfigured hook (X96ID), the session/outputs hook (50 MP stream, session keys) and X96CAM (open).
   The real ID is untouched where the camera is opened. Tele role geometry 8160x6144 crops 32 columns of 8192.
2. 50 MP reader: 8160x6128 for the main role (X9U main delivers 8160x6128), else 8192x6144 (unchanged).
3. vivo-only keys removed (unknown vendor keys throw on Oppo): 50 MP session keys (apply), full-res burst keys and
   forceSensorMode (fire150), forceSensorMode reads in X96V.pv (DCG check -> no DCG).
4. Full-res burst: com.qti.sensorbps.mode_index (Integer) = 13 / 5 / 8 / 25 for real camera 2 / 3 / 4 / 5.
   Log `X9U_001 full-res com.qti.sensorbps.mode_index=N camera C`.
5. Exposure: valid149 accepted viewfinder / plan ISO only up to 3200 (vivo). X9U viewfinder ISO reaches ~8000, so the
   HDR+e bracket fell back (`invalid_vf`) to the viewfinder policy (2x VF exposure, ISO cap -> 200 ms / ISO 1600 on
   every frame, ~2.2x GCam's plan, 12x on the reference frame). Limit raised to 12800 so GCam's plan is used.

Usage: python3 build_x9u_001.py XENIUS_X96_356_UNSIGNED.apk XENIUS_X9U_001_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'ec31ce187496823443c0302a7980aa2cfd6bcb06f20867b0eac3fc8e8349375a', 'parent is not exact X96_362'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

assert hashlib.sha256(d.b).hexdigest() == 'f25434f6f0eac408023186994e4bbcbed1104a0bffca82cee4e85aef4e9f64ec'
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def T(t): return d.types.index(t)
def code_of(mi): co = d.codes[mi]; return list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))
def ops(mi): return dict(d.ins(code_of(mi)))
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
OLDMSG = {d.strings[x[1]] for mi in d.codes for j, x in d.ins(code_of(mi))
          if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
assert len(OLDMSG) == 1 and 'X96_362' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X9U_006 OPPO Find X9 Ultra (on X96_362): X96_365 done toast (off: x96_donetoast365_off.txt), 50 MP frames with the lens moving or refocused skipped (max 8, off: x9u_lensskip005_off.txt), burst agingtest.mode.select + qti mode_index (GCam requests untouched), tele longer ZSL shutter (70 mm 1/50 s, 230 mm 1/125 s), burst 32 + 8 as in Jacob\'s port (358 sizing: x96_burst358_on.txt), camera roles 2>3 3>4 4>5 (+ static metadata), no vivo keys, plan / VF ISO to 12800, 209 cap off; NO WARMUP')
QK = 'com.qti.sensorbps.mode_index'
L1, L2 = 'X9U_006 full-res agingtest.mode.select + com.qti.sensorbps.mode_index=', ' camera '
L4 = 'X9U_006 static metadata role '
AG = 'com.oplus.engineercamera.agingtest.mode.select'
P20 = ('X96_158 PACE base initial=20 paced=8 total=28 auto eligible rear HDR+E', 'X96_158 PACE base initial=20 paced=8 total=28 auto eligible rear ZSL')
P32 = tuple(x.replace('initial=20 paced=8 total=28', 'initial=32 paced=8 total=40') for x in P20)
BOFF, BON = 'x96_burst358_off.txt', 'x96_burst358_on.txt'
NEW = [NEWMSG, QK, L1, L2, L4, AG]
SKOFF, SKG, SKN, SKR = 'x9u_lensskip005_off.txt', 'X9U5G', 'X9U5N', 'X9U5R'
SKLOG = 'X9U_005 skipped a 50 MP frame (lens moving or focus moved > 0.05 dpt from the shot\'s first frame), rawTS='
for k in NEW: assert k not in d.strings, k
NEW += [k for k in ('2', '3', '4', '5') if k not in d.strings]
exec((D / 'toast365.py').read_text())
NEW += [*P32, BON, SKOFF, SKG, SKN, SKR, SKLOG, *TOAST_STRS]
print('new id strings:', NEW[6:-14])
p.strings = sorted(set(d.strings + NEW)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
for x, y in zip((*P20, BOFF), (*P32, BON)): p.remap[d.strings.index(x)] = p.SI[y]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
S = d.strings.index
A = p.A

APPLY, FIRE, PV, VALID = M('Lacquire;', 'apply'), M('Lacquire;', 'fire150'), M('LX96V;', 'pv'), M('Lacquire;', 'valid149')
EQ = M('Ljava/lang/Object;', 'equals', '(Ljava/lang/Object;)Z')
GETID = M('Landroid/hardware/camera2/CameraDevice;', 'getId')
KEYI = M('Landroid/hardware/camera2/CaptureRequest$Key;', '<init>', '(Ljava/lang/String;Ljava/lang/Class;)V')
BSET = M('Landroid/hardware/camera2/CaptureRequest$Builder;', 'set')
BGET = M('Landroid/hardware/camera2/CaptureRequest$Builder;', 'get')
IVO = M('Ljava/lang/Integer;', 'valueOf', '(I)Ljava/lang/Integer;')
LG, MPUT = M('Lacquire;', 'lg'), M('Ljava/util/Map;', 'put')
SBI, SBT = M('Ljava/lang/StringBuilder;', '<init>', '()V'), M('Ljava/lang/StringBuilder;', 'toString')
SBS = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/String;)Ljava/lang/StringBuilder;')
SBN = M('Ljava/lang/StringBuilder;', 'append', '(I)Ljava/lang/StringBuilder;')
TKEY, TINT, TSB = T('Landroid/hardware/camera2/CaptureRequest$Key;'), T('Ljava/lang/Integer;'), T('Ljava/lang/StringBuilder;')
NRI = M('Ljava/lang/Integer;', 'intValue')

def role(r, t):
    """r = camera id string -> lens role: 2->3, 3->4, 4->5 (5 stays). t = temp register."""
    a = A()
    a.cs(t, '2'); a.inv(0x6e, EQ, t, r); a.mr(t); a.ifz(t, 'b'); a.cs(r, '3'); a.go('z')
    a.label('b'); a.cs(t, '3'); a.inv(0x6e, EQ, t, r); a.mr(t); a.ifz(t, 'c'); a.cs(r, '4'); a.go('z')
    a.label('c'); a.cs(t, '4'); a.inv(0x6e, EQ, t, r); a.mr(t); a.ifz(t, 'z'); a.cs(r, '5')
    a.label('z')
    return a

oa = ops(APPLY)
# onConfigured: v1 = device id, then the 3/4/5/9 checks and X96ID put
assert oa[3913] == [0x106e, GETID, 1] and oa[3916] == [0x010c] and oa[3917] == [0x021a, S('3')]
assert oa[3970] == [0x061a, S('X96ID')] and oa[3972][1] == MPUT and oa[3972][2] == 0x165
# session / outputs hook: v0 = device id, appended to the log, then 3/4/5/9 checks
assert oa[4214][1] == GETID and oa[4217] == [0x000c] and oa[4218][1] == SBS
assert oa[4221] == [0xe120, T('Lpic;')] and oa[4225] == [0x011a, S('3')]
# 50 MP session keys block (vivo) -> skip to the fi() call
assert oa[4367] == [0x0e1f, T('Lpic;')] and oa[4657][1] == M('Lacquire;', 'fi')
# reader size
assert oa[4788] == [0x0113, 8192] and oa[4790] == [0x0213, 6144] and oa[4792] == [0x0313, 32]
assert oa[4801][1] == M('Landroid/media/ImageReader;', 'newInstance')
# open hook: X96CAM put with v14
assert oa[690] == [0x011a, S('X96CAM')] and oa[692] == [0x3072, MPUT, 0xe13]

cam = A(); cam.e(0x07 | 2 << 8 | 14 << 12)                 # move-object v2, v14 (copy; v14 is the real id)
r = role(2, 1); cam.w += [w for w in r.w]; cam.fix += [(i + 1, n) for i, n in r.fix]; cam.labels.update({k: v + 1 for k, v in r.labels.items()})
p.IN[APPLY] = {3917: role(1, 2), 4221: role(0, 1), 4367: None, 4792: None, 690: cam}
sk = A(); sk.go(4657); p.IN[APPLY][4367] = sk
rd = A(); rd.cs(3, '3'); rd.inv(0x6e, EQ, 3, 0); rd.mr(3); rd.ifz(3, 'k'); rd.c(1, 8160); rd.c(2, 6128); rd.label('k')
p.IN[APPLY][4792] = rd
p.REPL[APPLY] = {692: [0x3072, MPUT, 0x213]}             # put X96CAM = role (v2)

of = ops(FIRE)
assert of[454] == [0x0222, TKEY] and of[456] == [0x031a, S('vivo.control.ai_highresolution')]
assert of[598][1] == GETID
assert of[1604] == [0x0222, TKEY] and of[1606] == [0x031a, S('vivo.control.forceSensorMode')]
assert of[1669] == [0x001a, S('X96MANUALNS')] and of[1666][1] == BSET
sk2 = A(); sk2.go(598)
q = A()
q.inv(0x6e, GETID, 14); q.mr(6, 2); q.c(4, 0)
for cid, mode, nxt in (('2', 13, 'm3'), ('3', 5, 'm4'), ('4', 8, 'm5'), ('5', 25, 'skip')):
    q.cs(5, cid); q.inv(0x6e, EQ, 5, 6); q.mr(5); q.ifz(5, nxt); q.c(4, mode); q.go('set')
    q.label(nxt) if nxt != 'skip' else None
q.label('skip'); q.go(1669)
q.label('set')
TIA = T('[I')
q.e(0x22 | 2 << 8, TKEY); q.cs(3, AG); q.e(0x1c | 5 << 8, TIA); q.inv(0x70, KEYI, 2, 3, 5)
q.c(5, 1); q.e(0x23 | 3 << 8 | 5 << 12, TIA); q.c(5, 0); q.e(0x4b | 4 << 8, 3 | 5 << 8)      # new int[]{mode}
q.inv(0x6e, BSET, 12, 2, 3)
q.e(0x22 | 2 << 8, TKEY); q.cs(3, QK); q.e(0x1c | 5 << 8, TINT); q.inv(0x70, KEYI, 2, 3, 5)
q.inv(0x71, IVO, 4); q.mr(3, 2); q.inv(0x6e, BSET, 12, 2, 3)
q.e(0x22 | 5 << 8, TSB); q.inv(0x70, SBI, 5); q.cs(2, L1); q.inv(0x6e, SBS, 5, 2); q.inv(0x6e, SBN, 5, 4)
q.cs(2, L2); q.inv(0x6e, SBS, 5, 2); q.inv(0x6e, SBS, 5, 6); q.inv(0x6e, SBT, 5); q.mr(2, 2); q.inv(0x71, LG, 2)
q.go(1669)
p.IN[FIRE] = {454: sk2, 1604: q}

op = ops(PV)
assert op[91] == [0x031a, S('vivo.control.forceSensorMode')] and op[98] == [0x206e, BGET, 0x26] and op[101] == [0x0b0c]
assert op[430] == [0x031a, S('vivo.control.forceSensorMode')] and op[437] == [0x206e, BGET, 0x26] and op[440] == [0x0b0c]
p.REPL[PV] = {98: [0x0b12, 0, 0], 101: [0], 437: [0x0b12, 0, 0], 440: [0]}   # v11 = null: no vivo key read

ov = ops(VALID)
assert ov[24] == [0x0313, 3200] and ov[26] == [0x3236, 18]
p.REPL[VALID] = {24: [0x0313, 12800]}


# ---- X9U_002 additions -------------------------------------------------------------------------------------------
GETP = M('Ljava/lang/System;', 'getProperties')
MGET = M('Ljava/util/Map;', 'get')
GDEV = M('Landroid/hardware/camera2/CameraCaptureSession;', 'getDevice')
TCCS = T('Landroid/hardware/camera2/CameraCaptureSession;')
# (1) static metadata hook ('sensor'): X96SM = lens role, not the real id (2>3, 3>4, 4>5), so the 50 MP size is right
assert oa[2366] == [0x011a, S('sensor')] and oa[2380][1] == M('Lpnu;', 'j') and oa[2384][1] == M('Ljava/lang/Object;', 'toString')
assert oa[2387] == [0x020c] and oa[2388][1] == GETP and oa[2392] == [0x061a, S('X96SM')] and oa[2394] == [0x3072, MPUT, 0x265]
sm = role(2, 1)
sm.e(0x22 | 1 << 8, TSB); sm.inv(0x70, SBI, 1); sm.cs(5, L4); sm.inv(0x6e, SBS, 1, 5); sm.inv(0x6e, SBS, 1, 2)
sm.inv(0x6e, SBT, 1); sm.mr(5, 2); sm.inv(0x71, LG, 5)
p.IN[APPLY][2388] = sm
of2 = ops(FIRE)
# (3) viewfinder policy ISO caps 3200 -> 12800 (X9U viewfinder runs at ISO 9000-16000)
assert of2[1301] == [0x0813, 3200] and of2[1303][0] & 255 == 0x37 and of2[1378] == [0x0813, 3200] and of2[1380][0] & 255 == 0x37
p.REPL[FIRE] = {1301: [0x0813, 12800], 1378: [0x0813, 12800]}
# (5) Jacob's burst for the Oppo driver: 32 requests at once + 8 paced (40), as in his port, instead of 358's
#     '6 at once, then one per frame' (measured on the vivo driver). 358's sizing becomes opt-in: x96_burst358_on.txt.
assert of2[2001] == [0x0113, 8] and of2[2003] == [0x0413, 20] and of2[2007] == [0x031a, S(P20[0])] and of2[2011] == [0x031a, S(P20[1])]
assert of2[2027] == [0x0313, 20] and of2[2267] == [0x031a, S(BOFF)] and of2[2273][0] == 0x0339
p.REPL[FIRE][2003] = [0x0413, 32]
p.REPL[FIRE][2273] = [0x0338, of2[2273][1]]          # if-nez -> if-eqz: 358's sizing only with the _on file
# (4) X96_209 ISO caps (main 1600 / tele 800) off: the x96_iso_cap209_off.txt branch becomes unconditional
BET, BISO = M('Lacquire;', 'balET209'), M('Lacquire;', 'balISO209')
ob, oi = ops(BET), ops(BISO)
assert ob[24] == [0x001a, S('x96_iso_cap209_off.txt')] and ob[30] == [0x0039, 0x7c]
assert oi[24] == [0x001a, S('x96_iso_cap209_off.txt')] and oi[30] == [0x0039, 0x2f]
p.REPL[BET] = {30: [0x0029, 0x7c]}; p.REPL[BISO] = {30: [0x0029, 0x2f]}

# ---- X9U_004: 362 tele longer ZSL shutter, 230 mm (real camera 5) capped at 8 ms (1/125 s); 70 mm keeps 20 ms ----
B254 = (M('Lacquire;', 'balET254'), M('Lacquire;', 'balISO254'))
for mi in B254:
    o = ops(mi)
    assert o[91] == [0x0412] or o[91] == [0x2412]
    assert o[92][0] & 255 == 0x33 and o[94] == [0x0a17, 0x2d00, 0x0131] and o[97] == [0x0431, 0x0a08]
    t = A()
    t.c(4, 2); t.if2(0x33, 5, 4, 'k')
    t.inv(0x71, GETP); t.mr(4, 2); t.cs(5, 'X96S'); t.inv(0x72, MGET, 4, 5); t.mr(4, 2); t.ifz(4, 'k')
    t.iof(5, 4, TCCS); t.ifz(5, 'k'); t.cast(4, TCCS); t.inv(0x6e, GDEV, 4); t.mr(4, 2)
    t.inv(0x6e, GETID, 4); t.mr(4, 2); t.cs(5, '5'); t.inv(0x6e, EQ, 5, 4); t.mr(5); t.ifz(5, 'k')
    t.e(0x17 | 10 << 8, 0x1200, 0x007a)          # 8 000 000 ns = 1/125 s
    t.label('k')
    p.IN[mi] = {97: t}


# ---- X9U_005: skip 50 MP frames taken while the lens moved (Oppo continuous AF hunts mid-burst) ---------------------
# takeInner150, normal path (pc 232: queue.poll -> map148 -> return). Each candidate's TotalCaptureResult is in
# X96C.full153 (SENSOR_TIMESTAMP -> result). Skipped (closed) when LENS_STATE == MOVING, or when LENS_FOCUS_DISTANCE is
# more than 0.05 dioptre from the first frame given to GCam this shot. At most 8 skips per shot, then frames are used
# as before; a result not there yet = frame used. Off: Download/x9u_lensskip005_off.txt.
def F(c, n):
    r = [i for i, (cc, t, nn) in enumerate(oldfields) if d.types[cc] == c and nn == n]; assert len(r) == 1, (c, n); return r[0]
TAKE = M('Lacquire;', 'takeInner150')
ot = ops(TAKE)
POLL = M('Ljava/util/concurrent/ConcurrentLinkedQueue;', 'poll')
MAP148, PD, PCLOSE = M('Lacquire;', 'map148'), M('Lpng;', 'd'), M('Lpng;', 'close')
assert ot[232] == [0x106e, POLL, 1] and ot[235] == [0x020c] and ot[236][0] == 0x0238 and ot[240] == [0x2071, MAP148, 0x2f] and ot[243] == [0x0211]
assert ot[20] == [0x011a, S('X96Q')] and ot[0][1] == GETP and ot[244] == [0x0212]
FLAG, MREM, LVO, CRGET = M('Lacquire;', 'flag154'), M('Ljava/util/Map;', 'remove'), M('Ljava/lang/Long;', 'valueOf', '(J)Ljava/lang/Long;'), M('Landroid/hardware/camera2/CaptureResult;', 'get')
FV, OTS, CAT = M('Ljava/lang/Float;', 'floatValue'), M('Ljava/lang/Object;', 'toString'), M('Ljava/lang/String;', 'concat')
FULL, FLS, FFD = F('LX96C;', 'full153'), F('Landroid/hardware/camera2/CaptureResult;', 'LENS_STATE'), F('Landroid/hardware/camera2/CaptureResult;', 'LENS_FOCUS_DISTANCE')
TX96C, TPNG, TCR, TFLT = T('LX96C;'), T('Lpng;'), T('Landroid/hardware/camera2/CaptureResult;'), T('Ljava/lang/Float;')
b = A()
b.cs(2, SKOFF); b.inv(0x71, FLAG, 2); b.mr(3); b.ifz(3, 'orig', 0x39)
b.cs(2, 'X96CB148'); b.inv(0x72, MGET, 0, 2); b.mr(4, 2); b.iof(5, 4, TX96C); b.ifz(5, 'orig')
b.cast(4, TX96C); b.e(0x54 | 4 << 8 | 4 << 12, FULL)                       # v4 = ts -> TotalCaptureResult
b.cs(2, SKG); b.inv(0x72, MGET, 0, 2); b.mr(5, 2); b.if2(0x32, 5, 14, 'loop')   # new shot (generation): reset
b.inv(0x72, MPUT, 0, 2, 14)
b.cs(2, SKN); b.c(6, 0); b.inv(0x71, IVO, 6); b.mr(6, 2); b.inv(0x72, MPUT, 0, 2, 6)
b.cs(2, SKR); b.inv(0x72, MREM, 0, 2)
b.label('loop')
b.inv(0x6e, POLL, 1); b.mr(5, 2); b.ifz(5, 244)
b.cast(5, TPNG)
b.cs(2, SKN); b.inv(0x72, MGET, 0, 2); b.mr(6, 2); b.cast(6, TINT); b.inv(0x6e, NRI, 6); b.mr(7)
b.c(8, 8); b.if2(0x35, 7, 8, 'accept')                                     # 8 skips used: take as before
b.inv(0x6e, PD, 5); b.mr(8, 1); b.inv(0x71, LVO, 8, 9); b.mr(10, 2)
b.inv(0x72, MGET, 4, 10); b.mr(11, 2); b.ifz(11, 'accept'); b.cast(11, TCR)
b.e(0x62 | 12 << 8, FLS); b.inv(0x6e, CRGET, 11, 12); b.mr(12, 2); b.ifz(12, 'dist')
b.cast(12, TINT); b.inv(0x6e, NRI, 12); b.mr(13); b.ifz(13, 'skip', 0x39)  # LENS_STATE 1 = moving
b.label('dist')
b.e(0x62 | 12 << 8, FFD); b.inv(0x6e, CRGET, 11, 12); b.mr(12, 2); b.ifz(12, 'accept')
b.cast(12, TFLT); b.inv(0x6e, FV, 12); b.mr(13)
b.cs(2, SKR); b.inv(0x72, MGET, 0, 2); b.mr(6, 2); b.ifz(6, 'setref')
b.cast(6, TFLT); b.inv(0x6e, FV, 6); b.mr(6)
b.e(0xa7 | 6 << 8, 13 | 6 << 8)                                           # v6 = focus - first focus
b.cf(7, 0.05); b.e(0x2d | 8 << 8, 6 | 7 << 8); b.ifz(8, 'skip', 0x3c)
b.e(0x7f | 6 << 8 | 6 << 12); b.e(0x2d | 8 << 8, 6 | 7 << 8); b.ifz(8, 'skip', 0x3c)
b.go('accept')
b.label('setref'); b.inv(0x72, MPUT, 0, 2, 12); b.go('accept')
b.label('skip')
b.inv(0x6e, PCLOSE, 5)
b.cs(2, SKN); b.inv(0x72, MGET, 0, 2); b.mr(6, 2); b.cast(6, TINT); b.inv(0x6e, NRI, 6); b.mr(7)
b.e(0xd8 | 7 << 8, 7 | 1 << 8); b.inv(0x71, IVO, 7); b.mr(6, 2); b.inv(0x72, MPUT, 0, 2, 6)
b.cs(2, SKLOG); b.inv(0x6e, OTS, 10); b.mr(3, 2); b.inv(0x6e, CAT, 2, 3); b.mr(2, 2); b.inv(0x71, LG, 2)
b.go('loop')
b.label('accept')
b.inv(0x71, MAP148, 15, 5); b.e(0x11 | 5 << 8)
b.label('orig')
p.IN[TAKE] = {232: b}

TOASTED = toast_apply()
users = {mi for mi in d.codes for j, x in d.ins(code_of(mi)) if x[0] & 255 == 0x1a and x[1] == S(OLDMSG)}
assert len(users) == 1
CHANGED = {APPLY, FIRE, PV, VALID, BET, BISO, TAKE} | set(B254) | TOASTED | users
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
print('PASS classes5: only apply, fire150, X96V.pv, valid149, balET209, balISO209, balET254, balISO254, takeInner150, next150, run (+ marker user) changed; branches on instructions')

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
