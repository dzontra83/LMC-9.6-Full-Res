"""X9U_015 classes5 (on X96_451) = X9U_014 + two MSL 3.61 behaviours (DB 23 Dec 13:10: 014 sets the OPPO session keys,
no freeze, but the 10x viewfinder is no steadier than before):
1. OPPO session operating mode 32777 (0x8009), MSL's X9 profile 'session = 32777' (capture_path oppo_x9_dual_raw10).
   At camera open (real ids 2/3/4/5) acquire puts System property "acquire" = "32777"; classes2 Lpmz;->d re-reads its
   session type after its first acquire call and, when it is 0 (normal) and the property is set, uses it
   (mkc2_x9u015.py). The session hook logs the type the SessionConfiguration really got. Off: x9u_ses32777_015_off.txt.
2. Quad Sabre merge like MSL's default (variant 0: physical 3x3 RBF with GCam's own kernel): our GR1 quad merge runs
   3x3 (mode 512), without the colour plane fit (128) and without the edge stretch (64). Guide stays GCam's own (as
   X96_241). Off: x9u_quadmsl015_off.txt (back to X96_219: 5x5, plane fit, stretch).
X9U_014 (history):
X9U_014 classes5 (on X96_451) = X9U_013 with the crash fixed: the 3x noise block used pre-remap field ids for
Pair.first / Pair.second (this build adds a field), so ART rejected acquire.apply at load (VerifyError, DB 23 Dec
12:31: "cannot access STATISTICS_OIS_SAMPLES from Pair"). Now p.FREMAP ids + name asserts. Behaviour = 013.
X9U_013: X9U_012 + two fixes from DB's 23 Dec tests.
1. OPPO session keys MERGED into GCam's own session parameters. 012's log: "GCam already set session parameters, OPPO
   keys not added" on every session, so 012 ran without the keys (no freeze, VF no steadier; DB: MSL "a clear notch
   more steady" at 10x). 013: builder = createCaptureRequest(TEMPLATE_PREVIEW), every key of GCam's session request
   copied (CameraMetadata.getKeys by reflection, CaptureRequest.get, Builder.set), + com.oplus.is.sdk.camera.package = 1
   + com.oplus.is.from.extension = [1], session.setSessionParameters(merged). Off: x9u_oplusis012_off.txt.
2. 3x (real camera 4, 70 mm) noise model x8 (S) / x40 (O). Dark frames (23 Dec 11:37, X9U_011, HDR+e 1/3 s): GCam's
   3x model S/g 1.2e-5, O/g^2 9.7e-10 (10x: 1.9e-4 / 2.0e-7, vivo main 1.85e-4 / 4e-8) = OPPO's HAL 3x profile; the 3x
   merged dark DNG was 7x noisier than the single-frame model -> red / magenta chroma blotches. Applied in the 'noise'
   hook before it returns (pc 4774), camera 4 only. Off: x9u_3xnoise013_off.txt.
X9U_012 (history):
X9U_012 classes5 (on X96_451): X9U_011 with MSL 3.61's two OPPO keys moved from every request to the SESSION
PARAMETERS only (DB 23 Dec x96_1.txt: 011's keys on every preview / ZSL request -> camera HAL fatal error,
CAMERA_ERROR 3 / device error 4, about 1.5 s after the viewfinder started).
classes2 Lpmz;->d (GCam's createCaptureSession(SessionConfiguration)) also calls acquire.apply(SessionConfiguration,
CameraDevice) right after GCam's own setSessionParameters (build_x9u012.py, dexpatch). acquire.apply pc 30 recognises
that call (v14 a CameraDevice, v13 a SessionConfiguration) and jumps into the hook's try range at pc 6215, so any
failure is caught by apply's catch-all (' EX ...' in the log) and the session still opens. There: GCam set no
session parameters -> builder = camera.createCaptureRequest(TEMPLATE_PREVIEW) + com.oplus.is.sdk.camera.package = 1
(Byte) + com.oplus.is.from.extension = [1] (int[]); session.setSessionParameters(builder.build()) (reflection).
GCam's session parameters already present -> logged, nothing added. No OPPO keys on any request.
Off: x9u_oplusis012_off.txt. Viewfinder EIS stays removed, OIS unchanged (011).
X9U_011 (history):
X9U_011 classes5 (on X96_451): X9U_011 + (DB 23 Dec 06:28: MSL's 3x / 10x viewfinder is steady in full-res, ours
needed EIS which crops the viewfinder) viewfinder EIS removed completely, and MSL 3.61's two OPPO session parameters
sent on every request of our session hook (apply, after fire150): com.oplus.is.sdk.camera.package = 1 (Byte, built
by reflection: Byte.decode("1")) and com.oplus.is.from.extension = [1] (int[]). Off: x9u_oplusis011_off.txt.
If the HAL refuses a key, apply's catch-all logs ' EX ...' for that request (fire150 has already run).
Viewfinder OIS (x9u_vfois007_off.txt) unchanged.
X9U_011 classes5 (on X96_451): OPPO Find X9 Ultra (CPH2841) full-res build. No DCG, no vivo keys.
X9U_011 = X9U_009 + (DB x96.txt 23 Dec 00:21) the 200 ms long frame was still dropped by the X96_149 "long frame at most
2x the viewfinder" rule (long_above_max) -> 8x on the OPPO; X96_379 tele frame gain x0.55 off (vivo tele 50 MP brightening
limit: GCam was told every 3x / 10x frame was 0.55x as bright, so it lifted and denoised harder).
X9U_011 = X9U_008 + HDR+e exposure fixes for the OPPO (DB, 22 Dec foggy-night 10x): GCam's long frames above 200 ms
were rejected (X96_149 limit) and the whole 10x burst ran on the short frame (100 ms ISO 1066 instead of 330 ms ISO
8919, 28x less light). Now a plan frame above 200 ms is shot at 200 ms with the ISO raised to keep its exposure (max
ISO 12800); vivo tele limits off (X96_159 long ISO 3200 clamp, X96_367 tele ISO 800); X96_312 single-plan ISO 1600
rule -> 12800.
X9U_011 = X9U_007 + preview EIS on by default for the 70 mm and 230 mm (DB: 230 mm "much stable" with 007's opt-in;
off: x9u_vfeis008_off.txt) + X96_283 column-stripe fix opt-in (x9u_stripe283_on.txt): a vivo sensor fix that took
~245 ms per UW 50 MP frame on the OPPO (main 10 ms), so GCam waited 4-5 s after capture for the UW frames.

Re-applies the X9U_001-006 changes (archive/rebuild/X9U_00N, rebuild/X9U_006) to X96_451's code, and turns off the
X96 363-451 parts that are vivo-only. All offsets refer to the hash-checked X96_451 classes5.

OPPO camera ids: 2 = main 23 mm, 3 = UW 14 mm, 4 = 3x 70 mm, 5 = 10x 230 mm, 1 = front.
X96 code works on lens ROLES (vivo ids): 3 = main, 4 = UW, 5 = tele. Role map: 2->3, 3->4, 4->5, 5->5.

 1. Roles: X96CAM (open), X96SM (static metadata), X96ID (onConfigured), session hook, and the real-id checks in
    fire150 (AF 383/385/208). The camera is still opened with its real id; X96_388_device keeps the real id.
 2. 448d per-lens LMC data: the LMC suffix comes from LMC's own lens slots (IdentifyIds.GetBackId_Main/_2.._5),
    not from vivo ids. No slot found -> start-lens data kept (logged).
 3. 50 MP reader 8160x6128 for the main role (X9U main delivers 8160x6128), else 8192x6144.
 4. No vivo keys: 50 MP session keys (apply), burst keys + extLensInfo (fire150), forceSensorMode reads (pv -> no DCG),
    418c decision frame (vivo keys), 413 YUV companion stream, 445 UW distortion correction (vivo calibration).
 5. Full-res burst: com.oplus.engineercamera.agingtest.mode.select (int[]) + com.qti.sensorbps.mode_index (Integer)
    = 13 / 5 / 8 / 25 for real camera 2 / 3 / 4 / 5 (X9U_003).
 6. Exposure: plan / VF ISO limits 3200 -> 12800 (valid149, fire150 VF policy), X96_209 caps off.
 7. Tele ZSL shutter: 70 mm 1/50 s, 230 mm 1/125 s (X9U_004) in the 421b and 368 paths.
 8. Burst 32 at once + 8 paced (Jacob's port); 358 sizing opt-in x96_burst358_on.txt (X9U_004).
 9. 50 MP frames with the lens moving / refocused skipped, max 8 per shot (X9U_005; off x9u_lensskip005_off.txt).
10. Viewfinder OIS on for main / 70 mm / 230 mm (repeating preview + ZSL requests; GCam/LMC can leave it off,
    which shakes the 10x viewfinder). Off: x9u_vfois007_off.txt. Preview EIS on the 70 mm and 230 mm
    (CONTROL_VIDEO_STABILIZATION_MODE = PREVIEW_STABILIZATION), off: x9u_vfeis008_off.txt.
11. X96_283 column-stripe fix (vivo sensors) opt-in: x9u_stripe283_on.txt.
"""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, ops, TYPE

