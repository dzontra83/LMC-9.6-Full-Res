"""X96_002 helper (classes5.dex), class `acquire` (name already present as a string in classes2 + classes4):
  Runnable.run()  once per process (from LMC/c2a.getC2apiPref): key40 state + RAW sizes of ids 0,1,3,4,5
                  (normal / maximum-resolution maps, pixel array) -> log
  BiFunction.apply(CameraDevice dev, List<OutputConfiguration> outs) (from Lpmz.d / Lpmz.g, session creation):
                  back camera (id "0") only: key40 = 1 (read back), RAW16 8192x6144 ImageReader (25 images,
                  usage 1<<24 as in 8.3) kept in System properties 'X96R', its OutputConfiguration appended; returns
                  the new list. Any failure: original list.
  OnImageAvailableListener.onImageAvailable(reader): log width x height + timestamp, close.
Log: logcat X96 + Download/x96.txt."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dexgen_base import DexGen, A

def build():
    g = DexGen()
    OBJ = 'Ljava/lang/Object;'; STR = 'Ljava/lang/String;'; SB = 'Ljava/lang/StringBuilder;'; CLS = 'Ljava/lang/Class;'
    MTH = 'Ljava/lang/reflect/Method;'; INT = 'Ljava/lang/Integer;'; MAP = 'Ljava/util/Map;'; LST = 'Ljava/util/List;'
    AL = 'Ljava/util/ArrayList;'; COL = 'Ljava/util/Collection;'
    FILE = 'Ljava/io/File;'; FW = 'Ljava/io/FileWriter;'; CTX = 'Landroid/content/Context;'
    CM = 'Landroid/hardware/camera2/CameraManager;'; CC = 'Landroid/hardware/camera2/CameraCharacteristics;'
    KEY = 'Landroid/hardware/camera2/CameraCharacteristics$Key;'; SCM = 'Landroid/hardware/camera2/params/StreamConfigurationMap;'
    DEV = 'Landroid/hardware/camera2/CameraDevice;'; IR = 'Landroid/media/ImageReader;'; IMG = 'Landroid/media/Image;'
    OC = 'Landroid/hardware/camera2/params/OutputConfiguration;'; SURF = 'Landroid/view/Surface;'
    OIAL = 'Landroid/media/ImageReader$OnImageAvailableListener;'; HND = 'Landroid/os/Handler;'; LOOP = 'Landroid/os/Looper;'
    ME = 'Lacquire;'
    DFS = int(__import__('os').environ.get('DFS', '2'))   # X96_117: default 2 (purple + green full)      # X96_093: defringe strength (0 = off)
    S = g.S
    sbi = g.M(SB, '<init>', '()V'); sbs = g.M(SB, 'append', '(' + STR + ')' + SB); sbo = g.M(SB, 'append', '(' + OBJ + ')' + SB)
    sbt = g.M(SB, 'toString', '()' + STR); sbj = g.M(SB, 'append', '(J)' + SB); sbI = g.M(SB, 'append', '(I)' + SB)
    fn = g.M(CLS, 'forName', '(' + STR + ')' + CLS); gm = g.M(CLS, 'getMethod', '(' + STR + '[' + CLS + ')' + MTH)
    inv = g.M(MTH, 'invoke', '(' + OBJ + '[' + OBJ + ')' + OBJ)
    ivo = g.M(INT, 'valueOf', '(I)' + INT)
    getp = g.M('Ljava/lang/System;', 'getProperties', '()Ljava/util/Properties;')
    now = g.M('Ljava/lang/System;', 'currentTimeMillis', '()J')
    mget = g.M(MAP, 'get', '(' + OBJ + ')' + OBJ); mput = g.M(MAP, 'put', '(' + OBJ + OBJ + ')' + OBJ)
    sleep = g.M('Ljava/lang/Thread;', 'sleep', '(J)V')
    tTYPE = g.Fd(INT, 'TYPE', CLS)
    pubdir = g.M('Landroid/os/Environment;', 'getExternalStoragePublicDirectory', '(' + STR + ')' + FILE)
    finit = g.M(FILE, '<init>', '(' + FILE + STR + ')V'); fwinit = g.M(FW, '<init>', '(' + FILE + 'Z)V')
    wr = g.M('Ljava/io/Writer;', 'write', '(' + STR + ')V'); wcl = g.M('Ljava/io/Writer;', 'close', '()V')
    logi = g.M('Landroid/util/Log;', 'i', '(' + STR + STR + ')I')
    gss = g.M(CTX, 'getSystemService', '(' + STR + ')' + OBJ)
    gcc = g.M(CM, 'getCameraCharacteristics', '(' + STR + ')' + CC); ccget = g.M(CC, 'get', '(' + KEY + ')' + OBJ)
    gos = g.M(SCM, 'getOutputSizes', '(I)[Landroid/util/Size;')
    ats = g.M('Ljava/util/Arrays;', 'toString', '([' + OBJ + ')' + STR)
    fMAP = g.Fd(CC, 'SCALER_STREAM_CONFIGURATION_MAP', KEY); fMAX = g.Fd(CC, 'SCALER_STREAM_CONFIGURATION_MAP_MAXIMUM_RESOLUTION', KEY)
    fPIX = g.Fd(CC, 'SENSOR_INFO_PIXEL_ARRAY_SIZE', KEY); fPIXM = g.Fd(CC, 'SENSOR_INFO_PIXEL_ARRAY_SIZE_MAXIMUM_RESOLUTION', KEY)
    oinit = g.M(OBJ, '<init>', '()V'); oeq = g.M(OBJ, 'equals', '(' + OBJ + ')Z')
    devid = g.M(DEV, 'getId', '()' + STR)
    irn = g.M(IR, 'newInstance', '(IIIIJ)' + IR); irs = g.M(IR, 'getSurface', '()' + SURF)
    irl = g.M(IR, 'setOnImageAvailableListener', '(' + OIAL + HND + ')V'); iracq = g.M(IR, 'acquireNextImage', '()' + IMG)
    imw = g.M(IMG, 'getWidth', '()I'); imh = g.M(IMG, 'getHeight', '()I'); imts = g.M(IMG, 'getTimestamp', '()J'); imc = g.M(IMG, 'close', '()V')
    ocinit = g.M(OC, '<init>', '(' + SURF + ')V')
    alinit = g.M(AL, '<init>', '(' + COL + ')V'); aladd = g.M(AL, 'add', '(' + OBJ + ')Z'); lsz = g.M(LST, 'size', '()I')
    mainl = g.M(LOOP, 'getMainLooper', '()' + LOOP); hinit = g.M(HND, '<init>', '(' + LOOP + ')V')
    lg = g.M(ME, 'lg', '(' + STR + ')V'); fi = g.M(ME, 'fi', '(' + OBJ + OBJ + ')V'); sz = g.M(ME, 'sz', '(' + SB + STR + ')V'); gate = g.M(ME, 'gate', '()' + OBJ)
    meinit = g.M(ME, '<init>', '()V')
    FLTc = 'Ljava/lang/Float;'; tFLT = g.T(FLTc); fltv = g.M(FLTc, 'floatValue', '()F')
    cFD = g.Fd('Landroid/hardware/camera2/CaptureResult;', 'LENS_FOCUS_DISTANCE', 'Landroid/hardware/camera2/CaptureResult$Key;')
    msq = g.M('Ljava/lang/Math;', 'sqrt', '(D)D')
    tFARR = g.T('[F')
    CCB = 'Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;'; CCC = 'LX96C;'; tCC = g.T(CCC)
    ccinit = g.M(CCC, '<init>', '()V')
    tIARR = g.T('[I')
    PRc = 'Landroid/util/Pair;'; tPRc = g.T(PRc); tPRA = g.T('[' + PRc); DBL = 'Ljava/lang/Double;'; tDBL = g.T(DBL)
    fPF = g.Fd(PRc, 'first', 'Ljava/lang/Object;'); fPS = g.Fd(PRc, 'second', 'Ljava/lang/Object;')
    dblv = g.M(DBL, 'doubleValue', '()D'); dblo = g.M(DBL, 'valueOf', '(D)' + DBL)
    pairi = g.M(PRc, '<init>', '(Ljava/lang/Object;Ljava/lang/Object;)V')
    # X96_017: libtbin pre-merge (TemporalBinning$N natives, same JNI names as 8.3), worker Runnable, frame wrapper
    BB = 'Ljava/nio/ByteBuffer;'; NCL = 'LTemporalBinning$N;'; WCL = 'LTemporalBinning$W;'; FCL = 'LX96F;'; PCL = 'LX96P;'; RCL = 'LX96R;'; QCL = 'LX96Q;'
    tBB = g.T(BB); tW = g.T(WCL); tF = g.T(FCL); tP = g.T(PCL); tR = g.T(RCL); tQ = g.T(QCL); THR = 'Ljava/lang/Thread;'; tTHR = g.T(THR); tTHRA = g.T('[' + THR)
    n_n = g.M(NCL, 'n', '(II)V'); n_p = g.M(NCL, 'p', '(' + BB + 'I)I'); n_q = g.M(NCL, 'q', '(' + BB + 'III' + BB + ')I')
    n_a = g.M(NCL, 'a', '()' + BB); n_r = g.M(NCL, 'r', '(' + BB + ')I'); n_w = g.M(NCL, 'w', '()V'); n_f = g.M(NCL, 'f', '()I')
    n_s = g.M(NCL, 's', '()' + STR); n_k = g.M(NCL, 'k', '(' + BB + 'III)I')
    winit = g.M(WCL, '<init>', '()V'); finit2 = g.M(FCL, '<init>', '(Lpng;' + BB + ')V'); pinit = g.M(PCL, '<init>', '(' + BB + ')V'); qinit = g.M(QCL, '<init>', '(' + BB + ')V'); rinit2 = g.M(RCL, '<init>', '(Lpng;' + BB + ')V')
    thi = g.M(THR, '<init>', '(Ljava/lang/Runnable;)V'); ths = g.M(THR, 'start', '()V'); thj = g.M(THR, 'join', '()V')
    PRV = 'Lprv;'; tPLV = g.T(PRV); prwg = g.M('Lprw;', 'g', '()Ljava/util/List;'); lget = g.M(LST, 'get', '(I)' + OBJ)
    prvb = g.M(PRV, 'getBuffer', '()' + BB); prvr = g.M(PRV, 'getRowStride', '()I')
    PLN = 'Landroid/media/Image$Plane;'; imgp = g.M(IMG, 'getPlanes', '()[' + PLN); plb = g.M(PLN, 'getBuffer', '()' + BB)
    plr = g.M(PLN, 'getRowStride', '()I'); mrem = g.M(MAP, 'remove', '(' + OBJ + ')' + OBJ)
    mgm = g.M(ME, 'mg', '(' + OBJ + ')' + OBJ)
    fFk_h = g.Fd(FCL, 'k', 'I'); pngcl = g.M('Lpng;', 'close', '()V')
    PRO = 'Lpro;'; tPRO = g.T(PRO); CRK = 'Landroid/hardware/camera2/CaptureResult$Key;'
    proa = g.M(PRO, 'a', '(' + CRK + ')Ljava/lang/Object;')
    cET = g.Fd('Landroid/hardware/camera2/CaptureResult;', 'SENSOR_EXPOSURE_TIME', CRK)
    cISO = g.Fd('Landroid/hardware/camera2/CaptureResult;', 'SENSOR_SENSITIVITY', CRK)
    cCROP = g.Fd('Landroid/hardware/camera2/CaptureResult;', 'SCALER_CROP_REGION', CRK)
    cAER = g.Fd('Landroid/hardware/camera2/CaptureResult;', 'CONTROL_AE_REGIONS', CRK)
    cAES = g.Fd('Landroid/hardware/camera2/CaptureResult;', 'CONTROL_AE_STATE', CRK)
    QK = 'Landroid/hardware/camera2/CaptureRequest$Key;'
    qAE = g.Fd('Landroid/hardware/camera2/CaptureRequest;', 'CONTROL_AE_MODE', QK)
    qET = g.Fd('Landroid/hardware/camera2/CaptureRequest;', 'SENSOR_EXPOSURE_TIME', QK)
    qISO = g.Fd('Landroid/hardware/camera2/CaptureRequest;', 'SENSOR_SENSITIVITY', QK)
    qAFM = g.Fd('Landroid/hardware/camera2/CaptureRequest;', 'CONTROL_AF_MODE', QK); qLFD = g.Fd('Landroid/hardware/camera2/CaptureRequest;', 'LENS_FOCUS_DISTANCE', QK)
    SMc = 'Lcom/google/googlex/gcam/StaticMetadata;'; PRc = 'Lcom/google/googlex/gcam/PixelRect;'
    PRVc = 'Lcom/google/googlex/gcam/PixelRectVector;'; PNU = 'Lpnu;'
    tSM = g.T(SMc); tPR = g.T(PRc); tPRV = g.T(PRVc); tPNU = g.T(PNU)
    pnuj = g.M(PNU, 'j', '()Lpnx;')
    smq = g.M(SMc, 'q', '(I)V'); smp = g.M(SMc, 'p', '(I)V'); sml = g.M(SMc, 'l', '(I)V'); smk = g.M(SMc, 'k', '(I)V')
    smi = g.M(SMc, 'i', '(' + PRc + ')V'); pri = g.M(PRc, '<init>', '()V')
    pr_i = g.M(PRc, 'i', '(I)V'); pr_j = g.M(PRc, 'j', '(I)V'); pr_k = g.M(PRc, 'k', '(I)V'); pr_l = g.M(PRc, 'l', '(I)V')
    prvi = g.M(PRVc, '<init>', '()V'); fSMa = g.Fd(SMc, 'a', 'J'); fPRVa = g.Fd(PRVc, 'a', 'J')
    obrs = g.M('Lcom/google/googlex/gcam/GcamModuleJNI;', 'StaticMetadata_optically_black_regions_set', '(J' + SMc + 'J' + PRVc + ')V')
    SIZE = 'Landroid/util/Size;'; RECT = 'Landroid/graphics/Rect;'; tSIZE = g.T(SIZE); tRECT = g.T(RECT)
    szw = g.M(SIZE, 'getWidth', '()I'); szh = g.M(SIZE, 'getHeight', '()I'); szi = g.M(SIZE, '<init>', '(II)V')
    rcw = g.M(RECT, 'width', '()I'); rch = g.M(RECT, 'height', '()I'); rci = g.M(RECT, '<init>', '(IIII)V')
    ots = g.M(OBJ, 'toString', '()' + STR); scont = g.M(STR, 'contains', '(Ljava/lang/CharSequence;)Z')
    curt = g.M('Ljava/lang/Thread;', 'currentThread', '()Ljava/lang/Thread;')
    gst = g.M('Ljava/lang/Thread;', 'getStackTrace', '()[Ljava/lang/StackTraceElement;')
    CF = 'Landroid/hardware/camera2/CaptureFailure;'; tCF = g.T(CF)
    cfr = g.M(CF, 'getReason', '()I'); cfw = g.M(CF, 'wasImageCaptured', '()Z'); cff = g.M(CF, 'getFrameNumber', '()J')
    sbz = g.M(SB, 'append', '(Z)' + SB); ivl = g.M(INT, 'intValue', '()I')
    SES = 'Landroid/hardware/camera2/CameraCaptureSession;'; BLD = 'Landroid/hardware/camera2/CaptureRequest$Builder;'
    CRQ = 'Landroid/hardware/camera2/CaptureRequest;'; FLD = 'Ljava/lang/reflect/Field;'; CB = 'Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;'
    tSES = g.T(SES); tBLD = g.T(BLD); tIR = g.T(IR); tINT2 = g.T(INT); tCRQ = g.T(CRQ)
    sesdev = g.M(SES, 'getDevice', '()' + DEV); sescap = g.M(SES, 'capture', '(' + CRQ + CB + HND + ')I')
    bset = g.M(BLD, 'set', '(Landroid/hardware/camera2/CaptureRequest$Key;' + OBJ + ')V'); bget = g.M(BLD, 'get', '(Landroid/hardware/camera2/CaptureRequest$Key;)' + OBJ)
    badd = g.M(BLD, 'addTarget', '(' + SURF + ')V'); bbuild = g.M(BLD, 'build', '()' + CRQ)
    dcr = g.M(DEV, 'createCaptureRequest', '(I)' + BLD)
    gcl = g.M(OBJ, 'getClass', '()' + CLS); gdf = g.M(CLS, 'getDeclaredFields', '()[' + FLD)
    fsa = g.M(FLD, 'setAccessible', '(Z)V'); fget = g.M(FLD, 'get', '(' + OBJ + ')' + OBJ)
    fINTENT = g.Fd(CRQ, 'CONTROL_CAPTURE_INTENT', 'Landroid/hardware/camera2/CaptureRequest$Key;')
    CLQ = 'Ljava/util/concurrent/ConcurrentLinkedQueue;'; PNG = 'Lpng;'; PRW = 'Lprw;'; HT = 'Landroid/os/HandlerThread;'
    LNG = 'Ljava/lang/Long;'
    tCLQ = g.T(CLQ); tPNG = g.T(PNG); tPRW = g.T(PRW); tHT = g.T(HT); tLNG = g.T(LNG)
    clqi = g.M(CLQ, '<init>', '()V'); clqo = g.M(CLQ, 'offer', '(' + OBJ + ')Z'); clqp = g.M(CLQ, 'poll', '()' + OBJ)
    clqs = g.M(CLQ, 'size', '()I')
    pngi = g.M(PNG, '<init>', '(' + IMG + ')V'); prwc = g.M(PRW, 'close', '()V'); pngc = g.M(PNG, 'close', '()V')
    hti = g.M(HT, '<init>', '(' + STR + ')V'); hts = g.M(HT, 'start', '()V'); htl = g.M(HT, 'getLooper', '()' + LOOP)
    lvo = g.M(LNG, 'valueOf', '(J)' + LNG); llv = g.M(LNG, 'longValue', '()J')
    PIC = 'Lpic;'; RKEY = 'Landroid/hardware/camera2/CaptureRequest$Key;'
    tPIC = g.T(PIC); tKEY = g.T(RKEY); tINTc = g.T(INT)
    kinit = g.M(RKEY, '<init>', '(' + STR + CLS + ')V'); picq = g.M(PIC, 'q', '(' + RKEY + OBJ + ')V')
    VKEYS = [('vivo.control.ai_highresolution', 1), ('vivo.control.ultra_highresolution', 0), ('vivo.control.is_ProRaw_on', 2),
             ('vivo.control.echo.mode', 2), ('vivo.control.scenery.subfunction', 5), ('vivo.control.session.uiSwitch_state', 2)]
    tSB, tFILE, tFW, tCLSA, tOA, tCTX, tCM, tSCM, tDEV, tCOL, tAL, tOC, tHND, tME, tLST = (g.T(x) for x in (
        SB, FILE, FW, '[' + CLS, '[' + OBJ, CTX, CM, SCM, DEV, COL, AL, OC, HND, ME, LST))

    def app(a, sb, t, s): a.cs(t, S(s)); a.inv(0x6e, sbs, [sb, t])
    RC = [0]
    def rear(a, idr, tmp, fail):
        RC[0] += 1; ok = 'rok%d' % RC[0]
        for cid in ('3', '4', '5', '9'):   # X96_081: 9 = repeated tele (teleconverter button)
            a.cs(tmp, S(cid)); a.inv(0x6e, oeq, [tmp, idr]); a.mr(tmp); a.b21(0x39, tmp, ok)
        a.go(fail); a.L(ok)

    # ---- lg(String s): v5 = s ----
    a = A()
    a.cs(0, S('X96')); a.inv(0x71, logi, [0, 5])
    a.L('t0')
    a.cs(0, S('Download')); a.inv(0x71, pubdir, [0]); a.mro(0)
    a.t21(0x22, 1, tFILE); a.cs(2, S('x96.txt')); a.inv(0x70, finit, [1, 0, 2])
    a.t21(0x22, 0, tFW); a.c4(2, 1); a.inv(0x70, fwinit, [0, 1, 2])
    a.t21(0x22, 1, tSB); a.inv(0x70, sbi, [1])
    a.inv(0x71, now, []); a.mrw(2); a.inv(0x6e, sbj, [1, 2, 3])
    a.cs(2, S(' ')); a.inv(0x6e, sbs, [1, 2]); a.inv(0x6e, sbs, [1, 5])
    a.cs(2, S('\n')); a.inv(0x6e, sbs, [1, 2])
    a.inv(0x6e, sbt, [1]); a.mro(1); a.inv(0x6e, wr, [0, 1]); a.inv(0x6e, wcl, [0])
    a.L('t1'); a.raw(0x000e)
    a.L('h'); a.raw(0x000e)
    w = a.done(); code_lg = (6, 1, 4, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

    # ---- X96_076 on(): true when the Resolution toggle (pref_capture_resolution) is on 50 MP; never throws ----
    a = A()
    a.L('t0')
    a.cs(0, S('android.app.ActivityThread')); a.inv(0x71, fn, [0]); a.mro(0)
    a.c4(1, 0); a.raw(0x23 | 2 << 8 | 1 << 12, tCLSA); a.cs(3, S('currentApplication')); a.inv(0x6e, gm, [0, 3, 2]); a.mro(0)
    a.raw(0x23 | 2 << 8 | 1 << 12, tOA); a.c4(3, 0); a.inv(0x6e, inv, [0, 3, 2]); a.mro(0); a.t21(0x1f, 0, tCTX)
    a.inv(0x71, g.M('Landroid/preference/PreferenceManager;', 'getDefaultSharedPreferences', '(' + CTX + ')Landroid/content/SharedPreferences;'), [0]); a.mro(0)
    a.cs(1, S('pref_capture_resolution')); a.cs(2, S('0'))
    a.inv(0x72, g.M('Landroid/content/SharedPreferences;', 'getString', '(' + STR + STR + ')' + STR), [0, 1, 2]); a.mro(0)
    a.cs(1, S('1')); a.inv(0x6e, oeq, [1, 0]); a.mr(1); a.raw(0x0f | 1 << 8)
    a.L('t1')
    a.L('h'); a.c4(1, 0); a.raw(0x0f | 1 << 8)
    w = a.done(); code_pf = (4, 0, 3, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

    # ---- X96_076 he(): HDR+ mode = Enhanced (pref_camera_hdr_plus_key "on"; "auto" = HDR+ On / ZSL); never throws ----
    a = A()
    a.L('t0')
    a.cs(0, S('android.app.ActivityThread')); a.inv(0x71, fn, [0]); a.mro(0)
    a.c4(1, 0); a.raw(0x23 | 2 << 8 | 1 << 12, tCLSA); a.cs(3, S('currentApplication')); a.inv(0x6e, gm, [0, 3, 2]); a.mro(0)
    a.raw(0x23 | 2 << 8 | 1 << 12, tOA); a.c4(3, 0); a.inv(0x6e, inv, [0, 3, 2]); a.mro(0); a.t21(0x1f, 0, tCTX)
    a.inv(0x71, g.M('Landroid/preference/PreferenceManager;', 'getDefaultSharedPreferences', '(' + CTX + ')Landroid/content/SharedPreferences;'), [0]); a.mro(0)
    a.cs(1, S('pref_camera_hdr_plus_key')); a.cs(2, S('auto'))
    a.inv(0x72, g.M('Landroid/content/SharedPreferences;', 'getString', '(' + STR + STR + ')' + STR), [0, 1, 2]); a.mro(0)
    a.cs(1, S('on')); a.inv(0x6e, oeq, [1, 0]); a.mr(1); a.raw(0x0f | 1 << 8)
    a.L('t1')
    a.L('h'); a.c4(1, 0); a.raw(0x0f | 1 << 8)
    w = a.done(); code_he = (4, 0, 3, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

    # ---- X96_076 on(): effective mode. Once the static metadata was decided (X96RES "1"/"0", set at camera
    #      characteristics time, cached by GCam for the whole process) it follows that, not the live toggle ----
    pf = g.M(ME, 'pf', '()Z')
    a = A()
    # X96_132: front camera open (X96CAM "1") -> never 50 MP: the front runs exactly as in 12 MP mode whatever the toggle
    a.inv(0x71, getp, []); a.mro(0); a.cs(1, S('X96CAM')); a.inv(0x72, mget, [0, 1]); a.mro(1); a.b21(0x38, 1, 'nfr')
    a.cs(0, S('1')); a.inv(0x6e, oeq, [0, 1]); a.mr(0); a.b21(0x38, 0, 'nfr'); a.c4(1, 0); a.raw(0x0f | 1 << 8)
    a.L('nfr')
    a.inv(0x71, getp, []); a.mro(0); a.cs(1, S('X96RES')); a.inv(0x72, mget, [0, 1]); a.mro(0); a.b21(0x38, 0, 'np')
    a.cs(1, S('1')); a.inv(0x6e, oeq, [1, 0]); a.mr(1); a.raw(0x0f | 1 << 8)
    a.L('np'); a.inv(0x71, pf, []); a.mr(1); a.raw(0x0f | 1 << 8)
    code_on = (2, 0, 3, a.done())

    # ---- X96_076 rst(): relaunch the camera app (launch intent, NEW_TASK|CLEAR_TASK) and kill this process, so GCam
    #      re-reads the camera characteristics with the new Resolution; never throws ----
    PMc = 'Landroid/content/pm/PackageManager;'; INTc = 'Landroid/content/Intent;'
    a = A()
    a.L('t0')
    a.cs(0, S('android.app.ActivityThread')); a.inv(0x71, fn, [0]); a.mro(0)
    a.c4(1, 0); a.raw(0x23 | 2 << 8 | 1 << 12, tCLSA); a.cs(3, S('currentApplication')); a.inv(0x6e, gm, [0, 3, 2]); a.mro(0)
    a.raw(0x23 | 2 << 8 | 1 << 12, tOA); a.c4(3, 0); a.inv(0x6e, inv, [0, 3, 2]); a.mro(0); a.t21(0x1f, 0, tCTX)
    # X96_076: the toggle was saved with apply() (async disk write): flush it with a synchronous commit (waits for the
    #   queued write) before this process is killed, else the restarted app reads the old Resolution again
    a.inv(0x71, g.M('Landroid/preference/PreferenceManager;', 'getDefaultSharedPreferences', '(' + CTX + ')' + 'Landroid/content/SharedPreferences;'), [0]); a.mro(1)
    a.inv(0x72, g.M('Landroid/content/SharedPreferences;', 'edit', '()' + 'Landroid/content/SharedPreferences$Editor;'), [1]); a.mro(1)
    a.inv(0x72, g.M('Landroid/content/SharedPreferences$Editor;', 'commit', '()Z'), [1])
    a.c16(2, 300); a.raw(0x81 | 2 << 8 | 2 << 12); a.inv(0x71, sleep, [2, 3])
    a.inv(0x6e, g.M(CTX, 'getPackageManager', '()' + PMc), [0]); a.mro(1)
    a.inv(0x6e, g.M(CTX, 'getPackageName', '()' + STR), [0]); a.mro(2)
    a.inv(0x6e, g.M(PMc, 'getLaunchIntentForPackage', '(' + STR + ')' + INTc), [1, 2]); a.mro(1); a.b21(0x38, 1, 'x')
    a.raw(0x14 | 2 << 8, 0x8000, 0x1000)                                   # const v2, 0x10008000
    a.inv(0x6e, g.M(INTc, 'addFlags', '(I)' + INTc), [1, 2])
    a.inv(0x6e, g.M(CTX, 'startActivity', '(' + INTc + ')V'), [0, 1])
    a.inv(0x71, g.M('Landroid/os/Process;', 'myPid', '()I'), []); a.mr(2)
    a.inv(0x71, g.M('Landroid/os/Process;', 'killProcess', '(I)V'), [2])
    a.L('t1')
    a.L('x'); a.raw(0x000e)
    a.L('h'); a.raw(0x000e)
    w = a.done(); code_rst = (4, 0, 3, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

    # ---- sz(StringBuilder sb, String id): v12 = sb, v13 = id; never throws ----
    a = A()
    app(a, 12, 9, ' | id='); a.inv(0x6e, sbs, [12, 13])
    a.L('t0')
    a.cs(0, S('android.app.ActivityThread')); a.inv(0x71, fn, [0]); a.mro(0)
    a.c4(1, 0); a.raw(0x23 | 2 << 8 | 1 << 12, tCLSA); a.cs(3, S('currentApplication')); a.inv(0x6e, gm, [0, 3, 2]); a.mro(0)
    a.raw(0x23 | 2 << 8 | 1 << 12, tOA); a.c4(3, 0); a.inv(0x6e, inv, [0, 3, 2]); a.mro(0); a.t21(0x1f, 0, tCTX)
    a.cs(1, S('camera')); a.inv(0x6e, gss, [0, 1]); a.mro(0); a.t21(0x1f, 0, tCM)
    a.inv(0x6e, gcc, [0, 13]); a.mro(5)
    a.raw(0x62 | 6 << 8, fMAP); a.inv(0x6e, ccget, [5, 6]); a.mro(6); a.b21(0x38, 6, 'nomap'); a.t21(0x1f, 6, tSCM)
    a.c16(7, 32); a.inv(0x6e, gos, [6, 7]); a.mro(8); a.inv(0x71, ats, [8]); a.mro(8)
    app(a, 12, 9, ' raw='); a.inv(0x6e, sbs, [12, 8])
    a.L('nomap')
    a.raw(0x62 | 6 << 8, fMAX); a.inv(0x6e, ccget, [5, 6]); a.mro(6); a.b21(0x38, 6, 'nomax'); a.t21(0x1f, 6, tSCM)
    a.c16(7, 32); a.inv(0x6e, gos, [6, 7]); a.mro(8); a.inv(0x71, ats, [8]); a.mro(8)
    app(a, 12, 9, ' rawmax='); a.inv(0x6e, sbs, [12, 8])
    a.L('nomax')
    a.raw(0x62 | 6 << 8, fPIX); a.inv(0x6e, ccget, [5, 6]); a.mro(6); app(a, 12, 9, ' pix='); a.inv(0x6e, sbo, [12, 6])
    a.raw(0x62 | 6 << 8, fPIXM); a.inv(0x6e, ccget, [5, 6]); a.mro(6); app(a, 12, 9, ' pixmax='); a.inv(0x6e, sbo, [12, 6])
    a.L('t1'); a.raw(0x000e)
    a.L('h'); a.raw(0x0d | 6 << 8); app(a, 12, 9, ' EX '); a.inv(0x6e, sbo, [12, 6]); a.raw(0x000e)
    w = a.done(); code_sz = (14, 2, 3, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

    def mk_gate(kv):
        # ---- gate(): key40 = 1 (VivoCameraManager setValue/getInfo), read back; returns getInfo(40) or the exception ----
        a = A()
        a.L('t0')
        a.cs(1, S('android.hardware.vivocamera.VivoCameraManager')); a.inv(0x71, fn, [1]); a.mro(3)
        a.c4(4, 0); a.raw(0x23 | 5 << 8 | 4 << 12, tCLSA); a.cs(1, S('getInstance')); a.inv(0x6e, gm, [3, 1, 5]); a.mro(6)
        a.raw(0x23 | 5 << 8 | 4 << 12, tOA); a.c4(7, 0); a.inv(0x6e, inv, [6, 7, 5]); a.mro(6)
        a.c4(10, 0); a.c4(12, 1); a.raw(0x62 | 9 << 8, tTYPE)
        a.c4(4, 1); a.raw(0x23 | 5 << 8 | 4 << 12, tCLSA); a.raw(0x4d | 9 << 8, 5 | 10 << 8)
        a.cs(1, S('getInfo')); a.inv(0x6e, gm, [3, 1, 5]); a.mro(8)
        a.c4(4, 2); a.raw(0x23 | 5 << 8 | 4 << 12, tCLSA); a.raw(0x4d | 9 << 8, 5 | 10 << 8); a.raw(0x4d | 9 << 8, 5 | 12 << 8)
        a.cs(1, S('setValue')); a.inv(0x6e, gm, [3, 1, 5]); a.mro(11)
        a.c4(4, 2); a.raw(0x23 | 5 << 8 | 4 << 12, tOA); a.c16(7, 40); a.inv(0x71, ivo, [7]); a.mro(7)
        a.raw(0x4d | 7 << 8, 5 | 10 << 8); a.c4(2, kv); a.inv(0x71, ivo, [2]); a.mro(7); a.raw(0x4d | 7 << 8, 5 | 12 << 8)   # X96_078: value in v2 (v12 is also array index 1)
        a.inv(0x6e, inv, [11, 6, 5])
        a.c16(2, 200); a.raw(0x81 | 2 << 8 | 2 << 12); a.inv(0x71, sleep, [2, 3])
        a.c4(4, 1); a.raw(0x23 | 5 << 8 | 4 << 12, tOA); a.c16(7, 40); a.inv(0x71, ivo, [7]); a.mro(7)
        a.raw(0x4d | 7 << 8, 5 | 10 << 8); a.inv(0x6e, inv, [8, 6, 5]); a.mro(0)
        a.L('t1'); a.raw(0x0011)
        a.L('h'); a.raw(0x0d | 0 << 8); a.raw(0x0011)
        w = a.done(); return (13, 0, 3, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])
    code_gate = mk_gate(1); code_gate0 = mk_gate(0)   # X96_077: key40 0 in 12 MP mode

    # ---- run(): v15 = this. Called at camera open (Lpee.b / Lrbh.z / Lffw.handleMessage entry) and per request
    #      (getC2apiPref): once per process key40 = 1 BEFORE the first openCamera (8.3: the HAL takes the full-size
    #      mode at open), once per process the size probe ----
    a = A()
    a.inv(0x71, getp, []); a.mro(0); a.cs(1, S('x96g')); a.inv(0x72, mget, [0, 1]); a.mro(2); a.b21(0x39, 2, 'pr')
    a.inv(0x72, mput, [0, 1, 1])
    a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(2); a.b21(0x38, 2, 'g12')
    a.inv(0x71, gate, []); a.mro(2); a.go('g50')
    a.L('g12'); a.inv(0x71, g.M(ME, 'gate0', '()' + OBJ), []); a.mro(2)   # X96_077: 12 MP -> key40 0 (stock sensor mode)
    a.L('g50')
    a.t21(0x22, 14, tSB); a.inv(0x70, sbi, [14]); app(a, 14, 1, 'X96_078 gate at first open/request key40=')
    a.inv(0x6e, sbo, [14, 2]); a.inv(0x6e, sbt, [14]); a.mro(2); a.inv(0x71, lg, [2])
    a.inv(0x71, g.M(ME, 'tg', '()V'), [])   # X96_109: file name suffix _9.6-ER / SR / GR at camera open
    a.L('pr')
    a.cs(1, S('x96p')); a.inv(0x72, mget, [0, 1]); a.mro(2); a.b21(0x39, 2, 'ret')
    a.inv(0x72, mput, [0, 1, 1])
    a.t21(0x22, 14, tSB); a.inv(0x70, sbi, [14]); app(a, 14, 1, 'X96_076 probe')
    for cid in ('3', '4', '5', '9'):
        a.cs(1, S(cid)); a.inv(0x71, sz, [14, 1])
    a.inv(0x6e, sbt, [14]); a.mro(0); a.inv(0x71, lg, [0])
    a.L('ret')
    a.inv(0x71, g.M(ME, 'reg', '()V'), []); a.inv(0x71, g.M(ME, 'chk', '()V'), [])
    a.L('rv'); a.raw(0x000e)
    code_run = (16, 1, 4, a.done())


    # ---- X96_076 chk(): live toggle != static metadata GCam cached -> restart once (from run() and the pref listener) ----
    a = A()
    # X96_076: the Resolution toggle no longer matches the static metadata GCam cached at start -> restart the app once
    a.inv(0x71, getp, []); a.mro(0); a.cs(1, S('X96RES')); a.inv(0x72, mget, [0, 1]); a.mro(2); a.b21(0x38, 2, 'cr')
    a.cs(1, S('X96RST')); a.inv(0x72, mget, [0, 1]); a.mro(3); a.b21(0x39, 3, 'cr')
    a.inv(0x71, g.M(ME, 'pf', '()Z'), []); a.mr(3); a.cs(1, S('1')); a.inv(0x6e, oeq, [1, 2]); a.mr(4); a.b22(0x32, 3, 4, 'cr')
    a.cs(1, S('X96RST')); a.inv(0x72, mput, [0, 1, 1])
    a.cs(1, S('X96_076 Resolution toggled (static metadata was ')); a.t21(0x22, 5, tSB); a.inv(0x70, sbi, [5]); a.inv(0x6e, sbs, [5, 1])
    a.inv(0x6e, sbo, [5, 2]); a.cs(1, S(') -> restarting the camera app')); a.inv(0x6e, sbs, [5, 1])
    a.inv(0x6e, sbt, [5]); a.mro(1); a.inv(0x71, lg, [1])
    a.inv(0x71, g.M(ME, 'rst', '()V'), [])
    a.L('cr'); a.raw(0x000e)
    code_chk = (6, 0, 3, a.done())

    # ---- X96_076 reg(): once per process, listen for SharedPreferences changes (the Resolution toggle) on a strongly
    #      held helper instance (props X96L; prefs keep listeners weakly); never throws ----
    SPc = 'Landroid/content/SharedPreferences;'; SPL = 'Landroid/content/SharedPreferences$OnSharedPreferenceChangeListener;'
    a = A()
    a.L('t0')
    a.inv(0x71, getp, []); a.mro(5); a.cs(1, S('X96L')); a.inv(0x72, mget, [5, 1]); a.mro(2); a.b21(0x39, 2, 'x')
    a.cs(0, S('android.app.ActivityThread')); a.inv(0x71, fn, [0]); a.mro(0)
    a.c4(1, 0); a.raw(0x23 | 2 << 8 | 1 << 12, tCLSA); a.cs(3, S('currentApplication')); a.inv(0x6e, gm, [0, 3, 2]); a.mro(0)
    a.raw(0x23 | 2 << 8 | 1 << 12, tOA); a.c4(3, 0); a.inv(0x6e, inv, [0, 3, 2]); a.mro(0); a.b21(0x38, 0, 'x'); a.t21(0x1f, 0, tCTX)
    a.inv(0x71, g.M('Landroid/preference/PreferenceManager;', 'getDefaultSharedPreferences', '(' + CTX + ')' + SPc), [0]); a.mro(0)
    a.t21(0x22, 4, tME); a.inv(0x70, meinit, [4])
    a.inv(0x72, g.M(SPc, 'registerOnSharedPreferenceChangeListener', '(' + SPL + ')V'), [0, 4])
    a.cs(1, S('X96L')); a.inv(0x72, mput, [5, 1, 4])
    a.cs(1, S('X96_076 Resolution toggle listener registered')); a.inv(0x71, lg, [1])
    a.L('t1')
    a.L('x'); a.raw(0x000e)
    a.L('h'); a.raw(0x000e)
    w = a.done(); code_reg = (6, 0, 3, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

    # ---- onSharedPreferenceChanged(prefs, key): v1 this, v2 prefs, v3 key -> chk() ----
    a = A(); a.inv(0x71, g.M(ME, 'chk', '()V'), []); a.raw(0x000e); code_spc = (4, 3, 0, a.done())

    # ---- apply(Object dev, Object list): v12 this, v13 dev, v14 list; returns list or new list ----
    a = A()
    a.t21(0x22, 11, tSB); a.inv(0x70, sbi, [11]); app(a, 11, 0, 'X96 session dev=')
    a.L('t0')
    # X96_093: defringe. Lkfz.c / Lkhc.a (GCam's final YuvImage, before the post-process step and the JPEG) call
    #   apply(yuv, yuv) -> df(YuvImage) -> native N.x on the luma / chroma planes.
    YIM = 'Lcom/google/googlex/gcam/YuvImage;'; IIU = 'Lcom/google/googlex/gcam/InterleavedImageU8;'
    if DFS:
        a.iof(1, 13, g.T(YIM)); a.b21(0x38, 1, 'ndf'); a.t21(0x1f, 13, g.T(YIM))
        a.inv(0x71, g.M(ME, 'df', '(' + YIM + ')V'), [13]); a.raw(0x11 | 14 << 8)
        a.L('ndf')
    # X96_121: diagnosis - which final-image callback 9.6 uses (no X96_120 df entry either): hooks call apply("image", img)
    a.cs(1, S('image')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'nimg')
    a.iof(1, 14, g.T(IIU)); a.b21(0x38, 1, 'imgq'); a.t21(0x1f, 14, g.T(IIU))
    a.inv(0x71, g.M(ME, 'rg', '(' + IIU + ')V'), [14]); a.raw(0x11 | 14 << 8)   # X96_122: defringe + stretch on the final RGB
    a.L('imgq'); a.raw(0x11 | 14 << 8)
    a.L('nimg')
    # X96_090: "open" (before CameraManager.openCamera in Lpee.b / Lrbh.z; v14 = camera id): key40 follows the camera.
    #   The vivo full-size mode (key40 1) is process-wide; left on, the front sensor opened in it gave pink pictures.
    #   Rear id in 50 MP mode -> key40 1, anything else (front, 12 MP) -> key40 0, before the HAL opens the camera.
    # X96_133: Lila.b(Lsyi) (GCam's FindFirstCamera for the shot's static metadata): apply(syi, syi). LMC's per-lens
    #   sensor id gave the front the main camera's id -> GCam used the main camera's static metadata for the front
    #   (12 MP: 4080x3064 + main CFA = the crop / x=1 shift; 50 MP: 8192x6144 -> SIGSEGV). Front open -> X96FSY.
    a.iof(1, 13, g.T('Lsyi;')); a.b21(0x38, 1, 'nsy')
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96CAM')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'sy1')
    a.cs(1, S('1')); a.inv(0x6e, oeq, [1, 7]); a.mr(1); a.b21(0x38, 1, 'sy1')
    a.cs(6, S('X96FSY')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'sy1'); a.raw(0x11 | 7 << 8)
    a.L('sy1'); a.raw(0x11 | 14 << 8)
    a.L('nsy')
    a.cs(1, S('open')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'nopn')
    a.iof(1, 14, g.T(STR)); a.b21(0x38, 1, 'opr'); a.t21(0x1f, 14, g.T(STR))
    a.inv(0x71, getp, []); a.mro(3); a.cs(1, S('X96CAM')); a.inv(0x72, mput, [3, 1, 14])   # X96_126 camera being opened; X96_132: stored before on() (front -> rear switch)
    rear(a, 14, 1, 'op0')
    a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(1); a.b21(0x38, 1, 'op0')
    a.inv(0x71, g.M(ME, 'gate', '()' + OBJ), []); a.mro(2); a.go('opl')
    a.L('op0'); a.inv(0x71, g.M(ME, 'gate0', '()' + OBJ), []); a.mro(2)
    a.L('opl'); a.b21(0x38, 2, 'opk'); a.inv(0x71, getp, []); a.mro(3); a.cs(1, S('X96K40')); a.inv(0x72, mput, [3, 1, 2])
    a.L('opk')   # X96_124: key40 of the camera being opened ('1' = rear 50 MP)
    a.t21(0x22, 10, tSB); a.inv(0x70, sbi, [10]); app(a, 10, 1, 'X96_090 open camera '); a.inv(0x6e, sbo, [10, 14])
    app(a, 10, 1, ' -> key40='); a.inv(0x6e, sbo, [10, 2]); a.inv(0x6e, sbt, [10]); a.mro(1); a.inv(0x71, lg, [1])
    a.L('opr'); a.raw(0x11 | 14 << 8)
    a.L('nopn')
    # X96_076: shot EV (AeShotParams.g(F), patched in classes3 to pass (this, Float ev) here): rear cameras get -1.0 EV
    #   on top of GCam's / the slider's value (8.3 night-key level; owner test 2026-11-28: EV -1 = reality). Viewfinder
    #   and shot both follow it. Front camera (X96ID "1") and no session: unchanged. Always returns a Float.
    AESP = 'Lcom/google/googlex/gcam/AeShotParams;'
    a.iof(1, 13, g.T('Lcom/google/googlex/gcam/ShotParams;')); a.b21(0x38, 1, 'nzs')        # X96_088: shot output size
    a.inv(0x71, g.M(ME, 'zs', '(' + OBJ + ')V'), [13]); a.raw(0x11 | 14 << 8)
    a.L('nzs')
    a.iof(1, 13, g.T(AESP)); a.b21(0x38, 1, 'nae')
    a.iof(8, 14, tFLT); a.b21(0x38, 8, 'aer')
    a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(8); a.b21(0x38, 8, 'aer'); a.go('aer')   # X96_076: no EV offset in HDR+e   # X96_076: EV offset only in 50 MP mode
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96ID')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'aer')
    a.cs(6, S('1')); a.inv(0x6e, oeq, [6, 7]); a.mr(8); a.b21(0x39, 8, 'aer')
    a.cs(6, S('6')); a.inv(0x6e, oeq, [6, 7]); a.mr(8); a.b21(0x39, 8, 'aer')
    a.t21(0x1f, 14, tFLT); a.inv(0x6e, fltv, [14]); a.mr(8)
    a.raw(0x15 | 9 << 8, 0xbf80); a.raw(0xc6 | 8 << 8 | 9 << 12)                  # + (-1.0f)
    a.inv(0x71, g.M(FLTc, 'valueOf', '(F)' + FLTc), [8]); a.mro(14)
    a.cs(6, S('X96EVL')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x39, 7, 'aer'); a.inv(0x72, mput, [5, 6, 6])
    a.cs(0, S('X96_076 shot EV -1.0 on the rear cameras (8.3 night-key level), viewfinder and shot')); a.inv(0x71, lg, [0])
    a.L('aer'); a.raw(0x11 | 14 << 8)
    a.L('nae')
    # X96_076: GCam's payload burst plan. Lldp.b entry (dev = FrameRequestVector, frames to capture): X96PSZ = count,
    #   X96PT = now, old plan cleared. Lldp.d after SENSOR_SENSITIVITY (dev = Integer ISO, arg = FrameRequest): first
    #   frame of the burst -> X96PISO = ISO, X96PET = Ltbt.f(FrameRequest.a()) ns (exactly what GCam puts on its request).
    a.iof(1, 13, g.T('Lcom/google/googlex/gcam/FrameRequestVector;')); a.b21(0x38, 1, 'nfrv')
    a.t21(0x1f, 13, g.T('Lcom/google/googlex/gcam/FrameRequestVector;')); a.inv(0x6e, g.M('Lcom/google/googlex/gcam/FrameRequestVector;', 'a', '()J'), [13]); a.mrw(2); a.inv(0x71, lvo, [2, 3]); a.mro(2)
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96PSZ')); a.inv(0x72, mput, [5, 6, 2])
    a.inv(0x71, now, []); a.mrw(2); a.inv(0x71, lvo, [2, 3]); a.mro(2); a.cs(6, S('X96PT')); a.inv(0x72, mput, [5, 6, 2])
    a.cs(6, S('X96PET')); a.inv(0x72, mrem, [5, 6]); a.cs(6, S('X96PISO')); a.inv(0x72, mrem, [5, 6])
    a.raw(0x11 | 14 << 8)
    a.L('nfrv')
    a.iof(1, 13, tINTc); a.b21(0x38, 1, 'npl'); a.iof(1, 14, g.T('Lcom/google/googlex/gcam/FrameRequest;')); a.b21(0x38, 1, 'npl')
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96PET')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x39, 7, 'plr')
    a.t21(0x1f, 14, g.T('Lcom/google/googlex/gcam/FrameRequest;')); a.inv(0x6e, g.M('Lcom/google/googlex/gcam/FrameRequest;', 'a', '()F'), [14]); a.mr(2)
    a.inv(0x71, g.M('Ltbt;', 'f', '(F)J'), [2]); a.mrw(2); a.inv(0x71, lvo, [2, 3]); a.mro(2); a.inv(0x72, mput, [5, 6, 2])
    a.cs(6, S('X96PISO')); a.inv(0x72, mput, [5, 6, 13])
    a.L('plr'); a.raw(0x11 | 14 << 8)
    a.L('npl')
    # X96_076: FrameMetadata gains (Ltbt.w, dev = the frame's Lpro, arg = float[]{analog, digital}). 50 MP ZSL shot at
    #   GCam's PSL plan (X96ZM): our frame's TET (X96ZET x delivered ISO X96DISO, else X96ZISO) / this ZSL frame's own
    #   TET (exposure x ISO from its result) -> analog x r (if < 1: analog 1, digital x rest). |r - 1| < 3 %: unchanged.
    a.iof(1, 13, tPRO); a.b21(0x38, 1, 'nzp'); a.iof(1, 14, tFARR); a.b21(0x38, 1, 'nzp')
    a.inv(0x71, getp, []); a.mro(10); a.cs(6, S('X96ZM')); a.inv(0x72, mget, [10, 6]); a.mro(7); a.b21(0x38, 7, 'zpr')
    a.cs(6, S('X96ZH')); a.inv(0x72, mget, [10, 6]); a.mro(7); a.b21(0x38, 7, 'zfr')   # X96_101: HDR+e = ISO clamp only
    a.cs(6, S('X96DISO')); a.inv(0x72, mget, [10, 6]); a.mro(6); a.b21(0x38, 6, 'zpr'); a.t21(0x1f, 6, tINTc); a.inv(0x6e, ivl, [6]); a.mr(6)
    a.cs(7, S('X96ZISO')); a.inv(0x72, mget, [10, 7]); a.mro(7); a.b21(0x38, 7, 'zpr'); a.t21(0x1f, 7, tINTc); a.inv(0x6e, ivl, [7]); a.mr(7)
    a.raw(0x82 | 6 << 8 | 6 << 12); a.raw(0x82 | 7 << 8 | 7 << 12); a.raw(0xc9 | 6 << 8 | 7 << 12); a.go('zrc')   # v6 = delivered / plan ISO
    a.L('zfr')
    a.t21(0x1f, 13, tPRO)
    a.raw(0x62 | 2 << 8, cET); a.inv(0x72, proa, [13, 2]); a.mro(2); a.b21(0x38, 2, 'zpr')
    a.raw(0x62 | 4 << 8, cISO); a.inv(0x72, proa, [13, 4]); a.mro(4); a.b21(0x38, 4, 'zpr')
    a.t21(0x1f, 2, tLNG); a.inv(0x6e, llv, [2]); a.mrw(2); a.raw(0x86 | 2 << 8 | 2 << 12)              # v2:v3 = frame ET (double)
    a.t21(0x1f, 4, tINTc); a.inv(0x6e, ivl, [4]); a.mr(4); a.raw(0x83 | 6 << 8 | 4 << 12); a.raw(0xcd | 2 << 8 | 6 << 12)   # x ISO
    a.cs(6, S('X96ZET')); a.inv(0x72, mget, [10, 6]); a.mro(4); a.b21(0x38, 4, 'zpr')
    a.t21(0x1f, 4, tLNG); a.inv(0x6e, llv, [4]); a.mrw(4); a.raw(0x86 | 4 << 8 | 4 << 12)              # v4:v5 = our ET
    a.cs(6, S('X96DISO')); a.inv(0x72, mget, [10, 6]); a.mro(6); a.b21(0x39, 6, 'zis')
    a.cs(6, S('X96ZISO')); a.inv(0x72, mget, [10, 6]); a.mro(6); a.b21(0x38, 6, 'zpr')
    a.L('zis'); a.t21(0x1f, 6, tINTc); a.inv(0x6e, ivl, [6]); a.mr(6); a.raw(0x83 | 8 << 8 | 6 << 12); a.raw(0xcd | 4 << 8 | 8 << 12)
    a.raw(0xce | 4 << 8 | 2 << 12); a.raw(0x8c | 6 << 8 | 4 << 12)                                      # v6 = r (float)
    a.L('zrc')
    a.raw(0x14 | 7 << 8, 0x51EC, 0x3F78); a.raw(0x2d | 8 << 8, 6 | 7 << 8); a.b21(0x3a, 8, 'zap')     # r < 0.97
    a.raw(0x14 | 7 << 8, 0xD70A, 0x3F83); a.raw(0x2d | 8 << 8, 6 | 7 << 8); a.b21(0x3d, 8, 'zpr')     # r <= 1.03: keep
    a.L('zap'); a.t21(0x1f, 14, tFARR); a.c4(7, 0); a.raw(0x44 | 8 << 8, 14 | 7 << 8); a.raw(0xc8 | 8 << 8 | 6 << 12)
    a.raw(0x15 | 9 << 8, 0x3f80); a.raw(0x2d | 1 << 8, 8 | 9 << 8); a.b21(0x3a, 1, 'zlo')
    a.raw(0x4b | 8 << 8, 14 | 7 << 8); a.go('zlg')
    a.L('zlo'); a.raw(0x4b | 9 << 8, 14 | 7 << 8); a.c4(7, 1); a.raw(0x44 | 9 << 8, 14 | 7 << 8); a.raw(0xc8 | 9 << 8 | 8 << 12)
    a.raw(0x4b | 9 << 8, 14 | 7 << 8)
    a.L('zlg'); a.cs(7, S('X96ZL')); a.inv(0x72, mget, [10, 7]); a.mro(8); a.b21(0x39, 8, 'zpr'); a.inv(0x72, mput, [10, 7, 7])
    a.t21(0x22, 3, tSB); a.inv(0x70, sbi, [3]); app(a, 3, 0, 'X96_103 frame metadata: gain x '); a.inv(0x6e, g.M(SB, 'append', '(F)' + SB), [3, 6])
    app(a, 3, 0, ' (ZSL at the PSL plan: our TET vs the replaced frame; HDR+e / viewfinder exposure kept: delivered / requested ISO)')
    a.inv(0x6e, sbt, [3]); a.mro(0); a.inv(0x71, lg, [0])
    a.L('zpr'); a.raw(0x11 | 14 << 8)
    a.L('nzp')
    # X96_006: info path - arg0 not a CameraDevice: log "X96 <arg0> | <arg1>" (CaptureFailure: reason / captured /
    # frame, first 30 only), return arg1
    a.iof(1, 13, tDEV); a.b21(0x39, 1, 'dev')
    # X96_010: HDR+ burst frame (Lhwy.t 'createHdrPlusFrame'): fire the 50 MP burst if none in the last 6 s, then wait
    #   up to 3 s for a queued 50 MP frame; got one -> close the original, return ours. Else the original.
    # X96_076: "max_hdr_plus_burst_frame_count" (Liim.a, GCam's HDR+ max payload frames, Integer): logged; in 50 MP
    #   HDR+e -> LMC's HDR+e frames setting (Lmod/add.setHDRFcount, per lens; 80 when unset), capped at 15
    a.cs(1, S('max_hdr_plus_burst_frame_count')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'nmf')
    a.t21(0x22, 10, tSB); a.inv(0x70, sbi, [10]); app(a, 10, 0, 'X96_076 GCam HDR+ max payload frames = '); a.inv(0x6e, sbo, [10, 14])
    a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(1); a.b21(0x38, 1, 'mfl')
    a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(1); a.b21(0x38, 1, 'mfl')
    a.inv(0x71, getp, []); a.mro(2); a.cs(1, S('X96S')); a.inv(0x72, mget, [2, 1]); a.mro(1); a.b21(0x38, 1, 'mfl')   # X96_089: front -> GCam's own
    a.inv(0x71, g.M('Lmod/add;', 'setHDRFcount', '()I'), []); a.mr(2); a.b21(0x3d, 2, 'mfl')   # <= 0: keep
    a.c16(3, 25); a.b22(0x37, 2, 3, 'mfk'); a.c16(2, 25)
    a.L('mfk'); a.inv(0x71, ivo, [2]); a.mro(14); app(a, 10, 0, ' -> 50 MP HDR+e: '); a.inv(0x6e, sbo, [10, 14])
    app(a, 10, 0, ' (LMC HDR+e frames, max 25)')
    a.L('mfl'); a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0]); a.raw(0x11 | 14 << 8)
    a.L('nmf')
    a.cs(1, S('createHdrPlusFrame')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'nhp')
    a.b21(0x38, 14, 'hret')
    DX0, DY0 = [int(x) for x in __import__('os').environ.get('X96SHIFT', '1,0').split(',')]
    # X96_126: front (camera "1") HDR+ frames are 4096x3072 but GCam checks them against the front's 4080x3064 active
    #   area (CheckPayloadBaseFrameSize) -> hand GCam an X96K view: same buffer / row stride, 4080x3064 (top-left crop,
    #   Bayer phase kept), no HardwareBuffer (GCam reads the plane).
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96CAM')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'nfc')
    a.cs(1, S('1')); a.inv(0x6e, oeq, [1, 7]); a.mr(1); a.b21(0x38, 1, 'nfc')
    a.cs(6, S('X96FSY')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x39, 7, 'nfc')   # X96_133: front has its own static metadata -> no crop
    a.iof(1, 14, tPRW); a.b21(0x38, 1, 'nfc'); a.t21(0x1f, 14, tPRW)
    a.inv(0x72, g.M(PRW, 'c', '()I'), [14]); a.mr(1); a.c16(2, 4096); a.b22(0x33, 1, 2, 'nfc')
    a.inv(0x72, g.M(PRW, 'b', '()I'), [14]); a.mr(1); a.c16(2, 3072); a.b22(0x33, 1, 2, 'nfc')
    a.t21(0x22, 10, g.T('LX96K;')); a.inv(0x70, g.M('LX96K;', '<init>', '(' + PRW + ')V'), [10, 14])
    a.cs(0, S('X96_133 fallback: front HDR+ frame 4096x3072 -> GCam 4080x3064 from x=%d y=%d' % (DX0, DY0))); a.inv(0x71, lg, [0])
    a.raw(0x11 | 10 << 8)
    a.L('nfc')
    a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(1); a.b21(0x38, 1, 'hret')   # X96_076: 12 MP selected -> GCam's own frame
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96S')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'hret')
    a.cs(6, S('X96MF')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x39, 7, 'nofi'); a.c4(1, 0); a.inv(0x71, fi, [1, 1])
    a.L('nofi')
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96MB')); a.inv(0x72, mget, [5, 6]); a.mro(8); a.b21(0x38, 8, 'hw0')
    a.cs(6, S('X96Q')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'hsp'); a.t21(0x1f, 7, tCLQ)
    a.inv(0x6e, clqp, [7]); a.mro(9); a.b21(0x39, 9, 'hgot')
    a.L('hsp'); a.cs(6, S('X96SP')); a.inv(0x72, mget, [5, 6]); a.mro(9); a.b21(0x38, 9, 'hw0')
    a.cs(6, S('X96SC')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.c4(4, 0); a.b21(0x38, 7, 'hsc'); a.t21(0x1f, 7, tINTc); a.inv(0x6e, ivl, [7]); a.mr(4)
    a.L('hsc'); a.raw(0xd8 | 4 << 8, 4 | 1 << 8); a.inv(0x71, ivo, [4]); a.mro(7); a.inv(0x72, mput, [5, 6, 7])
    a.t21(0x22, 10, tF); a.t21(0x1f, 9, tPNG); a.t21(0x1f, 8, tBB); a.inv(0x70, finit2, [10, 9, 8]); a.raw(0x59 | 4 << 8 | 10 << 12, fFk_h)
    a.t21(0x1f, 14, tPRW); a.inv(0x72, prwc, [14])
    a.c4(5, 1); a.b22(0x33, 4, 5, 'hsr')
    a.cs(0, S('X96 hdr+ frame past our captures -> merged spare copy (no wait, no 12 MP frame)')); a.inv(0x71, lg, [0])
    a.L('hsr'); a.raw(0x11 | 10 << 8)
    a.L('hw0')
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96T')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'hret')
    a.t21(0x1f, 7, tLNG); a.inv(0x6e, llv, [7]); a.mrw(2); a.inv(0x71, now, []); a.mrw(4); a.raw(0x9c | 4 << 8, 4 | 2 << 8)
    a.c16(0, 20000); a.raw(0x81 | 0 << 8 | 0 << 12); a.raw(0x31 | 0 << 8, 4 | 0 << 8); a.b21(0x3b, 0, 'hret')   # X96_076: >= 20 s (was 8: 21-frame HDR+e runs ~8.3 s, last frames fell back to GCam's 12 MP)
    a.inv(0x71, now, []); a.mrw(2)
    a.L('hw'); a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96Q')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'hs')
    a.t21(0x1f, 7, tCLQ); a.inv(0x6e, clqp, [7]); a.mro(9); a.b21(0x39, 9, 'hgot')
    a.L('hs'); a.inv(0x71, now, []); a.mrw(4); a.raw(0x9c | 4 << 8, 4 | 2 << 8)
    a.c16(0, 3000); a.raw(0x81 | 0 << 8 | 0 << 12); a.raw(0x31 | 0 << 8, 4 | 0 << 8); a.b21(0x3b, 0, 'hno')
    a.c16(0, 20); a.raw(0x81 | 0 << 8 | 0 << 12); a.inv(0x71, sleep, [0, 1]); a.go('hw')
    # X96_076: a 50 MP frame left in the queue from an earlier shot (paced captures GCam did not take) must not go into
    #   this burst: it is older than this shot's own HDR+ frame by more than 1 s -> close it and wait for a fresh one.
    # X96_076: stale = captured at or before the newest 50 MP frame seen when this shot fired (X96FTS). 053-056 compared
    #   with GCam's own frame, which in HDR+e is captured AFTER ours -> fresh frames were dropped (log 211fdd79).
    a.L('hgot'); a.t21(0x1f, 9, tPNG); a.inv(0x6e, g.M(PNG, 'd', '()J'), [9]); a.mrw(2)   # v2/v3 frame ts (v5 = map below)
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96FTS')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'hfresh')
    a.t21(0x1f, 7, tLNG); a.inv(0x6e, llv, [7]); a.mrw(6); a.raw(0x31 | 0 << 8, 2 | 6 << 8); a.b21(0x3c, 0, 'hfresh')
    a.inv(0x6e, pngc, [9]); a.cs(0, S('X96_076 hdr+ frame: dropped a stale 50 MP frame from an earlier shot')); a.inv(0x71, lg, [0])
    a.inv(0x71, now, []); a.mrw(2); a.go('hw')
    a.L('hfresh'); a.t21(0x22, 10, tSB); a.inv(0x70, sbi, [10]); app(a, 10, 0, 'X96 hdr+ frame '); a.inv(0x6e, sbo, [10, 14])
    app(a, 10, 0, ' -> '); a.inv(0x6e, sbo, [10, 9]); a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0])
    a.t21(0x1f, 14, tPRW); a.inv(0x72, prwc, [14]); a.inv(0x71, mgm, [9]); a.mro(9); a.raw(0x11 | 9 << 8)
    a.L('hno'); a.t21(0x22, 10, tSB); a.inv(0x70, sbi, [10]); app(a, 10, 0, 'X96 hdr+ frame: no 50 MP frame in 3 s, kept ')
    a.inv(0x6e, sbo, [10, 14]); a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0]); a.raw(0x11 | 14 << 8)
    a.L('hret'); a.raw(0x11 | 14 << 8)
    a.L('nhp')
    # X96_015: StaticMetadata for main only. arg1 Lpnu (Ltbt.x entry): X96SM = camera id ("3" = main), logged.
    #   arg1 StaticMetadata (after the sizes are set) and X96SM == "3": pixel array, active area, frame_raw_max
    #   8192x6144, black regions cleared.
    a.cs(1, S('sensor')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'nsn')
    a.iof(1, 14, tPNU); a.b21(0x38, 1, 'nsp')
    a.t21(0x1f, 14, tPNU); a.inv(0x72, pnuj, [14]); a.mro(2); a.inv(0x6e, ots, [2]); a.mro(2)
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96SM')); a.inv(0x72, mput, [5, 6, 2])
    a.t21(0x22, 10, tSB); a.inv(0x70, sbi, [10]); app(a, 10, 0, 'X96 static metadata for camera '); a.inv(0x6e, sbs, [10, 2])
    a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0]); a.go('snr')
    a.L('nsp'); a.iof(1, 14, tSM); a.b21(0x38, 1, 'snr')
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96RES')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x39, 7, 'smres')
    a.inv(0x71, g.M(ME, 'pf', '()Z'), []); a.mr(1); a.cs(7, S('0')); a.b21(0x38, 1, 'smr0'); a.cs(7, S('1'))
    a.L('smr0'); a.inv(0x72, mput, [5, 6, 7])
    a.L('smres')
    # X96_133: main ("3") -> X96MSY = its sensor id. Front ("1"): if its sensor id equals the main one, GCam's front id
    #   Lsyi.q; X96FSY = the front id; pixel array / active area / raw max 4096x3072 (its RAW stream), black regions cleared.
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96SM')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'fs0')
    a.t21(0x1f, 14, tSM)
    a.cs(1, S('3')); a.inv(0x6e, oeq, [1, 7]); a.mr(1); a.b21(0x38, 1, 'fs1')
    a.inv(0x6e, g.M(SMc, 'g', '()Lsyi;'), [14]); a.mro(2); a.b21(0x38, 2, 'fs0'); a.cs(6, S('X96MSY')); a.inv(0x72, mput, [5, 6, 2]); a.go('fs0')
    a.L('fs1'); a.cs(1, S('1')); a.inv(0x6e, oeq, [1, 7]); a.mr(1); a.b21(0x38, 1, 'fs0')
    a.inv(0x6e, g.M(SMc, 'g', '()Lsyi;'), [14]); a.mro(2)
    a.cs(6, S('X96MSY')); a.inv(0x72, mget, [5, 6]); a.mro(3); a.b21(0x38, 3, 'fs2')
    a.b21(0x38, 2, 'fs3'); a.inv(0x6e, oeq, [2, 3]); a.mr(1); a.b21(0x38, 1, 'fs2')
    a.L('fs3'); a.raw(0x62 | 2 << 8, g.Fd('Lsyi;', 'q', 'Lsyi;')); a.inv(0x6e, g.M(SMc, 'r', '(Lsyi;)V'), [14, 2])
    a.L('fs2'); a.cs(6, S('X96FSY')); a.inv(0x72, mput, [5, 6, 2])
    a.t21(0x22, 10, tSB); a.inv(0x70, sbi, [10]); app(a, 10, 0, 'X96_133 front static metadata: sensor id '); a.inv(0x6e, sbo, [10, 2])
    app(a, 10, 0, ' (main '); a.inv(0x6e, sbo, [10, 3]); app(a, 10, 0, '), 4096x3072 (pixel array, active area, raw max), black regions cleared')
    a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0])
    a.c16(2, 4096); a.c16(3, 3072); a.c4(4, 0)
    a.inv(0x6e, smq, [14, 2]); a.inv(0x6e, smp, [14, 3]); a.inv(0x6e, sml, [14, 2]); a.inv(0x6e, smk, [14, 3])
    a.t21(0x22, 9, tPR); a.inv(0x70, pri, [9]); a.inv(0x6e, pr_i, [9, 4]); a.inv(0x6e, pr_j, [9, 2])
    a.inv(0x6e, pr_k, [9, 4]); a.inv(0x6e, pr_l, [9, 3]); a.inv(0x6e, smi, [14, 9])
    a.t21(0x22, 9, tPRV); a.inv(0x70, prvi, [9])
    a.raw(0x53 | 2 << 8 | 14 << 12, fSMa); a.raw(0x53 | 5 << 8 | 9 << 12, fPRVa)
    a.raw(0x07 | 4 << 8 | 14 << 12); a.raw(0x07 | 7 << 8 | 9 << 12)
    a.raw(0x0677, obrs, 2)
    a.go('snr')
    a.L('fs0')
    a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(1); a.b21(0x38, 1, 'sm12')   # X96_076: 12 MP -> stock static metadata
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96SM')); a.inv(0x72, mget, [5, 6]); a.mro(7)
    a.b21(0x38, 7, 'snr'); rear(a, 7, 1, 'snr')
    a.t21(0x1f, 14, tSM); a.c16(2, 8192); a.c16(3, 6144); a.c4(4, 0)
    a.inv(0x6e, smq, [14, 2]); a.inv(0x6e, smp, [14, 3]); a.inv(0x6e, sml, [14, 2]); a.inv(0x6e, smk, [14, 3])
    a.t21(0x22, 9, tPR); a.inv(0x70, pri, [9]); a.inv(0x6e, pr_i, [9, 4]); a.inv(0x6e, pr_j, [9, 2])
    a.inv(0x6e, pr_k, [9, 4]); a.inv(0x6e, pr_l, [9, 3]); a.inv(0x6e, smi, [14, 9])
    a.t21(0x22, 9, tPRV); a.inv(0x70, prvi, [9])
    a.raw(0x53 | 2 << 8 | 14 << 12, fSMa); a.raw(0x53 | 5 << 8 | 9 << 12, fPRVa)     # iget-wide v2 = sm.a, v5 = vec.a
    a.raw(0x07 | 4 << 8 | 14 << 12); a.raw(0x07 | 7 << 8 | 9 << 12)                # v4 = sm, v7 = vec
    a.raw(0x0677, obrs, 2)                       # invoke-static/range {v2..v7}: (J sm.a, SM, J vec.a, vec)
    a.cs(0, S('X96 static metadata main -> 8192x6144 (pixel array, active area, raw max), black regions cleared'))
    a.inv(0x71, lg, [0])
    a.go('snr')
    a.L('sm12'); a.cs(0, S('X96_076 static metadata left stock (Resolution = 12 MP)')); a.inv(0x71, lg, [0])
    a.L('snr'); a.raw(0x11 | 14 << 8)
    a.L('nsn')
    # X96_016: "ISO" (Lila.d, ZSL frame result Lpro): store SENSOR_EXPOSURE_TIME (Long) / SENSOR_SENSITIVITY (Integer)
    a.cs(1, S('ISO')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'niso')
    a.iof(1, 14, tPRO); a.b21(0x38, 1, 'iret'); a.t21(0x1f, 14, tPRO)
    a.raw(0x62 | 2 << 8, cET); a.inv(0x72, proa, [14, 2]); a.mro(2); a.b21(0x38, 2, 'iret')
    a.raw(0x62 | 3 << 8, cISO); a.inv(0x72, proa, [14, 3]); a.mro(3); a.b21(0x38, 3, 'iret')
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96ET')); a.inv(0x72, mput, [5, 6, 2]); a.cs(6, S('X96ISO')); a.inv(0x72, mput, [5, 6, 3])
    a.raw(0x62 | 7 << 8, cFD); a.inv(0x72, proa, [14, 7]); a.mro(7); a.b21(0x38, 7, 'fd0'); a.cs(6, S('X96FD')); a.inv(0x72, mput, [5, 6, 7])
    a.L('fd0')
    a.t21(0x22, 10, tSB); a.inv(0x70, sbi, [10]); app(a, 10, 0, 'X96 zsl exposure ns='); a.inv(0x6e, sbo, [10, 2])
    app(a, 10, 0, ' iso='); a.inv(0x6e, sbo, [10, 3])
    # X96_086E: zoom diagnosis (on 084 code, 085 top-up left out: 085 fails to verify at apply 0x263)
    a.raw(0x62 | 7 << 8, cCROP); a.inv(0x72, proa, [14, 7]); a.mro(7); app(a, 10, 0, ' crop='); a.inv(0x6e, sbo, [10, 7])
    # X96_088: remember the crop width (digital zoom, 4080 scale) for zs: X96CW
    a.b21(0x38, 7, 'cr0'); a.t21(0x1f, 7, tRECT)
    a.inv(0x6e, g.M(RECT, 'width', '()I'), [7]); a.mr(8); a.inv(0x71, ivo, [8]); a.mro(8); a.cs(6, S('X96CW')); a.inv(0x72, mput, [5, 6, 8])
    a.L('cr0')
    a.raw(0x62 | 7 << 8, cAER); a.inv(0x72, proa, [14, 7]); a.mro(7); app(a, 10, 0, ' aeReg=')
    a.t21(0x1f, 7, tOA); a.inv(0x71, ats, [7]); a.mro(7); a.inv(0x6e, sbs, [10, 7])
    a.raw(0x62 | 7 << 8, cAES); a.inv(0x72, proa, [14, 7]); a.mro(7); app(a, 10, 0, ' aeState='); a.inv(0x6e, sbo, [10, 7])
    a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0])
    a.L('iret'); a.raw(0x11 | 14 << 8)
    a.L('niso')
    # X96_019: "noise" (Ltbt.w, Pair[] noise profile): while a merged 50 MP result exists (X96MB) S x 0.08, O x 0.04
    a.cs(1, S('noise')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'nnz')
    a.inv(0x71, getp, []); a.mro(5); a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(7); a.b21(0x38, 7, 'nzr')   # X96_076: 50 MP mode only
    a.cs(6, S('X96S')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'nzr')   # X96_089: no rear session (front) -> stock
    # X96_131: merge 3 (GR, ZSL or HDR+e) and dark ZSL (X96ZH) -> S x0.5 O x0.5: stock (vivo profile ~3x the real noise)
    #   let merge 3 accept mismatched tiles (ghosts), x0.30 / x0.10 made it reject tile by tile (blocks, X96_112 / 114).
    #   HDR+e in every mode x0.5 as well (owner); only merge 1 ZSL keeps x0.30 / x0.10 (X96_091).
    a.inv(0x71, g.M(ME, 'm3', '()Z'), []); a.mr(7); a.b21(0x39, 7, 'nzh')
    a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(7); a.b21(0x39, 7, 'nzh')   # X96_131: HDR+e (any merge) x0.5 too (owner)
    a.cs(6, S('X96ZH')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x39, 7, 'nzh')
    def nzloop(sfx, sw, ow, msg):
        a.iof(1, 14, tPRA); a.b21(0x38, 1, 'nzr'); a.t21(0x1f, 14, tPRA)
        a.raw(0x21 | 2 << 8 | 14 << 12); a.raw(0x23 | 3 << 8 | 2 << 12, tPRA); a.c4(4, 0)
        a.L('nzl' + sfx); a.b22(0x35, 4, 2, 'nzd' + sfx)
        a.raw(0x46 | 6 << 8, 14 | 4 << 8); a.b21(0x38, 6, 'nzn' + sfx)
        a.raw(0x54 | 7 << 8 | 6 << 12, fPF); a.t21(0x1f, 7, tDBL); a.inv(0x6e, dblv, [7]); a.mrw(8)
        a.raw(0x18 | 0 << 8, *sw); a.raw(0xcd | 8 << 8 | 0 << 12); a.inv(0x71, dblo, [8, 9]); a.mro(7)
        a.raw(0x54 | 10 << 8 | 6 << 12, fPS); a.t21(0x1f, 10, tDBL); a.inv(0x6e, dblv, [10]); a.mrw(8)
        a.raw(0x18 | 0 << 8, *ow); a.raw(0xcd | 8 << 8 | 0 << 12); a.inv(0x71, dblo, [8, 9]); a.mro(10)
        a.t21(0x22, 6, tPRc); a.inv(0x70, pairi, [6, 7, 10]); a.raw(0x4d | 6 << 8, 3 | 4 << 8)
        a.L('nzn' + sfx); a.raw(0xd8 | 4 << 8, 4 | 1 << 8); a.go('nzl' + sfx)
        a.L('nzd' + sfx); a.cs(6, S('X96NL')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x39, 7, 'nzq' + sfx); a.inv(0x72, mput, [5, 6, 6])
        a.cs(0, S(msg)); a.inv(0x71, lg, [0])
        a.L('nzq' + sfx); a.raw(0x11 | 3 << 8)
    nzloop('', (13107, 13107, 13107, 16339), (39322, 39321, 39321, 16313),
           'X96_091 noise model S x0.30 O x0.10 (P387 calibration) for the 50 MP ZSL burst (stricter Sabre ghost rejection)')
    a.L('nzh')
    nzloop('h', (0, 0, 0, 0x3FE0), (0, 0, 0, 0x3FE0), 'X96_131 noise model S x0.5 O x0.5 (merge 3 / GR, HDR+e or dark ZSL)')
    a.L('nzr'); a.raw(0x11 | 14 << 8)
    a.L('nnz')
    # X96_025: "scaler" (Ltbt.w float[]{analog, digital} gain): merged 50 MP and the sensor delivered ISO (X96DISO) below
    #   the requested one (X96ISO): gain x delivered/requested (digital first, then analog), logged once per shot
    # X96_030: Ltbt.z LiveHdrMetadata (GCam's per-frame live HDR data; vivo sends none): rear camera -> return Float cap
    #   (8.3 P290 HDRCAP 1.5: limits GCam's long/short HDR ratio = less local shadow lift, more natural tone), else null
    a.cs(1, S('LiveHdrMetadata_max_hdr_ratio_override_set')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'nhc')
    a.c4(14, 0)
    a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(1); a.b21(0x38, 1, 'hcr'); a.go('hcr')   # X96_076: GCam's own HDR ratio in HDR+e   # X96_076: cap only in 50 MP mode
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96ID')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'hcr')
    rear(a, 7, 8, 'hcr')   # X96_089: not on the front
    a.raw(0x15 | 8 << 8, 0x4040); a.inv(0x71, g.M(FLTc, 'valueOf', '(F)' + FLTc), [8]); a.mro(14)       # 2.5f (X96_076)
    a.cs(6, S('X96HC')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x39, 7, 'hcr'); a.inv(0x72, mput, [5, 6, 6])
    a.cs(0, S('X96_076 HDR ratio cap 3.0 on rear cameras in 50 MP mode (X96_076)')); a.inv(0x71, lg, [0])
    a.L('hcr'); a.raw(0x11 | 14 << 8)
    a.L('nhc')
    a.cs(1, S('scaler')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'nsc')
    a.iof(1, 14, tFARR); a.b21(0x38, 1, 'scr')
    # X96_076: no gain inflation (tone x2.4 / ISO-cap lift pushed GCam past its 102x gain limit and clamped its short TET:
    #   blown highlights). Kept behind X96GAIN (never set) for A/B; brightness comes from the shot EV now.
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96GAIN')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'scr')
    a.cs(6, S('X96T')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'scr')
    # X96_040: tone. GCam 9.6 re-normalises the merged image's brightness (output scale X96_039 had no effect), so tell it
    #   the frames already carry x1.8 more digital gain: it then lifts the image that much less (darker midtones / sky).
    a.t21(0x1f, 14, tFARR); a.c4(6, 1); a.raw(0x44 | 9 << 8, 14 | 6 << 8)
    a.raw(0x14 | 8 << 8, 39322, 16409); a.raw(0xa8 | 9 << 8, 9 | 8 << 8); a.raw(0x4b | 9 << 8, 14 | 6 << 8)
    a.cs(6, S('X96TG')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x39, 7, 'tgl'); a.inv(0x72, mput, [5, 6, 6])
    a.cs(0, S('X96_040 tone: digital gain told to GCam x2.4 (darker rendering)')); a.inv(0x71, lg, [0])
    a.L('tgl')
    a.cs(6, S('X96DISO')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'scr'); a.t21(0x1f, 7, tINTc); a.inv(0x6e, ivl, [7]); a.mr(2)
    a.cs(6, S('X96RISO')); a.inv(0x72, mget, [5, 6]); a.mro(8); a.iof(1, 8, tINTc); a.b21(0x38, 1, 'scr'); a.t21(0x1f, 8, tINTc)
    a.inv(0x6e, ivl, [8]); a.mr(3)
    a.b22(0x35, 2, 3, 'scr')                                                   # delivered >= requested: unchanged
    a.raw(0x82 | 9 << 8 | 2 << 12); a.raw(0x82 | 10 << 8 | 3 << 12); a.raw(0xa9 | 4 << 8, 9 | 10 << 8); a.raw(0x89 | 8 << 8 | 4 << 12); a.inv(0x71, msq, [8, 9]); a.mrw(8); a.raw(0x8c | 4 << 8 | 8 << 12)   # v4 = sqrt(r)
    a.t21(0x1f, 14, tFARR); a.c4(6, 1); a.raw(0x44 | 7 << 8, 14 | 6 << 8); a.raw(0xa8 | 7 << 8, 7 | 4 << 8)   # d = digital x r
    a.raw(0x15 | 8 << 8, 0x3f80); a.raw(0x2d | 9 << 8, 7 | 8 << 8); a.b21(0x3b, 9, 'scd')
    a.c4(6, 0); a.raw(0x44 | 9 << 8, 14 | 6 << 8); a.raw(0xa8 | 9 << 8, 9 | 7 << 8); a.raw(0x4b | 9 << 8, 14 | 6 << 8)
    a.c4(6, 1); a.raw(0x4b | 8 << 8, 14 | 6 << 8); a.go('scl')
    a.L('scd'); a.raw(0x4b | 7 << 8, 14 | 6 << 8)
    a.L('scl'); a.cs(6, S('X96GL')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x39, 7, 'scr'); a.inv(0x72, mput, [5, 6, 6])
    a.t21(0x22, 10, tSB); a.inv(0x70, sbi, [10]); app(a, 10, 0, 'X96 gain told to GCam: half of the ISO-cap gap lifted (8.3 night tone), delivered ISO '); a.inv(0x6e, sbI, [10, 2])
    app(a, 10, 0, ' of requested '); a.inv(0x6e, sbI, [10, 3]); a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0])
    a.L('scr'); a.raw(0x11 | 14 << 8)
    a.L('nsc')
    a.cs(1, S('frame')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'nfr')
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96Q')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'rx3')
    a.t21(0x1f, 7, tCLQ); a.cs(6, S('X96T')); a.inv(0x72, mget, [5, 6]); a.mro(8); a.b21(0x38, 8, 'rx3')
    a.t21(0x1f, 8, tLNG); a.inv(0x6e, llv, [8]); a.mrw(2)
    a.inv(0x71, now, []); a.mrw(4); a.raw(0x9c | 4 << 8, 4 | 2 << 8)
    a.c16(0, 20000); a.raw(0x81 | 0 << 8 | 0 << 12); a.raw(0x31 | 0 << 8, 4 | 0 << 8); a.b21(0x3b, 0, 'rx3')    # shot older than 8 s
    a.L('wt'); a.inv(0x6e, clqp, [7]); a.mro(9); a.b21(0x39, 9, 'got')
    a.inv(0x71, now, []); a.mrw(4); a.raw(0x9c | 4 << 8, 4 | 2 << 8)
    a.c16(0, 4000); a.raw(0x81 | 0 << 8 | 0 << 12); a.raw(0x31 | 0 << 8, 4 | 0 << 8); a.b21(0x3b, 0, 'nofr')   # waited past 4 s
    a.c16(0, 20); a.raw(0x81 | 0 << 8 | 0 << 12); a.inv(0x71, sleep, [0, 1]); a.go('wt')
    a.L('got'); a.t21(0x22, 10, tSB); a.inv(0x70, sbi, [10]); app(a, 10, 0, 'X96 payload frame '); a.inv(0x6e, sbo, [10, 14])
    app(a, 10, 0, ' -> '); a.inv(0x6e, sbo, [10, 9]); a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0])
    a.t21(0x1f, 14, tPRW); a.inv(0x72, prwc, [14]); a.raw(0x11 | 9 << 8)
    a.L('nofr'); a.cs(0, S('X96 payload frame: no 50 MP frame within 4 s, original kept')); a.inv(0x71, lg, [0])
    a.L('rx3'); a.raw(0x11 | 14 << 8)
    a.L('nfr')
    a.iof(1, 14, tSES); a.b21(0x38, 1, 'nses')
    a.cs(1, S('onConfigured')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'nses')
    a.t21(0x1f, 14, tSES); a.inv(0x6e, sesdev, [14]); a.mro(1); a.inv(0x6e, devid, [1]); a.mro(1)
    rear(a, 1, 2, 'nrear')
    # X96_081: camera 9 is the same 22.48 mm tele sensor as 5 (teleconverter / 200 mm button) -> stored as '5' so the
    #   tele paths (forceSensorMode, 8160x6144 ER size, tele QSC) apply to it too
    a.cs(2, S('9')); a.inv(0x6e, oeq, [2, 1]); a.mr(2); a.b21(0x38, 2, 'n9'); a.cs(1, S('5')); a.L('n9')
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96S')); a.inv(0x72, mput, [5, 6, 14]); a.cs(6, S('X96ID')); a.inv(0x72, mput, [5, 6, 1])
    a.go('nses')
    # X96_089: front (or any non-rear) session: drop the rear session (X96S) and store the real id, so no 50 MP burst is
    #   fired on the closed rear device, no 3 s wait per HDR+ frame and no 50 MP noise model / HDR cap on the front
    a.L('nrear'); a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96S')); a.inv(0x72, mrem, [5, 6]); a.cs(6, S('X96ID')); a.inv(0x72, mput, [5, 6, 1])
    a.L('nses')
    a.t21(0x22, 10, tSB); a.inv(0x70, sbi, [10]); app(a, 10, 2, 'X96 '); a.inv(0x6e, sbo, [10, 13]); app(a, 10, 2, ' | ')
    a.iof(1, 14, tCF); a.b21(0x38, 1, 'nocf')
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('x96f')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.c4(8, 0)
    a.b21(0x38, 7, 'cnt0'); a.t21(0x1f, 7, tINTc); a.inv(0x6e, ivl, [7]); a.mr(8)
    a.L('cnt0'); a.c16(9, 30); a.b22(0x35, 8, 9, 'rx2')
    a.raw(0xd8 | 8 << 8, 8 | 1 << 8); a.inv(0x71, ivo, [8]); a.mro(7); a.inv(0x72, mput, [5, 6, 7])
    a.t21(0x1f, 14, tCF); app(a, 10, 2, 'reason='); a.inv(0x6e, cfr, [14]); a.mr(2); a.inv(0x6e, sbI, [10, 2])
    app(a, 10, 2, ' captured='); a.inv(0x6e, cfw, [14]); a.mr(2); a.inv(0x6e, sbz, [10, 2])
    app(a, 10, 2, ' frame='); a.inv(0x6e, cff, [14]); a.mrw(2); a.inv(0x6e, sbj, [10, 2, 3]); a.go('out')
    a.L('nocf'); a.inv(0x6e, sbo, [10, 14])
    # X96_011: "raw" frames not from viewfinder metering (no refCount=2 double wrap): append the caller stack
    a.cs(1, S('raw')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'out')
    a.inv(0x6e, ots, [14]); a.mro(2); a.cs(3, S('refCount=2')); a.inv(0x6e, scont, [2, 3]); a.mr(2); a.b21(0x39, 2, 'out')
    a.inv(0x71, curt, []); a.mro(4); a.inv(0x6e, gst, [4]); a.mro(4); a.raw(0x21 | 5 << 8 | 4 << 12); a.c4(6, 2); a.c16(7, 14)
    a.L('sl'); a.b22(0x35, 6, 5, 'out'); a.b22(0x35, 6, 7, 'out'); a.raw(0x46 | 8 << 8, 4 | 6 << 8)
    app(a, 10, 9, ' < '); a.inv(0x6e, sbo, [10, 8]); a.raw(0xd8 | 6 << 8, 6 | 1 << 8); a.go('sl')
    a.L('out'); a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0])
    a.L('rx2'); a.raw(0x11 | 14 << 8)
    a.L('dev')
    a.t21(0x1f, 13, tDEV); a.inv(0x6e, devid, [13]); a.mro(0); a.inv(0x6e, sbs, [11, 0])
    # X96_005: request path (Lpmz.i -> new Lpic wrapper): main camera "3" gets the vivo high-res photo keys the 8.3
    # code put on every request (Laue.a): ai_highresolution 1, ultra_highresolution 0, is_ProRaw_on 2, echo.mode 2,
    # scenery.subfunction 5, session.uiSwitch_state 2
    a.iof(1, 14, tPIC); a.b21(0x38, 1, 'lst')
    rear(a, 0, 1, 'rx')
    a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(1); a.b21(0x39, 1, 'r50')   # X96_077: 12 MP -> stock request, no vivo keys
    # X96_084: 12 MP: camera 9 (teleconverter) still gets extLensInfo {1, 200, 2} (-> session parameters), nothing else
    a.cs(1, S('9')); a.inv(0x6e, oeq, [1, 0]); a.mr(1); a.b21(0x38, 1, 'rx'); a.t21(0x1f, 14, tPIC)
    a.t21(0x22, 2, tKEY); a.cs(3, S('vivo.control.extLensInfo')); a.t21(0x1c, 4, tIARR); a.inv(0x70, kinit, [2, 3, 4])
    a.c4(4, 3); a.raw(0x23 | 3 << 8 | 4 << 12, tIARR)
    for i, v in enumerate((1, 200, 2)): a.c16(5, v); a.c4(4, i); a.raw(0x4b | 5 << 8, 3 | 4 << 8)
    a.inv(0x6e, picq, [14, 2, 3]); a.go('rx')
    a.L('r50')
    a.t21(0x1f, 14, tPIC)
    for k, v in VKEYS:
        a.t21(0x22, 2, tKEY); a.cs(3, S(k)); a.t21(0x1c, 4, tINTc); a.inv(0x70, kinit, [2, 3, 4])
        a.c4(3, v); a.inv(0x71, ivo, [3]); a.mro(3); a.inv(0x6e, picq, [14, 2, 3])
    # X96_083: camera 9 = teleconverter: vivo.control.extLensInfo int[]{1, 200, 2} on every GCam request (so also the
    #   session parameters) -> the HAL runs camera 9 in teleconverter (external lens) mode, as vivo's camera does
    a.cs(1, S('9')); a.inv(0x6e, oeq, [1, 0]); a.mr(1); a.b21(0x38, 1, 'ne9')
    a.t21(0x22, 2, tKEY); a.cs(3, S('vivo.control.extLensInfo')); a.t21(0x1c, 4, tIARR); a.inv(0x70, kinit, [2, 3, 4])
    a.c4(4, 3); a.raw(0x23 | 3 << 8 | 4 << 12, tIARR)
    for i, v in enumerate((1, 200, 2)): a.c16(5, v); a.c4(4, i); a.raw(0x4b | 5 << 8, 3 | 4 << 8)
    a.inv(0x6e, picq, [14, 2, 3])
    a.L('ne9')
    a.inv(0x71, fi, [13, 14])
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('x96k')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x39, 7, 'rx')
    a.inv(0x72, mput, [5, 6, 6]); app(a, 11, 2, ' first request with vivo high-res keys')
    a.inv(0x6e, sbt, [11]); a.mro(0); a.inv(0x71, lg, [0])
    a.L('rx'); a.raw(0x11 | 14 << 8)
    a.L('lst')
    a.t21(0x1f, 14, tLST); a.inv(0x72, lsz, [14]); a.mr(1); app(a, 11, 2, ' outs='); a.inv(0x6e, sbI, [11, 1])
    rear(a, 0, 1, 'skip')
    a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(1); a.b21(0x39, 1, 's50'); app(a, 11, 2, ' 12 MP mode: no RAW16 50 MP stream'); a.go('skip')   # X96_077
    a.L('s50')
    a.inv(0x71, gate, []); a.mro(1); app(a, 11, 2, ' key40='); a.inv(0x6e, sbo, [11, 1])
    a.c16(1, 8192); a.c16(2, 6144); a.c16(3, 32); a.c16(4, 32); a.raw(0x18 | 5 << 8, 0, 0x100, 0, 0)    # const-wide v5, 1<<24
    a.raw(0x0677, irn, 1)                        # invoke-static/range {v1..v6} ImageReader.newInstance(IIIIJ)
    a.mro(7)
    a.t21(0x22, 8, tME); a.inv(0x70, meinit, [8])
    a.inv(0x71, getp, []); a.mro(9); a.cs(10, S('X96H')); a.inv(0x72, mget, [9, 10]); a.mro(10); a.b21(0x39, 10, 'hok')
    a.t21(0x22, 10, tHT); a.cs(1, S('x96r')); a.inv(0x70, hti, [10, 1]); a.inv(0x6e, hts, [10])
    a.inv(0x6e, htl, [10]); a.mro(1); a.t21(0x22, 10, tHND); a.inv(0x70, hinit, [10, 1])
    a.cs(1, S('X96H')); a.inv(0x72, mput, [9, 1, 10])
    a.L('hok'); a.t21(0x1f, 10, tHND)
    a.c16(1, 8192)
    a.inv(0x6e, irl, [7, 8, 10])
    a.inv(0x71, getp, []); a.mro(9); a.cs(10, S('X96R')); a.inv(0x72, mput, [9, 10, 7])
    a.inv(0x6e, irs, [7]); a.mro(8)
    a.t21(0x22, 9, tOC); a.inv(0x70, ocinit, [9, 8])
    a.t21(0x22, 10, tAL); a.inv(0x70, alinit, [10, 14]); a.inv(0x6e, aladd, [10, 9])
    app(a, 11, 2, ' +RAW16 8192x6144')
    a.inv(0x6e, sbt, [11]); a.mro(0); a.inv(0x71, lg, [0])
    a.raw(0x11 | 10 << 8)
    a.L('skip')
    a.inv(0x6e, sbt, [11]); a.mro(0); a.inv(0x71, lg, [0])
    a.L('t1'); a.raw(0x11 | 14 << 8)
    a.L('h'); a.raw(0x0d | 0 << 8); app(a, 11, 2, ' EX '); a.inv(0x6e, sbo, [11, 0])
    a.inv(0x6e, sbt, [11]); a.mro(0); a.inv(0x71, lg, [0]); a.raw(0x11 | 14 << 8)
    w = a.done(); code_apply = (15, 3, 6, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

    # ---- onImageAvailable(ImageReader r): v8 this, v9 r ----
    a = A()
    a.L('t0')
    a.inv(0x6e, iracq, [13]); a.mro(0); a.b21(0x38, 0, 'ret')
    a.t21(0x22, 1, tSB); a.inv(0x70, sbi, [1]); app(a, 1, 2, 'X96 RAW50 frame ')
    a.inv(0x6e, imw, [0]); a.mr(2); a.inv(0x6e, sbI, [1, 2]); app(a, 1, 2, 'x')
    a.inv(0x6e, imh, [0]); a.mr(2); a.inv(0x6e, sbI, [1, 2]); app(a, 1, 2, ' ts=')
    a.inv(0x6e, imts, [0]); a.mrw(2); a.inv(0x6e, sbj, [1, 2, 3])
    a.inv(0x71, getp, []); a.mro(4); a.inv(0x71, lvo, [2, 3]); a.mro(7); a.cs(6, S('X96LTS')); a.inv(0x72, mput, [4, 6, 7])
    a.cs(6, S('X96OUT')); a.inv(0x72, mget, [4, 6]); a.mro(7); a.c4(8, 0); a.b21(0x38, 7, 'oc0')
    a.t21(0x1f, 7, tINTc); a.inv(0x6e, ivl, [7]); a.mr(8)
    a.L('oc0'); a.b21(0x3d, 8, 'oc1'); a.raw(0xd8 | 8 << 8, 8 | 0xff << 8)
    a.L('oc1'); a.inv(0x71, ivo, [8]); a.mro(7); a.inv(0x72, mput, [4, 6, 7])
    a.cs(6, S('X96SKIP')); a.inv(0x72, mget, [4, 6]); a.mro(7); a.b21(0x38, 7, 'nskp')
    a.t21(0x1f, 7, tINTc); a.inv(0x6e, ivl, [7]); a.mr(8); a.b21(0x3d, 8, 'nskp')
    a.raw(0xd8 | 8 << 8, 8 | 0xff << 8); a.inv(0x71, ivo, [8]); a.mro(7); a.inv(0x72, mput, [4, 6, 7])
    a.inv(0x6e, g.M(IMG, 'close', '()V'), [0]); app(a, 1, 5, ' -> dropped: still in flight from the previous shot')
    a.inv(0x6e, sbt, [1]); a.mro(1); a.inv(0x71, lg, [1]); a.go('ret')
    a.L('nskp')
    a.inv(0x71, getp, []); a.mro(4); a.cs(5, S('X96Q')); a.inv(0x72, mget, [4, 5]); a.mro(6); a.b21(0x39, 6, 'qok')
    a.t21(0x22, 6, tCLQ); a.inv(0x70, clqi, [6]); a.inv(0x72, mput, [4, 5, 6])
    a.L('qok'); a.t21(0x1f, 6, tCLQ)
    a.t21(0x22, 7, tPNG); a.inv(0x70, pngi, [7, 0]); a.inv(0x6e, clqo, [6, 7])
    a.cs(5, S('X96RC')); a.inv(0x72, mget, [4, 5]); a.mro(8); a.b21(0x38, 8, 'rg0')
    a.t21(0x1f, 8, tINTc); a.inv(0x6e, ivl, [8]); a.mr(8); a.c16(9, 15)
    a.cs(5, S('X96ID')); a.inv(0x72, mget, [4, 5]); a.mro(10); a.b21(0x38, 10, 'rgl'); a.cs(5, S('4')); a.inv(0x6e, oeq, [5, 10]); a.mr(11)
    a.b21(0x38, 11, 'rgl'); a.c16(9, 8)
    a.L('rgl'); a.b22(0x35, 8, 9, 'nreg')   # 8 frames registered: enough
    a.L('rg0')
    a.inv(0x6e, imgp, [0]); a.mro(8); a.c4(9, 0); a.raw(0x46 | 8 << 8, 8 | 9 << 8)
    a.inv(0x6e, plb, [8]); a.mro(9); a.inv(0x6e, plr, [8]); a.mr(10); a.inv(0x71, n_p, [9, 10]); a.mr(10)
    app(a, 1, 5, ' reg='); a.inv(0x6e, sbI, [1, 10]); a.b21(0x3d, 10, 'nreg')
    a.inv(0x71, ivo, [10]); a.mro(11); a.cs(5, S('X96RC')); a.inv(0x72, mput, [4, 5, 11])
    a.L('nreg')
    a.inv(0x6e, clqs, [6]); a.mr(2); app(a, 1, 3, ' queued='); a.inv(0x6e, sbI, [1, 2])
    a.c16(3, 28); a.b22(0x34, 2, 3, 'qsm')                       # X96_076: queue holds a full 24-capture burst (was 16: 3 frames dropped at 15)
    # X96_076: queue full -> drop the NEW frame, not the oldest: the oldest are the ones GCam takes next; dropping them
    #   left 0.5-1 s holes in the burst (log a7c36430) -> ghost antenna / blocky sky in ZSL.
    a.inv(0x6e, g.M(CLQ, 'remove', '(' + OBJ + ')Z'), [6, 7]); a.inv(0x6e, pngc, [7]); app(a, 1, 5, ' (queue full, new frame dropped)')
    a.L('qsm')
    a.cs(5, S('X96N')); a.inv(0x72, mget, [4, 5]); a.mro(8); a.b21(0x38, 8, 'nonx'); a.t21(0x1f, 8, tINT2)
    a.inv(0x6e, ivl, [8]); a.mr(9); a.b21(0x3d, 9, 'nonx')                # if-lez (0x3d)
    a.raw(0xd8 | 9 << 8, 9 | 0xff << 8); a.inv(0x71, ivo, [9]); a.mro(8); a.inv(0x72, mput, [4, 5, 8])
    a.cs(5, S('X96S')); a.inv(0x72, mget, [4, 5]); a.mro(10); a.cs(5, S('X96REQ')); a.inv(0x72, mget, [4, 5]); a.mro(11)
    a.b21(0x38, 10, 'nonx'); a.b21(0x38, 11, 'nonx'); a.t21(0x1f, 10, tSES); a.t21(0x1f, 11, tCRQ)
    a.c4(5, 0); a.inv(0x6e, sescap, [10, 11, 5, 5]); app(a, 1, 5, ' next paced capture, left='); a.inv(0x6e, sbI, [1, 9])
    a.cs(6, S('X96OUT')); a.inv(0x72, mget, [4, 6]); a.mro(7); a.c4(8, 0); a.b21(0x38, 7, 'po0')
    a.t21(0x1f, 7, tINTc); a.inv(0x6e, ivl, [7]); a.mr(8)
    a.L('po0'); a.raw(0xd8 | 8 << 8, 8 | 1 << 8); a.inv(0x71, ivo, [8]); a.mro(7); a.inv(0x72, mput, [4, 6, 7])
    a.L('nonx')
    a.inv(0x6e, sbt, [1]); a.mro(1); a.inv(0x71, lg, [1])
    a.L('t1')
    a.L('ret'); a.raw(0x000e)
    a.L('h'); a.raw(0x000e)
    w = a.done(); code_oia = (14, 2, 4, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

    # ---- fi(Object dev, Object pic): v14 dev, v15 pic. Main-camera request built (Lpmz.i): find its Builder in the Lpic
    #      wrapper, log a non-preview capture intent; STILL_CAPTURE (2) -> own request on the stored main session with
    #      only the RAW16 8192x6144 reader as target + vivo keys (RawR H35: also is_pro_mode 1, current_ui_module 74) ----
    a = A()
    a.L('t0')
    a.b21(0x38, 15, 'fnul')
    a.inv(0x6e, gcl, [15]); a.mro(0); a.inv(0x6e, gdf, [0]); a.mro(1); a.raw(0x21 | 2 << 8 | 1 << 12); a.c4(3, 0); a.c4(4, 0)
    a.L('lp'); a.b22(0x35, 3, 2, 'dn')
    a.raw(0x46 | 5 << 8, 1 | 3 << 8); a.c4(6, 1); a.inv(0x6e, fsa, [5, 6]); a.inv(0x6e, fget, [5, 15]); a.mro(6)
    a.iof(7, 6, tBLD); a.b21(0x38, 7, 'nx'); a.raw(0x07 | 4 << 8 | 6 << 12)
    a.L('nx'); a.raw(0xd8 | 3 << 8, 3 | 1 << 8); a.go('lp')
    a.L('dn'); a.b21(0x38, 4, 'ret'); a.t21(0x1f, 4, tBLD)
    a.raw(0x62 | 5 << 8, fINTENT); a.inv(0x6e, bget, [4, 5]); a.mro(6); a.b21(0x38, 6, 'ret'); a.t21(0x1f, 6, tINT2)
    a.inv(0x6e, ivl, [6]); a.mr(7); a.c4(8, 1); a.b22(0x32, 7, 8, 'ret')
    a.t21(0x22, 12, tSB); a.inv(0x70, sbi, [12]); app(a, 12, 9, 'X96 main request intent='); a.inv(0x6e, sbI, [12, 7])
    a.inv(0x6e, sbt, [12]); a.mro(9); a.inv(0x71, lg, [9])
    a.c4(8, 2); a.b22(0x33, 7, 8, 'ret')
    a.raw(0x62 | 5 << 8, qAE); a.inv(0x6e, bget, [4, 5]); a.mro(0)
    a.raw(0x62 | 5 << 8, qET); a.inv(0x6e, bget, [4, 5]); a.mro(2)
    a.raw(0x62 | 5 << 8, qISO); a.inv(0x6e, bget, [4, 5]); a.mro(3)
    a.t21(0x22, 12, tSB); a.inv(0x70, sbi, [12]); app(a, 12, 9, 'X96 gcam still request ae='); a.inv(0x6e, sbo, [12, 0])
    app(a, 12, 9, ' exp='); a.inv(0x6e, sbo, [12, 2]); app(a, 12, 9, ' iso='); a.inv(0x6e, sbo, [12, 3])
    a.b21(0x38, 0, 'pl9'); a.iof(1, 0, tINTc); a.b21(0x38, 1, 'pl9'); a.t21(0x1f, 0, tINTc); a.inv(0x6e, ivl, [0]); a.mr(1)
    a.b21(0x39, 1, 'pl9'); a.b21(0x38, 2, 'pl9'); a.b21(0x38, 3, 'pl9')
    a.inv(0x71, getp, []); a.mro(9); a.cs(5, S('X96ET')); a.inv(0x72, mput, [9, 5, 2]); a.cs(5, S('X96ISO')); a.inv(0x72, mput, [9, 5, 3])
    app(a, 12, 9, ' -> burst uses this plan')
    a.L('pl9'); a.inv(0x6e, sbt, [12]); a.mro(9); a.inv(0x71, lg, [9])
    a.c16(6, 1500); a.go('fire')
    a.L('fnul'); a.c16(6, 20000)
    a.L('fire')
    a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(13); a.b21(0x38, 13, 'ret')   # X96_076: no 50 MP burst in 12 MP mode
    a.inv(0x71, getp, []); a.mro(9); a.cs(0, S('X96S')); a.inv(0x72, mget, [9, 0]); a.mro(10)
    a.cs(0, S('X96R')); a.inv(0x72, mget, [9, 0]); a.mro(11)
    a.b21(0x38, 10, 'nos'); a.b21(0x38, 11, 'nos')
    a.cs(0, S('X96T')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.b21(0x38, 13, 'fok')
    a.t21(0x1f, 13, tLNG); a.inv(0x6e, llv, [13]); a.mrw(2); a.inv(0x71, now, []); a.mrw(4)
    a.raw(0x9c | 4 << 8, 4 | 2 << 8)                               # sub-long v4 = now - last
    a.raw(0x81 | 2 << 8 | 6 << 12); a.raw(0x31 | 2 << 8, 4 | 2 << 8); a.b21(0x3a, 2, 'ret')   # cmp; if-ltz -> ret
    a.L('fok')
    a.cs(0, S('X96LTS')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.b21(0x38, 13, 'fts0'); a.cs(0, S('X96FTS')); a.inv(0x72, mput, [9, 0, 13])
    a.L('fts0')
    # X96_076: 50 MP captures of the previous shot still in flight (it fired < 6 s ago) arrive AFTER this fire and would
    #   enter this burst (ghost petals / antenna offset by the camera move between shots). The HAL delivers in order, so
    #   the next X96SKIP frames (outstanding count X96OUT, max 12) are dropped on arrival.
    a.c4(4, 0)
    a.cs(0, S('X96T')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.b21(0x38, 13, 'sk0')
    a.t21(0x1f, 13, tLNG); a.inv(0x6e, llv, [13]); a.mrw(2)
    a.inv(0x71, now, []); a.mrw(0); a.raw(0xbc | 0 << 8 | 2 << 12)
    a.raw(0x16 | 2 << 8, 6000); a.raw(0x31 | 13 << 8, 0 | 2 << 8); a.b21(0x3c, 13, 'sk0')
    a.cs(0, S('X96OUT')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.b21(0x38, 13, 'sk0')
    a.t21(0x1f, 13, tINTc); a.inv(0x6e, ivl, [13]); a.mr(4)
    a.c16(2, 12); a.b22(0x37, 4, 2, 'sk0'); a.c16(4, 12)
    a.L('sk0'); a.inv(0x71, ivo, [4]); a.mro(13); a.cs(0, S('X96SKIP')); a.inv(0x72, mput, [9, 0, 13])
    a.raw(0xd8 | 4 << 8, 4 | 12 << 8); a.inv(0x71, ivo, [4]); a.mro(13); a.cs(0, S('X96OUT')); a.inv(0x72, mput, [9, 0, 13])
    a.inv(0x71, now, []); a.mrw(2); a.inv(0x71, lvo, [2, 3]); a.mro(13); a.cs(0, S('X96T')); a.inv(0x72, mput, [9, 0, 13])
    a.cs(0, S('X96Q')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.b21(0x38, 13, 'qe')
    a.t21(0x1f, 13, tCLQ)
    a.L('ql'); a.inv(0x6e, clqp, [13]); a.mro(2); a.b21(0x38, 2, 'qe'); a.t21(0x1f, 2, tPNG); a.inv(0x6e, pngc, [2]); a.go('ql')
    a.L('qe')
    a.cs(0, S('X96MB2')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.b21(0x38, 13, 'rl1'); a.t21(0x1f, 13, tBB); a.inv(0x71, n_r, [13])
    a.L('rl1'); a.cs(0, S('X96MB')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.cs(0, S('X96MB2')); a.b21(0x38, 13, 'rl2')
    a.inv(0x72, mput, [9, 0, 13]); a.go('rl3')
    a.L('rl2'); a.inv(0x72, mrem, [9, 0])
    a.L('rl3')
    a.cs(0, S('X96SP')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.b21(0x38, 13, 'sp0'); a.t21(0x1f, 13, tPNG); a.inv(0x6e, pngcl, [13])
    a.L('sp0')
    for k in ('X96MB', 'X96MF', 'X96RC', 'X96NL', 'X96SP', 'X96SC', 'X96CL', 'X96DISO', 'X96GL', 'X96TG', 'X96PFL'): a.cs(0, S(k)); a.inv(0x72, mrem, [9, 0])
    None  # X96_076: no pre-merge (pm not armed): every frame is remosaiced on its own
    a.t21(0x1f, 10, tSES); a.t21(0x1f, 11, tIR); a.inv(0x6e, sesdev, [10]); a.mro(14)
    a.c4(8, 2); a.inv(0x6e, dcr, [14, 8]); a.mro(12)
    for k, v in VKEYS + [('vivo.control.is_pro_mode', 1), ('com.vivo.current_ui_module', 74)]:
        a.t21(0x22, 2, tKEY); a.cs(3, S(k)); a.t21(0x1c, 4, tINTc); a.inv(0x70, kinit, [2, 3, 4])
        a.c16(3, v); a.inv(0x71, ivo, [3]); a.mro(3); a.inv(0x6e, bset, [12, 2, 3])
    a.inv(0x6e, devid, [14]); a.mro(2); a.cs(3, S('9')); a.inv(0x6e, oeq, [3, 2]); a.mr(3); a.b21(0x38, 3, 'fe9')   # X96_083: burst too
    a.t21(0x22, 2, tKEY); a.cs(3, S('vivo.control.extLensInfo')); a.t21(0x1c, 4, tIARR); a.inv(0x70, kinit, [2, 3, 4])
    a.c4(4, 3); a.raw(0x23 | 3 << 8 | 4 << 12, tIARR)
    for i, v in enumerate((1, 200, 2)): a.c16(5, v); a.c4(4, i); a.raw(0x4b | 5 << 8, 3 | 4 << 8)
    a.inv(0x6e, bset, [12, 2, 3])
    a.L('fe9')
    # X96_076: HDR+e = GCam planned a payload burst (>= 3 frames, < 1.5 s ago) -> our 50 MP burst uses GCam's planned
    #   exposure / ISO (incl. the shot EV). ZSL (2 PSL frames or none) keeps the viewfinder (ZSL frame) exposure.
    # X96_076: GCam can start a ZSL shot from its buffer (createHdrPlusFrame -> fire) a few ms BEFORE it builds the PSL
    #   requests (Lldp.b = the plan): wait up to 300 ms for a fresh plan (< 1.5 s old) before deciding the exposure.
    a.c4(6, 0)
    a.L('pw'); a.cs(0, S('X96PT')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.b21(0x38, 13, 'pws')
    a.t21(0x1f, 13, tLNG); a.inv(0x6e, llv, [13]); a.mrw(2); a.inv(0x71, now, []); a.mrw(4)
    a.raw(0x9c | 4 << 8, 4 | 2 << 8); a.raw(0x16 | 2 << 8, 1500); a.raw(0x31 | 0 << 8, 4 | 2 << 8); a.b21(0x3b, 0, 'pws')
    # X96_076: fresh X96PT is set at Lldp.b ENTRY, the exposure (X96PET) only in the following Lldp.d -> wait for X96PET too
    a.cs(0, S('X96PET')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.b21(0x39, 13, 'pwd')
    a.L('pws'); a.raw(0xd8 | 6 << 8, 6 | 1 << 8); a.c16(0, 30); a.b22(0x35, 6, 0, 'pwd')
    a.c16(2, 10); a.raw(0x81 | 2 << 8 | 2 << 12); a.inv(0x71, sleep, [2, 3]); a.go('pw')
    a.L('pwd')
    for k in ('X96ZM', 'X96ZET', 'X96ZISO', 'X96ZL', 'X96ZH'): a.cs(0, S(k)); a.inv(0x72, mrem, [9, 0])
    a.cs(0, S('X96PT')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.b21(0x38, 13, 'npl')
    a.t21(0x1f, 13, tLNG); a.inv(0x6e, llv, [13]); a.mrw(2); a.inv(0x71, now, []); a.mrw(4)
    a.raw(0x9c | 4 << 8, 4 | 2 << 8); a.raw(0x16 | 2 << 8, 1500); a.raw(0x31 | 0 << 8, 4 | 2 << 8); a.b21(0x3c, 0, 'npl')
    a.cs(0, S('X96PSZ')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.b21(0x38, 13, 'npl')
    a.t21(0x1f, 13, tLNG); a.inv(0x6e, llv, [13]); a.mrw(2); a.raw(0x16 | 4 << 8, 3)
    a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(6); a.b21(0x39, 6, 'pl3'); a.raw(0x16 | 4 << 8, 1)   # X96_076: ZSL: PSL plan (>= 1)
    a.L('pl3'); a.raw(0x31 | 0 << 8, 2 | 4 << 8); a.b21(0x3a, 0, 'npl')
    a.cs(0, S('X96PET')); a.inv(0x72, mget, [9, 0]); a.mro(2); a.b21(0x38, 2, 'npl')
    a.cs(0, S('X96PISO')); a.inv(0x72, mget, [9, 0]); a.mro(3); a.b21(0x38, 3, 'npl')
    # X96_076: ZSL sanity check. In dark scenes GCam's PSL plan is far below what it wants for the merge (log 56b691e2:
    #   plan x0.011-0.022 of the viewfinder TET, while the merge wanted ~ the viewfinder TET -> 6 stops under, noise).
    #   Plan TET / viewfinder (ZSL frame) TET < 0.2 -> ignore the plan, keep the viewfinder exposure.
    a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(6); a.b21(0x39, 6, 'pok')
    a.cs(0, S('X96ET')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.b21(0x38, 13, 'pok')
    a.t21(0x1f, 13, tLNG); a.inv(0x6e, llv, [13]); a.mrw(4); a.raw(0x86 | 4 << 8 | 4 << 12)
    a.cs(0, S('X96ISO')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.b21(0x38, 13, 'pok')
    a.t21(0x1f, 13, tINTc); a.inv(0x6e, ivl, [13]); a.mr(0); a.raw(0x83 | 6 << 8 | 0 << 12); a.raw(0xcd | 4 << 8 | 6 << 12)   # v4 = vf TET
    a.raw(0x07 | 13 << 8 | 2 << 12); a.t21(0x1f, 13, tLNG); a.inv(0x6e, llv, [13]); a.mrw(0); a.raw(0x86 | 0 << 8 | 0 << 12)
    a.raw(0x07 | 13 << 8 | 3 << 12); a.t21(0x1f, 13, tINTc); a.inv(0x6e, ivl, [13]); a.mr(6); a.raw(0x83 | 7 << 8 | 6 << 12)
    a.raw(0xcd | 0 << 8 | 7 << 12); a.raw(0xce | 0 << 8 | 4 << 12); a.raw(0x8c | 6 << 8 | 0 << 12)          # v6 = plan / vf
    a.raw(0x14 | 7 << 8, 0xCCCD, 0x3E4C); a.raw(0x2d | 8 << 8, 6 | 7 << 8); a.b21(0x3a, 8, 'plo')       # < 0.2: dark scene
    # X96_092: plan above the viewfinder exposure -> viewfinder exposure kept (8.3 rule: burst = viewfinder exposure,
    #   only cut down to GCam's target, never raised). Log 15:09:22: tele session just opened, AE still converging
    #   (30 ms ISO 1950 -> 10 ms ISO 206), plan 63 ms ISO 1526 = 47x the converged viewfinder -> 'overexposed 860 %'.
    a.raw(0x14 | 7 << 8, 0x0000, 0x3F80); a.raw(0x2d | 8 << 8, 6 | 7 << 8); a.b21(0x3d, 8, 'pok')       # <= 1.0: use the plan
    # X96_099: viewfinder exposure kept (dark < 0.2 / > 1.0) -> still tell the frame metadata step our frame's TET
    #   (X96ZM / X96ZET / X96ZISO, delivered ISO X96DISO first): log 132af481 tele 80 ms ISO 12800 ZSL frames, our 50 MP
    #   frames delivered ISO 3200 -> GCam's noise model 4x too high = merge too permissive = ghosts (HDR+e consistent)
    a.cs(0, S('X96ET')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.cs(0, S('X96ZET')); a.inv(0x72, mput, [9, 0, 13])
    a.cs(0, S('X96ISO')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.cs(0, S('X96ZISO')); a.inv(0x72, mput, [9, 0, 13])
    a.cs(0, S('X96ZM')); a.inv(0x72, mput, [9, 0, 0])
    a.cs(0, S('X96ZH')); a.inv(0x72, mput, [9, 0, 0])   # X96_102: viewfinder exposure kept -> ISO clamp only (log 916ace52: x6.01 vs the replaced ZSL frame)
    a.t21(0x22, 13, tSB); a.inv(0x70, sbi, [13]); app(a, 13, 0, 'X96_092 ZSL: GCam PSL plan is x'); a.inv(0x6e, g.M(SB, 'append', '(F)' + SB), [13, 6])
    app(a, 13, 0, ' of the viewfinder exposure (> 1.0) -> viewfinder exposure kept, frame metadata at our delivered TET (X96_099)')
    a.inv(0x6e, sbt, [13]); a.mro(0); a.inv(0x71, lg, [0]); a.go('npl')
    a.L('plo')
    # X96_099: viewfinder exposure kept (dark < 0.2 / > 1.0) -> still tell the frame metadata step our frame's TET
    #   (X96ZM / X96ZET / X96ZISO, delivered ISO X96DISO first): log 132af481 tele 80 ms ISO 12800 ZSL frames, our 50 MP
    #   frames delivered ISO 3200 -> GCam's noise model 4x too high = merge too permissive = ghosts (HDR+e consistent)
    a.cs(0, S('X96ET')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.cs(0, S('X96ZET')); a.inv(0x72, mput, [9, 0, 13])
    a.cs(0, S('X96ISO')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.cs(0, S('X96ZISO')); a.inv(0x72, mput, [9, 0, 13])
    a.cs(0, S('X96ZM')); a.inv(0x72, mput, [9, 0, 0])
    a.cs(0, S('X96ZH')); a.inv(0x72, mput, [9, 0, 0])   # X96_102: viewfinder exposure kept -> ISO clamp only (log 916ace52: x6.01 vs the replaced ZSL frame)
    a.t21(0x22, 13, tSB); a.inv(0x70, sbi, [13]); app(a, 13, 0, 'X96_076 ZSL: GCam PSL plan is x'); a.inv(0x6e, g.M(SB, 'append', '(F)' + SB), [13, 6])
    app(a, 13, 0, ' of the viewfinder exposure (< 0.2, dark scene) -> viewfinder exposure kept, frame metadata at our delivered TET (X96_099)')
    a.inv(0x6e, sbt, [13]); a.mro(0); a.inv(0x71, lg, [0]); a.go('npl')
    a.L('pok')
    # X96_079: ZSL at the PSL plan = 1 stop under it (ISO / 2, or ET / 2 below ISO 200). GCam's PSL plan comes from the
    #   viewfinder stats; the merged 50 MP base frame sees small highlights the 12 MP stats miss (zip 230953241: plan
    #   short 798 ms, base-frame AE wants 383 ms -> 'base frame overexposed 108%, 87% lighter, highlights blown').
    #   GCam can add gain to a darker burst but cannot recover clipped highlights.
    a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(6); a.b21(0x39, 6, 'zh0')
    a.t21(0x1f, 3, tINTc); a.inv(0x6e, ivl, [3]); a.mr(6); a.c16(7, 143); a.b22(0x34, 6, 7, 'zhe')
    a.raw(0xda | 6 << 8, 6 | 10 << 8); a.raw(0xdb | 6 << 8, 6 | 10 << 8); a.inv(0x71, ivo, [6]); a.mro(3); a.go('zh1')   # X96_091: ISO x1.0 (was X96_080 x0.7)
    a.L('zhe'); a.t21(0x1f, 2, tLNG); a.inv(0x6e, llv, [2]); a.mrw(6); a.raw(0x84 | 6 << 8 | 6 << 12); a.raw(0xdb | 6 << 8, 6 | 10 << 8); a.raw(0xda | 6 << 8, 6 | 10 << 8); a.raw(0x81 | 6 << 8 | 6 << 12)   # X96_091: ET x1.0 (was X96_080 x0.7) (ns fits int: /10 then x7)
    a.inv(0x71, lvo, [6, 7]); a.mro(2)
    a.L('zh1'); a.t21(0x22, 6, tSB); a.inv(0x70, sbi, [6]); app(a, 6, 7, 'X96_091 ZSL: at the PSL plan (x1.0, same exposure scale as 8.3)')
    a.inv(0x6e, sbt, [6]); a.mro(7); a.inv(0x71, lg, [7])
    a.L('zh0')
    # X96_100: HDR+e too. X96_101: HDR+e marked X96ZH -> only the ISO clamp is corrected (delivered / plan ISO): the
    #   replaced HDR+e frame's own TET is no reference (log c40ff229: x0.15 .. x1.97 -> noisy / wrong brightness)
    a.cs(0, S('X96ZET')); a.inv(0x72, mput, [9, 0, 2]); a.cs(0, S('X96ZISO')); a.inv(0x72, mput, [9, 0, 3])   # = GCam's plan
    a.cs(0, S('X96ZM')); a.inv(0x72, mput, [9, 0, 0])
    a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(6); a.b21(0x38, 6, 'pzm')
    a.cs(0, S('X96ZH')); a.inv(0x72, mput, [9, 0, 0])
    # X96_103: HDR+e exposure floor (owner: 'tell GCam the real exposure'). GCam 9.6 plans HDR+e far under the viewfinder
    #   (log a3e25b0b: 7.4 ms ISO 50 vs viewfinder 10 ms ISO 163 = x0.23 -> dark, blotchy lifted shadows; 8.3 plans
    #   near the viewfinder). k = 0.5 x viewfinder TET / plan TET; k > 1 -> ISO x k (max 3200, exposure time kept = no
    #   extra blur / ghosts). The metadata step (X96ZH) then tells GCam delivered / plan ISO = the real exposure.
    a.cs(0, S('X96ET')); a.inv(0x72, mget, [9, 0]); a.mro(0); a.b21(0x38, 0, 'pzm')
    a.t21(0x1f, 0, tLNG); a.inv(0x6e, llv, [0]); a.mrw(4); a.raw(0x86 | 4 << 8 | 4 << 12)                  # v4 = vf ET
    a.cs(0, S('X96ISO')); a.inv(0x72, mget, [9, 0]); a.mro(0); a.b21(0x38, 0, 'pzm')
    a.t21(0x1f, 0, tINTc); a.inv(0x6e, ivl, [0]); a.mr(0); a.raw(0x83 | 6 << 8 | 0 << 12); a.raw(0xcd | 4 << 8 | 6 << 12)   # v4 = vf TET
    # X96_118: no floor in bright light (viewfinder TET < 10 ms at ISO 100 = 1e9 ns*ISO): GCam's short plan protects the
    #   highlights (log 7cfd3879 14:13:31: floor ISO 50 -> 111, gain x2.22 -> clipped sky / 2.22 = grey, nothing above ~220)
    a.raw(0x18 | 6 << 8, 0, 0, 0xCD65, 0x41CD); a.raw(0x2f | 0 << 8, 4 | 6 << 8); a.b21(0x3a, 0, 'pzb')
    a.t21(0x1f, 2, tLNG); a.inv(0x6e, llv, [2]); a.mrw(6); a.raw(0x86 | 6 << 8 | 6 << 12); a.raw(0xce | 4 << 8 | 6 << 12)    # / plan ET
    a.t21(0x1f, 3, tINTc); a.inv(0x6e, ivl, [3]); a.mr(0); a.raw(0x83 | 6 << 8 | 0 << 12); a.raw(0xce | 4 << 8 | 6 << 12)    # / plan ISO
    a.raw(0x18 | 6 << 8, 0, 0, 0, 16352); a.raw(0xcd | 4 << 8 | 6 << 12)                                                             # v4 = k
    a.raw(0x18 | 6 << 8, 0, 0, 0, 16368); a.raw(0x2f | 0 << 8, 4 | 6 << 8); a.b21(0x3d, 0, 'pzm')                                   # k <= 1: plan kept
    a.inv(0x6e, ivl, [3]); a.mr(0); a.raw(0x83 | 6 << 8 | 0 << 12); a.raw(0xcd | 6 << 8 | 4 << 12); a.raw(0x8a | 0 << 8 | 6 << 12)
    a.c16(4, 3200); a.b22(0x37, 0, 4, 'hfc'); a.raw(0x01 | 0 << 8 | 4 << 12)
    a.L('hfc'); a.inv(0x71, ivo, [0]); a.mro(3)
    a.t21(0x22, 4, tSB); a.inv(0x70, sbi, [4]); app(a, 4, 5, 'X96_103 HDR+e floor: plan under 0.5 x the viewfinder TET -> ISO raised to ')
    a.inv(0x6e, sbI, [4, 0]); app(a, 4, 5, ', exposure kept; GCam told delivered / plan ISO'); a.inv(0x6e, sbt, [4]); a.mro(5); a.inv(0x71, lg, [5])
    a.go('pzm')
    a.L('pzb'); a.cs(0, S('X96_118 HDR+e floor skipped: bright scene (viewfinder TET < 10 ms @ ISO 100), GCam plan kept')); a.inv(0x71, lg, [0])
    a.L('pzm')
    a.cs(0, S('X96ET')); a.inv(0x72, mput, [9, 0, 2]); a.cs(0, S('X96ISO')); a.inv(0x72, mput, [9, 0, 3])
    a.t21(0x22, 6, tSB); a.inv(0x70, sbi, [6]); app(a, 6, 7, 'X96_076 50 MP burst at GCam planned exposure (HDR+e plan / ZSL: PSL plan) ns='); a.inv(0x6e, sbo, [6, 2])
    app(a, 6, 7, ' iso='); a.inv(0x6e, sbo, [6, 3]); app(a, 6, 7, ' (payload frames '); a.inv(0x6e, sbo, [6, 13]); app(a, 6, 7, ')')
    a.inv(0x6e, sbt, [6]); a.mro(7); a.inv(0x71, lg, [7])
    a.L('npl')
    a.cs(0, S('X96ET')); a.inv(0x72, mget, [9, 0]); a.mro(2); a.b21(0x38, 2, 'noae')
    a.cs(0, S('X96ISO')); a.inv(0x72, mget, [9, 0]); a.mro(3); a.b21(0x38, 3, 'noae')
    a.cs(0, S('X96RISO')); a.inv(0x72, mput, [9, 0, 3])          # requested ISO frozen at fire
    a.raw(0x62 | 4 << 8, qAE); a.c4(5, 0); a.inv(0x71, ivo, [5]); a.mro(5); a.inv(0x6e, bset, [12, 4, 5])
    a.raw(0x62 | 4 << 8, qET); a.inv(0x6e, bset, [12, 4, 2]); a.raw(0x62 | 4 << 8, qISO); a.inv(0x6e, bset, [12, 4, 3])
    a.L('noae')
    # X96_076: focus lock. Our 50 MP request (STILL template) ran vivo's continuous-picture AF with no regions, so the lens
    #   could move away from where GCam focused (tap focus, AF lock). Now AF OFF + LENS_FOCUS_DISTANCE = the latest ZSL
    #   frame's focus distance (X96FD), i.e. exactly where the viewfinder was focused at the shutter.
    a.cs(0, S('X96FD')); a.inv(0x72, mget, [9, 0]); a.mro(2); a.b21(0x38, 2, 'nofd')
    # X96_076: focus lock removed (all frames came out soft on the f/1.85 main); the camera's own AF stays on.
    a.t21(0x22, 13, tSB); a.inv(0x70, sbi, [13]); app(a, 13, 3, 'X96_076 AF left on (no focus lock), viewfinder focus was '); a.inv(0x6e, sbo, [13, 2])
    a.inv(0x6e, sbt, [13]); a.mro(3); a.inv(0x71, lg, [3])
    a.L('nofd')
    a.t21(0x22, 2, tKEY); a.cs(3, S('vivo.control.forceSensorMode')); a.t21(0x1c, 4, tIARR); a.inv(0x70, kinit, [2, 3, 4])
    a.c4(5, 1); a.raw(0x23 | 3 << 8 | 5 << 12, tIARR); a.c4(4, 3)
    a.cs(6, S('X96ID')); a.inv(0x72, mget, [9, 6]); a.mro(6); a.b21(0x38, 6, 'rw')
    a.cs(5, S('5')); a.inv(0x6e, oeq, [5, 6]); a.mr(5); a.b21(0x38, 5, 'rw4'); a.c4(4, 1); a.go('rw')
    a.L('rw4'); a.cs(5, S('4')); a.inv(0x6e, oeq, [5, 6]); a.mr(5); a.b21(0x38, 5, 'rw'); a.c4(4, 4)
    a.L('rw'); a.c4(5, 0); a.raw(0x4b | 4 << 8, 3 | 5 << 8)
    # X96_105: 3-way remosaic switch = LMC's per-lens 'Sensor bayer pattern' (pref_sensor_bayer_pattern_key), which
    #   also sets GCam's StaticMetadata CFA (Ltbt.x): 0 default -> ER (quad + Ed's remosaic per frame), 1..4 Bayer ->
    #   SR (no forceSensorMode: vivo's HAL remosaic, frames to GCam as they come), 5..9 Quad -> GR (quad RAW to GCam,
    #   GCam remosaics after its merge).
    a.cs(5, S('quick_save')); a.inv(0x71, g.M('Lmod/Fix/Pref;', 'MenuValue', '(' + STR + ')I'), [5]); a.mr(5); a.b21(0x38, 5, 'fsm')   # X96_106: global 0 ER / 1 SR / 2 GR
    a.c4(4, 2); a.b22(0x35, 5, 4, 'fsm')                                        # >= 5 (Quad, GR): quad mode as ER
    a.cs(4, S('X96_107 SR: no forceSensorMode on the 50 MP burst (vivo HAL remosaic)')); a.inv(0x71, lg, [4]); a.go('nfs')
    a.L('fsm')
    a.inv(0x6e, bset, [12, 2, 3])
    a.L('nfs')
    a.inv(0x6e, irs, [11]); a.mro(13); a.inv(0x6e, badd, [12, 13]); a.inv(0x6e, bbuild, [12]); a.mro(13)
    a.cs(0, S('X96REQ')); a.inv(0x72, mput, [9, 0, 13]); a.c16(1, 16); a.inv(0x71, ivo, [1]); a.mro(1)   # X96_076: 16 paced (12 + 16 = 28: 25 + 3 spare; 071 shot 1 lost 2 in the HAL)
    a.cs(0, S('X96N')); a.inv(0x72, mput, [9, 0, 1])
    a.c16(1, 12)   # X96_076: 12 in flight (was 6): paced captures reach the sensor ~1-2 s late at long exposures -> gap / ghosts
    a.t21(0x22, 0, tCC); a.inv(0x70, ccinit, [0]); a.cs(5, S('X96H')); a.inv(0x72, mget, [9, 5]); a.mro(5); a.t21(0x1f, 5, tHND)
    # X96_077: the 12 in-flight captures go in ONE captureBurst: single capture() calls let the HAL slot a repeating
    #   (preview) request between the 1st and 2nd -> 66.7 ms gap after the first frame (log 56b691e2, every shot)
    a.inv(0x71, g.M(ME, 'tg', '()V'), [])   # X96_109: file name suffix again per shot (LMC's SetDefaults rebuilds the formatter)
    a.t21(0x22, 2, tAL); a.inv(0x70, g.M(AL, '<init>', '()V'), [2])
    a.L('cl'); a.inv(0x6e, aladd, [2, 13]); a.raw(0xd8 | 1 << 8, 1 | 0xff << 8); a.b21(0x3c, 1, 'cl')
    a.inv(0x6e, g.M(SES, 'captureBurst', '(' + LST + CB + HND + ')I'), [10, 2, 0, 5])
    a.cs(0, S('X96_084 fire RAW50 x12 in flight as one captureBurst, ZSL at the GCam plan (x1.0, capped at the viewfinder exposure) (+16 paced, X96_076: GCam asks up to 21 frames), exposure = ZSL frame (AE off), forceSensorMode 3 (quad), real gain, ZSL + HDR+e at GCam plan exposure, stock EV / HDR ratio, ZSL noise S x0.30 O x0.10, 12/50 toggle, black-level fix, auto QSC main / tele / UW, per-frame ER, GCam merges (set Number of frames 10)')); a.inv(0x71, lg, [0]); a.inv(0x71, g.M(ME, 'dg', '()V'), []); a.go('ret')
    a.L('nos'); a.cs(0, S('X96 fire: no main session / reader')); a.inv(0x71, lg, [0])
    a.L('t1')
    a.L('ret'); a.raw(0x000e)
    a.L('h'); a.raw(0x0d | 0 << 8); a.t21(0x22, 1, tSB); a.inv(0x70, sbi, [1]); app(a, 1, 2, 'X96 fire EX ')
    a.inv(0x6e, sbo, [1, 0]); a.inv(0x6e, sbt, [1]); a.mro(1); a.inv(0x71, lg, [1]); a.raw(0x000e)
    w = a.done(); code_fi = (16, 2, 4, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

    a = A()
    def lgs(txt, reg=None, reg2=None):
        a.t21(0x22, 13, tSB); a.inv(0x70, sbi, [13]); a.cs(14, S(txt)); a.inv(0x6e, sbs, [13, 14])
        if reg is not None: a.inv(0x6e, sbI, [13, reg])
        if reg2 is not None: a.cs(14, S(' ')); a.inv(0x6e, sbs, [13, 14]); a.inv(0x6e, sbo, [13, reg2])
        a.inv(0x6e, sbt, [13]); a.mro(14); a.inv(0x71, lg, [14])
    # X96_076: GCam merges 10 different frames itself (HDR+ / Sabre get real hand-tremor shifts). Each quad frame is
    #   remosaiced on its own (Ed's ER, plus auto QSC / UW QSC) into a pool buffer and handed over as an X96F wrapper;
    #   the wrapper releases the pool buffer when GCam closes it. No pre-merge, GCam's own noise model.
    a.L('t0')
    # X96_105: ER only when the lens' 'Sensor bayer pattern' is default (0); SR (1..4) and GR (5..9) frames go to GCam as
    #   they come (SR already remosaiced by vivo, GR quad for GCam's own remosaic)
    a.cs(1, S('quick_save')); a.inv(0x71, g.M('Lmod/Fix/Pref;', 'MenuValue', '(' + STR + ')I'), [1]); a.mr(1); a.b21(0x38, 1, 'er0')   # X96_106: global mode
    a.c4(2, 2); a.b22(0x35, 1, 2, 'gr0')
    a.inv(0x71, g.M(ME, 'm3', '()Z'), []); a.mr(11); a.b21(0x38, 11, 'plain')   # X96_113: merge 1 -> RAW16 unchanged
    lgs('X96_111 SR: vivo-remosaiced frame to GCam as RAW10')
    a.t21(0x1f, 15, tPRW); a.inv(0x72, prwg, [15]); a.mro(3); a.c4(5, 0); a.inv(0x72, lget, [3, 5]); a.mro(3); a.t21(0x1f, 3, tPLV)
    a.inv(0x72, prvb, [3]); a.mro(6); a.inv(0x72, prvr, [3]); a.mr(7); a.raw(0x07 | 8 << 8 | 6 << 12)
    a.c16(9, 8192); a.c16(10, 6144); a.inv(0x71, n_k, [6, 7, 9, 10]); a.mr(11); a.b21(0x39, 11, 'plain')
    a.t21(0x22, 3, tR); a.t21(0x1f, 15, tPNG); a.inv(0x70, rinit2, [3, 15, 6]); a.raw(0x11 | 3 << 8)
    # X96_110: GR + our per-colour auto QSC in place on the quad frame (N.c), then to GCam as quad
    a.L('gr0')
    a.t21(0x1f, 15, tPRW); a.inv(0x72, prwg, [15]); a.mro(3); a.c4(5, 0); a.inv(0x72, lget, [3, 5]); a.mro(3); a.t21(0x1f, 3, tPLV)
    a.inv(0x72, prvb, [3]); a.mro(6); a.inv(0x72, prvr, [3]); a.mr(7)
    lgs('X96_115 GR: quad RAW to GCam as RAW10, no QSC (X96_110 N.c left out: motion-block test)')
    a.c16(9, 8192); a.c16(10, 6144); a.inv(0x71, n_k, [6, 7, 9, 10]); a.mr(11); a.b21(0x39, 11, 'plain')
    a.t21(0x22, 3, tR); a.t21(0x1f, 15, tPNG); a.inv(0x70, rinit2, [3, 15, 6]); a.raw(0x11 | 3 << 8)
    a.L('er0')
    a.inv(0x71, getp, []); a.mro(0)
    a.t21(0x1f, 15, tPRW); a.inv(0x72, prwg, [15]); a.mro(3); a.c4(5, 0); a.inv(0x72, lget, [3, 5]); a.mro(3); a.t21(0x1f, 3, tPLV)
    a.inv(0x72, prvb, [3]); a.mro(6); a.inv(0x72, prvr, [3]); a.mr(7)
    a.inv(0x71, n_a, []); a.mro(8); a.b21(0x38, 8, 'nobuf')
    a.c16(9, 8160); a.c16(10, 6128)                                             # ER main: quad 8160 x 6128, mode 0 (Ed's remosaic)
    a.cs(1, S('X96ID')); a.inv(0x72, mget, [0, 1]); a.mro(3); a.b21(0x38, 3, 'dm')
    a.cs(1, S('5')); a.inv(0x6e, oeq, [1, 3]); a.mr(4); a.b21(0x38, 4, 'd4'); a.c16(10, 6144); a.go('dm')      # tele 8160 x 6144
    a.L('d4'); a.cs(1, S('4')); a.inv(0x6e, oeq, [1, 3]); a.mr(4); a.b21(0x38, 4, 'dm')
    a.c16(9, 8192); a.c16(10, 6144)                                             # UW 8192 x 6144 + QSC + focus weight
    a.cs(1, S('X96FD')); a.inv(0x72, mget, [0, 1]); a.mro(3); a.c4(5, 0); a.b21(0x38, 3, 'fk')
    a.iof(4, 3, tFLT); a.b21(0x38, 4, 'fk'); a.t21(0x1f, 3, tFLT); a.inv(0x6e, fltv, [3]); a.mr(4)
    a.raw(0x14 | 12 << 8, 35939, 16577); a.raw(0xc8 | 4 << 8 | 12 << 12)
    a.raw(0x14 | 12 << 8, 0, 16128); a.raw(0xc6 | 4 << 8 | 12 << 12); a.raw(0x87 | 5 << 8 | 4 << 12)
    a.b21(0x3b, 5, 'fk1'); a.c4(5, 0)
    a.L('fk1'); a.c16(12, 15); a.b22(0x37, 5, 12, 'fk'); a.c16(5, 15)
    a.L('fk'); a.raw(0xe0 | 5 << 8, 5 | 3 << 8); a.raw(0xde | 5 << 8, 5 | 4 << 8); a.raw(0xe0 | 5 << 8, 5 | 16 << 8); a.raw(0xb6 | 9 << 8 | 5 << 12)
    a.L('dm'); a.c4(13, 0)
    a.L('qtry'); a.inv(0x71, n_q, [6, 7, 9, 10, 8]); a.mr(11); a.b21(0x38, 11, 'qok')
    a.c16(12, 22); a.b22(0x33, 11, 12, 'qfail')                     # rc 22 = native busy (another frame): wait, retry
    a.raw(0xd8 | 13 << 8, 13 | 1 << 8); a.c16(12, 250); a.b22(0x35, 13, 12, 'qfail')   # at most 250 x 20 ms
    a.c16(4, 20); a.raw(0x81 | 4 << 8 | 4 << 12); a.inv(0x71, sleep, [4, 5]); a.go('qtry')
    a.L('qok')
    a.c4(5, 7); a.raw(0x23 | 12 << 8 | 5 << 12, tTHRA); a.c4(4, 0)
    a.L('tl'); a.b22(0x35, 4, 5, 'tdn')
    a.t21(0x22, 13, tW); a.inv(0x70, winit, [13]); a.t21(0x22, 14, tTHR); a.inv(0x70, thi, [14, 13]); a.inv(0x6e, ths, [14])
    a.raw(0x4d | 14 << 8, 12 | 4 << 8); a.raw(0xd8 | 4 << 8, 4 | 1 << 8); a.go('tl')
    a.L('tdn'); a.inv(0x71, n_w, []); a.c4(4, 0)
    a.L('jl'); a.b22(0x35, 4, 5, 'jdn'); a.raw(0x46 | 14 << 8, 12 | 4 << 8); a.inv(0x6e, thj, [14]); a.raw(0xd8 | 4 << 8, 4 | 1 << 8); a.go('jl')
    a.L('jdn'); a.inv(0x71, n_f, []); a.mr(11)
    a.raw(0xd5 | 12 << 8 | 11 << 12, 0xff); a.b21(0x39, 12, 'ffail')
    a.cs(1, S('X96PFL')); a.inv(0x72, mget, [0, 1]); a.mro(3); a.b21(0x39, 3, 'inpl'); a.inv(0x72, mput, [0, 1, 1])
    a.inv(0x71, n_s, []); a.mro(3)
    lgs('X96_076 per-frame ER remosaic -> GCam merges the frames itself, f=', 11, 3)
    # X96_076: copy the remosaic back into the frame's own plane and free the pool slot at once, so a 21-frame
    #   burst uses one or two pool buffers instead of 21 x 100 MB (X96_050S was killed for memory after frame 21).
    a.L('inpl'); a.c16(12, 16384); a.b22(0x33, 7, 12, 'wrap')                   # plane stride must match the pool's
    BUF = 'Ljava/nio/Buffer;'
    a.inv(0x6e, g.M(BB, 'duplicate', '()' + BB), [6]); a.mro(1); a.inv(0x6e, g.M(BUF, 'clear', '()' + BUF), [1])
    a.inv(0x6e, g.M(BB, 'duplicate', '()' + BB), [8]); a.mro(2); a.inv(0x6e, g.M(BUF, 'clear', '()' + BUF), [2])
    a.inv(0x6e, g.M(BUF, 'remaining', '()I'), [1]); a.mr(4); a.inv(0x6e, g.M(BUF, 'remaining', '()I'), [2]); a.mr(5)
    a.b22(0x34, 5, 4, 'wrap')                                                   # pool smaller than plane: keep wrapper path
    a.inv(0x6e, g.M(BUF, 'limit', '(I)' + BUF), [2, 4])
    a.inv(0x6e, g.M(BB, 'put', '(' + BB + ')' + BB), [1, 2])
    a.inv(0x71, n_r, [8]); a.mr(4); a.raw(0x07 | 8 << 8 | 6 << 12)              # wrapper now holds the plane (N.r ignores it)
    a.inv(0x71, n_s, []); a.mro(3); lgs('X96_076 in-place, pool slots in use=', 4, 3)
    a.go('wrap')
    a.L('ffail'); a.inv(0x71, n_r, [8]); lgs('X96_076 remosaic finish rc=', 11); a.go('plain')
    a.L('qfail'); a.inv(0x71, n_r, [8]); lgs('X96_076 remosaic q rc=', 11); a.go('plain')   # no N.f: the job may be another frame's
    a.L('nobuf'); lgs('X96_076: no pool buffer'); a.go('plain')
    a.L('wrap')
    # X96_111: hand GCam packed RAW10 (merge3 / Sabre wants uint8) - pack in place (rows 16384 -> 10240 bytes)
    a.inv(0x71, g.M(ME, 'm3', '()Z'), []); a.mr(11); a.b21(0x38, 11, 'wr16')   # X96_113: merge 1 -> RAW16
    a.c16(4, 16384); a.c16(9, 8192); a.c16(10, 6144); a.inv(0x71, n_k, [8, 4, 9, 10]); a.mr(11); a.b21(0x39, 11, 'wr16')
    a.t21(0x22, 3, tR); a.t21(0x1f, 15, tPNG); a.inv(0x70, rinit2, [3, 15, 8]); a.raw(0x11 | 3 << 8)
    a.L('wr16'); a.t21(0x22, 3, tF); a.t21(0x1f, 15, tPNG); a.inv(0x70, finit2, [3, 15, 8]); a.raw(0x11 | 3 << 8)
    a.L('plain'); a.raw(0x11 | 15 << 8)
    a.L('t1')
    a.L('h'); a.raw(0x0d | 0 << 8); a.t21(0x22, 13, tSB); a.inv(0x70, sbi, [13]); a.cs(14, S('X96 pre-merge EX ')); a.inv(0x6e, sbs, [13, 14])
    a.inv(0x6e, sbo, [13, 0]); a.inv(0x6e, sbt, [13]); a.mro(14); a.inv(0x71, lg, [14]); a.raw(0x11 | 15 << 8)
    w = a.done(); code_mg = (16, 1, 5, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

    # X96_032 dg(): which LMC lib patches are really in libgcastartup.so memory at shot time.
    #   lens suffix (LensValue.GetCurrentLens), lib base (/proc/self/maps, offset-0 mapping), for each patch: the pref value
    #   LMC stores (Pref.MenuValueString(key + suffix)), the address (RamPatcher$1.adr_*) and the 4 bytes in memory
    #   (/proc/self/mem), so we see whether the setting reached the library. Also the AWB profile prefs.
    STRc = STR
    a = A()
    a.L('t0')
    a.t21(0x22, 0, g.T(SB)); a.inv(0x70, sbi, [0]); a.cs(1, S('X96_076 libpatch lens=\'')); a.inv(0x6e, sbs, [0, 1])
    a.inv(0x71, g.M('Lmod/lens/LensValue;', 'GetCurrentLens', '()' + STR), []); a.mro(2); a.inv(0x6e, sbs, [0, 2])
    a.cs(1, S('\'')); a.inv(0x6e, sbs, [0, 1])
    FR = 'Ljava/io/FileReader;'; BR = 'Ljava/io/BufferedReader;'; RAF = 'Ljava/io/RandomAccessFile;'
    a.t21(0x22, 3, g.T(FR)); a.cs(8, S('/proc/self/maps')); a.inv(0x70, g.M(FR, '<init>', '(' + STR + ')V'), [3, 8])
    a.t21(0x22, 4, g.T(BR)); a.inv(0x70, g.M(BR, '<init>', '(Ljava/io/Reader;)V'), [4, 3])
    a.raw(0x16 | 6 << 8, 0)                                                     # base = 0L
    a.L('ml'); a.inv(0x6e, g.M(BR, 'readLine', '()' + STR), [4]); a.mro(5); a.b21(0x38, 5, 'md')
    ctn = g.M(STR, 'contains', '(Ljava/lang/CharSequence;)Z')
    a.cs(8, S('libgcastartup.so')); a.inv(0x6e, ctn, [5, 8]); a.mr(9); a.b21(0x38, 9, 'ml')
    a.cs(8, S(' 00000000 ')); a.inv(0x6e, ctn, [5, 8]); a.mr(9); a.b21(0x38, 9, 'ml')
    a.cs(8, S('-')); a.inv(0x6e, g.M(STR, 'indexOf', '(' + STR + ')I'), [5, 8]); a.mr(9); a.c4(10, 0)
    a.inv(0x6e, g.M(STR, 'substring', '(II)' + STR), [5, 10, 9]); a.mro(8); a.c16(9, 16)
    a.inv(0x71, g.M('Ljava/lang/Long;', 'parseLong', '(' + STR + 'I)J'), [8, 9]); a.mrw(6)
    a.L('md'); a.inv(0x6e, g.M(BR, 'close', '()V'), [4])
    a.cs(1, S(' base=0x')); a.inv(0x6e, sbs, [0, 1]); a.inv(0x71, g.M('Ljava/lang/Long;', 'toHexString', '(J)' + STR), [6, 7]); a.mro(1); a.inv(0x6e, sbs, [0, 1])
    # /proc/self/mem is blocked (SELinux): read with LMC's own native RamPatcher.readRegion(addr, len) on an
    #   instance made by Unsafe.allocateInstance (no constructor, so no re-patching)
    MTH_ = 'Ljava/lang/reflect/Method;'; FLD = 'Ljava/lang/reflect/Field;'; OA = '[' + OBJ; CA = '[' + CLS
    a.cs(8, S('sun.misc.Unsafe')); a.inv(0x71, fn, [8]); a.mro(3)
    a.cs(8, S('theUnsafe')); a.inv(0x6e, g.M(CLS, 'getDeclaredField', '(' + STR + ')' + FLD), [3, 8]); a.mro(5)
    a.c4(9, 1); a.inv(0x6e, g.M(FLD, 'setAccessible', '(Z)V'), [5, 9]); a.c4(10, 0)
    a.inv(0x6e, g.M(FLD, 'get', '(' + OBJ + ')' + OBJ), [5, 10]); a.mro(5)                 # v5 = Unsafe
    a.c4(9, 1); a.raw(0x23 | 8 << 8 | 9 << 12, g.T(CA))                                     # v8 = new Class[1]
    a.c4(10, 0); a.raw(0x1c | 9 << 8, g.T(CLS)); a.raw(0x4d | 9 << 8, 8 | 10 << 8)          # v8[0] = Class.class
    a.cs(9, S('allocateInstance')); a.inv(0x6e, g.M(CLS, 'getMethod', '(' + STR + CA + ')' + MTH_), [3, 9, 8]); a.mro(3)
    a.cs(8, S('com.RamPatcher')); a.inv(0x71, fn, [8]); a.mro(4)                           # v4 = RamPatcher.class
    a.c4(9, 1); a.raw(0x23 | 8 << 8 | 9 << 12, g.T(OA)); a.c4(10, 0); a.raw(0x4d | 4 << 8, 8 | 10 << 8)
    a.inv(0x6e, g.M(MTH_, 'invoke', '(' + OBJ + OA + ')' + OBJ), [3, 5, 8]); a.mro(3)      # v3 = RamPatcher instance
    a.c4(9, 2); a.raw(0x23 | 8 << 8 | 9 << 12, g.T(CA)); a.c4(10, 0)
    a.raw(0x62 | 9 << 8, g.Fd('Ljava/lang/Long;', 'TYPE', CLS)); a.raw(0x4d | 9 << 8, 8 | 10 << 8); a.c4(10, 1)
    a.raw(0x62 | 9 << 8, g.Fd(INT, 'TYPE', CLS)); a.raw(0x4d | 9 << 8, 8 | 10 << 8)
    a.cs(9, S('readRegion')); a.inv(0x6e, g.M(CLS, 'getDeclaredMethod', '(' + STR + CA + ')' + MTH_), [4, 9, 8]); a.mro(5)
    a.c4(9, 1); a.inv(0x6e, g.M(MTH_, 'setAccessible', '(Z)V'), [5, 9])                     # v5 = readRegion
    a.cs(8, S('com.RamPatcher$1')); a.inv(0x71, fn, [8]); a.mro(4)
    lvo = g.M('Ljava/lang/Long;', 'valueOf', '(J)Ljava/lang/Long;')
    for fld, key in (('adr_lumadenose_skip', 'lib_lumadenose_skip_key'), ('adr_global_sharpening_switch', 'lib_global_sharpening_key'),
                     ('adr_SharpCoeff', 'lib_SharpCoeff_key'), ('adr_SabreDetail', 'lib_SabreDetail_key'),
                     ('adr_ExposureMinus', 'lib_ExposureMinus_key'), ('adr_ColorSatParamsShadow', 'lib_ColorSatParamsShadow_key'),
                     ('adr_ColorSatParamsLight', 'lib_ColorSatParamsLight_key'),
                     ('adr_Tuning_DenoiseParams_Level_Chroma', 'lib_Tuning_DenoiseParams_Level_Chroma_key')):
        a.cs(1, S(' | ' + key + '=')); a.inv(0x6e, sbs, [0, 1])
        a.cs(8, S(key)); a.inv(0x6e, g.M(STR, 'concat', '(' + STR + ')' + STR), [8, 2]); a.mro(8)
        a.inv(0x71, g.M('Lmod/Fix/Pref;', 'MenuValueString', '(' + STR + ')' + STR), [8]); a.mro(8); a.inv(0x6e, sbs, [0, 8])
        a.cs(8, S(fld)); a.inv(0x6e, g.M(CLS, 'getDeclaredField', '(' + STR + ')' + FLD), [4, 8]); a.mro(8)
        a.c4(9, 1); a.inv(0x6e, g.M(FLD, 'setAccessible', '(Z)V'), [8, 9]); a.c4(10, 0)
        a.inv(0x6e, g.M(FLD, 'getInt', '(' + OBJ + ')I'), [8, 10]); a.mr(9)
        a.cs(1, S(' adr=0x')); a.inv(0x6e, sbs, [0, 1]); a.inv(0x71, g.M(INT, 'toHexString', '(I)' + STR), [9]); a.mro(1); a.inv(0x6e, sbs, [0, 1])
        a.raw(0x81 | 10 << 8 | 9 << 12); a.raw(0xbb | 10 << 8 | 6 << 12)                       # v10:v11 = base + adr
        a.inv(0x71, lvo, [10, 11]); a.mro(10)
        a.c4(9, 2); a.raw(0x23 | 8 << 8 | 9 << 12, g.T(OA)); a.c4(9, 0); a.raw(0x4d | 10 << 8, 8 | 9 << 8)
        a.c4(10, 4); a.inv(0x71, ivo, [10]); a.mro(10); a.c4(9, 1); a.raw(0x4d | 10 << 8, 8 | 9 << 8)
        a.inv(0x6e, g.M(MTH_, 'invoke', '(' + OBJ + OA + ')' + OBJ), [5, 3, 8]); a.mro(8)
        a.cs(1, S(' mem=')); a.inv(0x6e, sbs, [0, 1]); a.inv(0x6e, sbo, [0, 8])
    a.raw(0x07 | 15 << 8 | 5 << 12)                                                         # v15 = readRegion (kept)
    # X96_076: which library is really loaded: lib id string (0x49d256, LMC lib '695519190' / J0qZ 'J0qZ96xxx')
    #   and the GID14 T5 L1 luma denoise value (0x10a42a5: stock CDCCAC3F, J0qZ 00004040)
    for off, ln, tag in ((0x49d256, 9, ' | libid@49d256='), (0x10a42a5, 4, ' | gid14_t5_l1@10a42a5=')):
        a.cs(1, S(tag)); a.inv(0x6e, sbs, [0, 1])
        a.raw(0x14 | 9 << 8, off & 0xffff, off >> 16)                                       # const v9, off
        a.raw(0x81 | 10 << 8 | 9 << 12); a.raw(0xbb | 10 << 8 | 6 << 12)                       # v10:v11 = base + off
        a.inv(0x71, lvo, [10, 11]); a.mro(10)
        a.c4(9, 2); a.raw(0x23 | 8 << 8 | 9 << 12, g.T(OA)); a.c4(9, 0); a.raw(0x4d | 10 << 8, 8 | 9 << 8)
        a.c16(10, ln); a.inv(0x71, ivo, [10]); a.mro(10); a.c4(9, 1); a.raw(0x4d | 10 << 8, 8 | 9 << 8)
        a.inv(0x6e, g.M(MTH_, 'invoke', '(' + OBJ + OA + ')' + OBJ), [5, 3, 8]); a.mro(8); a.inv(0x6e, sbo, [0, 8])
    for key in ('pref_google_awb_key', 'number_of_lines_gawb_key', 'manual_google_awb_key_bg0'):
        a.cs(1, S(' | ' + key + '=')); a.inv(0x6e, sbs, [0, 1])
        a.cs(5, S(key)); a.inv(0x71, g.M('Lmod/Fix/Pref;', 'MenuValueString', '(' + STR + ')' + STR), [5]); a.mro(5); a.inv(0x6e, sbs, [0, 5])
        a.cs(1, S(' (lens ')); a.inv(0x6e, sbs, [0, 1])
        a.cs(5, S(key)); a.inv(0x6e, g.M(STR, 'concat', '(' + STR + ')' + STR), [5, 2]); a.mro(5)
        a.inv(0x71, g.M('Lmod/Fix/Pref;', 'MenuValueString', '(' + STR + ')' + STR), [5]); a.mro(5); a.inv(0x6e, sbs, [0, 5])
        a.cs(1, S(')')); a.inv(0x6e, sbs, [0, 1])
    a.inv(0x6e, sbt, [0]); a.mro(1); a.inv(0x71, lg, [1])
    # X96_076 per-ISO sharpening: LMC's Main Sharpness Coefficient replaces GCam's per-ISO tuned value with one constant
    #   (same at ISO 100 and 6400). When the user set it, re-patch it for this shot from the requested ISO (X96RISO):
    #   < 800 x1.0, 800-1599 x0.85, 1600-3199 x0.7, >= 3200 x0.55 (table: sharp_table.py, nearest fmov immediate).
    #   Written with LMC's own native RamPatcher.setBytes(base + adr_SharpCoeff, bytes), read back with readRegion.
    import json, sharp_table
    TAB = sharp_table.table([(None, h) for h in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sharp_opts.json')))])
    concat = g.M(STR, 'concat', '(' + STR + ')' + STR); mvs = g.M('Lmod/Fix/Pref;', 'MenuValueString', '(' + STR + ')' + STR)
    a.inv(0x71, getp, []); a.mro(12); a.cs(8, S('X96RISO')); a.inv(0x72, mget, [12, 8]); a.mro(13); a.b21(0x38, 13, 't1')
    a.t21(0x1f, 13, tINTc); a.inv(0x6e, ivl, [13]); a.mr(13)
    a.c4(14, 0); a.c16(12, 800); a.b22(0x34, 13, 12, 'kd'); a.c4(14, 1); a.c16(12, 1600); a.b22(0x34, 13, 12, 'kd')
    a.c4(14, 2); a.c16(12, 3200); a.b22(0x34, 13, 12, 'kd'); a.c4(14, 3)
    a.L('kd')
    a.cs(8, S('lib_SharpCoeff_key')); a.inv(0x6e, concat, [8, 2]); a.mro(8); a.inv(0x71, mvs, [8]); a.mro(2)   # v2 = pref
    a.t21(0x22, 5, g.T(SB)); a.inv(0x70, sbi, [5]); a.cs(1, S('X96_076 sharp iso=')); a.inv(0x6e, sbs, [5, 1]); a.inv(0x6e, sbI, [5, 13])
    a.cs(1, S(' band=')); a.inv(0x6e, sbs, [5, 1]); a.inv(0x6e, sbI, [5, 14]); a.cs(1, S(' pref=')); a.inv(0x6e, sbs, [5, 1]); a.inv(0x6e, sbs, [5, 2])
    a.cs(9, S(';')); a.inv(0x6e, concat, [9, 2]); a.mro(9); a.cs(10, S(':')); a.inv(0x6e, concat, [9, 10]); a.mro(9)
    a.cs(10, S(TAB)); a.inv(0x6e, g.M(STR, 'indexOf', '(' + STR + ')I'), [10, 9]); a.mr(11); a.b21(0x3a, 11, 'nsh')
    a.raw(0xda | 12 << 8, 14 | 9 << 8); a.raw(0xb0 | 11 << 8 | 12 << 12)                    # v11 += band * 9
    a.raw(0xd8 | 11 << 8, 11 | 10 << 8); a.raw(0xd8 | 12 << 8, 11 | 8 << 8)                 # v11 += 10, v12 = v11 + 8
    a.inv(0x6e, g.M(STR, 'substring', '(II)' + STR), [10, 11, 12]); a.mro(8)                # v8 = patch for this band
    a.inv(0x6e, g.M(OBJ, 'getClass', '()' + CLS), [3]); a.mro(9)                            # v9 = RamPatcher.class
    a.c4(11, 1); a.raw(0x23 | 10 << 8 | 11 << 12, g.T(CA)); a.c4(11, 0); a.t21(0x1c, 12, g.T(STR)); a.raw(0x4d | 12 << 8, 10 | 11 << 8)
    a.cs(12, S('hexStringToByteArray')); a.inv(0x6e, g.M(CLS, 'getDeclaredMethod', '(' + STR + CA + ')' + MTH_), [9, 12, 10]); a.mro(12)
    a.c4(11, 1); a.inv(0x6e, g.M(MTH_, 'setAccessible', '(Z)V'), [12, 11])
    a.c4(11, 1); a.raw(0x23 | 10 << 8 | 11 << 12, g.T(OA)); a.c4(11, 0); a.raw(0x4d | 8 << 8, 10 | 11 << 8)
    a.inv(0x6e, g.M(MTH_, 'invoke', '(' + OBJ + OA + ')' + OBJ), [12, 3, 10]); a.mro(12)    # v12 = byte[]
    a.b21(0x38, 12, 'nsh')
    a.c4(11, 2); a.raw(0x23 | 10 << 8 | 11 << 12, g.T(CA)); a.c4(11, 0)
    a.raw(0x62 | 1 << 8, g.Fd('Ljava/lang/Long;', 'TYPE', CLS)); a.raw(0x4d | 1 << 8, 10 | 11 << 8)
    a.c4(11, 1); a.t21(0x1c, 1, g.T('[B')); a.raw(0x4d | 1 << 8, 10 | 11 << 8)
    a.cs(11, S('setBytes')); a.inv(0x6e, g.M(CLS, 'getDeclaredMethod', '(' + STR + CA + ')' + MTH_), [9, 11, 10]); a.mro(9)
    a.c4(11, 1); a.inv(0x6e, g.M(MTH_, 'setAccessible', '(Z)V'), [9, 11])                   # v9 = setBytes
    a.cs(0, S('adr_SharpCoeff')); a.inv(0x6e, g.M(CLS, 'getDeclaredField', '(' + STR + ')' + FLD), [4, 0]); a.mro(0)
    a.c4(1, 1); a.inv(0x6e, g.M(FLD, 'setAccessible', '(Z)V'), [0, 1]); a.c4(1, 0)
    a.inv(0x6e, g.M(FLD, 'getInt', '(' + OBJ + ')I'), [0, 1]); a.mr(11)
    a.raw(0x81 | 0 << 8 | 11 << 12); a.raw(0xbb | 0 << 8 | 6 << 12)                         # v0:v1 = base + adr
    a.inv(0x71, lvo, [0, 1]); a.mro(0)                                                      # v0 = Long addr
    a.c4(11, 2); a.raw(0x23 | 10 << 8 | 11 << 12, g.T(OA)); a.c4(11, 0); a.raw(0x4d | 0 << 8, 10 | 11 << 8)
    a.c4(11, 1); a.raw(0x4d | 12 << 8, 10 | 11 << 8)
    a.inv(0x6e, g.M(MTH_, 'invoke', '(' + OBJ + OA + ')' + OBJ), [9, 3, 10])                # setBytes(addr, bytes)
    a.c4(11, 2); a.raw(0x23 | 10 << 8 | 11 << 12, g.T(OA)); a.c4(11, 0); a.raw(0x4d | 0 << 8, 10 | 11 << 8)
    a.c4(11, 4); a.inv(0x71, ivo, [11]); a.mro(11); a.c4(12, 1); a.raw(0x4d | 11 << 8, 10 | 12 << 8)
    a.inv(0x6e, g.M(MTH_, 'invoke', '(' + OBJ + OA + ')' + OBJ), [15, 3, 10]); a.mro(1)    # read back
    a.cs(9, S(' set=')); a.inv(0x6e, sbs, [5, 9]); a.inv(0x6e, sbs, [5, 8]); a.cs(9, S(' mem=')); a.inv(0x6e, sbs, [5, 9]); a.inv(0x6e, sbo, [5, 1])
    a.go('slog')
    a.L('nsh'); a.cs(9, S(' -> not set (Default): GCam per-ISO tuning kept')); a.inv(0x6e, sbs, [5, 9])
    a.L('slog'); a.inv(0x6e, sbt, [5]); a.mro(1); a.inv(0x71, lg, [1])
    a.L('t1'); a.raw(0x000e)
    a.L('h'); a.raw(0x0d | 0 << 8); a.t21(0x22, 1, g.T(SB)); a.inv(0x70, sbi, [1]); a.cs(2, S('X96_076 libpatch diag EX ')); a.inv(0x6e, sbs, [1, 2])
    a.inv(0x6e, sbo, [1, 0]); a.inv(0x6e, sbt, [1]); a.mro(2); a.inv(0x71, lg, [2]); a.raw(0x000e)
    w = a.done(); code_dg = (16, 0, 3, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

    # ---- X96_088 zs(ShotParams): 50 MP mode, digital zoom z = 4080 / crop width (last ZSL result, X96CW):
    #      z < 1.42 keep GCam's size; z < 2.4 -> 5792x4344 (25 MP); else 4096x3072 (12.6 MP).
    #      Sets the shot's AeShotParams target_width / target_height (GCam's final resample). ----
    SPz = 'Lcom/google/googlex/gcam/ShotParams;'; AEz = 'Lcom/google/googlex/gcam/AeShotParams;'; JNz = 'Lcom/google/googlex/gcam/GcamModuleJNI;'
    a = A()                                   # zs(ShotParams v10): zoom >= 1.42 -> 25 MP, >= 2.4 -> 12.5 MP final photo
    a.L('t0')
    a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(0); a.b21(0x38, 0, 'r')
    a.inv(0x71, getp, []); a.mro(1)
    a.cs(2, S('X96CW')); a.inv(0x72, mget, [1, 2]); a.mro(3); a.iof(0, 3, tINTc); a.b21(0x38, 0, 'r')
    a.t21(0x1f, 3, tINTc); a.inv(0x6e, g.M(INT, 'intValue', '()I'), [3]); a.mr(3)
    a.c16(5, 400); a.b22(0x34, 3, 5, 'r')
    a.c32(5, 1165950976); a.raw(0x82 | 6 << 8 | 3 << 12); a.raw(0xc9 | 5 << 8 | 6 << 12)        # v5 = z = 4080 / cw
    a.c32(6, 1068876431); a.raw(0x2d | 7 << 8, 5 | 6 << 8); a.b21(0x3a, 7, 'r')
    a.c16(7, 5792); a.c16(8, 4344)
    a.c32(6, 1075419546); a.raw(0x2d | 9 << 8, 5 | 6 << 8); a.b21(0x3a, 9, 'set')
    a.c16(7, 4096); a.c16(8, 3072)
    a.L('set')
    a.t21(0x1f, 10, g.T(SPz)); a.inv(0x6e, g.M(SPz, 'a', '()' + AEz), [10]); a.mro(4)
    a.raw(0x53 | 2 << 8 | 4 << 12, g.Fd(AEz, 'a', 'J'))                               # v2:v3 = cPtr (crop w no longer needed)
    a.inv(0x71, g.M(JNz, 'AeShotParams_target_width_set', '(J' + AEz + 'I)V'), [2, 3, 4, 7])
    a.inv(0x71, g.M(JNz, 'AeShotParams_target_height_set', '(J' + AEz + 'I)V'), [2, 3, 4, 8])
    a.t21(0x22, 2, tSB); a.inv(0x70, sbi, [2]); app(a, 2, 0, 'X96_088 shot output target ')
    a.inv(0x6e, sbI, [2, 7]); app(a, 2, 0, 'x'); a.inv(0x6e, sbI, [2, 8]); app(a, 2, 0, ' (digital zoom ')
    a.inv(0x6e, g.M(SB, 'append', '(F)' + SB), [2, 5]); app(a, 2, 0, 'x)')
    a.inv(0x6e, sbt, [2]); a.mro(2); a.inv(0x71, lg, [2])
    a.L('t1'); a.L('r'); a.raw(0x000e)
    a.L('h'); a.raw(0x000e)
    w = a.done(); code_zs = (11, 1, 4, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

    # ---- X96_093: df(YuvImage) static, v20 = image ----
    J = 'Lcom/google/googlex/gcam/GcamModuleJNI;'; RVw = 'Lcom/google/googlex/gcam/YuvReadView;'
    IV = 'Lcom/google/googlex/gcam/InterleavedReadViewU8;'; YWV = 'Lcom/google/googlex/gcam/YuvWriteView;'
    a = A(); a.cs(0, S('X96_120 df entry (final YuvImage)')); a.inv(0x71, lg, [0])   # X96_120: diagnosis, no X96_093 line in any log
    a.L('t0')
    a.inv(0x71, g.M('Ljava/lang/System;', 'nanoTime', '()J'), []); a.mrw(2)
    a.raw(0x08 | 4 << 8, 20)                                                     # move-object/from16 v4, v20
    a.raw(0x53 | 0 << 8 | 4 << 12, g.Fd(YIM, 'a', 'J'))                          # iget-wide v0, v4, YuvImage.a
    a.inv(0x71, g.M(J, 'YuvImage_ref', '(J' + YIM + ')J'), [0, 1, 4]); a.mrw(0)    # YuvWriteView*
    a.c4(4, 0)
    a.inv(0x71, g.M(J, 'YuvWriteView_cref', '(J' + YWV + ')J'), [0, 1, 4]); a.mrw(0)   # YuvReadView*
    a.inv(0x71, g.M(J, 'YuvReadView_luma', '(J' + RVw + ')J'), [0, 1, 4]); a.mrw(5)
    a.inv(0x71, g.M(J, 'YuvReadView_chroma', '(J' + RVw + ')J'), [0, 1, 4]); a.mrw(0)
    def plane(pr, rd, rw, rh, rx, ry, rc=None):
        a.inv(0x71, g.M(J, 'InterleavedReadViewU8_data', '(J' + IV + ')J'), [pr, pr + 1, 4]); a.mrw(rd)
        for r_, f_ in ((rw, 'width'), (rh, 'height'), (rx, 'x_stride'), (ry, 'y_stride'), (rc, 'c_stride')):
            if r_ is None: continue
            a.inv(0x71, g.M(J, 'InterleavedReadViewU8_' + f_, '(J' + IV + ')I'), [pr, pr + 1, 4]); a.mr(r_)
    plane(5, 7, 9, 10, 11, 12); plane(0, 13, 15, 16, 17, 18, 19)
    a.c16(20, DFS)
    a.invr(0x77, g.M(NCL, 'x', '(JIIIIJIIIIII)I'), 7, 14); a.mr(4)
    a.inv(0x71, g.M('Ljava/lang/System;', 'nanoTime', '()J'), []); a.mrw(0); a.raw(0x9c | 0 << 8, 0 | 2 << 8)
    a.t21(0x22, 2, tSB); a.inv(0x70, sbi, [2]); app(a, 2, 3, 'X96_093 defringe s=' + str(DFS) + ' n=')
    a.inv(0x6e, g.M(SB, 'append', '(I)' + SB), [2, 4]); app(a, 2, 3, ' luma ')
    a.inv(0x6e, g.M(SB, 'append', '(I)' + SB), [2, 9]); app(a, 2, 3, 'x'); a.inv(0x6e, g.M(SB, 'append', '(I)' + SB), [2, 10])
    app(a, 2, 3, ' chroma xs/ys/cs ')
    for r_ in (17, 18, 19):
        a.raw(0x02 | 5 << 8, r_); a.inv(0x6e, g.M(SB, 'append', '(I)' + SB), [2, 5]); app(a, 2, 3, '/' if r_ < 19 else ' ns ')
    a.inv(0x6e, g.M(SB, 'append', '(J)' + SB), [2, 0, 1])
    app(a, 2, 3, ' | X96_119 highlight stretch p99.9*1000+new='); a.inv(0x71, g.M(NCL, 'h', '()I'), []); a.mr(5); a.inv(0x6e, g.M(SB, 'append', '(I)' + SB), [2, 5])
    a.inv(0x6e, sbt, [2]); a.mro(2); a.inv(0x71, lg, [2])
    a.L('t1'); a.raw(0x0e)
    a.L('h'); a.raw(0x0d | 0 << 8); a.inv(0x6e, ots, [0]); a.mro(0); a.cs(1, S('X96_120 df failed: ')); a.inv(0x6e, g.M(STR, 'concat', '(' + STR + ')' + STR), [1, 0]); a.mro(1); a.inv(0x71, lg, [1]); a.raw(0x0e)
    w = a.done(); code_df = (21, 1, 14, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])
    # ---- X96_122: rg(InterleavedImageU8) static, v11 = image: native N.y on its pixels (in place) ----
    IIU = 'Lcom/google/googlex/gcam/InterleavedImageU8;'; IWV = 'Lcom/google/googlex/gcam/InterleavedWriteViewU8;'
    a = A(); a.L('t0')
    a.inv(0x71, g.M(IIU, 'e', '(' + IIU + ')J'), [11]); a.mrw(0)                  # X96_122b: static getCPtr (field b is private: IllegalAccessError)
    a.inv(0x71, g.M(J, 'InterleavedImageU8_write_view', '(J' + IIU + ')J'), [0, 1, 11]); a.mrw(0)
    a.c4(2, 0)
    a.inv(0x71, g.M(J, 'InterleavedWriteViewU8_read_view', '(J' + IWV + ')J'), [0, 1, 2]); a.mrw(0)
    a.inv(0x71, g.M(J, 'InterleavedReadViewU8_data', '(J' + IV + ')J'), [0, 1, 2]); a.mrw(3)
    for r_, f_ in ((5, 'width'), (6, 'height'), (7, 'x_stride'), (8, 'y_stride'), (9, 'c_stride'), (10, 'channels')):
        a.inv(0x71, g.M(J, 'InterleavedReadViewU8_' + f_, '(J' + IV + ')I'), [0, 1, 2]); a.mr(r_)
    a.c16(11, DFS)
    a.invr(0x77, g.M(NCL, 'y', '(JIIIIIII)I'), 3, 9); a.mr(0)
    a.t21(0x22, 1, tSB); a.inv(0x70, sbi, [1]); app(a, 1, 2, 'X96_123 final RGB: defringe s=' + str(DFS) + ' cells=')
    a.inv(0x6e, g.M(SB, 'append', '(I)' + SB), [1, 0]); app(a, 1, 2, ' ')
    a.inv(0x6e, g.M(SB, 'append', '(I)' + SB), [1, 5]); app(a, 1, 2, 'x'); a.inv(0x6e, g.M(SB, 'append', '(I)' + SB), [1, 6])
    app(a, 1, 2, ' ch='); a.inv(0x6e, g.M(SB, 'append', '(I)' + SB), [1, 10])
    app(a, 1, 2, ' | highlight stretch p99.9*1000+new='); a.inv(0x71, g.M(NCL, 'h', '()I'), []); a.mr(0); a.inv(0x6e, g.M(SB, 'append', '(I)' + SB), [1, 0])
    a.inv(0x6e, sbt, [1]); a.mro(1); a.inv(0x71, lg, [1])
    a.L('t1'); a.raw(0x0e)
    a.L('h'); a.raw(0x0d | 0 << 8); a.inv(0x6e, ots, [0]); a.mro(0); a.cs(1, S('X96_123 rg failed: ')); a.inv(0x6e, g.M(STR, 'concat', '(' + STR + ')' + STR), [1, 0]); a.mro(1); a.inv(0x71, lg, [1]); a.raw(0x0e)
    w = a.done(); code_rg = (12, 1, 9, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

    a = A(); a.inv(0x70, oinit, [0]); a.raw(0x000e); code_init = (1, 1, 1, a.done())
    # X96_109: file name suffix like 8.3's tag: GCam's file-name formatter (Lpsu.a = Llxg.g = Llxc.e, one SimpleDateFormat,
    #   built by LMC Lmod/add.set_config_name_to_name_file from mod_time_format) gets "'_9.6-ER'" / SR / GR appended
    #   (previous suffix stripped); 12 MP mode (!on()): suffix removed.
    SDF = 'Ljava/text/SimpleDateFormat;'; fPSU = g.Fd('Lpsu;', 'a', SDF); MVg = g.M('Lmod/Fix/Pref;', 'MenuValue', '(' + STR + ')I')
    a = A(); a.raw(0x62 | 0 << 8, fPSU); a.b21(0x38, 0, 'r')
    a.inv(0x6e, g.M(SDF, 'toPattern', '()' + STR), [0]); a.mro(1)
    a.cs(2, S("'_9.6-")); a.inv(0x6e, g.M(STR, 'indexOf', '(' + STR + ')I'), [1, 2]); a.mr(2); a.b21(0x3a, 2, 'nx')
    a.c4(3, 0); a.inv(0x6e, g.M(STR, 'substring', '(II)' + STR), [1, 3, 2]); a.mro(1)
    a.L('nx'); a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(2); a.b21(0x38, 2, 'set')
    a.cs(2, S('quick_save')); a.inv(0x71, MVg, [2]); a.mr(2)
    a.cs(3, S("'_9.6-ER'")); a.b21(0x38, 2, 'ap')
    a.c4(4, 1); a.b22(0x33, 2, 4, 'gr'); a.cs(3, S("'_9.6-SR'")); a.go('ap')
    a.L('gr'); a.cs(3, S("'_9.6-GR'"))
    a.L('ap'); a.inv(0x6e, g.M(STR, 'concat', '(' + STR + ')' + STR), [1, 3]); a.mro(1)
    a.L('set'); a.inv(0x6e, g.M(SDF, 'applyPattern', '(' + STR + ')V'), [0, 1])
    a.L('r'); a.raw(0x0e); code_tg = (5, 0, 3, a.done())
    # X96_106: toString() = the global remosaic mode label for the panel button, hashCode() = GCam's CFA override (5 GR)
    MVg = g.M('Lmod/Fix/Pref;', 'MenuValue', '(' + STR + ')I')
    a = A(); a.cs(0, S('quick_save')); a.inv(0x71, MVg, [0]); a.mr(0); a.b21(0x38, 0, 'e'); a.c4(1, 1); a.b22(0x32, 0, 1, 's')
    a.cs(0, S('GR')); a.raw(0x11)
    a.L('s'); a.cs(0, S('SR')); a.raw(0x11)
    a.L('e'); a.cs(0, S('ER')); a.raw(0x11); code_ts = (3, 1, 1, a.done())
    # X96_124: CFA override only for the rear 50 MP session (front in GR got StandardToQuad on its plain Bayer and died)
    a = A(); a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(0); a.b21(0x38, 0, 'z')
    a.inv(0x71, getp, []); a.mro(0); a.cs(1, S('X96SM')); a.inv(0x72, mget, [0, 1]); a.mro(0); a.b21(0x38, 0, 'z'); rear(a, 0, 1, 'z')   # X96_130: camera whose static metadata Ltbt.x is building (X96SM, set at its entry); X96CAM is still empty at app start   # X96_128: rear camera open (X96K40 is an Integer, '1'.equals never matched since X96_124)
    a.cs(0, S('quick_save')); a.inv(0x71, MVg, [0]); a.mr(0); a.c4(1, 2); a.b22(0x32, 0, 1, 'q')
    a.L('z'); a.c4(0, 0); a.raw(0x0f)
    a.L('q'); a.c4(0, 5); a.raw(0x0f); code_hc = (3, 1, 2, a.done())
    # X96_113: m3() = GCam merges with merge 3 (Sabre) this shot: GR mode (forced, see equals) or LMC's merge pref = 3
    #   -> frames go to GCam as RAW10 (merge 3 needs uint8); merge 1 needs RAW16. equals(o) = 50 MP and GR: the
    #   patched Lmod/add.merge_method_set then sets merge_method_override 3.
    a = A(); a.cs(0, S('quick_save')); a.inv(0x71, MVg, [0]); a.mr(0); a.c4(1, 2); a.b22(0x35, 0, 1, 'y')
    a.cs(0, S('pref_merge_key')); a.inv(0x71, g.M('Lmod/lens/LensValue;', 'SetLensKeyValue', '(' + STR + ')' + STR), [0]); a.mro(0)
    a.inv(0x71, MVg, [0]); a.mr(0); a.c4(1, 3); a.b22(0x33, 0, 1, 'n')
    a.L('y'); a.c4(0, 1); a.raw(0x0f)
    a.L('n'); a.c4(0, 0); a.raw(0x0f); code_m3 = (2, 0, 1, a.done())
    a = A(); a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(0); a.b21(0x38, 0, 'n')
    a.inv(0x71, getp, []); a.mro(0); a.cs(1, S('X96CAM')); a.inv(0x72, mget, [0, 1]); a.mro(0); a.b21(0x38, 0, 'n'); rear(a, 0, 1, 'n')   # X96_128: rear camera open (X96K40 is an Integer, '1'.equals never matched since X96_124)   # X96_124: camera opened as rear 50 MP (key40 1); X96_122: front (no rear session) -> LMC's own merge / MTK fix (front crashed with merge 3)
    a.cs(0, S('quick_save')); a.inv(0x71, MVg, [0]); a.mr(0); a.c4(1, 2); a.b22(0x35, 0, 1, 'y')
    a.L('n'); a.c4(0, 0); a.raw(0x0f)
    a.L('y'); a.cs(0, S('X96_116 GR (50 MP): merge 3 + Sabre MTK fix off (merge_method_set / RamPatcher)')); a.inv(0x71, g.M(ME, 'lg', '(' + STR + ')V'), [0]); a.c4(0, 1); a.raw(0x0f)
    code_eq = (4, 2, 2, a.done())   # X96_122a: outs 2 (Map.get added; 1 failed to verify)
    g.cls(ME, OBJ, 0x1, [('<init>', '()V', 0x10001, code_init), ('lg', '(' + STR + ')V', 0x9, code_lg), ('m3', '()Z', 0x9, code_m3), ('rg', '(Lcom/google/googlex/gcam/InterleavedImageU8;)V', 0x9, code_rg),
                         ('sz', '(' + SB + STR + ')V', 0x9, code_sz), ('on', '()Z', 0x9, code_on), ('he', '()Z', 0x9, code_he), ('chk', '()V', 0x9, code_chk), ('reg', '()V', 0x9, code_reg), ('pf', '()Z', 0x9, code_pf), ('rst', '()V', 0x9, code_rst), ('gate', '()' + OBJ, 0x9, code_gate), ('gate0', '()' + OBJ, 0x9, code_gate0), ('tg', '()V', 0x9, code_tg),
                         ('fi', '(' + OBJ + OBJ + ')V', 0x9, code_fi), ('mg', '(' + OBJ + ')' + OBJ, 0x9, code_mg),
                         ('dg', '()V', 0x9, code_dg), ('zs', '(' + OBJ + ')V', 0x9, code_zs), ('df', '(Lcom/google/googlex/gcam/YuvImage;)V', 0x9, code_df)],
          [('run', '()V', 0x1, code_run), ('apply', '(' + OBJ + OBJ + ')' + OBJ, 0x1, code_apply), ('toString', '()' + STR, 0x1, code_ts), ('hashCode', '()I', 0x1, code_hc), ('equals', '(' + OBJ + ')Z', 0x1, code_eq),
           ('onImageAvailable', '(' + IR + ')V', 0x1, code_oia),
           ('onSharedPreferenceChanged', '(Landroid/content/SharedPreferences;' + STR + ')V', 0x1, code_spc)],
          ['Ljava/lang/Runnable;', 'Ljava/util/function/BiFunction;', OIAL, 'Landroid/content/SharedPreferences$OnSharedPreferenceChangeListener;'])
    # X96C: CaptureCallback for our 50 MP requests: logs the first frame's real exposure / ISO per shot
    CRS = 'Landroid/hardware/camera2/CaptureResult;'; TCR = 'Landroid/hardware/camera2/TotalCaptureResult;'
    crget = g.M(CRS, 'get', '(' + CRK + ')' + OBJ)
    a = A(); a.inv(0x70, g.M(CCB, '<init>', '()V'), [0]); a.raw(0x000e); c_ci = (1, 1, 1, a.done())
    a = A()
    a.L('t0')
    a.inv(0x71, getp, []); a.mro(0); a.cs(1, S('X96CL')); a.inv(0x72, mget, [0, 1]); a.mro(2); a.b21(0x39, 2, 'r')
    a.inv(0x72, mput, [0, 1, 1])
    a.raw(0x62 | 1 << 8, cET); a.inv(0x6e, crget, [9, 1]); a.mro(2); a.raw(0x62 | 1 << 8, cISO); a.inv(0x6e, crget, [9, 1]); a.mro(3)
    a.t21(0x22, 4, tSB); a.inv(0x70, sbi, [4]); a.cs(5, S('X96 RAW50 result (sensor delivered) exp=')); a.inv(0x6e, sbs, [4, 5])
    a.inv(0x6e, sbo, [4, 2]); a.cs(5, S(' iso=')); a.inv(0x6e, sbs, [4, 5]); a.inv(0x6e, sbo, [4, 3])
    a.inv(0x6e, sbt, [4]); a.mro(5); a.inv(0x71, lg, [5])
    a.b21(0x38, 3, 'r'); a.cs(1, S('X96DISO')); a.inv(0x72, mput, [0, 1, 3])
    a.L('t1'); a.L('r'); a.raw(0x000e)
    a.L('h'); a.raw(0x000e)
    w = a.done(); c_cc = (10, 4, 3, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])
    g.cls(CCC, CCB, 0x1, [('<init>', '()V', 0x10001, c_ci)],
          [('onCaptureCompleted', '(Landroid/hardware/camera2/CameraCaptureSession;Landroid/hardware/camera2/CaptureRequest;' + TCR + ')V', 0x1, c_cc)])
    # TemporalBinning$N: libtbin natives (JNI names Java_TemporalBinning_00024N_*), loads libtbin.so
    loadl = g.M('Ljava/lang/System;', 'loadLibrary', '(' + STR + ')V')
    a = A(); a.cs(0, S('tbin')); a.inv(0x71, loadl, [0]); a.raw(0x000e); code_cl = (1, 0, 1, a.done())
    g.cls(NCL, OBJ, 0x1, [('<clinit>', '()V', 0x10008, code_cl), ('n', '(II)V', 0x109, None), ('p', '(' + BB + 'I)I', 0x109, None), ('x', '(JIIIIJIIIIII)I', 0x109, None),
                          ('q', '(' + BB + 'III' + BB + ')I', 0x109, None), ('a', '()' + BB, 0x109, None),
                          ('r', '(' + BB + ')I', 0x109, None), ('w', '()V', 0x109, None), ('f', '()I', 0x109, None),
                          ('s', '()' + STR, 0x109, None), ('c', '(' + BB + 'III)I', 0x109, None), ('k', '(' + BB + 'III)I', 0x109, None), ('h', '()I', 0x109, None), ('y', '(JIIIIIII)I', 0x109, None)])
    # TemporalBinning$W: worker thread -> N.w()
    a = A(); a.inv(0x70, oinit, [0]); a.raw(0x000e); c_wi = (1, 1, 1, a.done())
    a = A(); a.inv(0x71, n_w, []); a.raw(0x000e); c_wr = (1, 1, 0, a.done())
    g.cls(WCL, OBJ, 0x1, [('<init>', '()V', 0x10001, c_wi)], [('run', '()V', 0x1, c_wr)], ['Ljava/lang/Runnable;'])
    # X96P: Lprv plane over the merged buffer (RAW16, 8192 px rows)
    fPb = g.Fd(PCL, 'b', BB)
    a = A(); a.inv(0x70, oinit, [0]); a.raw(0x5b | 1 << 8 | 0 << 12, fPb); a.raw(0x000e); c_pi = (2, 2, 1, a.done())
    a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fPb); a.raw(0x11); c_pb = (2, 1, 0, a.done())
    a = A(); a.c16(0, 16384); a.raw(0x0f); c_pr = (2, 1, 0, a.done())
    a = A(); a.c4(0, 2); a.raw(0x0f); c_pp = (2, 1, 0, a.done())
    g.cls(PCL, OBJ, 0x1, [('<init>', '(' + BB + ')V', 0x10001, c_pi)],
          [('getBuffer', '()' + BB, 0x1, c_pb), ('getRowStride', '()I', 0x1, c_pr), ('getPixelStride', '()I', 0x1, c_pp)],
          [PRV], [('b', BB)])
    # X96F: Lprw frame = GCam's 50 MP Lpng with its pixels replaced by the merged buffer (no HardwareBuffer, so GCam
    #   reads the RawWriteView of our plane)
    PNGc = 'Lpng;'; fFi = g.Fd(FCL, 'i', PNGc); fFb = g.Fd(FCL, 'b', BB)
    a = A(); a.inv(0x70, oinit, [0]); a.raw(0x5b | 1 << 8 | 0 << 12, fFi); a.raw(0x5b | 2 << 8 | 0 << 12, fFb); a.raw(0x000e)
    c_fi = (3, 3, 1, a.done())
    virt = []
    for nm, ret in (('a', 'I'), ('b', 'I'), ('c', 'I'), ('i', 'Z')):
        a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fFi); a.inv(0x6e, g.M(PNGc, nm, '()' + ret), [0]); a.mr(0); a.raw(0x0f)
        virt.append((nm, '()' + ret, 0x1, (2, 1, 1, a.done())))
    fFk = g.Fd(FCL, 'k', 'I')
    a = A(); a.raw(0x54 | 0 << 8 | 3 << 12, fFi); a.inv(0x6e, g.M(PNGc, 'd', '()J'), [0]); a.mrw(0)
    a.raw(0x52 | 2 << 8 | 3 << 12, fFk); a.raw(0x81 | 2 << 8 | 2 << 12); a.raw(0xbb | 0 << 8 | 2 << 12); a.raw(0x10)
    virt.append(('d', '()J', 0x1, (4, 1, 1, a.done())))
    for nm, ret in (('e', 'Landroid/graphics/Rect;'), ('j', 'Lpic;'), ('toString', STR)):
        a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fFi); a.inv(0x6e, g.M(PNGc, nm, '()' + ret), [0]); a.mro(0); a.raw(0x11)
        virt.append((nm, '()' + ret, 0x1, (2, 1, 1, a.done())))
    a = A(); a.c4(0, 0); a.raw(0x11); virt.append(('f', '()Landroid/hardware/HardwareBuffer;', 0x1, (2, 1, 0, a.done())))
    a = A(); a.raw(0x52 | 0 << 8 | 1 << 12, fFk); a.b21(0x39, 0, 'cr')
    a.raw(0x54 | 0 << 8 | 1 << 12, fFi); a.inv(0x6e, g.M(PNGc, 'close', '()V'), [0]); a.raw(0x54 | 0 << 8 | 1 << 12, fFb); a.inv(0x71, n_r, [0]); a.L('cr'); a.raw(0x000e)
    virt.append(('close', '()V', 0x1, (2, 1, 1, a.done())))
    a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fFi); a.inv(0x6e, g.M(PNGc, 'h', '(Lprs;)V'), [0, 2]); a.raw(0x000e)
    virt.append(('h', '(Lprs;)V', 0x1, (3, 2, 2, a.done())))
    a = A(); a.t21(0x22, 0, tP); a.raw(0x54 | 1 << 8 | 2 << 12, fFb); a.inv(0x70, pinit, [0, 1])
    a.inv(0x71, g.M('Ljava/util/Collections;', 'singletonList', '(' + OBJ + ')' + LST), [0]); a.mro(0); a.raw(0x11)
    virt.append(('g', '()' + LST, 0x1, (3, 1, 2, a.done())))
    g.cls(FCL, OBJ, 0x1, [('<init>', '(' + PNGc + BB + ')V', 0x10001, c_fi)], virt, ['Lprw;'], [('i', PNGc), ('b', BB), ('k', 'I')])
    # X96_111 X96Q: Lprv plane, RAW10 packed rows (10240 bytes)
    fQb = g.Fd(QCL, 'b', BB)
    a = A(); a.inv(0x70, oinit, [0]); a.raw(0x5b | 1 << 8 | 0 << 12, fQb); a.raw(0x000e); c_qi = (2, 2, 1, a.done())
    a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fQb); a.raw(0x11); c_qb = (2, 1, 0, a.done())
    a = A(); a.c16(0, 10240); a.raw(0x0f); c_qr = (2, 1, 0, a.done())
    a = A(); a.c4(0, 0); a.raw(0x0f); c_qp = (2, 1, 0, a.done())
    g.cls(QCL, OBJ, 0x1, [('<init>', '(' + BB + ')V', 0x10001, c_qi)],
          [('getBuffer', '()' + BB, 0x1, c_qb), ('getRowStride', '()I', 0x1, c_qr), ('getPixelStride', '()I', 0x1, c_qp)],
          [PRV], [('b', BB)])
    # X96_111 X96R: as X96F but RAW10 (packed in place by N.k) - X96F: Lprw frame = GCam's 50 MP Lpng with its pixels replaced by the merged buffer (no HardwareBuffer, so GCam
    #   reads the RawWriteView of our plane)
    PNGc = 'Lpng;'; fFi = g.Fd(RCL, 'i', PNGc); fFb = g.Fd(RCL, 'b', BB)
    a = A(); a.inv(0x70, oinit, [0]); a.raw(0x5b | 1 << 8 | 0 << 12, fFi); a.raw(0x5b | 2 << 8 | 0 << 12, fFb); a.raw(0x000e)
    c_fi = (3, 3, 1, a.done())
    virt = []
    a = A(); a.c16(0, 37); a.raw(0x0f); virt.append(('a', '()I', 0x1, (2, 1, 0, a.done())))   # X96_111: ImageFormat.RAW10
    for nm, ret in (('b', 'I'), ('c', 'I'), ('i', 'Z')):
        a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fFi); a.inv(0x6e, g.M(PNGc, nm, '()' + ret), [0]); a.mr(0); a.raw(0x0f)
        virt.append((nm, '()' + ret, 0x1, (2, 1, 1, a.done())))
    fFk = g.Fd(RCL, 'k', 'I')
    a = A(); a.raw(0x54 | 0 << 8 | 3 << 12, fFi); a.inv(0x6e, g.M(PNGc, 'd', '()J'), [0]); a.mrw(0)
    a.raw(0x52 | 2 << 8 | 3 << 12, fFk); a.raw(0x81 | 2 << 8 | 2 << 12); a.raw(0xbb | 0 << 8 | 2 << 12); a.raw(0x10)
    virt.append(('d', '()J', 0x1, (4, 1, 1, a.done())))
    for nm, ret in (('e', 'Landroid/graphics/Rect;'), ('j', 'Lpic;'), ('toString', STR)):
        a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fFi); a.inv(0x6e, g.M(PNGc, nm, '()' + ret), [0]); a.mro(0); a.raw(0x11)
        virt.append((nm, '()' + ret, 0x1, (2, 1, 1, a.done())))
    a = A(); a.c4(0, 0); a.raw(0x11); virt.append(('f', '()Landroid/hardware/HardwareBuffer;', 0x1, (2, 1, 0, a.done())))
    a = A(); a.raw(0x52 | 0 << 8 | 1 << 12, fFk); a.b21(0x39, 0, 'cr')
    a.raw(0x54 | 0 << 8 | 1 << 12, fFi); a.inv(0x6e, g.M(PNGc, 'close', '()V'), [0]); a.raw(0x54 | 0 << 8 | 1 << 12, fFb); a.inv(0x71, n_r, [0]); a.L('cr'); a.raw(0x000e)
    virt.append(('close', '()V', 0x1, (2, 1, 1, a.done())))
    a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fFi); a.inv(0x6e, g.M(PNGc, 'h', '(Lprs;)V'), [0, 2]); a.raw(0x000e)
    virt.append(('h', '(Lprs;)V', 0x1, (3, 2, 2, a.done())))
    a = A(); a.t21(0x22, 0, tQ); a.raw(0x54 | 1 << 8 | 2 << 12, fFb); a.inv(0x70, qinit, [0, 1])
    a.inv(0x71, g.M('Ljava/util/Collections;', 'singletonList', '(' + OBJ + ')' + LST), [0]); a.mro(0); a.raw(0x11)
    virt.append(('g', '()' + LST, 0x1, (3, 1, 2, a.done())))
    g.cls(RCL, OBJ, 0x1, [('<init>', '(' + PNGc + BB + ')V', 0x10001, c_fi)], virt, ['Lprw;'], [('i', PNGc), ('b', BB), ('k', 'I')])
    # X96_126 X96K: Lprw view over a front frame, reported as 4080x3064 (c() = width, b() = height, as in Lpng)
    CCL = 'LX96K;'; fCi = g.Fd(CCL, 'i', PRW); RECT = 'Landroid/graphics/Rect;'
    a = A(); a.inv(0x70, oinit, [0]); a.raw(0x5b | 1 << 8 | 0 << 12, fCi); a.raw(0x000e); c_ci2 = (2, 2, 1, a.done())
    virt = []
    for nm, ret in (('a', 'I'), ('i', 'Z')):
        a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fCi); a.inv(0x72, g.M(PRW, nm, '()' + ret), [0]); a.mr(0); a.raw(0x0f)
        virt.append((nm, '()' + ret, 0x1, (2, 1, 1, a.done())))
    for nm, v in (('b', 3064), ('c', 4080)):
        a = A(); a.c16(0, v); a.raw(0x0f); virt.append((nm, '()I', 0x1, (2, 1, 0, a.done())))
    a = A(); a.raw(0x54 | 0 << 8 | 2 << 12, fCi); a.inv(0x72, g.M(PRW, 'd', '()J'), [0]); a.mrw(0); a.raw(0x10)
    virt.append(('d', '()J', 0x1, (3, 1, 1, a.done())))
    a = A(); a.t21(0x22, 0, g.T(RECT)); a.c4(1, 0); a.c4(2, 0); a.c16(3, 4080); a.c16(4, 3064)
    a.inv(0x70, g.M(RECT, '<init>', '(IIII)V'), [0, 1, 2, 3, 4]); a.raw(0x11)
    virt.append(('e', '()' + RECT, 0x1, (6, 1, 5, a.done())))
    a = A(); a.c4(0, 0); a.raw(0x11); virt.append(('f', '()Landroid/hardware/HardwareBuffer;', 0x1, (2, 1, 0, a.done())))
    for nm, ret in (('j', 'Lpic;'),):
        a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fCi); a.inv(0x72, g.M(PRW, nm, '()' + ret), [0]); a.mro(0); a.raw(0x11)
        virt.append((nm, '()' + ret, 0x1, (2, 1, 1, a.done())))
    # X96_127: start of GCam's 4080x3064 window inside the 4096x3072 front frame (DX columns, DY rows)
    DX, DY = [int(x) for x in __import__('os').environ.get('X96SHIFT', '1,0').split(',')]
    assert 0 <= DX <= 16 and 0 <= DY <= 8
    LCL = 'LX96L;'; PRVi = 'Lprv;'
    a = A(); a.raw(0x54 | 0 << 8 | 4 << 12, fCi); a.inv(0x72, g.M(PRW, 'g', '()' + LST), [0]); a.mro(0)
    a.c4(1, 0); a.inv(0x72, g.M(LST, 'get', '(I)' + OBJ), [0, 1]); a.mro(0); a.t21(0x1f, 0, g.T(PRVi))
    a.inv(0x72, g.M(PRVi, 'getRowStride', '()I'), [0]); a.mr(1)
    a.c16(2, DY); a.raw(0x92 | 1 << 8, 1 | 2 << 8)            # mul-int v1 = rowStride * DY
    a.c16(2, DX * 2); a.raw(0x90 | 1 << 8, 1 | 2 << 8)        # add-int v1 += DX * 2 bytes
    a.t21(0x22, 3, g.T(LCL)); a.inv(0x70, g.M(LCL, '<init>', '(' + PRVi + 'I)V'), [3, 0, 1])
    a.inv(0x71, g.M('Ljava/util/Collections;', 'singletonList', '(' + OBJ + ')' + LST), [3]); a.mro(0); a.raw(0x11)
    virt.append(('g', '()' + LST, 0x1, (5, 1, 3, a.done())))
    a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fCi); a.inv(0x6e, g.M(OBJ, 'toString', '()' + STR), [0]); a.mro(0); a.raw(0x11)
    virt.append(('toString', '()' + STR, 0x1, (2, 1, 1, a.done())))
    a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fCi); a.inv(0x72, g.M(PRW, 'h', '(Lprs;)V'), [0, 2]); a.raw(0x000e)
    virt.append(('h', '(Lprs;)V', 0x1, (3, 2, 2, a.done())))
    a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fCi); a.inv(0x72, g.M(PRW, 'close', '()V'), [0]); a.raw(0x000e)
    virt.append(('close', '()V', 0x1, (2, 1, 1, a.done())))
    g.cls(CCL, OBJ, 0x1, [('<init>', '(' + PRW + ')V', 0x10001, c_ci2)], virt, ['Lprw;'], [('i', PRW)])
    # X96_127 X96L: Lprv plane = the front frame's plane starting DX px / DY rows in (duplicate + position + slice)
    fLp = g.Fd(LCL, 'p', PRVi); fLo = g.Fd(LCL, 'o', 'I'); BBc = 'Ljava/nio/ByteBuffer;'
    a = A(); a.inv(0x70, oinit, [0]); a.raw(0x5b | 1 << 8 | 0 << 12, fLp); a.raw(0x59 | 2 << 8 | 0 << 12, fLo); a.raw(0x000e)
    c_li = (3, 3, 1, a.done())
    a = A(); a.raw(0x54 | 0 << 8 | 2 << 12, fLp); a.inv(0x72, g.M(PRVi, 'getBuffer', '()' + BBc), [0]); a.mro(0)
    a.inv(0x6e, g.M(BBc, 'duplicate', '()' + BBc), [0]); a.mro(0)
    a.raw(0x52 | 1 << 8 | 2 << 12, fLo); a.inv(0x6e, g.M('Ljava/nio/Buffer;', 'position', '(I)Ljava/nio/Buffer;'), [0, 1])
    a.inv(0x6e, g.M(BBc, 'slice', '()' + BBc), [0]); a.mro(0)
    a.inv(0x71, g.M('Ljava/nio/ByteOrder;', 'nativeOrder', '()Ljava/nio/ByteOrder;'), []); a.mro(1)
    a.inv(0x6e, g.M(BBc, 'order', '(Ljava/nio/ByteOrder;)' + BBc), [0, 1]); a.mro(0); a.raw(0x11)
    c_lb = (3, 1, 2, a.done())
    lv = [('getBuffer', '()' + BBc, 0x1, c_lb)]
    for nm in ('getRowStride', 'getPixelStride'):
        a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fLp); a.inv(0x72, g.M(PRVi, nm, '()I'), [0]); a.mr(0); a.raw(0x0f)
        lv.append((nm, '()I', 0x1, (2, 1, 1, a.done())))
    g.cls(LCL, OBJ, 0x1, [('<init>', '(' + PRVi + 'I)V', 0x10001, c_li)], lv, [PRVi], [('p', PRVi), ('o', 'I')])
    return g.build()

if __name__ == '__main__':
    b = build(); open(sys.argv[1], 'wb').write(b); print(len(b))
