#!/usr/bin/env python3
"""X300 Ultra front camera (ID 1, Samsung JN5) 50 MP probe 2. Built from the X200U probe v11 generator.
Does camera 1 deliver RAW16 8192x6144 with Xenius' X300U 50 MP recipe (key40=1 + vivo session keys + forceSensorMode)?
UW control first, then forceSensorMode none / 0..5, a key40-only run and the 12 MP baseline. Native pixel check says quad vs
remosaiced. Build: python3 mkfront1.py -> /tmp/X96_FRONTPROBE1_UNSIGNED.apk (owner signs)."""
import os as _os
_TELE_FIRST = _os.environ.get('ORDER') == 'tele'
_SUF = ''

import os, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../dex'))
from xasm import DexGen, A

# AndroidManifest writer from probe v1 (mkprobe.py), without running its build
_src = open(os.path.join(HERE, '../x200u_probe/mkprobe.py')).read()
_ns = {'struct': __import__('struct')}
exec(_src[_src.index('# ---------- binary AndroidManifest'):_src.index('VARIANTS=')], _ns)
axml = _ns['axml']

g = DexGen(); M = g.M; S = g.S; T = g.T; F = g.Fd
P = 'Lx/P;'; W = 'Lx/W;'; D = 'Lx/D;'; SS = 'Lx/S;'
ACT = 'Landroid/app/Activity;'; SB = 'Ljava/lang/StringBuilder;'; STR = 'Ljava/lang/String;'; OBJ = 'Ljava/lang/Object;'
CLS = 'Ljava/lang/Class;'; INT = 'Ljava/lang/Integer;'; THR = 'Ljava/lang/Thread;'; RUN = 'Ljava/lang/Runnable;'
CTX = 'Landroid/content/Context;'; TV = 'Landroid/widget/TextView;'; SV = 'Landroid/widget/ScrollView;'; VIEW = 'Landroid/view/View;'
CM = 'Landroid/hardware/camera2/CameraManager;'; CD = 'Landroid/hardware/camera2/CameraDevice;'
CCS = 'Landroid/hardware/camera2/CameraCaptureSession;'; CRQ = 'Landroid/hardware/camera2/CaptureRequest;'
CRB = 'Landroid/hardware/camera2/CaptureRequest$Builder;'; CRK = 'Landroid/hardware/camera2/CaptureRequest$Key;'
CBK = 'Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;'; HND = 'Landroid/os/Handler;'
DSC = 'Landroid/hardware/camera2/CameraDevice$StateCallback;'; SSC = 'Landroid/hardware/camera2/CameraCaptureSession$StateCallback;'
OC = 'Landroid/hardware/camera2/params/OutputConfiguration;'; SC = 'Landroid/hardware/camera2/params/SessionConfiguration;'
IR = 'Landroid/media/ImageReader;'; IMG = 'Landroid/media/Image;'; PL = 'Landroid/media/Image$Plane;'; SURF = 'Landroid/view/Surface;'
EXE = 'Ljava/util/concurrent/Executor;'; LBQ = 'Ljava/util/concurrent/LinkedBlockingQueue;'; TU = 'Ljava/util/concurrent/TimeUnit;'
AL = 'Ljava/util/ArrayList;'; LIST = 'Ljava/util/List;'; BB = 'Ljava/nio/ByteBuffer;'; BO = 'Ljava/nio/ByteOrder;'; BUF = 'Ljava/nio/Buffer;'
METH = 'Ljava/lang/reflect/Method;'; AC = 'Ljava/lang/AutoCloseable;'; CLK = 'Landroid/os/SystemClock;'
CV = 'Landroid/content/ContentValues;'; CR = 'Landroid/content/ContentResolver;'; URI = 'Landroid/net/Uri;'; OS = 'Ljava/io/OutputStream;'

# W fields
def fw(n, t): return F(W, n, t)
W_FIELDS = [('act', P), ('sb', SB), ('uri', URI), ('mode', 'I'), ('text', STR), ('cam', 'I'), ('w', 'I'), ('h', 'I'),
            ('sm', 'I'), ('fl', 'I'), ('idx', 'I'), ('dev', CD), ('ses', CCS), ('rr', IR), ('yr', IR), ('pr', IR),
            ('key', CRK), ('p40', 'I'), ('p33', 'I'), ('ex', EXE), ('tm', 'J'), ('dq', LBQ), ('nat', 'I'), ('rq', LBQ), ('tl', 'J'), ('us', 'I'), ('req', CRQ), ('rep', 'I'), ('p1', 'I'), ('phy', 'I'), ('r4', IR),
            ('n0', 'I'), ('n1', 'I'), ('n2', 'I'), ('n3', 'I'), ('f0', 'I'), ('f1', 'I'), ('f2', 'I'), ('f3', 'I')]
fW = {n: fw(n, t) for n, t in W_FIELDS}
fTV = F(P, 'tv', TV)
def ig(a, op, dst, obj, n): a.raw(op | dst << 8 | obj << 12, fW[n])     # iget 0x52, iget-wide 0x53, iget-object 0x54
def ip(a, op, src, obj, n): a.raw(op | src << 8 | obj << 12, fW[n])     # iput 0x59, iput-wide 0x5a, iput-object 0x5b

LOG = M(W, 'log', '(' + STR + ')V'); LOGI = M(W, 'logI', '(I)V'); LOGO = M(W, 'logO', '(' + OBJ + ')V'); LOGJ = M(W, 'logJ', '(J)V')
GETK = M(W, 'getKey', '(I)I'); SETK = M(W, 'setKey', '(II)V'); SLEEP = M(THR, 'sleep', '(J)V'); UPT = M(CLK, 'uptimeMillis', '()J')
PUMP = M(W, 'pump', '(I)I'); SAVE = M(W, 'save', '()V'); SAVEB = M(W, 'saveBin', '(' + STR + '[B)V'); ANA = M(W, 'analyze', '(' + IMG + ')V')
MEAN = M(W, 'mean', '(' + BB + 'III)I'); CLOSE = M(W, 'close', '(' + OBJ + ')V'); TEST = M(W, 'test', '()V')
def logc(a, s, t, this): a.cs(t, S(s)); a.inv(0x6e, LOG, [this, t])
def logi(a, r, this): a.inv(0x6e, LOGI, [this, r])
def sleep(a, ms, t):                                  # uses t, t+1
    a.raw(0x16 | t << 8, ms); a.inv(0x71, SLEEP, [t, t + 1])

# ---------------- P (activity) ----------------
a = A(); a.inv(0x70, M(ACT, '<init>', '()V'), [0]); a.raw(0x0e); c_pinit = (1, 1, 1, a.done())
a = A()   # onCreate: v4 this, v5 bundle
a.inv(0x6f, M(ACT, 'onCreate', '(Landroid/os/Bundle;)V'), [4, 5])
a.t21(0x22, 0, T(TV)); a.inv(0x70, M(TV, '<init>', '(' + CTX + ')V'), [0, 4])
a.c4(1, 1); a.inv(0x6e, M(TV, 'setTextIsSelectable', '(Z)V'), [0, 1])
a.cs(1, S('X300U front 50 MP probe is running. About 1-2 minutes; keep the phone still, screen on, front camera facing something lit and detailed.\n'
          'Results: Download/x96logical2.txt'))
a.inv(0x6e, M(TV, 'setText', '(Ljava/lang/CharSequence;)V'), [0, 1])
a.raw(0x5b | 0 << 8 | 4 << 12, fTV)
a.t21(0x22, 1, T(SV)); a.inv(0x70, M(SV, '<init>', '(' + CTX + ')V'), [1, 4])
a.inv(0x6e, M(SV, 'addView', '(' + VIEW + ')V'), [1, 0]); a.inv(0x6e, M(ACT, 'setContentView', '(' + VIEW + ')V'), [4, 1])
a.cs(0, S('android.permission.CAMERA')); a.inv(0x6e, M(ACT, 'checkSelfPermission', '(' + STR + ')I'), [4, 0]); a.mr(1)
a.b21(0x38, 1, 'go')
a.c4(1, 1); a.raw(0x23 | 2 << 8 | 1 << 12, T('[' + STR)); a.c4(3, 0); a.raw(0x4d | 0 << 8, 2 | 3 << 8)
a.inv(0x6e, M(ACT, 'requestPermissions', '([' + STR + 'I)V'), [4, 2, 1]); a.raw(0x0e)
a.L('go'); a.inv(0x6e, M(P, 'go', '()V'), [4]); a.raw(0x0e)
c_create = (6, 2, 3, a.done())
a = A(); a.inv(0x6e, M(P, 'go', '()V'), [0]); a.raw(0x0e); c_perm = (4, 4, 1, a.done())
a = A()   # go(): v3 this -> new Thread(new W(this, 0, null)).start()
a.t21(0x22, 0, T(W)); a.c4(1, 0); a.c4(2, 0); a.inv(0x70, M(W, '<init>', '(' + P + 'I' + STR + ')V'), [0, 3, 1, 2])
a.t21(0x22, 1, T(THR)); a.inv(0x70, M(THR, '<init>', '(' + RUN + ')V'), [1, 0]); a.inv(0x6e, M(THR, 'start', '()V'), [1])
a.raw(0x0e); c_go = (4, 1, 4, a.done())

# ---------------- D (CameraDevice.StateCallback) / S (CameraCaptureSession.StateCallback) ----------------
OFFER = M(LBQ, 'offer', '(' + OBJ + ')Z')
def cb_class(name, sup):
    fq = F(name, 'q', LBQ)
    a = A(); a.inv(0x70, M(sup, '<init>', '()V'), [0]); a.raw(0x5b | 1 << 8 | 0 << 12, fq); a.raw(0x0e); init = (2, 2, 1, a.done())
    def put_arg(regs, ins):            # q.offer(arg1): this = regs-ins, arg = this+1
        th = regs - ins; a = A(); a.raw(0x54 | 0 << 8 | th << 12, fq); a.inv(0x6e, OFFER, [0, th + 1]); a.raw(0x0e); return (regs, ins, 2, a.done())
    def put_str(regs, ins, s):
        th = regs - ins; a = A(); a.raw(0x54 | 0 << 8 | th << 12, fq); a.cs(1, S(s)); a.inv(0x6e, OFFER, [0, 1]); a.raw(0x0e); return (regs, ins, 2, a.done())
    return fq, init, put_arg, put_str
fqD, c_dinit, put_arg, put_str = cb_class(D, DSC)
c_opened = put_arg(4, 2); c_disc = put_str(4, 2, 'disconnected'); c_closed = put_str(4, 2, 'closed')
a = A()   # onError(CD, I): v5 this, v6 dev, v7 err -> q.offer("error " + err)
a.raw(0x54 | 0 << 8 | 5 << 12, fqD); a.t21(0x22, 1, T(SB)); a.inv(0x70, M(SB, '<init>', '()V'), [1])
a.cs(2, S('error ')); a.inv(0x6e, M(SB, 'append', '(' + STR + ')' + SB), [1, 2]); a.inv(0x6e, M(SB, 'append', '(I)' + SB), [1, 7])
a.inv(0x6e, M(SB, 'toString', '()' + STR), [1]); a.mro(2); a.inv(0x6e, OFFER, [0, 2]); a.raw(0x0e); c_err = (8, 3, 2, a.done())
g.cls(D, DSC, 0x1, [('<init>', '(' + LBQ + ')V', 0x10001, c_dinit)],
      [('onOpened', '(' + CD + ')V', 0x1, c_opened), ('onDisconnected', '(' + CD + ')V', 0x1, c_disc), ('onError', '(' + CD + 'I)V', 0x1, c_err), ('onClosed', '(' + CD + ')V', 0x1, c_closed)],
      ifields=[('q', LBQ)])
fqS, c_sinit, put_arg, put_str = cb_class(SS, SSC)
g.cls(SS, SSC, 0x1, [('<init>', '(' + LBQ + ')V', 0x10001, c_sinit)],
      [('onConfigured', '(' + CCS + ')V', 0x1, put_arg(4, 2)), ('onConfigureFailed', '(' + CCS + ')V', 0x1, put_str(4, 2, 'configure FAILED (onConfigureFailed)'))],
      ifields=[('q', LBQ)])


# R: CaptureCallback -> q.offer(TotalCaptureResult) / "capture failed reason=<n>"
RC = 'Lx/R;'; CCB = CBK; TCR = 'Landroid/hardware/camera2/TotalCaptureResult;'; CFL = 'Landroid/hardware/camera2/CaptureFailure;'
fqR = F(RC, 'q', LBQ)
a = A(); a.inv(0x70, M(CCB, '<init>', '()V'), [0]); a.raw(0x5b | 1 << 8 | 0 << 12, fqR); a.raw(0x0e); c_rinit = (2, 2, 1, a.done())
a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fqR); a.inv(0x6e, OFFER, [0, 4]); a.raw(0x0e); c_rdone = (5, 4, 2, a.done())   # v1 this, v2 ses, v3 req, v4 result
a = A(); a.raw(0x54 | 0 << 8 | 3 << 12, fqR); a.inv(0x6e, M(CFL, 'getReason', '()I'), [6]); a.mr(1)
a.t21(0x22, 2, T(SB)); a.inv(0x70, M(SB, '<init>', '()V'), [2]); a.cs(4, S('capture failed reason='))
a.inv(0x6e, M(SB, 'append', '(' + STR + ')' + SB), [2, 4]); a.inv(0x6e, M(SB, 'append', '(I)' + SB), [2, 1])
a.inv(0x6e, M(SB, 'toString', '()' + STR), [2]); a.mro(2); a.inv(0x6e, OFFER, [0, 2]); a.raw(0x0e); c_rfail = (7, 4, 2, a.done())   # v3 this, v4 ses, v5 req, v6 failure
g.cls(RC, CCB, 0x1, [('<init>', '(' + LBQ + ')V', 0x10001, c_rinit)],
      [('onCaptureCompleted', '(' + CCS + CRQ + TCR + ')V', 0x1, c_rdone), ('onCaptureFailed', '(' + CCS + CRQ + CFL + ')V', 0x1, c_rfail)],
      ifields=[('q', LBQ)])
