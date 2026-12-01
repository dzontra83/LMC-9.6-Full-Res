#!/usr/bin/env python3
"""X96_136 — dark-scene viewfinder AF / AE hold (vf_gen.py, class X96V): hooks Lplm.n (request builder before build), Lpmw.h (setRepeatingRequest), Lpmv.onCaptureCompleted (per-frame log + state machine); env HOLD=0 = diagnosis only. Previous: X96_135 — = X96_131 (front from the 12 MP mode, crop view x 1) + X96_134 Sabre MTK fix off at app start; X96_132 / X96_133 not included; front crop code without the build-time switch. Previous: X96_131 — noise model S x0.5 O x0.5 for merge 3 (GR), HDR+e in every mode and dark ZSL (stock ghosted, x0.30/x0.10 blocked); merge 1 ZSL keeps x0.30/x0.10. Previous: X96_130 — GR CFA 5 (Auto -> Quad) gated on X96SM (camera being built in Ltbt.x) instead of X96CAM (empty at app start, X96_128 gave GR plain Auto = purple). Previous: X96_128 — GR overrides (quad CFA, merge 3, MTK fix off) gated on a rear camera open (X96CAM) instead of X96K40 == "1" (Integer, never matched since X96_124); front window fixed at x=1 (127H). Previous: X96_127 — front: GCam window shifted inside the 4096x3072 frame (env X96SHIFT dx,dy; X96_126 was 0,0 = purple, wrong CFA phase). Previous: X96_126 — front camera HDR+: 4096x3072 frames handed to GCam as a 4080x3064 crop view (X96K) to match its active area (CheckPayloadBaseFrameSize); X96_125 static metadata change dropped (no effect). Previous: X96_124 — GR CFA override (acquire.hashCode = 5) only on the rear 50 MP session; front keeps its own CFA. Previous: X96_123 — = X96_122 with both phone fixes (equals outs 2, InterleavedImageU8.e pointer), new name so the old X96_122 file is not reinstalled by mistake. Previous: X96_122 — defringe + highlight stretch on the final RGB image (Linl.<init>, N.y); front keeps LMC merge / MTK fix in GR. Previous: X96_121 — diagnosis: log the RGB final-image callbacks (Lgbc / Liix / Liqj .f, Linl.<init>). Previous: X96_120 — defringe / stretch diagnosis: log at df entry and the exception if it fails. Previous: X96_119 — highlight stretch on GCam 9.6's final luma (p99.9 to 245, soft knee at 128). Previous: X96_118 — HDR+e floor only in dim light (viewfinder TET >= 10 ms @ ISO 100): bright HDR+e keeps GCam's plan (highlights). Previous: X96_117 — defringe stronger: strength 2 by default, hue ramp full from chroma 4 (was 10). Previous: X96_116 — GR also turns LMC's Sabre MTK fix (lib_merge3_sabre_fix_key) off: RamPatcher.NoiseModelLock. Previous: X96_115 — GR without our QSC (N.c), quad RAW straight to GCam as RAW10. Previous: X96_114 — merge 3 (GR) gets the stock noise model too; log when the stock model is used. Previous: X96_113 — GR forces merge 3 (Lmod/add.merge_method_set: acquire.equals -> override 3); RAW10 only under merge 3 (ER / SR on merge 1 get RAW16 again). Previous: X96_112 — dark ZSL (viewfinder exposure kept, X96ZH) gets the stock noise model; RAW10 pack clips at 1023. Previous: X96_111 — frames to GCam as packed RAW10 (in place; X96R / X96Q wrappers) for merge3 / Sabre (uint8 base_frame). Previous: X96_110 — GR: per-colour auto QSC applied in place on each quad frame before GCam (N.c). Previous: X96_109 — file name suffix _9.6-ER / _9.6-SR / _9.6-GR (GCam file-name formatter, 50 MP). Previous: X96_108 — panel switch saves with commit (setKeyStringSync) before the restart. Previous: X96_107 — panel switch restarts the camera; CFA hook merged into the existing Ltbt.x patch (X96_106 replaced it, losing the 50 MP static metadata). Previous: X96_106 — global ER / SR / GR switch on the LMC swipe-down panel (its Save button; pref key quick_save 0/1/2), GCam CFA follows. Previous: X96_105 — 3-way ER / SR / GR switch = LMC per-lens Sensor bayer pattern (0 ER, 1-4 SR, 5-9 GR). Previous: X96_104 — MSL method test: quad RAW frames to GCam unchanged (QPASS=1), GCam remosaics after the merge. Previous: X96_103 — HDR+e exposure floor 0.5 x viewfinder TET (ISO raised, max 3200), GCam told the real exposure. Previous: X96_102 — ZSL with the viewfinder exposure kept: metadata = ISO clamp only (delivered / requested ISO), like HDR+e. Previous: X96_101 — HDR+e frame metadata: only the ISO clamp (delivered / plan ISO); X96_100 compared with the replaced HDR+e frame (x0.15 .. x1.97, noisy). Previous: X96_100 — HDR+e frame metadata at our delivered TET too (plan ISO above the 50 MP HAL limit 3200). Previous: X96_099 — ZSL with the viewfinder exposure kept (dark / above plan): frame metadata gain at our delivered TET (tele dark: ISO 3200 delivered vs 12800 in the ZSL frame -> noise model 4x too high, ghosts). Previous: X96_098 — green equilibration on each remosaiced frame (per-region Gr - Gb offset removed, dithered) at finish. Previous: X96_097 — auto QSC measured per colour (R / G / B blocks, every block; was red blocks only): green sub-pixels no longer over-corrected (Gr / Gb grid). Previous: X96_096 — UW (camera 4): per-shot auto quad sensitivity correction like main / tele, the measured two-point UW table only as fallback (owner: 2x2 pattern on flat UW areas). Previous: X96_093 — defringe (purple / green fringes) on GCam's final YUV before the JPEG (env DFS = strength, default 1). Previous: X96_092 — ZSL: GCam PSL plan above the viewfinder exposure (> x1.0) -> viewfinder exposure kept (8.3 rule; fixes the occasional blown shot right after a lens switch). Previous: X96_091 — ZSL burst at the PSL plan (x1.0, like 8.3; was x0.7) + 50 MP ZSL noise model S x0.30 O x0.10 (P387 calibration; was x0.5 / x0.5). Previous: X96_090 — key40 follows the camera at openCamera: rear 50 MP -> 1, front / 12 MP -> 0 (front pink fix). Previous: X96_089 — front camera: non-rear session drops the rear session state (no 50 MP burst / 3 s waits / 50 MP noise model / HDR cap on the front). Previous: X96_088 — digital zoom output size: zoom >= 1.42 -> 5792x4344 (25 MP), >= 2.4 -> 4096x3072 (12.6 MP), on the shot ShotParams (Lila.M). Previous: X96_084 — camera 9 extLensInfo also in 12 MP (session). Previous: X96_083 — camera 9: vivo.control.extLensInfo {1,200,2} on session / requests / burst (teleconverter mode). Previous: X96_081 — camera 9 (repeated tele, teleconverter button) gets the 50 MP session, requests and static metadata like tele 5. Previous: X96_080 — ZSL 0.5 stop under the PSL plan (x0.7; 079 one stop = 1.8x digital gain, soft texture). Previous: X96_079 — ZSL burst 1 stop under the PSL plan (blown highlights). Previous: X96_078 — gate0 fix (key40 0 in 12 MP). Previous: X96_077 — clean 12 MP mode (no RAW16 50 MP stream, no vivo keys, key40 0), 12 in-flight captures as one captureBurst. Previous: X96_076 — Resolution toggle follows the static metadata, restart on change. Base: LMC 9.6: 50 MP RAW16 reader in the back camera session (no capture yet). On the original LMC 9.6 APK.

classes3.dex  pairip SignatureCheck.verifyIntegrity -> return (X96_001)
classes4.dex  LMC/c2a.getC2apiPref: Class.forName("acquire").newInstance() -> Runnable.run() (probe, once)
classes2.dex  Lpmz.d (SessionConfiguration) after the OutputConfiguration list is built, and Lpmz.g (both branches,
              createCustomCaptureSession / createCaptureSessionByOutputConfigurations):
              list = ((BiFunction) Class.forName("acquire").newInstance()).apply(cameraDevice, list)
classes5.dex  helper `acquire` (helper_gen.py): key40 = 1 + RAW16 8192x6144 reader for camera "0", frame log.
"""
import sys, os, zipfile, hashlib, struct, zlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, '../P352'), os.path.join(HERE, '../P149A'), os.path.join(HERE, '../P149B'),
                os.path.join(HERE, '../P163'), os.path.join(HERE, '../../tools/dex')]