p.INS = False
AC = 'Lacquire;'; V = 'LX96V;'; OBJ = 'Ljava/lang/Object;'; STR = 'Ljava/lang/String;'; CLS = 'Ljava/lang/Class;'
FLD = 'Ljava/lang/reflect/Field;'; MAP = 'Ljava/util/Map;'; SYS = 'Ljava/lang/System;'; INT = 'Ljava/lang/Integer;'
FLT = 'Ljava/lang/Float;'; LNG = 'Ljava/lang/Long;'
C2 = 'Landroid/hardware/camera2/'
KEY = C2 + 'CaptureRequest$Key;'; BU = C2 + 'CaptureRequest$Builder;'; RQ = C2 + 'CaptureRequest;'
RS = C2 + 'CaptureResult;'; CD = C2 + 'CameraDevice;'
QK = 'com.qti.sensorbps.mode_index'; AG = 'com.oplus.engineercamera.agingtest.mode.select'
L1, L2 = 'X9U_015 full-res agingtest.mode.select + com.qti.sensorbps.mode_index=', ' camera '
LNOID = 'X9U_015 full-res: camera not in the OPPO mode table, no mode keys'
LSM1, LSM2 = 'X9U_015 static metadata camera ', ' lens role '
L48A, L48B = 'X9U_015 448d camera ', " -> LMC lens suffix '"
L48N = 'X9U_015 448d: camera has no LMC lens slot, start-lens data kept: '
BOFF, BON = 'x96_burst358_off.txt', 'x96_burst358_on.txt'
P20 = ('X96_158 PACE base initial=20 paced=8 total=28 auto eligible rear HDR+E',
       'X96_158 PACE base initial=20 paced=8 total=28 auto eligible rear ZSL')