# ---------------- W ----------------
# <init>(P act, I mode, String text): v1 this, v2 act, v3 mode, v4 text
a = A(); a.inv(0x70, M(OBJ, '<init>', '()V'), [1]); ip(a, 0x5b, 2, 1, 'act'); ip(a, 0x59, 3, 1, 'mode'); ip(a, 0x5b, 4, 1, 'text')
a.t21(0x22, 0, T(SB)); a.inv(0x70, M(SB, '<init>', '()V'), [0]); ip(a, 0x5b, 0, 1, 'sb'); a.raw(0x0e)
c_winit = (5, 4, 1, a.done())
# log(String): v2 this, v3 s
a = A(); ig(a, 0x54, 0, 2, 'sb'); a.inv(0x6e, M(SB, 'append', '(' + STR + ')' + SB), [0, 3])
a.cs(1, S('X96FRONT3')); a.inv(0x71, M('Landroid/util/Log;', 'i', '(' + STR + STR + ')I'), [1, 3]); a.raw(0x0e); c_log = (4, 2, 2, a.done())
a = A(); ig(a, 0x54, 0, 1, 'sb'); a.inv(0x6e, M(SB, 'append', '(I)' + SB), [0, 2]); a.raw(0x0e); c_logi = (3, 2, 2, a.done())
a = A(); ig(a, 0x54, 0, 1, 'sb'); a.inv(0x6e, M(SB, 'append', '(J)' + SB), [0, 2, 3]); a.raw(0x0e); c_logj = (4, 3, 3, a.done())
a = A(); a.inv(0x71, M(STR, 'valueOf', '(' + OBJ + ')' + STR), [2]); a.mro(0); a.inv(0x6e, LOG, [1, 0]); a.raw(0x0e); c_logo = (3, 2, 2, a.done())

# vivo keys by reflection. getKey(I)I: v9 this, v10 key -> value, or -999
VCM = 'android.hardware.vivocamera.VivoCameraManager'
FORNAME = M(CLS, 'forName', '(' + STR + ')' + CLS); GETM = M(CLS, 'getMethod', '(' + STR + '[' + CLS + ')' + METH)
INVK = M(METH, 'invoke', '(' + OBJ + '[' + OBJ + ')' + OBJ); IVO = M(INT, 'valueOf', '(I)' + INT); ITYPE = F(INT, 'TYPE', CLS)
def vcm_instance(a):    # v0 = class, v1 = instance (uses v2, v3)
    a.cs(0, S(VCM)); a.inv(0x71, FORNAME, [0]); a.mro(0)
    a.cs(1, S('getInstance')); a.c4(2, 0); a.raw(0x23 | 2 << 8 | 2 << 12, T('[' + CLS)); a.inv(0x6e, GETM, [0, 1, 2]); a.mro(1)
    a.c4(2, 0); a.c4(3, 0); a.raw(0x23 | 3 << 8 | 3 << 12, T('[' + OBJ)); a.inv(0x6e, INVK, [1, 2, 3]); a.mro(1)