from dex import Dex
from dexpatch import Code, insert, check, relocate
import helper_gen

def mid(d, cls, name, proto):
    r = [i for i in range(len(d.methods)) if d.mname(i) == '%s->%s%s' % (cls, name, proto)]
    assert len(r) == 1, (cls, name, r); return r[0]

def fix_hdr(out):
    out[12:32] = hashlib.sha1(out[32:]).digest()
    struct.pack_into('<I', out, 8, zlib.adler32(bytes(out[12:])) & 0xffffffff)

def ids(d):
    return dict(fn=mid(d, 'Ljava/lang/Class;', 'forName', '(Ljava/lang/String;)Ljava/lang/Class;'),
                ni=mid(d, 'Ljava/lang/Class;', 'newInstance', '()Ljava/lang/Object;'), s=d.strings.index('acquire'))

def patch_c3(raw):
    open('/tmp/_x96c3.dex', 'wb').write(raw); d = Dex('/tmp/_x96c3.dex'); I = ids(d)
    m = mid(d, 'Lcom/pairip/SignatureCheck;', 'verifyIntegrity', '(Landroid/content/Context;)V'); c = Code(raw, d.code[m])
    insert(c, 0, lambda base, na: [0x000e]); check(c); new = {m: c.build()}
    # X96_076: AeShotParams.g(F)V (v2 this, v3 ev; v0/v1 written at pc 0 before any read): at entry
    #   v3 = ((Float) helper.apply(this, Float.valueOf(v3))).floatValue()
    m2 = mid(d, 'Lcom/google/googlex/gcam/AeShotParams;', 'g', '(F)V'); c2 = Code(raw, d.code[m2])
    assert c2.regs == 4 and c2.ins == 2 and c2.w[0] & 0xff == 0x53, [hex(x) for x in c2.w]
    fvo = mid(d, 'Ljava/lang/Float;', 'valueOf', '(F)Ljava/lang/Float;'); fvl = mid(d, 'Ljava/lang/Float;', 'floatValue', '()F')
    ap = mid(d, 'Ljava/util/function/BiFunction;', 'apply', '(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;')
    tBF = d.types.index('Ljava/util/function/BiFunction;'); tFl = d.types.index('Ljava/lang/Float;')
    blk = [0x1071, fvo, 3, 0x000c,
           0x1a | 1 << 8, I['s'], 0x1071, I['fn'], 1, 0x010c, 0x106e, I['ni'], 1, 0x010c, 0x011f, tBF,
           0x3072, ap, 1 | 2 << 4 | 0 << 8, 0x000c,
           0x001f, tFl, 0x106e, fvl, 0, 0x030a]
    insert(c2, 0, lambda base, na: blk); check(c2); c2.outs = max(c2.outs, 3); new[m2] = c2.build()
    out = bytearray(relocate(raw, new)); fix_hdr(out); return bytes(out)