P32 = tuple(x.replace('initial=20 paced=8 total=28', 'initial=32 paced=8 total=40') for x in P20)
SKOFF, SKG, SKN, SKR = 'x9u_lensskip005_off.txt', 'X9U5G', 'X9U5N', 'X9U5R'
SKLOG = "X9U_005 skipped a 50 MP frame (lens moving or focus moved > 0.05 dpt from the shot's first frame), rawTS="
OISOFF, EISOFF, OISK = 'x9u_vfois007_off.txt', 'x9u_vfeis008_off.txt', 'X9U15OIS'
STOFF, STON = 'x96_stripe283_off.txt', 'x9u_stripe283_on.txt'
OISLOG = 'X9U_015 viewfinder OIS on (main / 70 mm / 230 mm; off: x9u_vfois007_off.txt), first request camera '
EISLOG = 'X9U_015 viewfinder EIS PREVIEW_STABILIZATION on the 70 mm / 230 mm (off: x9u_vfeis008_off.txt), camera '
EISK = 'X9U15EIS'
VSM = 'CONTROL_VIDEO_STABILIZATION_MODE'
DEV = 'X96_388_device'
ISOFF = 'x9u_oplusis012_off.txt'; ISK = 'X9U15IS'
PKG, EXT = 'com.oplus.is.sdk.camera.package', 'com.oplus.is.from.extension'
ISLOG = 'X9U_015 OPPO SESSION parameters set (com.oplus.is.sdk.camera.package=1 Byte, com.oplus.is.from.extension=[1]; none on requests; off: x9u_oplusis012_off.txt), camera '
SCHAS = 'X9U_015 GCam session parameters copied (keys: '
SCHAS2 = ') + OPPO keys added, camera '
NZOFF = 'x9u_3xnoise013_off.txt'; NZLOG = 'X9U_015 3x (camera 4) noise model S x8 O x40 (OPPO HAL 3x profile too low; off: x9u_3xnoise013_off.txt)'; NZK = 'X9U15NZ'
SCN = 'android.hardware.camera2.params.SessionConfiguration'; RQN = 'android.hardware.camera2.CaptureRequest'
SGET, SSET = 'getSessionParameters', 'setSessionParameters'
SESOFF = 'x9u_ses32777_015_off.txt'; QOFF = 'x9u_quadmsl015_off.txt'; STYPE = 'getSessionType'; STLOG = ', session type '
SCLOG = 'X9U_015 HDR+e plan frame above 200 ms shot at 200 ms, ISO raised to keep the exposure: '
SLOTS = (('GetBackId_Main', ''), ('GetBackId_2', '_2'), ('GetBackId_3', '_3'), ('GetBackId_4', '_4'), ('GetBackId_5', '_5'))
NEWS = [QK, AG, L1, L2, LNOID, LSM1, LSM2, L48A, L48B, L48N, BON, *P32, SKOFF, SKG, SKN, SKR, SKLOG, OISOFF, EISOFF,
        OISK, STON, SCLOG + 'long ET=', SCLOG + 'single ET=', ' ISO=', OISLOG, EISLOG, EISK, VSM, 'mod.lens.IdentifyIds', "' (white level, AWB)",
        '2', '3', '4', '5', '_5', ISOFF, ISK, PKG, EXT, ISLOG, 'java.lang.Byte', 'decode', '1', SCHAS, SCHAS2, NZOFF, NZLOG, NZK, 'getKeys', SESOFF, QOFF, STYPE, STLOG, '32777', 'acquire', SCN, RQN, SGET, SSET, 'X9U_015 session hook: '] + [f for f, _ in SLOTS] + [x for _, x in SLOTS]
MARKADD = ('; X9U_015 OPPO Find X9 Ultra on X96_451: no DCG / vivo keys, roles 2>3 3>4 4>5 5>5, burst agingtest + qti '
           'mode_index, LMC-slot 448d, 70 mm 1/50 s, 230 mm 1/125 s, burst 32+8, lens-moving skip, VF ISO 12800, '
           'no 413/418c/445, viewfinder OIS on (x9u_vfois007_off.txt), 70 mm + 230 mm VF EIS (x9u_vfeis008_off.txt), '
           '283 column fix opt-in (x9u_stripe283_on.txt)')


def S(x): return d.strings.index(x)


def role_into(a, r, t, pfx):
    """v{r} = camera id string -> lens role (2->3, 3->4, 4->5; anything else unchanged). v{t} = temp."""
    for src, dst, nxt in (('2', '3', 'b'), ('3', '4', 'c'), ('4', '5', 'z')):
        a.cs(t, src); a.call(OBJ, 'equals', t, t, r, kind=0); a.ifz(t, pfx + nxt)
        a.cs(r, dst)
        if nxt != 'z':
            a.go(pfx + 'z')
        a.label(pfx + nxt)


def role(r, t):
    a = A(); role_into(a, r, t, 'r'); return a


def wide32(a, r, v):          # const-wide/32 v{r}, v
    a.e(0x17 | r << 8, v & 65535, (v >> 16) & 65535)


def real_is_5(a, props, key, out, label_no):   # out = (X96_388_device == '5'); jumps to label_no when not
    a.cs(key, DEV); a.call(MAP, 'get', out, props, key, op=0x72)
    a.cs(key, '5'); a.call(OBJ, 'equals', key, key, out, kind=0); a.ifz(key, label_no)