a = A(); a.L('t0'); vcm_instance(a)
a.cs(2, S('getInfo')); a.c4(3, 1); a.raw(0x23 | 3 << 8 | 3 << 12, T('[' + CLS)); a.raw(0x62 | 4 << 8, ITYPE); a.c4(5, 0); a.raw(0x4d | 4 << 8, 3 | 5 << 8)
a.inv(0x6e, GETM, [0, 2, 3]); a.mro(2)
a.c4(3, 1); a.raw(0x23 | 3 << 8 | 3 << 12, T('[' + OBJ)); a.inv(0x71, IVO, [10]); a.mro(4); a.c4(5, 0); a.raw(0x4d | 4 << 8, 3 | 5 << 8)
a.inv(0x6e, INVK, [2, 1, 3]); a.mro(2); a.t21(0x1f, 2, T(INT)); a.inv(0x6e, M(INT, 'intValue', '()I'), [2]); a.mr(2); a.L('t1'); a.raw(0x0f | 2 << 8)
a.L('h'); a.raw(0x0d | 0 << 8); a.c16(0, -999); a.raw(0x0f | 0 << 8)
w_ = a.done(); c_getk = (11, 2, 3, w_, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])
# setKey(II)V: v9 this, v10 key, v11 value
a = A(); a.L('t0'); vcm_instance(a)
a.cs(2, S('setValue')); a.c4(3, 2); a.raw(0x23 | 3 << 8 | 3 << 12, T('[' + CLS)); a.raw(0x62 | 4 << 8, ITYPE)
a.c4(5, 0); a.raw(0x4d | 4 << 8, 3 | 5 << 8); a.c4(5, 1); a.raw(0x4d | 4 << 8, 3 | 5 << 8)
a.inv(0x6e, GETM, [0, 2, 3]); a.mro(2)
a.c4(3, 2); a.raw(0x23 | 3 << 8 | 3 << 12, T('[' + OBJ))
a.inv(0x71, IVO, [10]); a.mro(4); a.c4(5, 0); a.raw(0x4d | 4 << 8, 3 | 5 << 8)
a.inv(0x71, IVO, [11]); a.mro(4); a.c4(5, 1); a.raw(0x4d | 4 << 8, 3 | 5 << 8)
a.inv(0x6e, INVK, [2, 1, 3]); a.L('t1'); a.raw(0x0e)
a.L('h'); a.raw(0x0d | 0 << 8); logc(a, ' [setKey failed: ', 1, 9); a.inv(0x6e, LOGO, [9, 0]); logc(a, ']', 1, 9); a.raw(0x0e)
w_ = a.done(); c_setk = (12, 3, 3, w_, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

# dumpKeys(String)V: v4 this, v5 label; logs every vivo key 0..127 whose value is not -999 / -1
a = A(); a.inv(0x6e, LOG, [4, 5]); a.c4(0, 0)
a.L('lp'); a.c16(1, 128); a.b22(0x35, 0, 1, 'dn'); a.inv(0x6e, GETK, [4, 0]); a.mr(2)
a.c16(3, -999); a.b22(0x32, 2, 3, 'sk'); a.c4(3, -1); a.b22(0x32, 2, 3, 'sk')
logc(a, ' k', 3, 4); logi(a, 0, 4); logc(a, '=', 3, 4); logi(a, 2, 4)
a.L('sk'); a.raw(0xd8 | 0 << 8, 0 | 1 << 8); a.go('lp')
a.L('dn'); a.raw(0x0e); c_dumpk = (6, 2, 2, a.done())

# close(Object): AutoCloseable.close(), errors ignored. v1 this, v2 o
a = A(); a.b21(0x38, 2, 'r'); a.L('t0'); a.t21(0x1f, 2, T(AC)); a.inv(0x72, M(AC, 'close', '()V'), [2]); a.L('t1'); a.L('r'); a.raw(0x0e)
a.L('h'); a.raw(0x0d | 0 << 8); a.raw(0x0e)
w_ = a.done(); c_close = (3, 2, 1, w_, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

# pump(I ms)I: drain viewfinder / YUV readers for ms; returns viewfinder images seen. v9 this, v10 ms
a = A(); a.c4(8, 0); a.L('t0')
a.inv(0x71, UPT, []); a.mrw(0); a.raw(0x81 | 2 << 8 | 10 << 12); a.raw(0xbb | 0 << 8 | 2 << 12)     # v0:v1 = end
a.L('lp')
ig(a, 0x54, 4, 9, 'pr'); a.b21(0x38, 4, 'ny'); a.inv(0x6e, M(IR, 'acquireLatestImage', '()' + IMG), [4]); a.mro(5); a.b21(0x38, 5, 'ny')
a.raw(0xd8 | 8 << 8, 8 | 1 << 8); a.inv(0x6e, M(IMG, 'close', '()V'), [5])
a.L('ny'); ig(a, 0x54, 4, 9, 'yr'); a.b21(0x38, 4, 'nz'); a.inv(0x6e, M(IR, 'acquireLatestImage', '()' + IMG), [4]); a.mro(5); a.b21(0x38, 5, 'nz')
a.inv(0x6e, M(IMG, 'close', '()V'), [5])
a.L('nz'); sleep(a, 20, 2)
a.inv(0x71, UPT, []); a.mrw(2); a.raw(0x31 | 4 << 8, 2 | 0 << 8); a.b21(0x3a, 4, 'lp')            # now < end -> loop
a.L('t1'); a.raw(0x0f | 8 << 8)
a.L('h'); a.raw(0x0d | 0 << 8); a.raw(0x0f | 8 << 8)
w_ = a.done(); c_pump = (11, 2, 2, w_, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

# writeTo(Uri, byte[]) helper inside save / saveBin. save(): v10 this
GETCR = M(ACT, 'getContentResolver', '()' + CR); PUT = M(CV, 'put', '(' + STR + STR + ')V')
DL_URI = F('Landroid/provider/MediaStore$Downloads;', 'EXTERNAL_CONTENT_URI', URI)
def insert(a, this, name_reg, mime, out_reg):   # out_reg = uri; uses v0..v3 (name_reg must not be v0..v3)
    a.t21(0x22, 0, T(CV)); a.inv(0x70, M(CV, '<init>', '()V'), [0])
    a.cs(1, S('_display_name')); a.inv(0x6e, PUT, [0, 1, name_reg])
    a.cs(1, S('mime_type')); a.cs(2, S(mime)); a.inv(0x6e, PUT, [0, 1, 2])
    a.cs(1, S('relative_path')); a.cs(2, S('Download/')); a.inv(0x6e, PUT, [0, 1, 2])
    ig(a, 0x54, 3, this, 'act'); a.inv(0x6e, GETCR, [3]); a.mro(3); a.raw(0x62 | 1 << 8, DL_URI)
    a.inv(0x6e, M(CR, 'insert', '(' + URI + CV + ')' + URI), [3, 1, 0]); a.mro(out_reg)
def write(a, this, uri_reg, bytes_reg):          # uses v0..v3
    ig(a, 0x54, 3, this, 'act'); a.inv(0x6e, GETCR, [3]); a.mro(3); a.cs(1, S('wt'))
    a.inv(0x6e, M(CR, 'openOutputStream', '(' + URI + STR + ')' + OS), [3, uri_reg, 1]); a.mro(2)
    a.inv(0x6e, M(OS, 'write', '([B)V'), [2, bytes_reg]); a.inv(0x6e, M(OS, 'close', '()V'), [2])
a = A(); a.L('t0')
ig(a, 0x54, 5, 10, 'uri'); a.b21(0x39, 5, 'have'); a.cs(4, S('x96logical2.txt')); insert(a, 10, 4, 'text/plain', 5); ip(a, 0x5b, 5, 10, 'uri')
a.L('have'); ig(a, 0x54, 6, 10, 'sb'); a.inv(0x6e, M(SB, 'toString', '()' + STR), [6]); a.mro(6); a.inv(0x6e, M(STR, 'getBytes', '()[B'), [6]); a.mro(6)
write(a, 10, 5, 6); a.L('t1'); a.raw(0x0e)
a.L('h'); a.raw(0x0d | 0 << 8); a.raw(0x0e)
w_ = a.done(); c_save = (11, 1, 3, w_, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])
# saveBin(String name, byte[] data): v8 this, v9 name, v10 data
a = A(); a.L('t0'); insert(a, 8, 9, 'application/octet-stream', 5); write(a, 8, 5, 10); a.L('t1'); a.raw(0x0e)
a.L('h'); a.raw(0x0d | 0 << 8); logc(a, ' [save failed: ', 1, 8); a.inv(0x6e, LOGO, [8, 0]); logc(a, ']', 1, 8); a.raw(0x0e)
w_ = a.done(); c_saveb = (11, 3, 3, w_, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])


GETC = M(BB, 'getChar', '(I)C')          # unsigned 16-bit, honours the buffer's byte order
def addl8(a, d, s, v): a.raw(0xd8 | d << 8, s | (v & 0xff) << 8)
def addi(a, d, b, c): a.raw(0x90 | d << 8, b | c << 8)
def abs_(a, r, lab): a.b21(0x3b, r, lab); a.raw(0x7b | r << 8 | r << 12); a.L(lab)     # if-gez skip; neg-int

# el(): append ms since tm. v4 this
a = A(); a.inv(0x71, UPT, []); a.mrw(0); ig(a, 0x53, 2, 4, 'tm'); a.raw(0xbc | 0 << 8 | 2 << 12); a.inv(0x6e, LOGJ, [4, 0, 1]); a.raw(0x0e)
c_el = (5, 1, 3, a.done())
EL = M(W, 'el', '()V')
def mark(a, this, r=0):   # tm = now (uses v r, r+1)
    a.inv(0x71, UPT, []); a.mrw(r); ip(a, 0x5a, r, this, 'tm')

# mean(ByteBuffer bb, I rs, I x0, I y0)I over 64x64. v11 this, v12 bb, v13 rs, v14 x0, v15 y0
a = A(); a.c4(0, 0); a.c4(1, 0)
a.L('ly'); a.c16(5, 64); a.b22(0x35, 1, 5, 'end'); a.c4(2, 0)
a.L('lx'); a.b22(0x35, 2, 5, 'nx')
addi(a, 3, 15, 1); a.raw(0xb2 | 3 << 8 | 13 << 12)                     # v3 = (y0 + dy) * rs
addi(a, 4, 14, 2); a.raw(0xb0 | 4 << 8 | 4 << 12); a.raw(0xb0 | 3 << 8 | 4 << 12)   # v3 += 2 * (x0 + dx)
a.inv(0x6e, GETC, [12, 3]); a.mr(4); a.raw(0xb0 | 0 << 8 | 4 << 12)
addl8(a, 2, 2, 1); a.go('lx')
a.L('nx'); addl8(a, 1, 1, 1); a.go('ly')
a.L('end'); a.raw(0xd3 | 0 << 8 | 0 << 12, 4096); a.raw(0x0f | 0 << 8)
c_mean = (16, 5, 5, a.done())

# analyze(Image): v14 this, v15 img
a = A(); a.L('t0')
a.inv(0x6e, M(IMG, 'getPlanes', '()[' + PL), [15]); a.mro(0); a.c4(1, 0); a.raw(0x46 | 0 << 8, 0 | 1 << 8)
a.inv(0x6e, M(PL, 'getBuffer', '()' + BB), [0]); a.mro(1)
a.inv(0x6e, M(PL, 'getRowStride', '()I'), [0]); a.mr(2); a.inv(0x6e, M(PL, 'getPixelStride', '()I'), [0]); a.mr(3)
a.raw(0x62 | 4 << 8, F(BO, 'LITTLE_ENDIAN', BO)); a.inv(0x6e, M(BB, 'order', '(' + BO + ')' + BB), [1, 4])
logc(a, ' rowStride=', 0, 14); logi(a, 2, 14); logc(a, ' pixelStride=', 0, 14); logi(a, 3, 14)
a.inv(0x6e, M(BUF, 'capacity', '()I'), [1]); a.mr(3); logc(a, ' bytes=', 0, 14); logi(a, 3, 14)
a.inv(0x6e, M(IMG, 'getWidth', '()I'), [15]); a.mr(4); a.inv(0x6e, M(IMG, 'getHeight', '()I'), [15]); a.mr(5)
for d, s_ in ((6, 4), (7, 5)):                                          # x0 / y0 = (dim / 2 - 128) & ~7
    a.raw(0xe1 | d << 8, s_ | 1 << 8); a.raw(0xd0 | d << 8 | d << 12, (-128) & 0xffff); a.raw(0xdd | d << 8, d | 0xf8 << 8)
for r in (8, 9, 10, 11): a.c4(r, 0)
a.c4(12, 0)
a.L('ly'); a.c16(0, 256); a.b22(0x35, 12, 0, 'qdone'); a.c4(13, 0)
a.L('lx'); a.c16(0, 256); a.b22(0x35, 13, 0, 'nx')
addi(a, 3, 7, 12); a.raw(0xb2 | 3 << 8 | 2 << 12)                       # v3 = (y0 + dy) * rs
addi(a, 0, 6, 13); a.raw(0xb0 | 0 << 8 | 0 << 12); a.raw(0xb0 | 3 << 8 | 0 << 12)   # + 2 * (x0 + dx)
a.inv(0x6e, GETC, [1, 3]); a.mr(4)                                      # v4 = p(x, y)
addl8(a, 0, 3, 2); a.inv(0x6e, GETC, [1, 0]); a.mr(5); a.raw(0xb1 | 5 << 8 | 4 << 12); abs_(a, 5, 'a1')
a.raw(0xdd | 0 << 8, 13 | 1 << 8); a.b21(0x39, 0, 'hout'); a.raw(0xb0 | 8 << 8 | 5 << 12); a.go('hv')
a.L('hout'); a.raw(0xb0 | 9 << 8 | 5 << 12)
a.L('hv'); addi(a, 0, 3, 2); a.inv(0x6e, GETC, [1, 0]); a.mr(5); a.raw(0xb1 | 5 << 8 | 4 << 12); abs_(a, 5, 'a2')
a.raw(0xdd | 0 << 8, 12 | 1 << 8); a.b21(0x39, 0, 'vout'); a.raw(0xb0 | 10 << 8 | 5 << 12); a.go('nxt')
a.L('vout'); a.raw(0xb0 | 11 << 8 | 5 << 12)
a.L('nxt'); addl8(a, 13, 13, 1); a.go('lx')
a.L('nx'); addl8(a, 12, 12, 1); a.go('ly')
a.L('qdone')
logc(a, '\n   quad test (centre 256x256, sums of |neighbour difference|): H inside 2x2=', 0, 14); logi(a, 8, 14)
logc(a, ' across=', 0, 14); logi(a, 9, 14); logc(a, ' | V inside=', 0, 14); logi(a, 10, 14); logc(a, ' across=', 0, 14); logi(a, 11, 14)
a.raw(0xda | 0 << 8, 9 | 10 << 8); a.raw(0xda | 3 << 8, 8 | 13 << 8); a.b22(0x37, 0, 3, 'notq')   # mul-int/lit8
a.raw(0xda | 0 << 8, 11 | 10 << 8); a.raw(0xda | 3 << 8, 10 | 13 << 8); a.b22(0x37, 0, 3, 'notq')
logc(a, ' => 2x2 QUAD data (not remosaiced)', 0, 14); a.go('mns')
a.L('notq'); logc(a, ' => no 2x2 quad pattern (Bayer, remosaiced or binned)', 0, 14)
a.L('mns')
a.inv(0x6e, M(IMG, 'getWidth', '()I'), [15]); a.mr(4); a.inv(0x6e, M(IMG, 'getHeight', '()I'), [15]); a.mr(5)
a.raw(0xe1 | 8 << 8, 4 | 3 << 8); a.raw(0xe1 | 9 << 8, 5 | 3 << 8)       # w/8, h/8
a.raw(0x91 | 10 << 8, 4 | 8 << 8); addl8(a, 10, 10, -64); a.raw(0x91 | 11 << 8, 5 | 9 << 8); addl8(a, 11, 11, -64)
a.raw(0xe1 | 12 << 8, 4 | 1 << 8); addl8(a, 12, 12, -32); a.raw(0xe1 | 13 << 8, 5 | 1 << 8); addl8(a, 13, 13, -32)
logc(a, '\n   64x64 means TL=', 0, 14)
for lab, (xr, yr) in (('', (8, 9)), (' TR=', (10, 9)), (' BL=', (8, 11)), (' BR=', (10, 11)), (' C=', (12, 13))):
    if lab: logc(a, lab, 0, 14)
    a.inv(0x6e, M(W, 'mean', '(' + BB + 'III)I'), [14, 1, 2, xr, yr]); a.mr(0); logi(a, 0, 14)
# 512 x 512 centre crop -> Download
for d, s_ in ((6, 4), (7, 5)):
    a.raw(0xe1 | d << 8, s_ | 1 << 8); a.raw(0xd0 | d << 8 | d << 12, (-256) & 0xffff); a.raw(0xdd | d << 8, d | 0xf8 << 8)
a.c32(0, 512 * 1024); a.raw(0x23 | 3 << 8 | 0 << 12, T('[B')); a.c4(8, 0)
a.L('lc'); a.c16(0, 512); a.b22(0x35, 8, 0, 'cdone')
addi(a, 0, 7, 8); a.raw(0xb2 | 0 << 8 | 2 << 12); addi(a, 5, 6, 6); a.raw(0xb0 | 0 << 8 | 5 << 12)
a.inv(0x6e, M(BUF, 'position', '(I)' + BUF), [1, 0])
a.raw(0xd2 | 0 << 8 | 8 << 12, 1024); a.c16(5, 1024); a.inv(0x6e, M(BB, 'get', '([BII)' + BB), [1, 3, 0, 5])
addl8(a, 8, 8, 1); a.go('lc')
a.L('cdone')
a.t21(0x22, 4, T(SB)); a.inv(0x70, M(SB, '<init>', '()V'), [4])
def sbs(a, sbr, s, t): a.cs(t, S(s)); a.inv(0x6e, M(SB, 'append', '(' + STR + ')' + SB), [sbr, t])
def sbi_(a, sbr, r): a.inv(0x6e, M(SB, 'append', '(I)' + SB), [sbr, r])
sbs(a, 4, 'x96logical2_T', 0); ig(a, 0x52, 0, 14, 'idx'); sbi_(a, 4, 0); sbs(a, 4, '_cam', 0); ig(a, 0x52, 0, 14, 'cam'); sbi_(a, 4, 0)
sbs(a, 4, '_crop512x512_x', 0); sbi_(a, 4, 6); sbs(a, 4, '_y', 0); sbi_(a, 4, 7); sbs(a, 4, '.raw', 0)
a.inv(0x6e, M(SB, 'toString', '()' + STR), [4]); a.mro(4); a.inv(0x6e, SAVEB, [14, 4, 3])
logc(a, '\n   saved 512x512 centre crop (RAW16 little-endian): ', 0, 14); a.inv(0x6e, LOG, [14, 4])
a.L('t1'); a.raw(0x0e)
a.L('h'); a.raw(0x0d | 0 << 8); logc(a, ' [analyze error: ', 1, 14); a.inv(0x6e, LOGO, [14, 0]); logc(a, ']', 1, 14); a.raw(0x0e)
w_ = a.done(); c_ana = (16, 2, 5, w_, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

# test(): v15 this; parameters in fields idx, cam, w, h, sm, fl
GETSYS = M(ACT, 'getSystemService', '(' + STR + ')' + OBJ); NEWI = M(IR, 'newInstance', '(IIII)' + IR); NEWIU = M(IR, 'newInstance', '(IIIIJ)' + IR)
GSURF = M(IR, 'getSurface', '()' + SURF); CREQ = M(CD, 'createCaptureRequest', '(I)' + CRB); ADDT = M(CRB, 'addTarget', '(' + SURF + ')V')
SETK = M(CRB, 'set', '(' + CRK + OBJ + ')V'); BUILD = M(CRB, 'build', '()' + CRQ); POLL = M(LBQ, 'poll', '(J' + TU + ')' + OBJ)
MS = F(TU, 'MILLISECONDS', TU)
def flag(a, bit, skip, t=0):      # if (fl & bit) == 0 goto skip (uses v t)
    ig(a, 0x52, t, 15, 'fl'); a.raw(0xd5 | t << 8 | t << 12, bit); a.b21(0x38, t, skip)   # and-int/lit16 (v4: bits up to 128)
def setkey_on_builder(a, b):      # builder v b: set(forceSensorMode, new int[]{sm}); uses v2..v4
    ig(a, 0x54, 2, 15, 'key'); a.c4(3, 1); a.raw(0x23 | 3 << 8 | 3 << 12, T('[I')); ig(a, 0x52, 4, 15, 'sm'); a.c4(0, 0)
    a.raw(0x4b | 4 << 8, 3 | 0 << 8); a.inv(0x6e, SETK, [b, 2, 3])
AI, ULT, PRO, ECHO, SCEN, UISW, PM, UIM = ('vivo.control.ai_highresolution', 'vivo.control.ultra_highresolution', 'vivo.control.is_ProRaw_on',
    'vivo.control.echo.mode', 'vivo.control.scenery.subfunction', 'vivo.control.session.uiSwitch_state', 'vivo.control.is_pro_mode', 'com.vivo.current_ui_module')
VK_SES = ((AI, 1), (ULT, 0), (PRO, 2), (ECHO, 2), (UISW, 0))                    # Xenius 423 session parameters (no ui_module: 417 blocked shots)
VK_DEC = ((UIM, 74), (AI, 1), (PRO, 2), (PM, 1), (SCEN, 5))                     # 418c / RawR decision frame (preview template, YUV companion only)
VK_STILL = ((AI, 1), (ULT, 0), (PRO, 2), (ECHO, 2), (SCEN, 5), (UISW, 2), (PM, 1), (UIM, 74))   # Xenius 50 MP still keys (warm282 / fire150)
def setvk(a, b, skip, keys, bit=8):   # if (fl & bit) set keys on builder v b (uses v2..v4)
    flag(a, bit, skip, 2)
    for name, val in keys:
        a.t21(0x22, 2, T(CRK)); a.cs(3, S(name)); a.t21(0x1c, 4, T(INT)); a.inv(0x70, M(CRK, '<init>', '(' + STR + CLS + ')V'), [2, 3, 4])
        a.c16(3, val); a.inv(0x71, IVO, [3]); a.mro(3); a.inv(0x6e, SETK, [b, 2, 3])
    a.L(skip)
a = A(); a.L('t0')
logc(a, '\n\n== T', 0, 15); ig(a, 0x52, 0, 15, 'idx'); logi(a, 0, 15); logc(a, ' camera ', 0, 15); ig(a, 0x52, 0, 15, 'cam'); logi(a, 0, 15)
logc(a, ' physical-stream=', 0, 15); ig(a, 0x52, 0, 15, 'phy'); logi(a, 0, 15)
logc(a, ' RAW16 ', 0, 15); ig(a, 0x52, 0, 15, 'w'); logi(a, 0, 15); logc(a, 'x', 0, 15); ig(a, 0x52, 0, 15, 'h'); logi(a, 0, 15)
logc(a, ' forceSensorMode=', 0, 15); ig(a, 0x52, 0, 15, 'sm'); logi(a, 0, 15); logc(a, ' flags=', 0, 15); ig(a, 0x52, 0, 15, 'fl'); logi(a, 0, 15)
for bit, txt in ((4096, ' KEY1=2'), (8192, ' KEY1=1'), (2048, ' x3 BURSTS IN ONE SESSION'), (1, ' VCF'), (4, ' VIEWFINDER'), (16, ' DECISION-FRAME(ui_module 74, YUV only)'), (8, ' STILL-KEYS(ai 1, ultra 0, ProRaw 2, echo 2, scenery 5, uiSwitch 2, pro_mode 1, ui_module 74)'), (32, ' MANUAL(30 ms, ISO 800)'), (2, ' SESSION-KEYS(ai 1, ultra 0, ProRaw 2, echo 2, uiSwitch 0)'), (64, ' NO-forceSensorMode'), (128, ' +YUV-320x240 + AE-WARMUP 1.5 s'), (256, ' BURST x12'), (512, ' (each frame closed on arrival)'), (1024, ' (held; released after a 3 s stall)'), (16384, ' 12MP-VIEWFINDER-SESSION-FIRST'), (32768, ' +YUV-640x480-IN-50MP-SESSION')):
    flag(a, bit, 'f%d' % bit); logc(a, txt, 0, 15); a.L('f%d' % bit)
a.c4(1, 0); flag(a, 4 | 128 | 32768, 'fb'); a.go('fe'); a.L('fb'); logc(a, ' (RAW16 stream ONLY in the session)', 0, 15); a.L('fe')
a.inv(0x6e, M(W, 'avail', '()V'), [15])
# gate
a.c16(1, 40); a.inv(0x6e, GETK, [15, 1]); a.mr(0); ip(a, 0x59, 0, 15, 'p40'); a.c16(1, 33); a.inv(0x6e, GETK, [15, 1]); a.mr(0); ip(a, 0x59, 0, 15, 'p33')
a.c4(1, 1); a.inv(0x6e, GETK, [15, 1]); a.mr(0); ip(a, 0x59, 0, 15, 'p1')
a.cs(0, S('\n   all keys before:')); a.inv(0x6e, M(W, 'dumpKeys', '(' + STR + ')V'), [15, 0])
logc(a, '\n   keys before: key40=', 0, 15); ig(a, 0x52, 0, 15, 'p40'); logi(a, 0, 15); logc(a, ' key33=', 0, 15); ig(a, 0x52, 0, 15, 'p33'); logi(a, 0, 15)
a.c16(1, 40); a.c4(2, 1); a.inv(0x6e, M(W, 'setKey', '(II)V'), [15, 1, 2])
flag(a, 1, 'nvcf'); a.c16(1, 33); a.c4(2, 2); a.inv(0x6e, M(W, 'setKey', '(II)V'), [15, 1, 2]); a.L('nvcf')
flag(a, 4096, 'nk12'); a.c4(1, 1); a.c4(2, 2); a.inv(0x6e, M(W, 'setKey', '(II)V'), [15, 1, 2]); a.L('nk12')
flag(a, 8192, 'nk11'); a.c4(1, 1); a.c4(2, 1); a.inv(0x6e, M(W, 'setKey', '(II)V'), [15, 1, 2]); a.L('nk11')
sleep(a, 150, 0)
logc(a, ' -> set: key40=', 0, 15); a.c16(1, 40); a.inv(0x6e, GETK, [15, 1]); a.mr(0); logi(a, 0, 15)
logc(a, ' key33=', 0, 15); a.c16(1, 33); a.inv(0x6e, GETK, [15, 1]); a.mr(0); logi(a, 0, 15)
ig(a, 0x54, 0, 15, 'act'); a.inv(0x6e, M(ACT, 'getMainExecutor', '()' + EXE), [0]); a.mro(0); ip(a, 0x5b, 0, 15, 'ex')
# open
mark(a, 15)
a.t21(0x22, 0, T(LBQ)); a.inv(0x70, M(LBQ, '<init>', '()V'), [0])
ig(a, 0x54, 1, 15, 'act'); a.cs(2, S('camera')); a.inv(0x6e, GETSYS, [1, 2]); a.mro(1); a.t21(0x1f, 1, T(CM))
ig(a, 0x52, 2, 15, 'cam'); a.inv(0x71, M(STR, 'valueOf', '(I)' + STR), [2]); a.mro(2); ig(a, 0x54, 3, 15, 'ex')
a.t21(0x22, 4, T(D)); a.inv(0x70, M(D, '<init>', '(' + LBQ + ')V'), [4, 0]); ip(a, 0x5b, 0, 15, 'dq')
a.inv(0x6e, M(CM, 'openCamera', '(' + STR + EXE + DSC + ')V'), [1, 2, 3, 4])
a.raw(0x16 | 5 << 8, 5000); a.raw(0x62 | 7 << 8, MS); a.inv(0x6e, POLL, [0, 5, 6, 7]); a.mro(8)
a.iof(9, 8, T(CD)); a.b21(0x38, 9, 'openfail'); a.t21(0x1f, 8, T(CD)); ip(a, 0x5b, 8, 15, 'dev')
logc(a, '\n   opened in ', 0, 15); a.inv(0x6e, EL, [15]); logc(a, ' ms', 0, 15)
# v11: 12 MP viewfinder session first (RawR: RAW16 4096x3072 + YUV 320x240, preview template, no vivo key), then closed
flag(a, 16384, 'nopv')
a.c16(0, 4096); a.c16(1, 3072); a.c16(2, 0x20); a.c4(3, 4); a.inv(0x71, NEWI, [0, 1, 2, 3]); a.mro(6); ip(a, 0x5b, 6, 15, 'pr')
a.c16(0, 320); a.c16(1, 240); a.c16(2, 0x23); a.c4(3, 2); a.inv(0x71, NEWI, [0, 1, 2, 3]); a.mro(6); ip(a, 0x5b, 6, 15, 'yr')
a.t21(0x22, 6, T(AL)); a.inv(0x70, M(AL, '<init>', '()V'), [6])
for fld in ('pr', 'yr'):
    ig(a, 0x54, 0, 15, fld); a.inv(0x6e, GSURF, [0]); a.mro(1)
    a.t21(0x22, 2, T(OC)); a.inv(0x70, M(OC, '<init>', '(' + SURF + ')V'), [2, 1]); a.inv(0x6e, M(AL, 'add', '(' + OBJ + ')Z'), [6, 2])
a.t21(0x22, 8, T(LBQ)); a.inv(0x70, M(LBQ, '<init>', '()V'), [8])
a.t21(0x22, 9, T(SS)); a.inv(0x70, M(SS, '<init>', '(' + LBQ + ')V'), [9, 8])
a.t21(0x22, 10, T(SC)); a.c4(11, 0); ig(a, 0x54, 12, 15, 'ex')
a.inv(0x70, M(SC, '<init>', '(I' + LIST + EXE + SSC + ')V'), [10, 11, 6, 12, 9])
mark(a, 15); ig(a, 0x54, 0, 15, 'dev'); a.inv(0x6e, M(CD, 'createCaptureSession', '(' + SC + ')V'), [0, 10])
a.raw(0x16 | 12 << 8, 8000); a.raw(0x62 | 14 << 8, MS); a.inv(0x6e, POLL, [8, 12, 13, 14]); a.mro(11)
logc(a, '\n   12 MP viewfinder session configure (', 0, 15); a.inv(0x6e, EL, [15]); logc(a, ' ms): ', 0, 15)
a.iof(12, 11, T(CCS)); a.b21(0x38, 12, 'cfail'); a.t21(0x1f, 11, T(CCS)); ip(a, 0x5b, 11, 15, 'ses'); logc(a, 'OK', 0, 15)
ig(a, 0x54, 0, 15, 'dev'); a.c4(1, 1); a.inv(0x6e, CREQ, [0, 1]); a.mro(1)
for fld in ('pr', 'yr'):
    ig(a, 0x54, 2, 15, fld); a.inv(0x6e, GSURF, [2]); a.mro(2); a.inv(0x6e, ADDT, [1, 2])
a.inv(0x6e, BUILD, [1]); a.mro(1); ig(a, 0x54, 2, 15, 'ses'); a.c4(3, 0); a.c4(4, 0)
a.inv(0x6e, M(CCS, 'setRepeatingRequest', '(' + CRQ + CBK + HND + ')I'), [2, 1, 3, 4])
a.c16(0, 1500); a.inv(0x6e, PUMP, [15, 0]); a.mr(0); logc(a, ', frames in 1.5 s: ', 1, 15); logi(a, 0, 15)
mark(a, 15)
for fld in ('ses', 'pr', 'yr'):
    ig(a, 0x54, 0, 15, fld); a.inv(0x6e, CLOSE, [15, 0]); a.c4(0, 0); ip(a, 0x5b, 0, 15, fld)
sleep(a, 300, 0); logc(a, '; closed, 50 MP session ', 0, 15); a.inv(0x6e, EL, [15]); logc(a, ' ms later', 0, 15)
a.L('nopv')
# readers
ig(a, 0x52, 0, 15, 'w'); ig(a, 0x52, 1, 15, 'h'); a.c16(2, 0x20); a.c16(3, 14)   # v5: room for a 12-frame burst
a.raw(0x17 | 4 << 8, 0, 0x100); a.invr(0x77, NEWIU, 0, 6); a.mro(6)   # GPU_DATA_BUFFER (CPU-readable is refused)
ip(a, 0x5b, 6, 15, 'rr')
flag(a, 32768 | 128, 'skipyr')
a.c16(0, 320); a.c16(1, 240); a.c16(2, 0x23); a.c4(3, 2); a.inv(0x71, NEWI, [0, 1, 2, 3]); a.mro(6); ip(a, 0x5b, 6, 15, 'yr')
a.L('skipyr')
flag(a, 4, 'novf')
a.c16(0, 1920); a.c16(1, 1440); a.c16(2, 0x22); a.c4(3, 3)
flag(a, 16, 'prvf', 6); a.c16(0, 4080); a.c16(1, 3064); a.c16(2, 0x20); a.L('prvf')
a.inv(0x71, NEWI, [0, 1, 2, 3]); a.mro(6); ip(a, 0x5b, 6, 15, 'pr')
a.L('novf')
a.t21(0x22, 6, T(AL)); a.inv(0x70, M(AL, '<init>', '()V'), [6])
for fld in ('pr', 'yr', 'rr'):
    ig(a, 0x54, 0, 15, fld); a.b21(0x38, 0, 'no' + fld); a.inv(0x6e, GSURF, [0]); a.mro(1)
    a.t21(0x22, 2, T(OC)); a.inv(0x70, M(OC, '<init>', '(' + SURF + ')V'), [2, 1])
    if fld == 'rr':                                   # logical probe: RAW reader -> setPhysicalCameraId(phy) when phy >= 0
        ig(a, 0x52, 3, 15, 'phy'); a.b21(0x3a, 3, 'nophy')          # if-ltz
        a.inv(0x71, M(STR, 'valueOf', '(I)' + STR), [3]); a.mro(3); a.inv(0x6e, M(OC, 'setPhysicalCameraId', '(' + STR + ')V'), [2, 3])
        logc(a, '\n   RAW stream bound to physical camera ', 4, 15); ig(a, 0x52, 3, 15, 'phy'); logi(a, 3, 15)
        a.L('nophy')
    a.inv(0x6e, M(AL, 'add', '(' + OBJ + ')Z'), [6, 2]); a.L('no' + fld)
a.t21(0x22, 7, T(CRK)); a.cs(8, S('vivo.control.forceSensorMode')); a.t21(0x1c, 9, T('[I'))
a.inv(0x70, M(CRK, '<init>', '(' + STR + CLS + ')V'), [7, 8, 9]); ip(a, 0x5b, 7, 15, 'key')
a.t21(0x22, 8, T(LBQ)); a.inv(0x70, M(LBQ, '<init>', '()V'), [8])
a.t21(0x22, 9, T(SS)); a.inv(0x70, M(SS, '<init>', '(' + LBQ + ')V'), [9, 8])
a.t21(0x22, 10, T(SC)); a.c4(11, 0); ig(a, 0x54, 12, 15, 'ex')
a.inv(0x70, M(SC, '<init>', '(I' + LIST + EXE + SSC + ')V'), [10, 11, 6, 12, 9])
flag(a, 2, 'nosp')
ig(a, 0x54, 0, 15, 'dev'); a.c4(1, 1); a.inv(0x6e, CREQ, [0, 1]); a.mro(1)
setvk(a, 1, 'spvk', VK_SES, 2)
a.inv(0x6e, BUILD, [1]); a.mro(1)
a.inv(0x6e, M(SC, 'setSessionParameters', '(' + CRQ + ')V'), [10, 1]); logc(a, '\n   session parameters (vivo keys) set', 0, 15)
a.L('nosp')
mark(a, 15); ig(a, 0x54, 0, 15, 'dev'); a.inv(0x6e, M(CD, 'createCaptureSession', '(' + SC + ')V'), [0, 10])
a.raw(0x16 | 12 << 8, 8000); a.raw(0x62 | 14 << 8, MS); a.inv(0x6e, POLL, [8, 12, 13, 14]); a.mro(11)
logc(a, '\n   configure (', 0, 15); a.inv(0x6e, EL, [15]); logc(a, ' ms): ', 0, 15)
a.iof(12, 11, T(CCS)); a.b21(0x38, 12, 'cfail'); a.t21(0x1f, 11, T(CCS)); ip(a, 0x5b, 11, 15, 'ses'); logc(a, 'OK', 0, 15)
# viewfinder
flag(a, 4, 'still')
ig(a, 0x54, 0, 15, 'dev'); a.c4(1, 1); a.inv(0x6e, CREQ, [0, 1]); a.mro(1); ig(a, 0x54, 2, 15, 'pr'); a.inv(0x6e, GSURF, [2]); a.mro(2); a.inv(0x6e, ADDT, [1, 2])

a.inv(0x6e, BUILD, [1]); a.mro(1); ig(a, 0x54, 2, 15, 'ses'); a.c4(3, 0); a.c4(4, 0)
a.inv(0x6e, M(CCS, 'setRepeatingRequest', '(' + CRQ + CBK + HND + ')I'), [2, 1, 3, 4])
a.c16(0, 1500); a.inv(0x6e, PUMP, [15, 0]); a.mr(0); logc(a, '\n   viewfinder frames in 1.5 s: ', 1, 15); logi(a, 0, 15)
# still
a.L('still')
flag(a, 128, 'nowu')                                    # AE warm-up: repeating request on the 640x480 YUV reader, no key
ig(a, 0x54, 0, 15, 'dev'); a.c4(1, 1); a.inv(0x6e, CREQ, [0, 1]); a.mro(1); ig(a, 0x54, 2, 15, 'yr'); a.inv(0x6e, GSURF, [2]); a.mro(2); a.inv(0x6e, ADDT, [1, 2])
a.inv(0x6e, BUILD, [1]); a.mro(1); ig(a, 0x54, 2, 15, 'ses'); a.c4(3, 0); a.c4(4, 0)
a.inv(0x6e, M(CCS, 'setRepeatingRequest', '(' + CRQ + CBK + HND + ')I'), [2, 1, 3, 4])
a.c16(0, 1500); a.inv(0x6e, PUMP, [15, 0]); logc(a, '\n   AE warm-up 1.5 s on YUV 320x240 done', 1, 15)
a.L('nowu')
flag(a, 16, 'nodec')                                    # decision frame (418c / RawR): preview template to the YUV companion only, ui_module 74
ig(a, 0x54, 0, 15, 'dev'); a.c4(1, 1); a.inv(0x6e, CREQ, [0, 1]); a.mro(1); ig(a, 0x54, 2, 15, 'yr'); a.inv(0x6e, GSURF, [2]); a.mro(2); a.inv(0x6e, ADDT, [1, 2])
setvk(a, 1, 'dcvk', VK_DEC, 16); a.inv(0x6e, BUILD, [1]); a.mro(1)
a.t21(0x22, 5, T(LBQ)); a.inv(0x70, M(LBQ, '<init>', '()V'), [5]); a.t21(0x22, 6, T(RC)); a.inv(0x70, M(RC, '<init>', '(' + LBQ + ')V'), [6, 5])
ig(a, 0x54, 2, 15, 'ses'); ig(a, 0x54, 4, 15, 'ex'); mark(a, 15, 8)
a.inv(0x6e, M(CCS, 'captureSingleRequest', '(' + CRQ + EXE + CBK + ')I'), [2, 1, 4, 6])
a.raw(0x16 | 8 << 8, 3000); a.raw(0x62 | 10 << 8, MS); a.inv(0x6e, POLL, [5, 8, 9, 10]); a.mro(7)
logc(a, '\n   decision frame (', 0, 15); a.inv(0x6e, EL, [15]); logc(a, ' ms): ', 0, 15)
a.iof(8, 7, T(TCR)); a.b21(0x38, 8, 'decbad'); logc(a, 'result OK', 0, 15); a.go('nodec')
a.L('decbad'); a.inv(0x6e, LOGO, [15, 7])
a.L('nodec')
ig(a, 0x54, 0, 15, 'dev'); a.c4(1, 2); a.inv(0x6e, CREQ, [0, 1]); a.mro(1); ig(a, 0x54, 2, 15, 'rr'); a.inv(0x6e, GSURF, [2]); a.mro(2); a.inv(0x6e, ADDT, [1, 2])
ig(a, 0x52, 0, 15, 'fl'); a.raw(0xdd | 0 << 8, 0 | 64 << 8); a.b21(0x39, 0, 'nokey'); setkey_on_builder(a, 1); a.L('nokey'); setvk(a, 1, 'stvk', VK_STILL)
flag(a, 32, 'noman')
a.raw(0x62 | 2 << 8, F(CRQ, 'CONTROL_AE_MODE', CRK)); a.c4(3, 0); a.inv(0x71, IVO, [3]); a.mro(3); a.inv(0x6e, SETK, [1, 2, 3])
a.raw(0x62 | 2 << 8, F(CRQ, 'SENSOR_EXPOSURE_TIME', CRK)); a.raw(0x17 | 4 << 8, 0xC380, 0x01C9)
a.inv(0x71, M('Ljava/lang/Long;', 'valueOf', '(J)Ljava/lang/Long;'), [4, 5]); a.mro(3); a.inv(0x6e, SETK, [1, 2, 3])
a.raw(0x62 | 2 << 8, F(CRQ, 'SENSOR_SENSITIVITY', CRK)); a.c16(3, 800); a.inv(0x71, IVO, [3]); a.mro(3); a.inv(0x6e, SETK, [1, 2, 3])
a.raw(0x62 | 2 << 8, F(CRQ, 'SENSOR_FRAME_DURATION', CRK)); a.raw(0x17 | 4 << 8, 0xa055, 0x01fc)   # v10: 33.33 ms frame duration, as RawR
a.inv(0x71, M('Ljava/lang/Long;', 'valueOf', '(J)Ljava/lang/Long;'), [4, 5]); a.mro(3); a.inv(0x6e, SETK, [1, 2, 3])
a.L('noman')
a.inv(0x6e, BUILD, [1]); a.mro(1); mark(a, 15, 4)
ip(a, 0x5b, 1, 15, 'req'); a.c4(0, 0); ip(a, 0x59, 0, 15, 'rep')
a.L('again'); ig(a, 0x54, 1, 15, 'req')   # v8: same session, next burst
a.t21(0x22, 5, T(LBQ)); a.inv(0x70, M(LBQ, '<init>', '()V'), [5]); ip(a, 0x5b, 5, 15, 'rq')
a.t21(0x22, 6, T(RC)); a.inv(0x70, M(RC, '<init>', '(' + LBQ + ')V'), [6, 5])
ig(a, 0x54, 2, 15, 'ses'); ig(a, 0x54, 4, 15, 'ex')
flag(a, 256, 'single')
a.inv(0x6e, M(W, 'memMB', '()I'), [15]); a.mr(9); logc(a, '\n   burst of 12: free memory before ', 0, 15); logi(a, 9, 15); logc(a, ' MB', 0, 15)
a.t21(0x22, 7, T(AL)); a.inv(0x70, M(AL, '<init>', '()V'), [7]); a.c4(8, 0)
a.L('bl'); a.c16(9, 12); a.b22(0x35, 8, 9, 'bld'); a.inv(0x6e, M(AL, 'add', '(' + OBJ + ')Z'), [7, 1]); a.raw(0xd8 | 8 << 8, 8 | 1 << 8); a.go('bl')
a.L('bld'); mark(a, 15, 10); ip(a, 0x5a, 10, 15, 'tl'); a.c4(0, 0); ip(a, 0x59, 0, 15, 'us')
a.inv(0x6e, M(CCS, 'captureBurstRequests', '(' + LIST + EXE + CBK + ')I'), [2, 7, 4, 6])
a.t21(0x22, 12, T(AL)); a.inv(0x70, M(AL, '<init>', '()V'), [12]); a.t21(0x22, 13, T(SB)); a.inv(0x70, M(SB, '<init>', '()V'), [13]); a.c4(14, 0)
a.L('bw'); a.c16(9, 12); a.b22(0x35, 14, 9, 'bdone')
ig(a, 0x54, 2, 15, 'rr'); a.inv(0x6e, M(IR, 'acquireNextImage', '()' + IMG), [2]); a.mro(3); a.b21(0x38, 3, 'bnone')
a.raw(0xd8 | 14 << 8, 14 | 1 << 8); a.cs(0, S(' ')); a.inv(0x6e, M(SB, 'append', '(' + STR + ')' + SB), [13, 0])
a.inv(0x71, UPT, []); a.mrw(8); ip(a, 0x5a, 8, 15, 'tl'); ig(a, 0x53, 10, 15, 'tm'); a.raw(0xbc | 8 << 8 | 10 << 12); a.inv(0x6e, M(SB, 'append', '(J)' + SB), [13, 8, 9])
flag(a, 512, 'bhold'); a.inv(0x6e, M(IMG, 'close', '()V'), [3]); a.go('bw')
a.L('bhold'); a.inv(0x6e, M(AL, 'add', '(' + OBJ + ')Z'), [12, 3]); a.go('bw')
a.L('bnone'); a.inv(0x71, UPT, []); a.mrw(8); ig(a, 0x53, 10, 15, 'tm'); a.raw(0xbc | 8 << 8 | 10 << 12)   # v8:v9 = now - tm
a.raw(0x17 | 4 << 8, 20000, 0); a.raw(0x31 | 0 << 8, 8 | 4 << 8); a.b21(0x3c, 0, 'bdone')             # 20 s
flag(a, 1024, 'bpump'); ig(a, 0x52, 0, 15, 'us'); a.b21(0x39, 0, 'bpump')
a.inv(0x71, UPT, []); a.mrw(8); ig(a, 0x53, 10, 15, 'tl'); a.raw(0xbc | 8 << 8 | 10 << 12); a.raw(0x17 | 4 << 8, 3000, 0); a.raw(0x31 | 0 << 8, 8 | 4 << 8); a.b21(0x3d, 0, 'bpump')   # < 3 s since last frame
a.inv(0x6e, M(AL, 'size', '()I'), [12]); a.mr(9); a.b21(0x38, 9, 'bpump')
a.c4(0, 1); ip(a, 0x59, 0, 15, 'us'); a.cs(0, S(' [stalled: released ')); a.inv(0x6e, M(SB, 'append', '(' + STR + ')' + SB), [13, 0])
a.inv(0x6e, M(SB, 'append', '(I)' + SB), [13, 9]); a.cs(0, S(' held]')); a.inv(0x6e, M(SB, 'append', '(' + STR + ')' + SB), [13, 0])
a.c4(8, 0)
a.L('brl'); a.b22(0x35, 8, 9, 'brd'); a.inv(0x6e, M(AL, 'get', '(I)' + OBJ), [12, 8]); a.mro(3); a.t21(0x1f, 3, T(IMG)); a.inv(0x6e, M(IMG, 'close', '()V'), [3])
a.raw(0xd8 | 8 << 8, 8 | 1 << 8); a.go('brl')
a.L('brd'); a.inv(0x6e, M(AL, 'clear', '()V'), [12])
a.L('bpump'); a.c16(4, 30); a.inv(0x6e, PUMP, [15, 4]); a.go('bw')
a.L('bdone'); logc(a, '\n   burst frames received=', 0, 15); logi(a, 14, 15)
logc(a, ' arrival ms after the request:', 0, 15); a.inv(0x6e, M(SB, 'toString', '()' + STR), [13]); a.mro(0); a.inv(0x6e, LOG, [15, 0])
a.inv(0x6e, M(W, 'memMB', '()I'), [15]); a.mr(9); logc(a, '\n   free memory at the end of the burst ', 0, 15); logi(a, 9, 15); logc(a, ' MB', 0, 15)
# capture results vs failures (the callback queue)
a.c4(5, 0); a.c4(6, 0)
a.L('rqd'); ig(a, 0x54, 0, 15, 'rq'); a.inv(0x6e, M(LBQ, 'poll', '()' + OBJ), [0]); a.mro(7); a.b21(0x38, 7, 'rqe')
a.iof(8, 7, T(TCR)); a.b21(0x38, 8, 'rqf'); a.raw(0xd8 | 5 << 8, 5 | 1 << 8); a.go('rqd')
a.L('rqf'); a.raw(0xd8 | 6 << 8, 6 | 1 << 8); a.c4(8, 3); a.b22(0x36, 6, 8, 'rqd'); logc(a, '\n   ', 0, 15); a.inv(0x6e, LOGO, [15, 7]); a.go('rqd')
a.L('rqe'); logc(a, '\n   capture results=', 0, 15); logi(a, 5, 15); logc(a, ' failures=', 0, 15); logi(a, 6, 15)
a.inv(0x6e, M(AL, 'size', '()I'), [12]); a.mr(9); a.c4(8, 0)
a.L('bcl'); a.b22(0x35, 8, 9, 'bcd'); a.inv(0x6e, M(AL, 'get', '(I)' + OBJ), [12, 8]); a.mro(3); a.t21(0x1f, 3, T(IMG)); a.inv(0x6e, M(IMG, 'close', '()V'), [3])
a.raw(0xd8 | 8 << 8, 8 | 1 << 8); a.go('bcl')
a.L('bcd'); flag(a, 2048, 'fin')
ig(a, 0x52, 0, 15, 'rep'); a.raw(0xd8 | 0 << 8, 0 | 1 << 8); ip(a, 0x59, 0, 15, 'rep'); a.c4(9, 3); a.b22(0x35, 0, 9, 'fin')
logc(a, '\n   -- next burst in the SAME session, 2 s later --', 0, 15); sleep(a, 2000, 8); a.go('again')
a.L('single')
a.inv(0x6e, M(CCS, 'captureSingleRequest', '(' + CRQ + EXE + CBK + ')I'), [2, 1, 4, 6])
a.L('wait'); ig(a, 0x54, 2, 15, 'rr'); a.inv(0x6e, M(IR, 'acquireNextImage', '()' + IMG), [2]); a.mro(3); a.b21(0x39, 3, 'got')
a.inv(0x71, UPT, []); a.mrw(4); ig(a, 0x53, 6, 15, 'tm'); a.raw(0xbc | 4 << 8 | 6 << 12); a.raw(0x16 | 6 << 8, 8000); a.raw(0x31 | 8 << 8, 4 | 6 << 8); a.b21(0x3c, 8, 'tout')
a.c16(4, 50); a.inv(0x6e, PUMP, [15, 4]); a.go('wait')
a.L('got'); logc(a, '\n   still frame in ', 0, 15); a.inv(0x6e, EL, [15]); logc(a, ' ms: ', 0, 15)
a.inv(0x6e, M(IMG, 'getWidth', '()I'), [3]); a.mr(0); logi(a, 0, 15); logc(a, 'x', 0, 15); a.inv(0x6e, M(IMG, 'getHeight', '()I'), [3]); a.mr(0); logi(a, 0, 15)
logc(a, ' format=', 0, 15); a.inv(0x6e, M(IMG, 'getFormat', '()I'), [3]); a.mr(0); logi(a, 0, 15)
ig(a, 0x54, 0, 15, 'rq'); a.raw(0x16 | 4 << 8, 3000); a.raw(0x62 | 6 << 8, MS); a.inv(0x6e, POLL, [0, 4, 5, 6]); a.mro(7)
a.iof(8, 7, T(TCR)); a.b21(0x38, 8, 'nores'); a.t21(0x1f, 7, T(TCR))
for lab, key in (('\n   result: exposure ns=', 'SENSOR_EXPOSURE_TIME'), (' ISO=', 'SENSOR_SENSITIVITY'), (' frameDuration ns=', 'SENSOR_FRAME_DURATION'),
                 (' aeMode=', 'CONTROL_AE_MODE'), (' aeState=', 'CONTROL_AE_STATE'), (' focusDist=', 'LENS_FOCUS_DISTANCE'), (' postRawBoost=', 'CONTROL_POST_RAW_SENSITIVITY_BOOST'),
                 ('\n   activePhysicalId=', 'LOGICAL_MULTI_CAMERA_ACTIVE_PHYSICAL_ID'), (' dynamicWhite=', 'SENSOR_DYNAMIC_WHITE_LEVEL'), (' zoomRatio=', 'CONTROL_ZOOM_RATIO')):
    logc(a, lab, 0, 15); a.raw(0x62 | 8 << 8, F('Landroid/hardware/camera2/CaptureResult;', key, 'Landroid/hardware/camera2/CaptureResult$Key;'))
    a.inv(0x6e, M('Landroid/hardware/camera2/CaptureResult;', 'get', '(Landroid/hardware/camera2/CaptureResult$Key;)' + OBJ), [7, 8]); a.mro(8); a.inv(0x6e, LOGO, [15, 8])
logc(a, ' physicalResults=', 0, 15)
a.inv(0x6e, M(TCR, 'getPhysicalCameraResults', '()Ljava/util/Map;'), [7]); a.mro(8); a.inv(0x72, M('Ljava/util/Map;', 'keySet', '()Ljava/util/Set;'), [8]); a.mro(8); a.inv(0x6e, LOGO, [15, 8])
logc(a, ' dynamicBlack=', 0, 15); a.raw(0x62 | 8 << 8, F('Landroid/hardware/camera2/CaptureResult;', 'SENSOR_DYNAMIC_BLACK_LEVEL', 'Landroid/hardware/camera2/CaptureResult$Key;'))
a.inv(0x6e, M('Landroid/hardware/camera2/CaptureResult;', 'get', '(Landroid/hardware/camera2/CaptureResult$Key;)' + OBJ), [7, 8]); a.mro(8)
a.iof(9, 8, T('[F')); a.b21(0x38, 9, 'nobl'); a.t21(0x1f, 8, T('[F')); a.c4(9, 0); a.raw(0x44 | 9 << 8, 8 | 9 << 8)
a.inv(0x71, M('Ljava/lang/Float;', 'valueOf', '(F)Ljava/lang/Float;'), [9]); a.mro(9); a.inv(0x6e, LOGO, [15, 9])
a.L('nobl')
a.go('resd')
a.L('nores'); logc(a, '\n   result: ', 0, 15); a.inv(0x6e, LOGO, [15, 7])
a.L('resd')
a.inv(0x6e, M(W, 'planeTest', '(' + IMG + ')V'), [15, 3])
a.inv(0x6e, M(W, 'anaHB', '(' + IMG + ')V'), [15, 3])
a.L('imgc'); a.inv(0x6e, M(IMG, 'close', '()V'), [3]); a.go('fin')
a.L('tout'); logc(a, '\n   NO still frame within 8 s', 0, 15); a.go('fin')
a.L('cfail'); a.inv(0x6e, LOGO, [15, 11]); a.go('fin')
a.L('openfail'); logc(a, '\n   open FAILED: ', 0, 15); a.inv(0x6e, LOGO, [15, 8]); a.go('fin')
a.L('t1')
a.L('h'); a.raw(0x0d | 0 << 8); logc(a, '\n   EXCEPTION: ', 1, 15); a.inv(0x6e, LOGO, [15, 0])
a.L('fin')
for fld in ('ses', 'dev'):
    ig(a, 0x54, 0, 15, fld); a.inv(0x6e, CLOSE, [15, 0]); a.c4(0, 0); ip(a, 0x5b, 0, 15, fld)
a.inv(0x6e, M(W, 'waitClosed', '()V'), [15])
for fld in ('rr', 'yr', 'pr'):
    ig(a, 0x54, 0, 15, fld); a.inv(0x6e, CLOSE, [15, 0]); a.c4(0, 0); ip(a, 0x5b, 0, 15, fld)
sleep(a, 1000, 0)
flag(a, 1, 'r40'); a.c16(1, 33); ig(a, 0x52, 2, 15, 'p33'); a.inv(0x6e, M(W, 'setKey', '(II)V'), [15, 1, 2]); a.L('r40')
flag(a, 4096 | 8192, 'r1'); a.c4(1, 1); ig(a, 0x52, 2, 15, 'p1'); a.inv(0x6e, M(W, 'setKey', '(II)V'), [15, 1, 2]); a.L('r1')
a.c16(1, 40); ig(a, 0x52, 2, 15, 'p40'); a.inv(0x6e, M(W, 'setKey', '(II)V'), [15, 1, 2]); sleep(a, 150, 0)
a.cs(0, S('\n   all keys after:')); a.inv(0x6e, M(W, 'dumpKeys', '(' + STR + ')V'), [15, 0])
logc(a, '\n   keys restored: key40=', 0, 15); a.c16(1, 40); a.inv(0x6e, GETK, [15, 1]); a.mr(0); logi(a, 0, 15)
logc(a, ' key33=', 0, 15); a.c16(1, 33); a.inv(0x6e, GETK, [15, 1]); a.mr(0); logi(a, 0, 15)
a.raw(0x0e)
w_ = a.done(); c_test = (16, 1, 6, w_, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])


HB = 'Landroid/hardware/HardwareBuffer;'
def geti(a, dst, arr, k): a.c16(dst, k); a.raw(0x44 | dst << 8, arr | dst << 8)
# anaHB(Image): v14 this, v15 img - native look at the GPU buffer
a = A(); a.L('t0')
ig(a, 0x52, 0, 14, 'nat'); a.b21(0x39, 0, 'hn'); logc(a, ' (native lib missing: no pixel check)', 0, 14); a.raw(0x0e)
a.L('hn'); a.inv(0x6e, M(IMG, 'getHardwareBuffer', '()' + HB), [15]); a.mro(0); a.b21(0x39, 0, 'hb'); logc(a, ' (no HardwareBuffer)', 1, 14); a.raw(0x0e)
a.L('hb'); a.c16(1, 32); a.raw(0x23 | 1 << 8 | 1 << 12, T('[I')); a.c32(2, 512 * 1024); a.raw(0x23 | 2 << 8 | 2 << 12, T('[B'))
a.c32(6, 1024 * 768 * 2); a.raw(0x23 | 6 << 8 | 6 << 12, T('[B'))
a.inv(0x6e, M(W, 'nat', '(' + HB + '[I[B[B)I'), [14, 0, 1, 2, 6]); a.mr(3); a.inv(0x6e, M(HB, 'close', '()V'), [0])
logc(a, '\n   native rc=', 0, 14); logi(a, 3, 14)
for k, lab in ((0, ' buffer '), (1, 'x'), (2, ' stride='), (3, ' format='), (4, ' usage='), (5, ' lock=')):
    logc(a, lab, 0, 14); geti(a, 4, 1, k); logi(a, 4, 14)
a.b21(0x39, 3, 'r')
logc(a, '\n   whole frame (every 4th px): min=', 0, 14)
for k, lab in ((18, None), (19, ' max='), (22, ' mean='), (20, ' clipped(>=1020) permille='), (21, ' near-black(<=70) permille=')):
    if lab: logc(a, lab, 0, 14)
    geti(a, 4, 1, k); logi(a, 4, 14)
logc(a, '\n   best-exposed 512x512 tile at x=', 0, 14); geti(a, 4, 1, 15); logi(a, 4, 14); logc(a, ' y=', 0, 14); geti(a, 4, 1, 16); logi(a, 4, 14)
logc(a, ' (well-exposed samples permille=', 0, 14); geti(a, 4, 1, 25); logi(a, 4, 14); logc(a, ')', 0, 14)
logc(a, '\n   quad test (best tile, 256x256, sums of |neighbour difference|): H inside 2x2=', 0, 14)
for k, lab in ((6, None), (7, ' across='), (8, ' | V inside='), (9, ' across=')):
    if lab: logc(a, lab, 0, 14)
    geti(a, 4, 1, k); logi(a, 4, 14)
geti(a, 4, 1, 17); a.b21(0x38, 4, 'nq'); logc(a, ' => 2x2 QUAD data (not remosaiced)', 0, 14); a.go('mn')
a.L('nq'); logc(a, ' => no 2x2 quad pattern (Bayer, remosaiced or binned)', 0, 14)
a.L('mn'); logc(a, '\n   64x64 means TL=', 0, 14)
for k, lab in ((10, None), (11, ' TR='), (12, ' BL='), (13, ' BR='), (14, ' C=')):
    if lab: logc(a, lab, 0, 14)
    geti(a, 4, 1, k); logi(a, 4, 14)
a.t21(0x22, 4, T(SB)); a.inv(0x70, M(SB, '<init>', '()V'), [4])
sbs(a, 4, 'x96logical2_T', 0); ig(a, 0x52, 0, 14, 'idx'); sbi_(a, 4, 0); sbs(a, 4, '_cam', 0); ig(a, 0x52, 0, 14, 'cam'); sbi_(a, 4, 0)
sbs(a, 4, '_crop512x512_x', 0); geti(a, 5, 1, 15); sbi_(a, 4, 5); sbs(a, 4, '_y', 0); geti(a, 5, 1, 16); sbi_(a, 4, 5); sbs(a, 4, '.raw', 0)
a.inv(0x6e, M(SB, 'toString', '()' + STR), [4]); a.mro(4); a.inv(0x6e, SAVEB, [14, 4, 2])
logc(a, '\n   saved 512x512 best-tile crop (RAW16 little-endian): ', 0, 14); a.inv(0x6e, LOG, [14, 4])
a.t21(0x22, 4, T(SB)); a.inv(0x70, M(SB, '<init>', '()V'), [4])
sbs(a, 4, 'x96logical2_T', 0); ig(a, 0x52, 0, 14, 'idx'); sbi_(a, 4, 0); sbs(a, 4, '_cam', 0); ig(a, 0x52, 0, 14, 'cam'); sbi_(a, 4, 0)
sbs(a, 4, '_preview', 0); geti(a, 5, 1, 23); sbi_(a, 4, 5); sbs(a, 4, 'x', 0); geti(a, 5, 1, 24); sbi_(a, 4, 5); sbs(a, 4, '.raw', 0)
a.inv(0x6e, M(SB, 'toString', '()' + STR), [4]); a.mro(4); a.inv(0x6e, SAVEB, [14, 4, 6])
logc(a, '\n   saved whole-frame preview (8x8 means, RAW16 little-endian, rows packed): ', 0, 14); a.inv(0x6e, LOG, [14, 4])
a.L('r'); a.L('t1'); a.raw(0x0e)
a.L('h'); a.raw(0x0d | 0 << 8); logc(a, ' [native check error: ', 1, 14); a.inv(0x6e, LOGO, [14, 0]); logc(a, ']', 1, 14); a.raw(0x0e)
w_ = a.done(); c_anahb = (16, 2, 5, w_, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])
# loadNat(): v2 this
a = A(); a.L('t0'); a.cs(0, S('x200p')); a.inv(0x71, M('Ljava/lang/System;', 'loadLibrary', '(' + STR + ')V'), [0])
a.c4(0, 1); ip(a, 0x59, 0, 2, 'nat'); logc(a, '\nnative lib loaded', 0, 2); a.L('t1'); a.raw(0x0e)
a.L('h'); a.raw(0x0d | 0 << 8); logc(a, '\nnative lib NOT loaded (no pixel check): ', 1, 2); a.inv(0x6e, LOGO, [2, 0]); a.raw(0x0e)
w_ = a.done(); c_loadnat = (3, 1, 2, w_, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])
# waitClosed(): v7 this - poll the device queue for 'closed' (up to 8 x 500 ms)
a = A(); a.L('t0'); mark(a, 7); ig(a, 0x54, 0, 7, 'dq'); a.b21(0x38, 0, 'r'); a.c4(6, 0)
a.L('lp'); a.c16(5, 8); a.b22(0x35, 6, 5, 'nc'); addl8(a, 6, 6, 1)
a.raw(0x16 | 1 << 8, 500); a.raw(0x62 | 4 << 8, MS); a.inv(0x6e, POLL, [0, 1, 2, 4]); a.mro(3); a.b21(0x38, 3, 'lp')
a.cs(5, S('closed')); a.inv(0x6e, M(STR, 'equals', '(' + OBJ + ')Z'), [5, 3]); a.mr(5); a.b21(0x38, 5, 'lp')
logc(a, '\n   device closed after ', 5, 7); a.inv(0x6e, EL, [7]); logc(a, ' ms', 5, 7); a.go('r')
a.L('nc'); logc(a, '\n   device close NOT confirmed within 4 s', 5, 7)
a.L('r'); a.c4(0, 0); ip(a, 0x5b, 0, 7, 'dq'); a.L('t1'); a.raw(0x0e)
a.L('h'); a.raw(0x0d | 0 << 8); a.raw(0x0e)
w_ = a.done(); c_waitc = (8, 1, 4, w_, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])
# tryChars()Z: v5 this - camera <cam> known to the camera service?
a = A(); a.L('t0'); ig(a, 0x54, 0, 5, 'act'); a.cs(1, S('camera')); a.inv(0x6e, GETSYS, [0, 1]); a.mro(0); a.t21(0x1f, 0, T(CM))
ig(a, 0x52, 1, 5, 'cam'); a.inv(0x71, M(STR, 'valueOf', '(I)' + STR), [1]); a.mro(1)
a.inv(0x6e, M(CM, 'getCameraCharacteristics', '(' + STR + ')Landroid/hardware/camera2/CameraCharacteristics;'), [0, 1]); a.mro(2)
a.c4(3, 1); a.L('t1'); a.raw(0x0f | 3 << 8)
a.L('h'); a.c4(3, 0); a.raw(0x0f | 3 << 8)
w_ = a.done(); c_tryc = (6, 1, 2, w_, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])
# avail(): v4 this - wait up to 20 s for the camera
a = A(); mark(a, 4); a.c4(2, 0)
a.L('lp'); a.inv(0x6e, M(W, 'tryChars', '()Z'), [4]); a.mr(3); a.b21(0x39, 3, 'ok'); a.c16(3, 40); a.b22(0x35, 2, 3, 'no'); addl8(a, 2, 2, 1)
sleep(a, 500, 0); a.go('lp')
a.L('ok'); a.b21(0x38, 2, 'r'); logc(a, '\n   camera listed again after ', 3, 4); a.inv(0x6e, EL, [4]); logc(a, ' ms', 3, 4); a.go('r')
a.L('no'); logc(a, '\n   camera NOT available after 20 s (camera service lost it; reboot needed?)', 3, 4)
a.L('r'); a.raw(0x0e)
c_avail = (5, 1, 2, a.done())