def patch_c4(raw):
    open('/tmp/_x96c4.dex', 'wb').write(raw); d = Dex('/tmp/_x96c4.dex'); I = ids(d)
    m = mid(d, 'LMC/c2a;', 'getC2apiPref', '(Lpic;I)Lpic;'); c = Code(raw, d.code[m])
    assert c.regs == 15 and c.ins == 2
    run = mid(d, 'Ljava/lang/Runnable;', 'run', '()V'); t = d.types.index('Ljava/lang/Runnable;')
    insert(c, 0, lambda base, na: [0x001a, I['s'], 0x1071, I['fn'], 0, 0x000c, 0x106e, I['ni'], 0, 0x000c, 0x001f, t, 0x1072, run, 0])
    check(c); c.outs = max(c.outs, 1); new = {m: c.build()}
    # X96_106: LMC swipe-down panel (Lmod/custom/OptionsButton): its 'Save' button (tag 10) becomes the global
    #   remosaic switch. Label = new acquire().toString() ('ER' / 'SR' / 'GR'); click = pref 'quick_save' 0 -> 1 -> 2 -> 0
    #   (Pref.MenuValue / setMenuValue), then the popup is rebuilt.
    fn, ni = I['fn'], I['ni']; sa = I['s']; sq = d.strings.index('quick_save')
    ts = mid(d, 'Ljava/lang/Object;', 'toString', '()Ljava/lang/String;')
    MV = mid(d, 'Lmod/Fix/Pref;', 'MenuValue', '(Ljava/lang/String;)I'); SMV = mid(d, 'Lmod/Fix/Pref;', 'setKeyStringSync', '(Ljava/lang/String;Ljava/lang/String;)V')   # X96_108: commit() (apply() was lost in the restart: log 5f160295 stayed GR)
    VO = mid(d, 'Ljava/lang/String;', 'valueOf', '(I)Ljava/lang/String;')
    DPM = mid(d, 'Lmod/custom/OptionsButton;', 'dismissPopupMenu', '()V'); SPM = mid(d, 'Lmod/custom/OptionsButton;', 'showPopupMenu', '()V')
    HMA = mid(d, 'Lmod/custom/OptionsButton;', 'handleMenuAction', '(I)V')
    # X96_107: mode change -> camera restart as LMC's own panel switches do (camera_fast_restart = 1; Lmod/add.onRestart())
    FR = [i for i, f in enumerate(d.fields) if f[0] == 'Lmod/add;' and f[2] == 'camera_fast_restart']; assert len(FR) == 1; FR = FR[0]
    ORS = mid(d, 'Lmod/add;', 'onRestart', '()I')
    m = mid(d, 'Lmod/custom/OptionsButton;', 'createPopupContent', '()Landroid/view/View;'); c = Code(raw, d.code[m])
    assert c.w[741] == 0x1a | 9 << 8 and c.w[742] == sq and c.w[750] == 0x090c, [hex(x) for x in c.w[741:752]]
    insert(c, 751, lambda base, na: [0x1a | 11 << 8, sa, 0x1071, fn, 11, 0x0c | 11 << 8, 0x106e, ni, 11, 0x0c | 11 << 8,
                                     0x106e, ts, 11, 0x0c | 9 << 8])
    check(c); new[m] = c.build()
    m = mid(d, 'Lmod/custom/OptionsButton;', 'onClick', '(Landroid/view/View;)V'); c = Code(raw, d.code[m])
    assert c.regs == 12 and c.ins == 2 and c.w[43] == 0x2070 and c.w[44] == HMA, [hex(x) for x in c.w[40:47]]
    def blk(base, na):
        b = [0x13 | 1 << 8, 10, 0x33 | (0 | 1 << 4) << 8, 0, 0x1a, sq, 0x1071, MV, 0, 0x0a | 1 << 8,
             0xd8 | 1 << 8, 1 | 1 << 8, 0x12 | 2 << 8 | 3 << 12, 0x34 | (1 | 2 << 4) << 8, 3, 0x12 | 1 << 8,
             0x1071, VO, 1, 0x0c | 1 << 8, 0x2071, SMV, 0 | 1 << 4,
             0x12 | 2 << 8 | 1 << 12, 0x67 | 2 << 8, FR, 0x0071, ORS, 0, 0x106e, DPM, 10, 0x0e]
        assert len(b) == 33
        b[3] = (na(43) - (base + 2)) & 0xffff
        return b
    insert(c, 43, blk); check(c); c.outs = max(c.outs, 2); new[m] = c.build()
    print('X96_106 panel switch: OptionsButton.createPopupContent / onClick')
    # X96_113: Lmod/add.merge_method_set(ShotParams): GR on 50 MP (new acquire().equals(..)) -> v0 = 3 and on to the
    #   override set (pc 65); otherwise LMC's own code (pref_merge_key, auto)
    EQ = mid(d, 'Ljava/lang/Object;', 'equals', '(Ljava/lang/Object;)Z')
    m = mid(d, 'Lmod/add;', 'merge_method_set', '(Lcom/google/googlex/gcam/ShotParams;)V'); c = Code(raw, d.code[m])
    assert c.regs == 4 and c.ins == 1 and c.w[65] == 0x3153, [hex(x) for x in c.w[60:70]]
    def mblk(base, na):
        b = [0x001a, I['s'], 0x1071, fn, 0, 0x000c, 0x106e, ni, 0, 0x000c, 0x206e, EQ, 0x0000, 0x000a,
             0x0038, 0, 0x3012, 0x0029, 0]
        b[15] = (na(0) - (base + 14)) & 0xffff; b[18] = (na(65) - (base + 17)) & 0xffff
        return b
    insert(c, 0, mblk); check(c); c.outs = max(c.outs, 2); new[m] = c.build()
    print('X96_113 GR -> merge 3: Lmod/add.merge_method_set')
    # X96_116: Lcom/RamPatcher.NoiseModelLock: after MenuValueLens('lib_merge3_sabre_fix_key') (pc 14 move-result v0)
    #   GR on 50 MP (new acquire().equals(..)) -> v0 = 0: the dpeasant3 bytes go back to stock (merge 3 artifacts on
    #   motion with the fix on; merge 1 needs it, so other modes keep the pref)
    m = mid(d, 'Lcom/RamPatcher;', 'NoiseModelLock', '()V'); c = Code(raw, d.code[m])
    sf = d.strings.index('lib_merge3_sabre_fix_key')
    assert c.regs == 5 and c.w[9] == 0x001a and c.w[10] == sf and c.w[14] == 0x000a and (c.w[15] & 0xff) == 0x38, [hex(x) for x in c.w[9:17]]
    def sblk(base, na):
        b = [0x011a, I['s'], 0x1071, fn, 1, 0x010c, 0x106e, ni, 1, 0x010c, 0x206e, EQ, 0x0011, 0x010a,
             0x0138, 0, 0x0012]
        b[15] = (na(15) - (base + 14)) & 0xffff
        return b
    insert(c, 15, sblk); check(c); c.outs = max(c.outs, 2); new[m] = c.build()
    print('X96_116 GR -> Sabre MTK fix off: Lcom/RamPatcher.NoiseModelLock')
    out = bytearray(relocate(raw, new)); fix_hdr(out); return bytes(out)

def entry_run(d, raw, cls, name, proto, I, tmp=0, pre=None):
    """Class.forName("acquire").newInstance() -> Runnable.run() at method entry (locals are free there).
    pre(c): X96_090, more insertions in the same method at its original pcs (done first)."""
    m = mid(d, cls, name, proto); c = Code(raw, d.code[m]); assert c.regs - c.ins > tmp, (cls, name)
    if pre: pre(c)
    run = mid(d, 'Ljava/lang/Runnable;', 'run', '()V'); t = d.types.index('Ljava/lang/Runnable;')
    insert(c, 0, lambda base, na: [0x1a | tmp << 8, I['s'], 0x1071, I['fn'], tmp, 0x0c | tmp << 8, 0x106e, I['ni'], tmp,
                                   0x0c | tmp << 8, 0x1f | tmp << 8, t, 0x1072, run, tmp])
    check(c); c.outs = max(c.outs, 1); return m, c.build()