def assemble():
    (old,) = {d.strings[x[1]] for mi in d.codes for x in ops(mi).values()
              if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
    assert 'X9U_015' not in old
    new = old + MARKADD
    for k in NEWS[:10] + [SKOFF, SKLOG, OISOFF, EISOFF, OISLOG, EISLOG, STON]:
        assert k not in d.strings, k
    p.strings = sorted(set(d.strings + [new] + NEWS))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[x] for x in d.strings]
    p.remap[S(old)] = p.SI[new]
    for x, y in zip((*P20, BOFF, STOFF), (*P32, BON, STON)):
        p.remap[S(x)] = p.SI[y]
    oldf = [(c, t, d.strings[n]) for c, t, n in (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    add = [(TYPE(RQ), TYPE(KEY), VSM)]
    assert add[0] not in oldf
    p.FIELDS = sorted(oldf + add, key=lambda x: (x[0], x[2], x[1]))
    p.FREMAP = [p.FIELDS.index(x) for x in oldf]
    p.NEW_BY_CLASS = {}
    FI = lambda c, n: [i for i, (cc, t, nn) in enumerate(p.FIELDS) if d.types[cc] == c and nn == n][0]
    MPUT = method(MAP, 'put'); GETID = method(CD, 'getId')
    p.IN, p.REPL, p.REGS, p.OUTS = {}, {}, {}, {}

    # ================================================================== apply
    ap = method(AC, 'apply'); ao = ops(ap)
    # open hook: X96CAM = role (v4), camera still opened with the real id (v14)
    assert ao[1301] == [0x011a, S('X96CAM')] and ao[1303] == [0x3072, MPUT, 0xe13] and ao[1306][0] & 255 == 0x71
    o = A()
    o.skip_if_off(SESOFF, 'sno', tmp=1)                               # X9U_015: OPPO session mode 32777
    for i, cid in enumerate(('2', '3', '4', '5')):
        o.cs(1, cid); o.call(OBJ, 'equals', 1, 1, 14, kind=0); o.ifz(1, 'sy', 0x39)
    o.go('sno')
    o.label('sy'); o.cs(1, 'acquire'); o.cs(4, '32777'); o.call(MAP, 'put', None, 3, 1, 4, op=0x72); o.go('sd')
    o.label('sno'); o.cs(1, 'acquire'); o.call(MAP, 'remove', None, 3, 1, op=0x72)
    o.label('sd')
    o.mov(4, 14); role_into(o, 4, 1, 'o')
    # static metadata: X96SM = role (v7), v2 keeps the real id for 448d and the log
    assert ao[3391] == [0x061a, S('X96SM')] and ao[3393] == [0x3072, MPUT, 0x265] and ao[3387][0] & 255 == 0x71
    sm = A(); sm.mov(7, 2); role_into(sm, 7, 6, 's'); sm.msg(9, 8, LSM1, (STR, 2), LSM2, (STR, 7))
    # 448d suffix from LMC's lens slots (v2 = real id; v4 = suffix; jumps into 448d's reflection part at 3454)
    assert ao[3404] == [0x001a, S('3')] and ao[3412] == [0x041a, S('')] and ao[3454] == [0x001a, S('mod.lens.LensValue')]
    assert ao[3402][0] & 255 == 0x39 and ao[3555][0] & 255 == 0x22
    sl = A()
    sl.cs(0, 'mod.lens.IdentifyIds'); sl.stat(CLS, 'forName', 0, 0)
    for i, (f, suf) in enumerate(SLOTS):
        sl.cs(1, f); sl.call(CLS, 'getDeclaredField', 1, 0, 1); sl.c(3, 0); sl.call(FLD, 'get', 1, 1, 3)
        sl.ifz(1, 'n%d' % i); sl.call(OBJ, 'toString', 1, 1); sl.call(OBJ, 'equals', 1, 1, 2, kind=0)
        sl.ifz(1, 'n%d' % i); sl.cs(4, suf); sl.go('found'); sl.label('n%d' % i)
    sl.msg(9, 10, L48N, (STR, 2)); sl.go(3555)
    sl.label('found'); sl.msg(9, 10, L48A, (STR, 2), L48B, (STR, 4), "' (white level, AWB)"); sl.go(3454)
    # onConfigured: X96ID = role (after the X96_388 device log, which keeps the real id)
    assert ao[5233][1] == GETID and ao[5243] == [0x3072, MPUT, 0x165] and ao[5266] == [0x021a, S('3')]
    # session / request hook: v0 = real id -> role
    assert ao[5587][1] == GETID and ao[5591][0] & 255 == 0x6e and ao[5594][0] & 255 == 0x20
    # 50 MP session keys (vivo ai_highresolution, ultra_highresolution, ProRaw, echo, scenery, uiSwitch, gyro,
    # advance_fullsize, extLensInfo, 388 probe) -> straight to fi()
    assert ao[5740][0] & 255 == 0x1f and ao[6167][0] & 255 == 0x71 and d.methods[ao[6167][1]][1] == 'fi'
    sk = A(); sk.go(6167)
    # 50 MP reader size: main role 8160x6128
    assert ao[6345] == [0x0113, 8192] and ao[6347] == [0x0213, 6144] and ao[6349] == [0x0313, 32]
    rd = A(); rd.cs(3, '3'); rd.call(OBJ, 'equals', 3, 3, 0, kind=0); rd.ifz(3, 'k'); rd.c(1, 8160); rd.c(2, 6128); rd.label('k')
    # 413 YUV companion stream: off (it only serves the vivo 418c decision frame)
    assert ao[6441] == [0x011a, S('x96_yuv413_off.txt')] and ao[6447] == [0x0139, 6489 - 6447]
    yu = A(); yu.go(6489)
    assert ao[2728] == [0x011a, S('x96_tele50379_off.txt')] and ao[2734][0] == 0x0139
    p.REPL.setdefault(ap, {})
    t379 = [0x0029, ao[2734][1]]
    # X9U_015: OPPO session parameters (MSL 3.61). Reached only from the pc 30 dispatch below, for
    # acquire.apply(SessionConfiguration v13, CameraDevice v14) from classes2 Lpmz;->d. Inside apply's try range
    # (1131-6545): any exception -> catch-all ' EX ' log (v11 = StringBuilder, set by the dispatch) -> return v14.
    assert ao[6215] == [0x0e11] and ao[6167][1] == method(AC, 'fi')
    assert ao[6546][0] & 255 == 0x0d and ao[6549][2] == 0x2b       # handler: move-exception, append via v11
    ob = A()
    ob.iof(0, 14, TYPE('Lpic;')); ob.ifz(0, 'end', 0x39)            # normal request (v14 = pic): untouched
    ob.skip_if_off(ISOFF, 'end', tmp=1)
    ob.call(OBJ, 'getClass', 1, 13)                                   # v1 = SessionConfiguration class
    ob.c(3, 0); ob.e(0x23 | 4 << 8 | 3 << 12, TYPE('[Ljava/lang/Class;'))
    ob.cs(2, SGET); ob.call(CLS, 'getMethod', 5, 1, 2, 4)
    ob.e(0x23 | 4 << 8 | 3 << 12, TYPE('[Ljava/lang/Object;'))
    ob.call('Ljava/lang/reflect/Method;', 'invoke', 6, 5, 13, 4)     # v6 = GCam's session parameters
    ob.cast(14, TYPE(CD)); ob.call(CD, 'getId', 7, 14)                # v7 = camera id
    ob.c(2, 1); ob.call(CD, 'createCaptureRequest', 8, 14, 2)         # v8 = builder (TEMPLATE_PREVIEW)
    ob.ifz(6, 'fresh')
    # GCam's session parameters: copy every key into v8
    ob.call(OBJ, 'getClass', 1, 6); ob.cs(2, 'getKeys'); ob.c(3, 0)
    ob.e(0x23 | 4 << 8 | 3 << 12, TYPE('[Ljava/lang/Class;')); ob.call(CLS, 'getMethod', 5, 1, 2, 4)
    ob.e(0x23 | 4 << 8 | 3 << 12, TYPE('[Ljava/lang/Object;'))
    ob.call('Ljava/lang/reflect/Method;', 'invoke', 9, 5, 6, 4)       # v9 = List<Key>
    ob.cast(9, TYPE('Ljava/util/List;')); ob.cast(6, TYPE(RQ))
    ob.call('Ljava/util/List;', 'size', 10, 9, op=0x72, kind=0); ob.c(3, 0)
    ob.label('cp')
    ob.if2(0x35, 3, 10, 'cpd')
    ob.call('Ljava/util/List;', 'get', 4, 9, 3, op=0x72); ob.cast(4, TYPE(KEY))
    ob.call(RQ, 'get', 5, 6, 4); ob.ifz(5, 'cpn')
    ob.call(BU, 'set', None, 8, 4, 5)
    ob.label('cpn')
    ob.e(0xd8 | 3 << 8, 3 | 1 << 8); ob.go('cp')
    ob.label('cpd')
    ob.msg(12, 4, SCHAS, ('I', 10), SCHAS2, (STR, 7))
    ob.label('fresh')
    ob.c(2, 1)
    ob.cs(1, 'java.lang.Byte'); ob.stat(CLS, 'forName', 1, 1)         # v1 = Byte.class
    ob.c(5, 0)
    ob.e(0x23 | 3 << 8 | 2 << 12, TYPE('[Ljava/lang/Class;'))         # v3 = new Class[1]{String.class}
    ob.e(0x1c | 4 << 8, TYPE(STR)); ob.e(0x4d | 4 << 8, 3 | 5 << 8)
    ob.cs(4, 'decode'); ob.call(CLS, 'getMethod', 4, 1, 4, 3)         # v4 = Byte.decode(String)
    ob.e(0x23 | 3 << 8 | 2 << 12, TYPE('[Ljava/lang/Object;'))
    ob.cs(6, '1'); ob.e(0x4d | 6 << 8, 3 | 5 << 8)
    ob.c(6, 0); ob.call('Ljava/lang/reflect/Method;', 'invoke', 9, 4, 6, 3)   # v9 = Byte 1
    ob.e(0x22 | 6 << 8, TYPE(KEY)); ob.cs(10, PKG); ob.call(KEY, '<init>', None, 6, 10, 1, op=0x70)
    ob.call(BU, 'set', None, 8, 6, 9)
    ob.e(0x22 | 6 << 8, TYPE(KEY)); ob.cs(10, EXT); ob.e(0x1c | 12 << 8, TYPE('[I'))
    ob.call(KEY, '<init>', None, 6, 10, 12, op=0x70)
    ob.e(0x23 | 9 << 8 | 2 << 12, TYPE('[I')); ob.e(0x4b | 2 << 8, 9 | 5 << 8)   # v9 = {1}
    ob.call(BU, 'set', None, 8, 6, 9)
    ob.call(BU, 'build', 9, 8)                                        # v9 = session-parameter request
    ob.call(OBJ, 'getClass', 1, 13); ob.cs(10, RQN); ob.stat(CLS, 'forName', 10, 10)
    ob.e(0x23 | 3 << 8 | 2 << 12, TYPE('[Ljava/lang/Class;')); ob.e(0x4d | 10 << 8, 3 | 5 << 8)
    ob.cs(4, SSET); ob.call(CLS, 'getMethod', 4, 1, 4, 3)
    ob.e(0x23 | 3 << 8 | 2 << 12, TYPE('[Ljava/lang/Object;')); ob.e(0x4d | 9 << 8, 3 | 5 << 8)
    ob.call('Ljava/lang/reflect/Method;', 'invoke', None, 4, 13, 3)   # session.setSessionParameters(v9)
    ob.call(OBJ, 'getClass', 1, 13); ob.cs(2, STYPE); ob.c(3, 0)
    ob.e(0x23 | 4 << 8 | 3 << 12, TYPE('[Ljava/lang/Class;')); ob.call(CLS, 'getMethod', 5, 1, 2, 4)
    ob.e(0x23 | 4 << 8 | 3 << 12, TYPE('[Ljava/lang/Object;'))
    ob.call('Ljava/lang/reflect/Method;', 'invoke', 9, 5, 13, 4)        # v9 = Integer session type
    ob.msg(12, 10, ISLOG, (STR, 7), STLOG, ('Ljava/lang/Object;', 9))
    ob.label('end')
    # pc 30 dispatch: apply(SessionConfiguration, CameraDevice) from classes2 Lpmz;->d -> 6215 (in the try range)
    assert ao[30] == [0xd020, TYPE('[F')] and ao[0][0] & 255 == 0x33 and ao[4][0] & 255 == 0x38
    sc = A()
    sc.iof(0, 14, TYPE(CD)); sc.ifz(0, 'no'); sc.ifz(13, 'no')
    sc.cs(1, SCN); sc.stat(CLS, 'forName', 1, 1)
    sc.call(OBJ, 'getClass', 0, 13); sc.call(OBJ, 'equals', 0, 1, 0, kind=0); sc.ifz(0, 'no')
    sc.e(0x22 | 11 << 8, TYPE('Ljava/lang/StringBuilder;')); sc.call('Ljava/lang/StringBuilder;', '<init>', None, 11, op=0x70, sig='()V')
    sc.cs(0, 'X9U_015 session hook: '); sc.call('Ljava/lang/StringBuilder;', 'append', None, 11, 0, sig='(Ljava/lang/String;)Ljava/lang/StringBuilder;')
    sc.go(6215)
    sc.label('no')
    # 3x noise model (camera 4): before the 'noise' hook returns its Pair[] (pc 4774, every path)
    assert ao[4774] == [0x0311] and d.strings[ao[4164][1]] == 'noise'
    for pc in (4400, 4505, 4619, 4714):
        assert ao[pc][0] & 255 == 0x39 and pc + ao[pc][1] == 4774, pc
    # field ids in inserted code must be the NEW ids (this build adds a field: FREMAP). X9U_015 used the old ids ->
    # VerifyError 'STATISTICS_OIS_SAMPLES from Pair' at class load (DB, 23 Dec 12:31).
    FF, FS = p.FREMAP[ao[4647][1]], p.FREMAP[ao[4672][1]]
    assert ao[4647][0] == 0x6754 and ao[4672][0] == 0x6a54
    assert p.FIELDS[FF][2] == 'first' and p.FIELDS[FS][2] == 'second', (p.FIELDS[FF], p.FIELDS[FS])
    assert d.types[p.FIELDS[FF][0]] == 'Landroid/util/Pair;' and d.types[p.FIELDS[FS][0]] == 'Landroid/util/Pair;'
    nz = A()
    nz.skip_if_off(NZOFF, 'end', tmp=6)
    nz.prop(5, DEV, 7, 6); nz.cs(6, '4'); nz.call(OBJ, 'equals', 6, 6, 7, kind=0); nz.ifz(6, 'end')
    nz.e(0x19 | 0 << 8, 0x4020)                                       # v0 = 8.0  (S)
    nz.e(0x19 | 8 << 8, 0x4044)                                       # v8 = 40.0 (O)
    nz.prop(5, NZK, 7, 6); nz.ifz(7, 'lg'); nz.go('scale')
    nz.label('lg'); nz.cs(6, NZK); nz.call(MAP, 'put', None, 5, 6, 6, op=0x72); nz.log(NZLOG, 6)
    nz.label('scale')
    nz.e(0x21 | 2 << 8 | 3 << 12); nz.c(4, 0)
    nz.label('loop')
    nz.if2(0x35, 4, 2, 'end')
    nz.e(0x46 | 6 << 8, 3 | 4 << 8); nz.ifz(6, 'next')
    nz.e(0x54 | 7 << 8 | 6 << 12, FF); nz.cast(7, TYPE('Ljava/lang/Double;'))
    nz.call('Ljava/lang/Double;', 'doubleValue', 12, 7, kind=1); nz.e(0xcd | 12 << 8 | 0 << 12)
    nz.stat('Ljava/lang/Double;', 'valueOf', 7, 12, 13, sig='(D)Ljava/lang/Double;')
    nz.e(0x54 | 10 << 8 | 6 << 12, FS); nz.cast(10, TYPE('Ljava/lang/Double;'))
    nz.call('Ljava/lang/Double;', 'doubleValue', 12, 10, kind=1); nz.e(0xcd | 12 << 8 | 8 << 12)
    nz.stat('Ljava/lang/Double;', 'valueOf', 10, 12, 13, sig='(D)Ljava/lang/Double;')
    nz.e(0x22 | 6 << 8, TYPE('Landroid/util/Pair;')); nz.call('Landroid/util/Pair;', '<init>', None, 6, 7, 10, op=0x70)
    nz.e(0x4d | 6 << 8, 3 | 4 << 8)
    nz.label('next'); nz.e(0xd8 | 4 << 8, 4 | 1 << 8); nz.go('loop')
    nz.label('end')
    p.IN[ap] = {30: sc, 4774: nz, 1301: o, 3391: sm, 3404: sl, 5266: role(1, 2), 5594: role(0, 1), 5740: sk, 6349: rd, 6441: yu, 6215: ob}
    p.REPL[ap] = {1303: [0x3072, MPUT, 0x413], 3393: [0x3072, MPUT, 0x765], 2734: t379}

    # ================================================================== fire150
    fi = method(AC, 'fire150'); fo = ops(fi)
    assert fo[490] == [0x0222, TYPE(KEY)] and fo[492] == [0x031a, S('vivo.control.ai_highresolution')]
    assert fo[676] == [0x0612] and fo[634][1] == GETID
    f1 = A(); f1.go(676)
    assert fo[1640] == [0x0222, TYPE(KEY)] and fo[1642] == [0x031a, S('vivo.control.forceSensorMode')]
    assert fo[1705] == [0x001a, S('X96MANUALNS')] and fo[1702][1] == method(BU, 'set')
    q = A()
    q.call(CD, 'getId', 6, 14); q.c(4, 0)
    for cid, mode in (('2', 13), ('3', 5), ('4', 8), ('5', 25)):
        q.cs(5, cid); q.call(OBJ, 'equals', 5, 5, 6, kind=0); q.ifz(5, 'n' + cid); q.c(4, mode); q.go('set'); q.label('n' + cid)
    q.log(LNOID, 5); q.go(1705)
    q.label('set')
    q.e(0x22 | 2 << 8, TYPE(KEY)); q.cs(3, AG); q.e(0x1c | 5 << 8, TYPE('[I'))
    q.call(KEY, '<init>', None, 2, 3, 5, op=0x70)
    q.c(5, 1); q.e(0x23 | 3 << 8 | 5 << 12, TYPE('[I')); q.c(5, 0); q.e(0x4b | 4 << 8, 3 | 5 << 8)   # new int[]{mode}
    q.call(BU, 'set', None, 12, 2, 3)
    q.e(0x22 | 2 << 8, TYPE(KEY)); q.cs(3, QK); q.e(0x1c | 5 << 8, TYPE(INT))
    q.call(KEY, '<init>', None, 2, 3, 5, op=0x70)
    q.stat(INT, 'valueOf', 3, 4, sig='(I)' + INT); q.call(BU, 'set', None, 12, 2, 3)
    q.msg(5, 2, L1, ('I', 4), L2, (STR, 6))
    q.go(1705)
    # real-id AF checks -> roles
    assert fo[1713][1] == GETID and fo[1716] == [0x030c] and fo[1717] == [0x001a, S('3')]
    assert fo[1754][1] == GETID and fo[1757] == [0x030c] and fo[1758][0] & 255 == 0x6e
    assert fo[2022][1] == GETID and fo[2025] == [0x000c] and fo[2026] == [0x011a, S('5')]
    # 418c decision frame (vivo keys): off
    assert fo[3199] == [0x031a, S('x96_dec418_off.txt')] and fo[3205] == [0x0339, 3362 - 3205]
    dc = A(); dc.go(3362)
    p.IN[fi] = {490: f1, 1640: q, 1717: role(3, 0), 1758: role(3, 0), 2026: role(0, 1), 3199: dc}
    # VF policy ISO caps 3200 -> 12800 (X9U viewfinder runs at ISO 9000-16000)
    assert fo[1337] == [0x0813, 3200] and fo[1339][0] & 255 == 0x37 and fo[1414] == [0x0813, 3200] and fo[1416][0] & 255 == 0x37
    # burst 32 + 8 (Jacob's port); 358 sizing opt-in
    assert fo[2402] == [0x0413, 20] and fo[2406] == [0x031a, S(P20[0])] and fo[2410] == [0x031a, S(P20[1])]
    assert fo[2666] == [0x031a, S(BOFF)] and fo[2672][0] == 0x0339
    p.REPL[fi] = {1337: [0x0813, 12800], 1414: [0x0813, 12800], 2402: [0x0413, 32], 2672: [0x0338, fo[2672][1]]}

    # ================================================================== valid149, 209 caps
    va = method(AC, 'valid149'); vo = ops(va)
    assert vo[24] == [0x0313, 3200] and vo[26][0] & 255 == 0x36
    p.REPL[va] = {24: [0x0313, 12800]}
    for nm in ('balET209', 'balISO209'):
        mi = method(AC, nm); o2 = ops(mi)
        assert o2[24] == [0x001a, S('x96_iso_cap209_off.txt')] and o2[30][0] == 0x0039
        p.REPL[mi] = {30: [0x0029, o2[30][1]]}

    # ================================================================== tele shutter: 70 mm 1/50 s, 230 mm 1/125 s
    for nm, at2 in (('balET254', 454), ('balISO254', 364)):
        mi = method(AC, nm); o2 = ops(mi)
        assert o2[38][0] == 0x0617 and o2[41] == [0x021a, S('X96MANUALNS')]
        assert o2[at2][0] == 0x0431 and o2[at2][1] == 0x0a08                    # cmp-long v4, v8, v10 (v10 = cap)
        t = A(); real_is_5(t, 0, 2, 1, 't70'); wide32(t, 6, 8000000); t.go('k')
        t.label('t70'); wide32(t, 6, 20000000); t.label('k')
        b = A(); b.stat(SYS, 'getProperties', 3); real_is_5(b, 3, 4, 3, 'k'); wide32(b, 10, 8000000); b.label('k')
        p.IN[mi] = {41: t, at2: b}

    # ================================================================== 50 MP frames with the lens moving: skip
    ta = method(AC, 'takeInner150'); to = ops(ta)
    POLL = method('Ljava/util/concurrent/ConcurrentLinkedQueue;', 'poll')
    assert to[298] == [0x106e, POLL, 1] and to[301] == [0x020c] and to[306][1] == method(AC, 'map148') and to[310] == [0x0212]
    assert to[20] == [0x011a, S('X96Q')]
    X96C, PNG = 'LX96C;', 'Lpng;'
    b = A()
    b.skip_if_off(SKOFF, 'orig', tmp=2)
    b.cs(2, 'X96CB148'); b.call(MAP, 'get', 4, 0, 2, op=0x72); b.iof(5, 4, TYPE(X96C)); b.ifz(5, 'orig')
    b.cast(4, TYPE(X96C)); b.e(0x54 | 4 << 8 | 4 << 12, FI(X96C, 'full153'))
    b.cs(2, SKG); b.call(MAP, 'get', 5, 0, 2, op=0x72); b.if2(0x32, 5, 14, 'loop')
    b.call(MAP, 'put', None, 0, 2, 14, op=0x72)
    b.cs(2, SKN); b.c(6, 0); b.stat(INT, 'valueOf', 6, 6, sig='(I)' + INT); b.call(MAP, 'put', None, 0, 2, 6, op=0x72)
    b.cs(2, SKR); b.call(MAP, 'remove', None, 0, 2, op=0x72)
    b.label('loop')
    b.call('Ljava/util/concurrent/ConcurrentLinkedQueue;', 'poll', 5, 1); b.ifz(5, 310); b.cast(5, TYPE(PNG))
    b.cs(2, SKN); b.call(MAP, 'get', 6, 0, 2, op=0x72); b.cast(6, TYPE(INT)); b.call(INT, 'intValue', 7, 6, kind=0)
    b.c(8, 8); b.if2(0x35, 7, 8, 'accept')
    b.call(PNG, 'd', 8, 5, kind=1); b.stat(LNG, 'valueOf', 10, 8, 9, sig='(J)' + LNG)
    b.call(MAP, 'get', 11, 4, 10, op=0x72); b.ifz(11, 'accept'); b.cast(11, TYPE(RS))
    b.e(0x62 | 12 << 8, FI(RS, 'LENS_STATE')); b.call(RS, 'get', 12, 11, 12); b.ifz(12, 'dist')
    b.cast(12, TYPE(INT)); b.call(INT, 'intValue', 13, 12, kind=0); b.ifz(13, 'skip', 0x39)
    b.label('dist')
    b.e(0x62 | 12 << 8, FI(RS, 'LENS_FOCUS_DISTANCE')); b.call(RS, 'get', 12, 11, 12); b.ifz(12, 'accept')
    b.cast(12, TYPE(FLT)); b.call(FLT, 'floatValue', 13, 12, kind=0)
    b.cs(2, SKR); b.call(MAP, 'get', 6, 0, 2, op=0x72); b.ifz(6, 'setref')
    b.cast(6, TYPE(FLT)); b.call(FLT, 'floatValue', 6, 6, kind=0)
    b.e(0xa7 | 6 << 8, 13 | 6 << 8)                                            # v6 = focus - first focus
    b.cf(7, 0.05); b.e(0x2d | 8 << 8, 6 | 7 << 8); b.ifz(8, 'skip', 0x3c)
    b.e(0x7f | 6 << 8 | 6 << 12); b.e(0x2d | 8 << 8, 6 | 7 << 8); b.ifz(8, 'skip', 0x3c)
    b.go('accept')
    b.label('setref'); b.call(MAP, 'put', None, 0, 2, 12, op=0x72); b.go('accept')
    b.label('skip')
    b.call(PNG, 'close', None, 5)
    b.cs(2, SKN); b.call(MAP, 'get', 6, 0, 2, op=0x72); b.cast(6, TYPE(INT)); b.call(INT, 'intValue', 7, 6, kind=0)
    b.e(0xd8 | 7 << 8, 7 | 1 << 8); b.stat(INT, 'valueOf', 6, 7, sig='(I)' + INT); b.call(MAP, 'put', None, 0, 2, 6, op=0x72)
    b.cs(2, SKLOG); b.call(OBJ, 'toString', 3, 10); b.call(STR, 'concat', 2, 2, 3); b.stat(AC, 'lg', None, 2)
    b.go('loop')
    b.label('accept')
    b.stat(AC, 'map148', None, 15, 5); b.e(0x11 | 5 << 8)
    b.label('orig')
    p.IN[ta] = {298: b}

    # ================================================================== X96V.pv: no DCG, viewfinder OIS / EIS
    pv = method(V, 'pv'); po = ops(pv)
    BGET = method(BU, 'get')
    for at in (98, 437):
        assert po[at] == [0x206e, BGET, 0x26] and po[at + 3] == [0x0b0c] and po[at - 7][0] & 255 == 0x1a
    assert po[1448][0] & 255 == 0x62 and po[1443][0] & 255 == 0x32 and po[1446][0] & 255 == 0x33
    assert po[1421] == [0x061f, TYPE(BU)]
    oi = A()
    oi.skip_if_off(OISOFF, 'eis', tmp=0)
    oi.stat(SYS, 'getProperties', 0); oi.cs(1, DEV); oi.call(MAP, 'get', 8, 0, 1, op=0x72); oi.ifz(8, 'end')
    for cid in ('2', '4', '5'):
        oi.cs(1, cid); oi.call(OBJ, 'equals', 1, 1, 8, kind=0); oi.ifz(1, 'set', 0x39)
    oi.go('eis')
    oi.label('set')
    oi.c(1, 1); oi.stat(INT, 'valueOf', 1, 1, sig='(I)' + INT)
    oi.e(0x62 | 0 << 8, FI(RQ, 'LENS_OPTICAL_STABILIZATION_MODE')); oi.call(BU, 'set', None, 6, 0, 1)
    oi.stat(SYS, 'getProperties', 0); oi.cs(1, OISK); oi.call(MAP, 'get', 1, 0, 1, op=0x72); oi.ifz(1, 'olog')
    oi.go('eis')
    oi.label('olog'); oi.cs(1, OISK); oi.call(MAP, 'put', None, 0, 1, 1, op=0x72)
    oi.msg(0, 1, OISLOG, (OBJ, 8))
    oi.label('eis')
    # X9U_015: no viewfinder EIS (008-010 set PREVIEW_STABILIZATION on the 70 mm / 230 mm here)
    oi.label('end')
    p.IN[pv] = {1448: oi}
    p.REPL[pv] = {98: [0x0b12, 0, 0], 101: [0], 437: [0x0b12, 0, 0], 440: [0]}   # v11 = null: no DCG

    # ================================================================== rg: 445 UW distortion correction off
    rg = method(AC, 'rg'); ro = ops(rg)
    assert ro[274] == [0x001a, S('x96_uwldc445_off.txt')] and ro[280][0] == 0x0039
    p.REPL[rg] = {280: [0x0029, ro[280][1]]}

    # ================================================================== 283 column-stripe fix: opt-in
    st = method(AC, 'stripe283'); so = ops(st)
    assert so[10] == [0x001a, S(STOFF)] and so[16][0] == 0x0039
    p.REPL[st] = {16: [0x0038, so[16][1]]}

    # ================================================================== HDR+e plan frames on the OPPO
    def scale200(a, et, iso, tag):
        a.iof(1, et, TYPE(LNG)); a.ifz(1, 'k'); a.iof(1, iso, TYPE(INT)); a.ifz(1, 'k')
        a.cast(et, TYPE(LNG)); a.call(LNG, 'longValue', 4, et, kind=1)
        wide32(a, 10, 200000000); a.e(0x31 | 1 << 8, 4 | 10 << 8); a.ifz(1, 'k', 0x3d)          # ET <= 200 ms: keep
        a.cast(iso, TYPE(INT)); a.call(INT, 'intValue', 1, iso, kind=0)
        a.e(0x81 | 10 << 8 | 1 << 12); a.e(0xbd | 10 << 8 | 4 << 12)                              # v10 = ISO * ET
        wide32(a, 4, 200000000); a.e(0xbe | 10 << 8 | 4 << 12); a.e(0x84 | 1 << 8 | 10 << 12)      # / 200 ms -> int
        a.c(10, 12800); a.if2(0x37, 1, 10, 'ok'); a.e(0x01 | 1 << 8 | 10 << 12)
        a.label('ok')
        a.stat(INT, 'valueOf', iso, 1, sig='(I)' + INT); a.stat(LNG, 'valueOf', et, 4, 5, sig='(J)' + LNG)
        a.msg(10, 11, SCLOG + tag + ' ET=', (OBJ, et), ' ISO=', (OBJ, iso))
        a.label('k')
    br = method(AC, 'bracket149'); bo = ops(br)
    assert bo[134][1] == method(AC, 'clamp159') and bo[138][1] == method(AC, 'valid149') and bo[141] == [0x040b]
    assert bo[337][1] == method(AC, 'valid149') and bo[340] == [0x040b] and bo[622] == [0x0a13, 1600]
    l2 = A(); scale200(l2, 8, 9, 'long'); s1 = A(); scale200(s1, 6, 7, 'single')
    p.IN[br] = {138: l2, 337: s1}
    assert bo[227] == [0x0a16, 2] and bo[230][0] & 255 == 0x31 and bo[232][0] & 255 == 0x3c
    p.REPL[br] = {622: [0x0a13, 12800], 227: [0x0a16, 8]}
    cl = method(AC, 'clamp159'); co = ops(cl)
    assert co[4][0] == 0x0038
    p.REPL[cl] = {4: [0x0029, co[4][1]]}
    cp = method(AC, 'cap158'); cpo = ops(cp)
    assert cpo[52] == [0x011a, S('x96_teleiso367_off.txt')] and cpo[58][0] == 0x0139
    p.REPL[cp] = {58: [0x0029, cpo[58][1]]}

    # X9U_015: quad Sabre merge like MSL variant 0 (3x3, no colour plane fit, no edge stretch), guide unchanged
    sq = method(AC, 'sq217'); so = ops(sq)
    assert so[198][0] == 0x1071 and d.methods[so[198][1]][1] == 's' and so[198][2] == 1 and so[201] == [0x030a]
    assert so[191] == [0x11d6, 512] and so[194][0] == 0x1071 and d.methods[so[194][1]][1] == 'u'
    q5 = A()
    q5.e(0xdd | 0 << 8, 1 | 1 << 8); q5.ifz(0, 'qend')                    # and-int/lit8 v0, v1, 1 (hook enabled?)
    q5.skip_if_off(QOFF, 'qend', tmp=0)
    q5.e(0xd6 | 1 << 8 | 1 << 12, 704)                                   # or-int/lit16 v1, v1, 512|128|64
    q5.label('qend')
    p.IN[sq] = {198: q5}

    users = {mi for mi in d.codes for x in ops(mi).values() if x[0] & 255 == 0x1a and x[1] == S(old)}
    changed = set(p.IN) | set(p.REPL) | users
    p.HELPER = b''
    return bytes(p.build()), changed, (old, new)