# memMB()I: free memory (ActivityManager.MemoryInfo.availMem) in MB, -1 on error. v4 this
AMG = 'Landroid/app/ActivityManager;'; AMI = 'Landroid/app/ActivityManager$MemoryInfo;'
a = A(); a.L('t0'); ig(a, 0x54, 0, 4, 'act'); a.cs(1, S('activity')); a.inv(0x6e, GETSYS, [0, 1]); a.mro(0); a.t21(0x1f, 0, T(AMG))
a.t21(0x22, 1, T(AMI)); a.inv(0x70, M(AMI, '<init>', '()V'), [1]); a.inv(0x6e, M(AMG, 'getMemoryInfo', '(' + AMI + ')V'), [0, 1])
a.raw(0x53 | 2 << 8 | 1 << 12, F(AMI, 'availMem', 'J')); a.c16(0, 20); a.raw(0xc5 | 2 << 8 | 0 << 12)   # ushr-long/2addr v2:v3 >>= 20 (MB)
a.L('t1'); a.raw(0x84 | 0 << 8 | 2 << 12); a.raw(0x0f | 0 << 8)
a.L('h'); a.raw(0x0d | 0 << 8); a.c4(0, -1); a.raw(0x0f | 0 << 8)
w_ = a.done(); c_mem = (5, 1, 2, w_, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])
# planeTest(Image): Java read through Image.getPlanes(). v14 this, v15 img
a = A(); a.L('t0')
a.inv(0x6e, M(IMG, 'getPlanes', '()[' + PL), [15]); a.mro(0); a.c4(1, 0); a.raw(0x46 | 0 << 8, 0 | 1 << 8)
a.inv(0x6e, M(PL, 'getBuffer', '()' + BB), [0]); a.mro(1); a.inv(0x6e, M(PL, 'getRowStride', '()I'), [0]); a.mr(2)
a.raw(0x62 | 4 << 8, F(BO, 'LITTLE_ENDIAN', BO)); a.inv(0x6e, M(BB, 'order', '(' + BO + ')' + BB), [1, 4])
a.inv(0x6e, M(BUF, 'capacity', '()I'), [1]); a.mr(3)
logc(a, '\n   Java plane read OK: rowStride=', 0, 14); logi(a, 2, 14); logc(a, ' bytes=', 0, 14); logi(a, 3, 14)
a.inv(0x6e, M(IMG, 'getWidth', '()I'), [15]); a.mr(4); a.inv(0x6e, M(IMG, 'getHeight', '()I'), [15]); a.mr(5)
a.raw(0xe1 | 6 << 8, 4 | 1 << 8); a.raw(0xd8 | 6 << 8, 6 | (-32 & 0xff) << 8); a.raw(0xe1 | 7 << 8, 5 | 1 << 8); a.raw(0xd8 | 7 << 8, 7 | (-32 & 0xff) << 8)
a.inv(0x6e, M(W, 'mean', '(' + BB + 'III)I'), [14, 1, 2, 6, 7]); a.mr(8); logc(a, ' centre 64x64 mean=', 0, 14); logi(a, 8, 14)
logc(a, ' (compare the native C= below)', 0, 14)
a.L('t1'); a.raw(0x0e)
a.L('h'); a.raw(0x0d | 0 << 8); logc(a, '\n   Java plane read FAILED: ', 1, 14); a.inv(0x6e, LOGO, [14, 0]); a.raw(0x0e)
w_ = a.done(); c_plane = (16, 2, 5, w_, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

# ---------------- probe 2: one session, several streams, repeating steps (zoom switching) ----------------
import struct as _st
def fbits(x): return _st.unpack('<i', _st.pack('<f', x))[0]
a = A(); a.L('t0')                                   # grab(IR)I: v2 this, v3 reader
a.inv(0x6e, M(IR, 'acquireLatestImage', '()' + IMG), [3]); a.mro(0); a.b21(0x39, 0, 'g'); a.c4(1, 0); a.raw(0x0f | 1 << 8)
a.L('g'); a.inv(0x6e, M(IMG, 'close', '()V'), [0]); a.c4(1, 1); a.raw(0x0f | 1 << 8)
a.L('t1')
a.L('h'); a.raw(0x0d | 0 << 8); a.c4(1, 0); a.raw(0x0f | 1 << 8)
w_ = a.done(); c_grab = (4, 2, 1, w_, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])
GRAB = M(W, 'grab', '(' + IR + ')I')
def el_int(a, dst, t):                              # dst = (int)(uptime - tm); uses v t..t+3
    a.inv(0x71, UPT, []); a.mrw(t); ig(a, 0x53, t + 2, 15, 'tm'); a.raw(0xbc | t << 8 | (t + 2) << 12); a.raw(0x84 | dst << 8 | t << 12)