def patch_c1(raw):
    """classes.dex has no Class.newInstance id: forName("acquire").getDeclaredConstructor(null).newInstance(null)."""
    open('/tmp/_x96c1.dex', 'wb').write(raw); d = Dex('/tmp/_x96c1.dex')
    fn = mid(d, 'Ljava/lang/Class;', 'forName', '(Ljava/lang/String;)Ljava/lang/Class;')
    gdc = mid(d, 'Ljava/lang/Class;', 'getDeclaredConstructor', '([Ljava/lang/Class;)Ljava/lang/reflect/Constructor;')
    cni = mid(d, 'Ljava/lang/reflect/Constructor;', 'newInstance', '([Ljava/lang/Object;)Ljava/lang/Object;')
    run = mid(d, 'Ljava/lang/Runnable;', 'run', '()V'); t = d.types.index('Ljava/lang/Runnable;'); s = d.strings.index('acquire')
    m = mid(d, 'Lffw;', 'handleMessage', '(Landroid/os/Message;)V'); c = Code(raw, d.code[m]); assert c.regs - c.ins > 1
    insert(c, 0, lambda base, na: [0x001a, s, 0x1071, fn, 0, 0x000c, 0x0112, 0x206e, gdc, 0x0010, 0x000c,
                                   0x206e, cni, 0x0010, 0x000c, 0x001f, t, 0x1072, run, 0])
    check(c); c.outs = max(c.outs, 2); cb = c.build()
    new = {m: cb}
    # X96_010: Lhwy.t(Lpge) 'createHdrPlusFrame' (every HDR+ burst frame -> Ltcv{RawWriteView, FrameMetadata, gain map,
    #   release}): after pc 31 (v3 = frame Lprw) v3 = helper.apply("createHdrPlusFrame", v3) -> a 50 MP Lpng (the
    #   helper closes the original; GCam's release Runnable closes ours). v5..v7 are free there (v5 set at pc 32).
    bf = mid(d, 'Ljava/util/function/BiFunction;', 'apply', '(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;')
    tBF = d.types.index('Ljava/util/function/BiFunction;'); tPRW = d.types.index('Lprw;'); sH = d.strings.index('createHdrPlusFrame')
    # X96_012: the HDR+ payload frames go through Lila.n (leo.a -> ila.n, ~7 per shot; v34 converted at pc 374,
    #   closed at pc 551): entry v34 = apply("createHdrPlusFrame", v34)
    m2 = mid(d, 'Lila;', 'n', '(Linb;Lpnx;ILpro;Lsxd;Lprw;Lprw;Lrss;Lpro;)V'); c2 = Code(raw, d.code[m2])
    assert c2.regs == 38 and c2.ins == 10 and c2.w[10] == 0x0508 and c2.w[11] == 34, [hex(x) for x in c2.w[8:12]]
    insert(c2, 0, lambda base, na: [0x001a, s, 0x1071, fn, 0, 0x000c, 0x0112, 0x206e, gdc, 0x0010, 0x000c,
                                    0x206e, cni, 0x0010, 0x000c, 0x001f, tBF, 0x011a, sH, 0x0208, 34,
                                    0x3072, bf, 0x0210, 0x020c, 0x021f, tPRW, 0x2208, 2])
    check(c2); c2.outs = max(c2.outs, 3); new[m2] = c2.build()
    # X96_016: Lila.d(Lprw, Lpro, Z, Lpck) entry (the ZSL frame GCam plans the burst from, just before the shutter):
    #   helper.apply("ISO", v12 Lpro) stores its exposure time + ISO for the 50 MP requests (result dropped)
    sI = d.strings.index('ISO')
    m3 = mid(d, 'Lila;', 'd', '(Lprw;Lpro;ZLpck;)Lilt;'); c3 = Code(raw, d.code[m3])
    assert c3.regs == 15 and c3.ins == 5
    insert(c3, 0, lambda base, na: [0x001a, s, 0x1071, fn, 0, 0x000c, 0x0112, 0x206e, gdc, 0x0010, 0x000c,
                                    0x206e, cni, 0x0010, 0x000c, 0x001f, tBF, 0x011a, sI, 0x3072, bf, 0 | 1 << 4 | 12 << 8])
    check(c3); c3.outs = max(c3.outs, 3); new[m3] = c3.build()
    # X96_076: GCam's own 50 MP mode never starts: Ljqb.c() ("high-res capture active") always false. The Resolution
    #   toggle (pref_capture_resolution) keeps working in the UI and is read by our helper (acquire.on()) as the 12/50 switch.
    mq = mid(d, 'Ljqb;', 'c', '()Z'); cq = Code(raw, d.code[mq]); assert cq.regs >= 1
    insert(cq, 0, lambda base, na: [0x0012, 0x000f]); check(cq); new[mq] = cq.build()
    # X96_076: Liim.a (BuildPayloadBurstSpecOptions for every HDR+ shot): before max_frame_count_set at pc 264
    #   v1 = ((Integer) helper.apply("max_hdr_plus_burst_frame_count", Integer.valueOf(v1))).intValue()
    #   (logged; 50 MP HDR+e -> LMC's HDR+e frames, max 15). v5..v7 are written before any read after pc 264.
    mm = mid(d, 'Liim;', 'a', '()Lcom/google/googlex/gcam/BuildPayloadBurstSpecOptions;'); cm = Code(raw, d.code[mm])
    assert cm.regs == 11 and cm.ins == 1 and cm.w[264] == 0x0353 and cm.w[266] == 0x4071, [hex(x) for x in cm.w[262:268]]
    ivo1 = mid(d, 'Ljava/lang/Integer;', 'valueOf', '(I)Ljava/lang/Integer;'); ivl1 = mid(d, 'Ljava/lang/Integer;', 'intValue', '()I')
    tI = d.types.index('Ljava/lang/Integer;'); sMF = d.strings.index('max_hdr_plus_burst_frame_count')
    insert(cm, 264, lambda base, na: [0x1071, ivo1, 1, 0x050c,
                                      0x1a | 6 << 8, s, 0x1071, fn, 6, 0x060c, 0x0712, 0x206e, gdc, 0x0076, 0x060c,
                                      0x206e, cni, 0x0076, 0x060c, 0x061f, tBF, 0x1a | 7 << 8, sMF,
                                      0x3072, bf, 6 | 7 << 4 | 5 << 8, 0x050c, 0x051f, tI, 0x106e, ivl1, 5, 0x010a])
    check(cm); cm.outs = max(cm.outs, 3); new[mm] = cm.build()
    # X96_088: Lila.M (HDR+ ShotParams for the shot) before return-object v6: helper.apply(v6, v6) -> zs(ShotParams) sets
    #   the shot's AeShotParams target_width / height (final photo size) from the digital zoom (needs the zx lib resample)
    mz = mid(d, 'Lila;', 'M', '(FILkvu;IZZZLrss;ZZZLpro;Lpnx;JFLioy;ZZ)Lcom/google/googlex/gcam/ShotParams;'); cz = Code(raw, d.code[mz])
    assert cz.w[2005] == 0x0611, hex(cz.w[2005])
    insert(cz, 2005, lambda base, na: [0x001a, s, 0x1071, fn, 0, 0x000c, 0x0112, 0x206e, gdc, 0x0010, 0x000c,
                                       0x206e, cni, 0x0010, 0x000c, 0x001f, tBF, 0x3072, bf, 0 | 6 << 4 | 6 << 8])
    check(cz); cz.outs = max(cz.outs, 3); new[mz] = cz.build()
    # X96_120: 9.6's final YuvImage goes through Liiw.a ('YuvCallback', Lilr from Limy.a), not Lkfz.c / Lkhc.a (no
    #   X96_093 line in any log): entry v4 = yuv -> apply(yuv, yuv) -> df (defringe + X96_119 stretch). v0 / v1 free.
    m = mid(d, 'Liiw;', 'a', '(Linb;Lcom/google/googlex/gcam/YuvImage;Lcom/google/googlex/gcam/ShotMetadata;)V'); c = Code(raw, d.code[m])
    assert c.regs == 6 and c.ins == 4 and not c.tries, (c.regs, c.ins)
    insert(c, 0, lambda base, na: [0x001a, s, 0x1071, fn, 0, 0x000c, 0x0112, 0x206e, gdc, 0x0010, 0x000c,
                                   0x206e, cni, 0x0010, 0x000c, 0x001f, tBF, 0x3072, bf, 0x0440])
    check(c); c.outs = max(c.outs, 3); new[m] = c.build()
    print('X96_120 defringe hook: Liiw.a (YuvCallback)')
    # X96_121: diagnosis - log the final-image callbacks (InterleavedImageU8 RGB path): apply("image", img) at entry
    sIMG = d.strings.index('image')
    for cls_, nm_, proto_, ir in (('Lgbc;', 'f', '(Linb;Lcom/google/googlex/gcam/InterleavedImageU8;Lcom/google/googlex/gcam/ShotMetadata;)V', -2),
                                  ('Liix;', 'f', '(Linb;Lcom/google/googlex/gcam/InterleavedImageU8;Lcom/google/googlex/gcam/ShotMetadata;)V', -2),
                                  ('Liqj;', 'f', '(Linb;Lcom/google/googlex/gcam/InterleavedImageU8;Lcom/google/googlex/gcam/ShotMetadata;)V', -2)):
        m = mid(d, cls_, nm_, proto_); c = Code(raw, d.code[m]); r = c.regs + ir; assert c.regs - c.ins >= 2 and r < 16
        insert(c, 0, lambda base, na, r=r: [0x001a, s, 0x1071, fn, 0, 0x000c, 0x0112, 0x206e, gdc, 0x0010, 0x000c,
                                            0x206e, cni, 0x0010, 0x000c, 0x001f, tBF, 0x011a, sIMG, 0x3072, bf, 0x0010 | r << 8])
        check(c); c.outs = max(c.outs, 3); new[m] = c.build()
    m = [k for k in d.code if d.mname(k).startswith('Linl;-><init>(Lcom/google/googlex/gcam/InterleavedImageU8;')]; assert len(m) == 1; m = m[0]
    c = Code(raw, d.code[m]); assert c.regs == 23 and c.ins == 20
    insert(c, 0, lambda base, na: [0x001a, s, 0x1071, fn, 0, 0x000c, 0x0112, 0x206e, gdc, 0x0010, 0x000c,
                                   0x206e, cni, 0x0010, 0x000c, 0x001f, tBF, 0x011a, sIMG, 0x3072, bf, 0x0410,
                                   0x0538, 0x0005, 0x3072, bf, 0x0550])   # X96_122: + apply(yuv, yuv) for the YuvImage (v5)
    check(c); c.outs = max(c.outs, 3); new[m] = c.build()
    print('X96_122 final image hooks: Lgbc.f, Liix.f, Liqj.f, Linl.<init> (RGB + YuvImage)')
    out = bytearray(relocate(raw, new)); fix_hdr(out); return bytes(out)