def set17(a, b):                                    # forceSensorMode int[]{17} on builder v b (uses v2..v4)
    a.t21(0x22, 2, T(CRK)); a.cs(3, S('vivo.control.forceSensorMode')); a.t21(0x1c, 4, T('[I'))
    a.inv(0x70, M(CRK, '<init>', '(' + STR + CLS + ')V'), [2, 3, 4])
    a.c4(3, 1); a.raw(0x23 | 3 << 8 | 3 << 12, T('[I')); a.c16(4, 17); a.c4(0, 0); a.raw(0x4b | 4 << 8, 3 | 0 << 8); a.inv(0x6e, SETK, [b, 2, 3])
def gen(title, cam, streams, steps, dcg):
    # streams: (field, w, h, fmt, maxImages, gpu, physical id or None); steps: (label, zoom or None, [stream idx], ms)
    a = A(); a.L('t0')
    logc(a, '\n\n== ' + title, 0, 15)
    a.c16(1, 40); a.c4(2, 1); a.inv(0x6e, M(W, 'setKey', '(II)V'), [15, 1, 2]); sleep(a, 150, 0)
    ig(a, 0x54, 0, 15, 'act'); a.inv(0x6e, M(ACT, 'getMainExecutor', '()' + EXE), [0]); a.mro(0); ip(a, 0x5b, 0, 15, 'ex')
    mark(a, 15)
    a.t21(0x22, 0, T(LBQ)); a.inv(0x70, M(LBQ, '<init>', '()V'), [0])
    ig(a, 0x54, 1, 15, 'act'); a.cs(2, S('camera')); a.inv(0x6e, GETSYS, [1, 2]); a.mro(1); a.t21(0x1f, 1, T(CM))
    a.cs(2, S(str(cam))); ig(a, 0x54, 3, 15, 'ex')
    a.t21(0x22, 4, T(D)); a.inv(0x70, M(D, '<init>', '(' + LBQ + ')V'), [4, 0]); ip(a, 0x5b, 0, 15, 'dq')
    a.inv(0x6e, M(CM, 'openCamera', '(' + STR + EXE + DSC + ')V'), [1, 2, 3, 4])
    a.raw(0x16 | 5 << 8, 5000); a.raw(0x62 | 7 << 8, MS); a.inv(0x6e, POLL, [0, 5, 6, 7]); a.mro(8)
    a.iof(9, 8, T(CD)); a.b21(0x38, 9, 'openfail'); a.t21(0x1f, 8, T(CD)); ip(a, 0x5b, 8, 15, 'dev')
    logc(a, '\n   camera ' + str(cam) + ' opened in ', 0, 15); a.inv(0x6e, EL, [15]); logc(a, ' ms', 0, 15)
    for fld, w, h, fmt, mx, gpu, ph in streams:
        a.c16(0, w); a.c16(1, h); a.c16(2, fmt); a.c4(3, mx)
        if gpu: a.raw(0x17 | 4 << 8, 0, 0x100); a.invr(0x77, NEWIU, 0, 6)
        else: a.inv(0x71, NEWI, [0, 1, 2, 3])
        a.mro(6); ip(a, 0x5b, 6, 15, fld)
    a.t21(0x22, 6, T(AL)); a.inv(0x70, M(AL, '<init>', '()V'), [6])
    for fld, w, h, fmt, mx, gpu, ph in streams:
        ig(a, 0x54, 0, 15, fld); a.inv(0x6e, GSURF, [0]); a.mro(1)
        a.t21(0x22, 2, T(OC)); a.inv(0x70, M(OC, '<init>', '(' + SURF + ')V'), [2, 1])
        if ph is not None: a.cs(3, S(str(ph))); a.inv(0x6e, M(OC, 'setPhysicalCameraId', '(' + STR + ')V'), [2, 3])
        a.inv(0x6e, M(AL, 'add', '(' + OBJ + ')Z'), [6, 2])
    desc = ', '.join('%s %dx%d fmt %d%s' % (f, w, h, fm, (' -> physical %s' % ph) if ph is not None else '') for f, w, h, fm, mx, gp, ph in streams)
    logc(a, '\n   streams: ' + desc + (' | DCG: forceSensorMode 17 as session parameter and on every request' if dcg else ''), 0, 15)
    a.t21(0x22, 8, T(LBQ)); a.inv(0x70, M(LBQ, '<init>', '()V'), [8])
    a.t21(0x22, 9, T(SS)); a.inv(0x70, M(SS, '<init>', '(' + LBQ + ')V'), [9, 8])
    a.t21(0x22, 10, T(SC)); a.c4(11, 0); ig(a, 0x54, 12, 15, 'ex')
    a.inv(0x70, M(SC, '<init>', '(I' + LIST + EXE + SSC + ')V'), [10, 11, 6, 12, 9])
    if dcg:
        ig(a, 0x54, 0, 15, 'dev'); a.c4(1, 1); a.inv(0x6e, CREQ, [0, 1]); a.mro(1); set17(a, 1)
        a.inv(0x6e, BUILD, [1]); a.mro(1); a.inv(0x6e, M(SC, 'setSessionParameters', '(' + CRQ + ')V'), [10, 1])
    mark(a, 15); ig(a, 0x54, 0, 15, 'dev'); a.inv(0x6e, M(CD, 'createCaptureSession', '(' + SC + ')V'), [0, 10])
    a.raw(0x16 | 12 << 8, 8000); a.raw(0x62 | 14 << 8, MS); a.inv(0x6e, POLL, [8, 12, 13, 14]); a.mro(11)
    logc(a, '\n   configure (', 0, 15); a.inv(0x6e, EL, [15]); logc(a, ' ms): ', 0, 15)
    a.iof(12, 11, T(CCS)); a.b21(0x38, 12, 'cfail'); a.t21(0x1f, 11, T(CCS)); ip(a, 0x5b, 11, 15, 'ses'); logc(a, 'OK', 0, 15)
    for si, (lab, zoom, tg, ms) in enumerate(steps):
        for k in range(4):
            a.c4(0, 0); ip(a, 0x59, 0, 15, 'n%d' % k); ip(a, 0x59, 0, 15, 'f%d' % k)
        ig(a, 0x54, 0, 15, 'dev'); a.c4(1, 1); a.inv(0x6e, CREQ, [0, 1]); a.mro(1)
        for k in tg:
            ig(a, 0x54, 2, 15, streams[k][0]); a.inv(0x6e, GSURF, [2]); a.mro(2); a.inv(0x6e, ADDT, [1, 2])
        if dcg: set17(a, 1)
        if zoom is not None:
            a.raw(0x62 | 2 << 8, F(CRQ, 'CONTROL_ZOOM_RATIO', CRK)); a.c32(3, fbits(zoom))
            a.inv(0x71, M('Ljava/lang/Float;', 'valueOf', '(F)Ljava/lang/Float;'), [3]); a.mro(3); a.inv(0x6e, SETK, [1, 2, 3])
        a.inv(0x6e, BUILD, [1]); a.mro(1)
        a.t21(0x22, 5, T(LBQ)); a.inv(0x70, M(LBQ, '<init>', '()V'), [5]); ip(a, 0x5b, 5, 15, 'rq')
        a.t21(0x22, 6, T(RC)); a.inv(0x70, M(RC, '<init>', '(' + LBQ + ')V'), [6, 5])
        for k in range(len(streams)):                                # flush frames of the previous step
            for _ in range(3): ig(a, 0x54, 0, 15, streams[k][0]); a.inv(0x6e, GRAB, [15, 0])
        ig(a, 0x54, 2, 15, 'ses'); ig(a, 0x54, 4, 15, 'ex'); mark(a, 15, 8)
        a.inv(0x6e, M(CCS, 'setSingleRepeatingRequest', '(' + CRQ + EXE + CBK + ')I'), [2, 1, 4, 6])
        L = 'lp%d' % si; a.L(L)
        for k in range(len(streams)):
            ig(a, 0x54, 0, 15, streams[k][0]); a.inv(0x6e, GRAB, [15, 0]); a.mr(1); a.b21(0x38, 1, 'sk%d_%d' % (si, k))
            ig(a, 0x52, 2, 15, 'n%d' % k); a.raw(0xd8 | 2 << 8, 2 | 1 << 8); ip(a, 0x59, 2, 15, 'n%d' % k)
            ig(a, 0x52, 2, 15, 'f%d' % k); a.b21(0x39, 2, 'sk%d_%d' % (si, k)); el_int(a, 2, 8); ip(a, 0x59, 2, 15, 'f%d' % k)
            a.L('sk%d_%d' % (si, k))
        sleep(a, 8, 0)
        el_int(a, 2, 8); a.c16(3, ms); a.b22(0x34, 2, 3, L)          # if-lt elapsed < ms -> loop
        logc(a, '\n   step ' + lab + ': frames/first-ms', 0, 15)
        for k in range(len(streams)):
            logc(a, ' ' + streams[k][0] + '=', 0, 15); ig(a, 0x52, 0, 15, 'n%d' % k); logi(a, 0, 15)
            logc(a, '/', 0, 15); ig(a, 0x52, 0, 15, 'f%d' % k); logi(a, 0, 15)
        a.c4(6, 0); a.c4(7, 0)                                           # drain results: v6 count, v7 last TCR
        a.L('dr%d' % si); ig(a, 0x54, 0, 15, 'rq'); a.inv(0x6e, M(LBQ, 'poll', '()' + OBJ), [0]); a.mro(8); a.b21(0x38, 8, 'de%d' % si)
        a.iof(9, 8, T(TCR)); a.b21(0x38, 9, 'dr%d' % si); a.raw(0x07 | 7 << 8 | 8 << 12); a.raw(0xd8 | 6 << 8, 6 | 1 << 8); a.go('dr%d' % si)
        a.L('de%d' % si); logc(a, ' | results=', 0, 15); logi(a, 6, 15); a.b21(0x38, 7, 'nr%d' % si); a.t21(0x1f, 7, T(TCR))
        for lab2, key in ((' active=', 'LOGICAL_MULTI_CAMERA_ACTIVE_PHYSICAL_ID'), (' zoom=', 'CONTROL_ZOOM_RATIO'), (' et=', 'SENSOR_EXPOSURE_TIME'), (' iso=', 'SENSOR_SENSITIVITY')):
            logc(a, lab2, 0, 15); a.raw(0x62 | 8 << 8, F('Landroid/hardware/camera2/CaptureResult;', key, 'Landroid/hardware/camera2/CaptureResult$Key;'))
            a.inv(0x6e, M('Landroid/hardware/camera2/CaptureResult;', 'get', '(Landroid/hardware/camera2/CaptureResult$Key;)' + OBJ), [7, 8]); a.mro(8); a.inv(0x6e, LOGO, [15, 8])
        logc(a, ' black=', 0, 15); a.raw(0x62 | 8 << 8, F('Landroid/hardware/camera2/CaptureResult;', 'SENSOR_DYNAMIC_BLACK_LEVEL', 'Landroid/hardware/camera2/CaptureResult$Key;'))
        a.inv(0x6e, M('Landroid/hardware/camera2/CaptureResult;', 'get', '(Landroid/hardware/camera2/CaptureResult$Key;)' + OBJ), [7, 8]); a.mro(8)
        a.iof(9, 8, T('[F')); a.b21(0x38, 9, 'nr%d' % si); a.t21(0x1f, 8, T('[F')); a.c4(9, 0); a.raw(0x44 | 9 << 8, 8 | 9 << 8)
        a.inv(0x71, M('Ljava/lang/Float;', 'valueOf', '(F)Ljava/lang/Float;'), [9]); a.mro(9); a.inv(0x6e, LOGO, [15, 9])
        a.L('nr%d' % si); a.inv(0x6e, SAVE, [15])
    a.go('fin')
    a.L('cfail'); a.inv(0x6e, LOGO, [15, 11]); a.go('fin')
    a.L('openfail'); logc(a, '\n   open FAILED: ', 0, 15); a.inv(0x6e, LOGO, [15, 8]); a.go('fin')
    a.L('t1')
    a.L('h'); a.raw(0x0d | 0 << 8); logc(a, '\n   EXCEPTION: ', 1, 15); a.inv(0x6e, LOGO, [15, 0])
    a.L('fin')
    for fld in ('ses', 'dev'):
        ig(a, 0x54, 0, 15, fld); a.inv(0x6e, CLOSE, [15, 0]); a.c4(0, 0); ip(a, 0x5b, 0, 15, fld)
    a.inv(0x6e, M(W, 'waitClosed', '()V'), [15])
    for fld in ('rr', 'yr', 'pr', 'r4'):
        ig(a, 0x54, 0, 15, fld); a.inv(0x6e, CLOSE, [15, 0]); a.c4(0, 0); ip(a, 0x5b, 0, 15, fld)
    a.c16(1, 40); a.c4(2, 0); a.inv(0x6e, M(W, 'setKey', '(II)V'), [15, 1, 2]); sleep(a, 1000, 0)
    a.raw(0x0e)
    w_ = a.done(); return (16, 1, 6, w_, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])
YUV = ('yr', 320, 240, 0x23, 4, False, None)
SW = [YUV, ('rr', 4080, 3064, 0x20, 3, True, 3), ('pr', 4080, 3072, 0x20, 3, True, 5), ('r4', 4096, 3072, 0x20, 3, True, 4)]
ZS = [('1.0x', 1.0, [0, 1, 2, 3], 1500), ('2.5x', 2.5, [0, 1, 2, 3], 1500), ('0.6x', 0.6, [0, 1, 2, 3], 1500),
      ('1.0x again', 1.0, [0, 1, 2, 3], 1500), ('3.0x', 3.0, [0, 1, 2, 3], 1500), ('1.0x end', 1.0, [0, 1, 2, 3], 1500)]
ZSW = [('zsw1', 'Z1 logical 0: ONE session, YUV + RAW bound to 3 / 5 / 4, zoom steps (which stream gets frames, switch time)', 0, SW, ZS, False),
       ('zsw2', 'Z2 same with DCG (forceSensorMode 17 session + request)', 0, SW, ZS, True),
       ('zsw3', 'Z3 colour camera 7: YUV 320x240 preview only', 7, [YUV], [('YUV', None, [0], 2000)], False),
       ('zsw4', 'Z4 colour camera 7: YUV, then YUV + RAW16 1440x900 repeating', 7, [YUV, ('rr', 1440, 900, 0x20, 3, True, None)],
        [('YUV', None, [0], 1500), ('YUV+RAW', None, [0, 1], 2000)], False)]