def patch_c2(raw):
    open('/tmp/_x96c2.dex', 'wb').write(raw); d = Dex('/tmp/_x96c2.dex'); I = ids(d)
    ap = mid(d, 'Ljava/util/function/BiFunction;', 'apply', '(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;')
    tBF = d.types.index('Ljava/util/function/BiFunction;'); tL = d.types.index('Ljava/util/List;')
    def hook(tmp, dev, lst):       # lst = ((BiFunction) new acquire).apply(dev, lst); tmp clobbered
        return [0x1a | tmp << 8, I['s'], 0x1071, I['fn'], tmp, 0x0c | tmp << 8, 0x106e, I['ni'], tmp, 0x0c | tmp << 8,
                0x1f | tmp << 8, tBF, 0x3072, ap, tmp | dev << 4 | lst << 8, 0x0c | lst << 8, 0x1f | lst << 8, tL]
    new = {}
    # Lpmz.d(Lprr;): v6 this, v7 prr; pc 12 invoke-static Lrgw.M -> pc 15 move-result-object v2 (outputs);
    # v3 / v4 are written right after (free); camera device = iget-object Lpmz.a (field from pc 60)
    m = mid(d, 'Lpmz;', 'd', '(Lprr;)V'); c = Code(raw, d.code[m])
    assert c.regs == 8 and c.w[15] == 0x020c and (c.w[16] & 0xff) == 0x54, [hex(x) for x in c.w[12:18]]
    k = [i for i in range(len(c.w) - 1) if c.w[i] == (0x54 | 6 << 8 | 6 << 12)]
    assert len(k) == 1; fA = c.w[k[0] + 1]
    def info(tmp, a0, a1):      # ((BiFunction) new acquire).apply(a0, a1), result dropped
        return [0x1a | tmp << 8, I['s'], 0x1071, I['fn'], tmp, 0x0c | tmp << 8, 0x106e, I['ni'], tmp, 0x0c | tmp << 8,
                0x1f | tmp << 8, tBF, 0x3072, ap, tmp | a0 << 4 | a1 << 8]
    insert(c, 16, lambda base, na: info(3, 7, 2) + [0x54 | 4 << 8 | 6 << 12, fA] + hook(3, 4, 2)); check(c); new[m] = c.build()
    # X96_090: before CameraManager.openCamera: helper.apply("open", cameraId) sets key40 for that camera
    #   Lpee.b pc 27 (v6 / v10 / v11 are written at 27..31 before any read): v10 = this.a (id)
    so = d.strings.index('open'); tSTRd = d.types.index('Ljava/lang/String;')
    fPa = [i for i in range(len(d.fields)) if d.fname(i) == 'Lpee;->a:Ljava/lang/String;'][0]
    def pre_pee(c):
        assert c.w[27] == (0x54 | 6 << 8 | 7 << 12) and c.w[29] == (0x54 | 10 << 8 | 7 << 12), [hex(x) for x in c.w[27:31]]
        insert(c, 27, lambda base, na: [0x54 | 10 << 8 | 7 << 12, fPa, 0x1a | 11 << 8, so] + info(6, 11, 10)); check(c); c.outs = max(c.outs, 3)
    #   Lrbh.z pc 218 (v6 / v11 written at 221 / 225 before any read; v12 = id, the openCamera argument)
    def pre_rbh(c):
        assert c.w[218] & 0xff == 0x71 and c.w[221] == (0x0c | 6 << 8) and (c.w[225] & 0xff) == 0x1a and (c.w[225] >> 8) == 11, [hex(x) for x in c.w[218:228]]
        insert(c, 218, lambda base, na: [0x1a | 11 << 8, so] + info(6, 11, 12)); check(c); c.outs = max(c.outs, 3)
    # X96_006: Lpne.onConfigured / onConfigureFailed rewritten with 2 more registers: log, then the original body
    #   (regs 2 -> 4: this v2, session v3)
    for nm, tag, cbm in (('onConfigured', 'onConfigured', 'f'), ('onConfigureFailed', 'onConfigureFailed', 'e')):
        m = mid(d, 'Lpne;', nm, '(Landroid/hardware/camera2/CameraCaptureSession;)V'); c = Code(raw, d.code[m])
        assert c.regs == 2 and c.ins == 2 and len(c.w) == 10 and not c.tries, (nm, c.regs, len(c.w))
        fa, ma, mf = c.w[1], c.w[3], c.w[7]
        c.w = (info(0, 1, 3) if False else
               [0x001a, I['s'], 0x1071, I['fn'], 0, 0x000c, 0x106e, I['ni'], 0, 0x000c, 0x001f, tBF,
                0x011a, d.strings.index(tag), 0x3072, ap, 0 | 1 << 4 | 3 << 8]
               + [0x54 | 0 << 8 | 2 << 12, fa, 0x1071, ma, 3, 0x010c, 0x206e, mf, 0x0010, 0x000e])
        c.regs = 4; c.debug = 0; c.outs = 3; check(c); new[m] = c.build()
    # Lpmv.onCaptureFailed (regs 4 = params): rewritten with regs 6 (this v2, session v3, request v4, failure v5)
    m = mid(d, 'Lpmv;', 'onCaptureFailed', '(Landroid/hardware/camera2/CameraCaptureSession;Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/CaptureFailure;)V')
    c = Code(raw, d.code[m]); w = c.w
    assert c.regs == 4 and c.ins == 4 and len(w) == 21 and c.tries == [[0, 15, 0]] and c.handlers == [[[], 16]]
    assert [w[0], w[2], w[4], w[6], w[7], w[9], w[11], w[12], w[14], w[15], w[16], w[17], w[19], w[20]] == \
        [0x54, 0x122, 0x2070, 0x21, 0x222, 0x2070, 0x32, 0x306e, 0x210, 0xe, 0xd, 0x1071, 0, 0xe], [hex(x) for x in w]
    blk = [0x001a, I['s'], 0x1071, I['fn'], 0, 0x000c, 0x106e, I['ni'], 0, 0x000c, 0x001f, tBF,
           0x011a, d.strings.index('failed'), 0x3072, ap, 0 | 1 << 4 | 5 << 8]
    if len(blk) % 2: blk.append(0)
    body = [0x2054, w[1], 0x0122, w[3], 0x2070, w[5], 0x0041, 0x0222, w[8], 0x2070, w[10], 0x0052,
            0x306e, w[13], 0x0210, 0x000e, 0x000d, 0x1071, w[18], 0x0000, 0x000e]
    L = len(blk); c.w = blk + body
    c.tries = [[L, 15, 0]]; c.handlers = [[[], L + 16]]
    c.regs = 6; c.debug = 0; c.outs = 3; check(c); new[m] = c.build()
    # Lpmz.g(List, Lpko, Handler): v0 = device; branch 1 pc 9-12 bq -> v2 (then v4/v5 set); branch 2 pc 24-27 -> v7
    m = mid(d, 'Lpmz;', 'g', '(Ljava/util/List;Lpko;Landroid/os/Handler;)V'); c = Code(raw, d.code[m])
    assert c.w[12] == 0x020c and c.w[27] == 0x070c, (hex(c.w[12]), hex(c.w[27]))
    insert(c, 28, lambda base, na: hook(1, 0, 7)); insert(c, 13, lambda base, na: hook(4, 0, 2)); check(c)
    c.outs = max(c.outs, 3); new[m] = c.build()
    # Lpmz.i(template): v0 = getC2apiPref(new Lpic(builder)) at pc 15; v2 = CameraDevice, v1 / v3 free after it
    m = mid(d, 'Lpmz;', 'i', '(I)Lpic;'); c = Code(raw, d.code[m])
    assert c.regs == 4 and c.w[15] == 0x000c and c.w[16] == 0x0011, [hex(x) for x in c.w[12:17]]
    insert(c, 16, lambda base, na: [0x1a | 1 << 8, I['s'], 0x1071, I['fn'], 1, 0x010c, 0x106e, I['ni'], 1, 0x010c,
                                    0x011f, tBF, 0x3072, ap, 1 | 2 << 4 | 0 << 8])
    check(c); c.outs = max(c.outs, 3); new[m] = c.build()
    # X96_009: Ltbs.b(Lprw) entry (every raw frame GCam turns into a RawWriteView): apply("raw", frame) -> log only
    m = mid(d, 'Ltbs;', 'b', '(Lprw;)Lcom/google/googlex/gcam/RawWriteView;'); c = Code(raw, d.code[m])
    assert c.regs == 12 and c.ins == 2
    insert(c, 0, lambda base, na: [0x001a, I['s'], 0x1071, I['fn'], 0, 0x000c, 0x106e, I['ni'], 0, 0x000c, 0x001f, tBF,
                                   0x011a, d.strings.index('raw'), 0x3072, ap, 0 | 1 << 4 | 11 << 8])
    check(c); c.outs = max(c.outs, 3); new[m] = c.build()
    # X96_015: Ltbt.x StaticMetadata, main camera only (no size guessing): entry apply("sensor", pnu) records
    #   whether this is camera "3"; at pc 862 (after frame_raw_max is set, v1 / v2 dead) apply("sensor", v7) -> the
    #   helper sets pixel array, active area and frame_raw_max to 8192x6144 and clears the black regions.
    m = mid(d, 'Ltbt;', 'x', '(Lpnu;)Lcom/google/googlex/gcam/StaticMetadata;'); c = Code(raw, d.code[m])
    sS = d.strings.index('sensor'); SM = 'Lcom/google/googlex/gcam/StaticMetadata;'
    mk = mid(d, SM, 'k', '(I)V')
    assert c.regs == 19 and c.ins == 1 and c.w[859] == 0x206e and c.w[860] == mk and c.w[861] == 0x0017
    def call(t1, t2, arg):
        return lambda base, na: [0x1a | t1 << 8, I['s'], 0x1071, I['fn'], t1, 0x0c | t1 << 8, 0x106e, I['ni'], t1,
                                 0x0c | t1 << 8, 0x1f | t1 << 8, tBF, 0x1a | t2 << 8, sS, 0x3072, ap, t1 | t2 << 4 | arg << 8]
    insert(c, 862, call(1, 2, 7))
    # X96_106/107: GCam's StaticMetadata CFA (pc 339 Pref.MenuValueLens('pref_sensor_bayer_pattern_key') -> 342 move-result
    #   v2) = new acquire().hashCode(): 5 (quad, GR) or 0 (sensor CFA, ER / SR); v3 is written before any read after 343.
    #   In this same Code object (X96_106 rebuilt Ltbt.x from the original and dropped the 50 MP static metadata hook).
    mvl = mid(d, 'Lmod/Fix/Pref;', 'MenuValueLens', '(Ljava/lang/String;)I'); hc = mid(d, 'Ljava/lang/Object;', 'hashCode', '()I')
    assert c.w[339] == 0x1071 and c.w[340] == mvl and c.w[342] == 0x020a, [hex(x) for x in c.w[337:344]]
    insert(c, 343, lambda base, na: [0x1a | 3 << 8, I['s'], 0x1071, I['fn'], 3, 0x0c | 3 << 8, 0x106e, I['ni'], 3,
                                     0x0c | 3 << 8, 0x106e, hc, 3, 0x0a | 2 << 8])
    insert(c, 0, lambda base, na: [0x0008, 18] + call(1, 2, 0)(base, na))     # v0 = pnu (move-object/from16)
    check(c); c.outs = max(c.outs, 3); new[m] = c.build()
    # X96_019: Ltbt.w (FrameMetadata): after LMC's NoiseMODELer.BuildNoisePairs (pc 1726 move-result-object v2,
    #   Pair[] S/O) -> v2 = helper.apply("noise", v2): scaled for merged 50 MP frames (8.3 P352 NZS/NZO 0.08/0.04).
    #   v10 / v11 are written before they are read after this point (pc 1737 / 1741).
    m = mid(d, 'Ltbt;', 'w', '(Lpro;Lcom/google/googlex/gcam/GyroSampleVector;Ljava/util/Map;Lpnx;)Lcom/google/googlex/gcam/FrameMetadata;')
    c = Code(raw, d.code[m]); tPA = d.types.index('[Landroid/util/Pair;'); sN = d.strings.index('noise')
    assert c.w[1726] == 0x020c and (c.w[1727] & 0xff) == 0x22, [hex(x) for x in c.w[1720:1730]]
    insert(c, 1727, lambda base, na: [0x1a | 10 << 8, I['s'], 0x1071, I['fn'], 10, 0x0c | 10 << 8, 0x106e, I['ni'], 10,
                                      0x0c | 10 << 8, 0x1f | 10 << 8, tBF, 0x1a | 11 << 8, sN, 0x3072, ap, 10 | 11 << 4 | 2 << 8,
                                      0x020c, 0x021f, tPA])
    # X96_025: (same method, lower pc, inserted after the noise hook) after Ltbt.R (pc 339 move-result-object v1 =
    #   float[]{analog, digital}) v1 = helper.apply("scaler", v1): merged 50 MP + the sensor delivered a lower ISO than
    #   requested (quad-mode cap) -> gain x delivered / requested, so GCam brightens the darker frames itself.
    #   v4 / v6 are written at pc 340 / 341 before any read.
    tFA = d.types.index('[F'); sSc = d.strings.index('scaler')
    assert c.w[339] == 0x010c and c.w[340] == 0x0412, [hex(x) for x in c.w[336:342]]
    insert(c, 340, lambda base, na: [0x1a | 4 << 8, I['s'], 0x1071, I['fn'], 4, 0x0c | 4 << 8, 0x106e, I['ni'], 4,
                                     0x0c | 4 << 8, 0x1f | 4 << 8, tBF, 0x3072, ap, 4 | 8 << 4 | 1 << 8,   # X96_076: apply(Lpro v8, float[] v1)
                                    
                                     0x010c, 0x011f, tFA])
    check(c); c.outs = max(c.outs, 3); new[m] = c.build()
    # X96_030: Ltbt.z (LiveHdrMetadata, v0) before return-object v0 at pc 143 (v1..v6 dead):
    #   v1 = helper.apply("LiveHdrMetadata_max_hdr_ratio_override_set", v0); Float -> max_hdr_ratio_override_set(cap)
    m = mid(d, 'Ltbt;', 'z', '(Lpro;)Lcom/google/googlex/gcam/LiveHdrMetadata;'); c = Code(raw, d.code[m])
    assert c.regs == 7 and c.w[143] == 0x0011, hex(c.w[143])
    LH = 'Lcom/google/googlex/gcam/LiveHdrMetadata;'; tFl = d.types.index('Ljava/lang/Float;')
    fvl = mid(d, 'Ljava/lang/Float;', 'floatValue', '()F')
    mset = mid(d, 'Lcom/google/googlex/gcam/GcamModuleJNI;', 'LiveHdrMetadata_max_hdr_ratio_override_set', '(J' + LH + 'F)V')
    fla = [i for i, f in enumerate(d.fields) if f == (LH, 'J', 'a')]; assert len(fla) == 1; fla = fla[0]
    sk = d.strings.index('LiveHdrMetadata_max_hdr_ratio_override_set')
    blk = [0x1a | 1 << 8, I['s'], 0x1071, I['fn'], 1, 0x010c, 0x106e, I['ni'], 1, 0x010c, 0x011f, tBF,
           0x021a, sk, 0x3072, ap, 1 | 2 << 4 | 0 << 8, 0x010c,
           0x20 | 2 << 8 | 1 << 12, tFl, 0x38 | 2 << 8, 13,
           0x011f, tFl, 0x106e, fvl, 1, 0x020a, 0x53 | 3 << 8 | 0 << 12, fla, 0x4071, mset, 3 | 4 << 4 | 0 << 8 | 2 << 12]
    assert len(blk) == 33
    insert(c, 143, lambda base, na: blk); check(c); c.outs = max(c.outs, 4); new[m] = c.build()
    # X96_076: GCam's payload burst plan for HDR+e. Lldp.b entry (v13 FrameRequestVector, v14 Lpro; v0 free):
    #   apply(vector, pro) -> frame count. Lldp.d at pc 123 (SENSOR_SENSITIVITY just set from v7 Integer; v5 / v6 are
    #   written before any read after this point): v6 = v21 FrameRequest; apply(v7 ISO, v6) -> planned exposure / ISO.
    m = mid(d, 'Lldp;', 'b', '(JLqgk;Lcom/google/googlex/gcam/FrameRequestVector;Lpro;I)Ljava/util/List;'); c = Code(raw, d.code[m])
    assert c.regs == 16 and c.ins == 7
    insert(c, 0, lambda base, na: [0x001a, I['s'], 0x1071, I['fn'], 0, 0x000c, 0x106e, I['ni'], 0, 0x000c, 0x001f, tBF,
                                   0x3072, ap, 0 | 13 << 4 | 14 << 8])
    check(c); c.outs = max(c.outs, 3); new[m] = c.build()
    m = mid(d, 'Lldp;', 'd', '(Lqgk;Lcom/google/googlex/gcam/FrameRequest;Lpro;)Lmhz;'); c = Code(raw, d.code[m])
    assert c.regs == 23 and c.w[120] == 0x306e and c.w[122] == 0x0761 and (c.w[123] & 0xff) == 0x74, [hex(x) for x in c.w[118:125]]
    insert(c, 123, lambda base, na: [0x0608, 21, 0x1a | 5 << 8, I['s'], 0x1071, I['fn'], 5, 0x0c | 5 << 8, 0x106e, I['ni'], 5,
                                     0x0c | 5 << 8, 0x1f | 5 << 8, tBF, 0x3072, ap, 5 | 7 << 4 | 6 << 8])
    check(c); c.outs = max(c.outs, 3); new[m] = c.build()
    for cls, name, proto, pre in (('Lpee;', 'b', '(Lpep;ZJJZ)Lqxk;', pre_pee), ('Lrbh;', 'z', '(Ljava/lang/String;IJLrkg;Ltzy;)Ljava/lang/Object;', pre_rbh)):
        mm, cb = entry_run(d, raw, cls, name, proto, I, pre=pre); new[mm] = cb
    # X96_093: defringe. GCam's final YuvImage enters the post-process step (Lkhf.a) from Lkfz.c (v6 yuv, v0 free at
    #   entry) and Lkhc.a (v6 yuv, v0 free): helper.apply(yuv, yuv) -> acquire.df -> native N.x.
    if os.environ.get('DFS', '1') != '0':
        YI = '(Lcom/google/googlex/gcam/YuvImage;Lcom/google/googlex/gcam/ShotMetadata;)V'
        for cls_, nm_, proto_, ins_ in (('Lkfz;', 'c', YI, 3), ('Lkhc;', 'a', '(Linb;' + YI[1:], 4)):
            m = mid(d, cls_, nm_, proto_); c = Code(raw, d.code[m])
            assert c.regs == 8 and c.ins == ins_ and not c.tries, (cls_, c.regs, c.ins)
            insert(c, 0, lambda base, na: info(0, 6, 6)); check(c); c.outs = max(c.outs, 3); new[m] = c.build()
        print('X96_093 defringe hooks: Lkfz.c, Lkhc.a')
    # X96_136: viewfinder AF / AE hold (helper class X96V, dispatched in acquire.apply by the first argument's type).
    #   Lplm.n before pc 291 (invoke-virtual {v1} Lpic.p(): every GCam request is built here; v2 = the Long tag set at
    #   pc 177 and not written after; v3 is dead from here): apply(v1 Lpic, v2 tag) -> X96V.pv
    m = mid(d, 'Lplm;', 'n', '(Lpjz;Lrzb;Ljava/util/Map;Z)Lprj;'); c = Code(raw, d.code[m])
    pp = mid(d, 'Lpic;', 'p', '()Lprj;'); st = mid(d, 'Landroid/hardware/camera2/CaptureRequest$Builder;', 'setTag', '(Ljava/lang/Object;)V')
    assert c.regs == 14 and c.w[291] == 0x106e and c.w[292] == pp and c.w[293] == 1 and c.w[294] == 0x090c, [hex(x) for x in c.w[288:296]]
    assert c.w[177] == 0x206e and c.w[178] == st and c.w[179] == 0x0023, [hex(x) for x in c.w[175:181]]
    insert(c, 291, lambda base, na: info(3, 1, 2)); check(c); c.outs = max(c.outs, 3); new[m] = c.build()
    #   Lpmw.h(Lprj, Lpll, Handler) = setRepeatingRequest, entry (v0 free; this v1, prj v2, pll v3, handler v4):
    #   apply(this, prj) -> X96V.hw, apply(pll, handler) -> X96V.hc
    m = mid(d, 'Lpmw;', 'h', '(Lprj;Lpll;Landroid/os/Handler;)I'); c = Code(raw, d.code[m])
    assert c.regs == 5 and c.ins == 4 and c.w[0] == 0x1154, [hex(x) for x in c.w[:4]]
    insert(c, 0, lambda base, na: info(0, 1, 2) + info(0, 3, 4)); check(c); c.outs = max(c.outs, 3); new[m] = c.build()
    #   Lpmv.onCaptureCompleted entry (v0..v2 free; this v3, session v4, request v5, result v6): apply(request, result)
    m = mid(d, 'Lpmv;', 'onCaptureCompleted', '(Landroid/hardware/camera2/CameraCaptureSession;Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/TotalCaptureResult;)V')
    c = Code(raw, d.code[m]); assert c.regs == 7 and c.ins == 4 and c.w[0] == 0x3354, [hex(x) for x in c.w[:4]]
    insert(c, 0, lambda base, na: info(0, 5, 6)); check(c); c.outs = max(c.outs, 3); new[m] = c.build()
    print('X96_136 viewfinder hooks: Lplm.n (pre-build), Lpmw.h (repeating), Lpmv.onCaptureCompleted (results); HOLD=%s' % os.environ.get('HOLD', '1'))
    out = bytearray(relocate(raw, new)); fix_hdr(out); return bytes(out)

if __name__ == '__main__':
    src, dst = sys.argv[1], sys.argv[2]
    from build_p352 import rebuild_apk
    z = zipfile.ZipFile(src)
    c1 = patch_c1(z.read('classes.dex')); c2 = patch_c2(z.read('classes2.dex')); c3 = patch_c3(z.read('classes3.dex')); c4 = patch_c4(z.read('classes4.dex'))
    c5 = helper_gen.build()
    rebuild_apk(src, dst, {'classes.dex': c1, 'classes2.dex': c2, 'classes3.dex': c3, 'classes4.dex': c4},
                {'classes5.dex': c5, 'lib/arm64-v8a/libtbin.so': open(os.path.join(HERE, 'libtbin.so'), 'rb').read()})
    for nm, b in (('classes.dex', c1), ('classes2.dex', c2), ('classes3.dex', c3), ('classes4.dex', c4), ('classes5.dex', c5)):
        print(nm, hashlib.sha256(b).hexdigest())
    print('wrote', dst)