c_zsw = {n: gen(tt, cam, st, sp, dcg) for n, tt, cam, st, sp, dcg in ZSW}
# run(): v15 this
X = 2 | 8 | 16 | 32 | 128       # full Xenius/RawR sequence
NOSM = 64
DCG = 128                      # YUV 320x240 companion + 1.5 s AE warm-up, then the still (auto exposure)
VARIANTS = [(1, 3, -1, 8192, 6144, 3, X),            # control: physical main 50 MP
            (2, 0, 3, 8192, 6144, 3, X & ~16),        # logical -> 3, 50 MP, no decision frame
            (3, 0, -1, 8192, 6144, 3, X)]             # logical, RAW not bound, 50 MP
a = A()
ig(a, 0x52, 0, 15, 'mode'); a.b21(0x38, 0, 'work')
ig(a, 0x54, 1, 15, 'act'); a.raw(0x54 | 1 << 8 | 1 << 12, fTV); ig(a, 0x54, 2, 15, 'text')
a.inv(0x6e, M(TV, 'setText', '(Ljava/lang/CharSequence;)V'), [1, 2]); a.raw(0x0e)
a.L('work'); a.L('t0')
logc(a, 'Xenius X300 Ultra LOGICAL camera probe 2: lens switching by zoom in ONE logical session (plain + DCG), colour camera 7 gently, 50 MP retries on logical 0\nmodel=', 0, 15)
a.raw(0x62 | 0 << 8, F('Landroid/os/Build;', 'MODEL', STR)); a.inv(0x6e, LOG, [15, 0])
logc(a, ' build=', 0, 15); a.raw(0x62 | 0 << 8, F('Landroid/os/Build;', 'DISPLAY', STR)); a.inv(0x6e, LOG, [15, 0])
logc(a, ' sdk=', 0, 15); a.raw(0x60 | 0 << 8, F('Landroid/os/Build$VERSION;', 'SDK_INT', 'I')); logi(a, 0, 15)
a.cs(0, S('\nall vivo keys at start (not -1 / -999):')); a.inv(0x6e, M(W, 'dumpKeys', '(' + STR + ')V'), [15, 0])
logc(a, '\nkeys at start: key1=', 0, 15)
for k, lab in ((1, None), (33, ' key33='), (40, ' key40=')):
    if lab: logc(a, lab, 0, 15)
    a.c16(1, k); a.inv(0x6e, GETK, [15, 1]); a.mr(0); logi(a, 0, 15)
logc(a, '\nRecipe = Xenius 423 / RawR: session keys, YUV 320x240 companion + RAW16 50 MP, 1.5 s AE warm-up on the YUV, decision frame (preview, YUV only, ui_module 74) waited for, then the still (still keys + forceSensorMode int[] + manual 30 ms ISO 800). 64 = no forceSensorMode. key40=1 in every test (restored after)', 0, 15)
a.inv(0x6e, M(W, 'loadNat', '()V'), [15]); a.inv(0x6e, SAVE, [15])
for _n, *_r in ZSW:
    a.inv(0x6e, M(W, _n, '()V'), [15]); a.inv(0x6e, SAVE, [15])
for idx, cam, phy, w, h, sm, fl in VARIANTS:
    for fld, v in (('idx', idx), ('cam', cam), ('phy', phy), ('w', w), ('h', h), ('sm', sm), ('fl', fl)):
        a.c16(0, v); ip(a, 0x59, 0, 15, fld)
    a.inv(0x6e, TEST, [15]); a.inv(0x6e, SAVE, [15])
logc(a, '\n\nDONE. Please send Download/x96logical2.txt and the x96logical2_T*.raw files.', 0, 15)
a.L('t1'); a.go('post')
a.L('h'); a.raw(0x0d | 0 << 8); logc(a, '\nFATAL: ', 1, 15); a.inv(0x6e, LOGO, [15, 0])
a.L('post'); a.inv(0x6e, SAVE, [15])
ig(a, 0x54, 0, 15, 'sb'); a.inv(0x6e, M(SB, 'toString', '()' + STR), [0]); a.mro(0)
ig(a, 0x54, 1, 15, 'act'); a.t21(0x22, 2, T(W)); a.c4(3, 1); a.inv(0x70, M(W, '<init>', '(' + P + 'I' + STR + ')V'), [2, 1, 3, 0])
a.inv(0x6e, M(ACT, 'runOnUiThread', '(' + RUN + ')V'), [1, 2]); a.raw(0x0e)
w_ = a.done(); c_run = (16, 1, 4, w_, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

g.cls(W, OBJ, 0x1,
      [('<init>', '(' + P + 'I' + STR + ')V', 0x10001, c_winit)],
      [('run', '()V', 0x1, c_run), ('test', '()V', 0x1, c_test), ('log', '(' + STR + ')V', 0x1, c_log), ('logI', '(I)V', 0x1, c_logi),
       ('logJ', '(J)V', 0x1, c_logj), ('logO', '(' + OBJ + ')V', 0x1, c_logo), ('getKey', '(I)I', 0x1, c_getk),
       ('setKey', '(II)V', 0x1, c_setk), ('dumpKeys', '(' + STR + ')V', 0x1, c_dumpk), ('close', '(' + OBJ + ')V', 0x1, c_close), ('pump', '(I)I', 0x1, c_pump),
       ('save', '()V', 0x1, c_save), ('saveBin', '(' + STR + '[B)V', 0x1, c_saveb), ('el', '()V', 0x1, c_el),
       ('mean', '(' + BB + 'III)I', 0x1, c_mean), ('analyze', '(' + IMG + ')V', 0x1, c_ana), ('anaHB', '(' + IMG + ')V', 0x1, c_anahb), ('memMB', '()I', 0x1, c_mem), ('planeTest', '(' + IMG + ')V', 0x1, c_plane),
       ('loadNat', '()V', 0x1, c_loadnat), ('waitClosed', '()V', 0x1, c_waitc), ('tryChars', '()Z', 0x1, c_tryc), ('avail', '()V', 0x1, c_avail),
       ('grab', '(' + IR + ')I', 0x1, c_grab)] + [(n, '()V', 0x1, c_zsw[n]) for n, *_r in ZSW] + [
       ('nat', '(' + HB + '[I[B[B)I', 0x101, None)],
      ifaces=[RUN], ifields=W_FIELDS)
g.cls(P, ACT, 0x1, [('<init>', '()V', 0x10001, c_pinit)],
      [('onCreate', '(Landroid/os/Bundle;)V', 0x4, c_create), ('onRequestPermissionsResult', '(I[' + STR + '[I)V', 0x1, c_perm),
       ('go', '()V', 0x1, c_go)], ifields=[('tv', TV)])
dex = g.build()
import struct
sys.path.insert(0, os.path.join(HERE, '../../rebuild/X96_274')); from dex import Dex as _Dex, FMT as _FMT, LEN as _LEN
open('/tmp/xl2_chk.dex', 'wb').write(dex); _d = _Dex('/tmp/xl2_chk.dex')
for _mi, _off in _d.code.items():
    _r, _i, _o, _t, _, _n = struct.unpack_from('<HHHHII', _d.b, _off); _w = struct.unpack_from('<%dH' % _n, _d.b, _off + 16); _k = 0
    while _k < _n:
        _op = _w[_k] & 255
        if _op == 0 and _w[_k] in (0x100, 0x200, 0x300): break
        _c = _w[_k] >> 12 if 0x6e <= _op <= 0x72 or _op == 0x24 else _w[_k] >> 8 if 0x74 <= _op <= 0x78 or _op == 0x25 else 0
        assert _c <= _o, ('outs too small', _d.mname(_mi), _k, _c, _o)
        _k += _LEN[_FMT[_op]]
print('outs scan PASS', len(_d.code), 'methods')
import subprocess
NAT = os.path.join(HERE, '../x200u_probe/native'); STUB = '/tmp/x200stub'; os.makedirs(STUB, exist_ok=True); T29 = '--target=aarch64-linux-android29'
for lib, src in (('libandroid.so', 'stub_android.c'), ('libnativewindow.so', 'stub_nativewindow.c')):
    subprocess.run(['clang', T29, '-shared', '-nostdlib', '-fPIC', '-fuse-ld=lld', '-Wl,-soname,' + lib, '-o', os.path.join(STUB, lib), os.path.join(NAT, src)], check=True)
so = '/tmp/libx200p.so'
subprocess.run(['clang', T29, '-O2', '-fPIC', '-ffreestanding', '-fno-builtin', '-nostdlib', '-shared', '-fuse-ld=lld', '-fvisibility=hidden',
                '-Wl,-soname,libx200p.so', '-Wl,-z,now', '-Wl,--hash-style=both', '-Wl,-z,max-page-size=16384', '-s', '-o', so,
                os.path.join(NAT, 'x200p4.c'), '-L' + STUB, '-landroid', '-lnativewindow'], check=True)
open('/tmp/xl2_classes.dex', 'wb').write(dex)
out = os.environ.get('OUT', '/tmp/X96_LOGICALPROBE2_UNSIGNED.apk')
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr('AndroidManifest.xml', axml('com.xenius.logicalprobe2', 'X300U Logical Probe 2'))
    z.writestr('classes.dex', dex)
    z.write(so, 'lib/arm64-v8a/libx200p.so')
print(out, len(dex))
