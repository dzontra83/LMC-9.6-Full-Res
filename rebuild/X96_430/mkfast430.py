"""X96_430 classes7.dex: Lcamera_fast_restart; - lens switch without killing the app (MSL "lens restart mode" idea).

LMC's lens button (classes4 Lmod/lens/mdmitriev/AuxButtonsLayout$1;->onRestart) refuses while a photo is processing
(Lmod/add;->hdr_processing != 0, toast) and otherwise sleeps 500 ms, relaunches CameraActivity and calls System.exit(0).
MSL R265 (Chunsuke) has a second mode, CameraActivity.ReInit(): onPause / onStop / onStart / onResume on the running
activity, after clearing GCam's cached back-camera choice (Lhco;->g, which MSL turned into a static; here it is an
instance field, found by a bounded reflection walk from the activity).

classes4 onRestart is rewritten in place to call camera_fast_restart.onRestart() by reflection (only method ids and
strings classes4 already has). This class:
  - x96_lens430_on.txt (acquire.flag154: Download marker) not set -> the original LMC behaviour, unchanged;
  - set -> soft switch: activity from AuxButtonsLayout.GetInstance.getContext(), Lhco.g = false on the instance found,
    then the four lifecycle calls (virtual: CameraActivity's own onStop / onStart run, incl. Xenius' exit / resume
    hooks). No hdr_processing check: GCam's ProcessingService keeps merging in the same process.
  - any exception -> X96_430 log line and the original LMC behaviour.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../tools/dex'))
from xasm import DexGen, A

g = DexGen(); M = g.M; S = g.S; T = g.T; F = g.Fd
C = 'Lcamera_fast_restart;'
OBJ = 'Ljava/lang/Object;'; STR = 'Ljava/lang/String;'; CLS = 'Ljava/lang/Class;'; SB = 'Ljava/lang/StringBuilder;'
ACT = 'Landroid/app/Activity;'; CW = 'Landroid/content/ContextWrapper;'; CTX = 'Landroid/content/Context;'
FLD = 'Ljava/lang/reflect/Field;'; METH = 'Ljava/lang/reflect/Method;'; AL = 'Ljava/util/ArrayList;'; IHM = 'Ljava/util/IdentityHashMap;'
AUX = 'Lmod/lens/mdmitriev/AuxButtonsLayout;'; PLUS = 'Lmod/lens/mdmitriev/plus;'; INTENT = 'Landroid/content/Intent;'
CAMACT = 'Lcom/google/android/apps/camera/legacy/app/activity/main/CameraActivity;'
LG = M('Lacquire;', 'lg', '(' + STR + ')V'); FLAG = M('Lacquire;', 'flag154', '(' + STR + ')Z')
UPT = M('Landroid/os/SystemClock;', 'uptimeMillis', '()J')
SB_INIT = M(SB, '<init>', '()V'); SBS = M(SB, 'append', '(' + STR + ')' + SB); SBI = M(SB, 'append', '(I)' + SB)
SBO = M(SB, 'append', '(' + OBJ + ')' + SB); SBJ = M(SB, 'append', '(J)' + SB); SBT = M(SB, 'toString', '()' + STR)
HCO = M(C, 'hco', '(' + OBJ + ')I'); LEGACY = M(C, 'legacy', '()V')


def logs(a, parts, sb=10, t=11):
    """lg(concat(parts)); parts: str or ('i', reg) / ('o', reg) / ('j', reg). Uses v sb, v t."""
    a.t21(0x22, sb, T(SB)); a.inv(0x70, SB_INIT, [sb])
    for p in parts:
        if isinstance(p, str): a.cs(t, S(p)); a.inv(0x6e, SBS, [sb, t])
        elif p[0] == 'i': a.inv(0x6e, SBI, [sb, p[1]])
        elif p[0] == 'j': a.inv(0x6e, SBJ, [sb, p[1], p[1] + 1])
        else: a.inv(0x6e, SBO, [sb, p[1]])
    a.inv(0x6e, SBT, [sb]); a.mro(sb); a.inv(0x71, LG, [sb])


# ---- legacy()V: LMC's original onRestart, verbatim semantics ----
a = A()
a.raw(0x60 | 0 << 8, F('Lmod/add;', 'hdr_processing', 'I')); a.b21(0x39, 0, 'toast')          # sget; if-nez
a.raw(0x16 | 0 << 8, 500); a.inv(0x71, M('Ljava/lang/Thread;', 'sleep', '(J)V'), [0, 1])
a.inv(0x71, M('Landroid/app/AppGlobals;', 'getInitialApplication', '()Landroid/app/Application;'), []); a.mro(0)
a.inv(0x6e, M('Landroid/app/Application;', 'getPackageName', '()' + STR), [0]); a.mro(1); a.c4(2, 0)
a.inv(0x6e, M('Landroid/app/Application;', 'createPackageContext', '(' + STR + 'I)' + CTX), [0, 1, 2]); a.mro(2)
a.t21(0x22, 0, T(INTENT)); a.t21(0x1c, 1, T(CAMACT)); a.inv(0x70, M(INTENT, '<init>', '(' + CTX + CLS + ')V'), [0, 2, 1])
a.c32(1, 32768); a.inv(0x6e, M(INTENT, 'addFlags', '(I)' + INTENT), [0, 1])
a.c32(1, 0x10000000); a.inv(0x6e, M(INTENT, 'addFlags', '(I)' + INTENT), [0, 1])
a.inv(0x71, M(PLUS, 'GetEachModeIndividually', '(' + INTENT + ')V'), [0])
a.inv(0x6e, M(CTX, 'startActivity', '(' + INTENT + ')V'), [2, 0])
a.c4(0, 0); a.inv(0x71, M('Ljava/lang/System;', 'exit', '(I)V'), [0]); a.raw(0x0e)
a.L('toast'); a.c32(0, 2132019185); a.inv(0x71, M(PLUS, 'Toast', '(I)V'), [0]); a.raw(0x0e)
c_legacy = (3, 0, 3, a.done())

# ---- hco(Object act)I: breadth-first walk over instance fields (GCam / app classes only), reset Lhco;->g ----
# v15 = act (arg). returns objects scanned (>= 0) when found, -scanned - 1 when not found, -100000 on exception
a = A(); a.L('t0')
a.t21(0x22, 0, T(AL)); a.inv(0x70, M(AL, '<init>', '()V'), [0])                 # v0 list
a.t21(0x22, 1, T(IHM)); a.inv(0x70, M(IHM, '<init>', '()V'), [1])               # v1 seen
a.inv(0x6e, M(AL, 'add', '(' + OBJ + ')Z'), [0, 15]); a.inv(0x6e, M(IHM, 'put', '(' + OBJ + OBJ + ')' + OBJ), [1, 15, 15])
a.c4(2, 0)                                                                      # v2 i
a.L('loop')
a.inv(0x6e, M(AL, 'size', '()I'), [0]); a.mr(3); a.b22(0x35, 2, 3, 'nf')        # if i >= size
a.c16(3, 6000); a.b22(0x35, 2, 3, 'nf')                                         # cap
a.inv(0x6e, M(AL, 'get', '(I)' + OBJ), [0, 2]); a.mro(4); a.raw(0xd8 | 2 << 8, 2 | 1 << 8)   # v4 = o; i++
a.inv(0x6e, M(OBJ, 'getClass', '()' + CLS), [4]); a.mro(5)                      # v5 class
a.inv(0x6e, M(CLS, 'getName', '()' + STR), [5]); a.mro(6)
a.cs(7, S('hco')); a.inv(0x6e, M(STR, 'equals', '(' + OBJ + ')Z'), [6, 7]); a.mr(7); a.b21(0x39, 7, 'found')
a.c16(7, ord('.')); a.inv(0x6e, M(STR, 'indexOf', '(I)I'), [6, 7]); a.mr(7); a.b21(0x3a, 7, 'expand')   # no '.' -> GCam class
a.cs(7, S('com.google.android.apps.camera')); a.inv(0x6e, M(STR, 'startsWith', '(' + STR + ')Z'), [6, 7]); a.mr(7)
a.b21(0x38, 7, 'loop')
a.L('expand')                                                                   # v5 = k
a.L('kloop'); a.b21(0x38, 5, 'loop')
a.inv(0x6e, M(CLS, 'getName', '()' + STR), [5]); a.mro(6)
for pre in ('android.', 'androidx.', 'java.', 'kotlin.'):
    a.cs(7, S(pre)); a.inv(0x6e, M(STR, 'startsWith', '(' + STR + ')Z'), [6, 7]); a.mr(7); a.b21(0x39, 7, 'loop')
a.inv(0x6e, M(CLS, 'getDeclaredFields', '()[' + FLD), [5]); a.mro(8); a.raw(0x21 | 9 << 8 | 8 << 12); a.c4(10, 0)   # v8 fields, v9 len, v10 j
a.L('floop'); a.b22(0x35, 10, 9, 'next')
a.raw(0x46 | 11 << 8, 8 | 10 << 8); a.raw(0xd8 | 10 << 8, 10 | 1 << 8)          # v11 = f; j++
a.inv(0x6e, M(FLD, 'getModifiers', '()I'), [11]); a.mr(12); a.raw(0xdd | 12 << 8, 12 | 8 << 8); a.b21(0x39, 12, 'floop')   # static
a.inv(0x6e, M(FLD, 'getType', '()' + CLS), [11]); a.mro(12); a.inv(0x6e, M(CLS, 'isPrimitive', '()Z'), [12]); a.mr(12); a.b21(0x39, 12, 'floop')
a.c4(12, 1); a.inv(0x6e, M('Ljava/lang/reflect/AccessibleObject;', 'setAccessible', '(Z)V'), [11, 12])
a.inv(0x6e, M(FLD, 'get', '(' + OBJ + ')' + OBJ), [11, 4]); a.mro(12); a.b21(0x38, 12, 'floop')
a.inv(0x6e, M(IHM, 'containsKey', '(' + OBJ + ')Z'), [1, 12]); a.mr(13); a.b21(0x39, 13, 'floop')
a.inv(0x6e, M(IHM, 'put', '(' + OBJ + OBJ + ')' + OBJ), [1, 12, 12]); a.inv(0x6e, M(AL, 'add', '(' + OBJ + ')Z'), [0, 12]); a.go('floop')
a.L('next'); a.inv(0x6e, M(CLS, 'getSuperclass', '()' + CLS), [5]); a.mro(5); a.go('kloop')
a.L('found')
a.cs(6, S('g')); a.inv(0x6e, M(CLS, 'getDeclaredField', '(' + STR + ')' + FLD), [5, 6]); a.mro(6)
a.c4(7, 1); a.inv(0x6e, M('Ljava/lang/reflect/AccessibleObject;', 'setAccessible', '(Z)V'), [6, 7])
a.c4(7, 0); a.inv(0x6e, M(FLD, 'setBoolean', '(' + OBJ + 'Z)V'), [6, 4, 7])
a.raw(0x0f | 2 << 8)
a.L('nf'); a.raw(0x7b | 2 << 8 | 2 << 12); a.raw(0xd8 | 2 << 8, 2 | (-1 & 0xff) << 8); a.raw(0x0f | 2 << 8)   # neg; -1
a.L('t1')
a.L('h'); a.raw(0x0d | 0 << 8); a.c32(0, -100000); a.raw(0x0f | 0 << 8)
w = a.done(); c_hco = (16, 1, 3, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

# ---- onRestart()V ----
a = A(); a.L('t0')
a.cs(0, S('x96_lens430_on.txt')); a.inv(0x71, FLAG, [0]); a.mr(0); a.b21(0x38, 0, 'old')
a.raw(0x62 | 1 << 8, F(AUX, 'GetInstance', AUX)); a.b21(0x38, 1, 'nolay')
a.inv(0x6e, M('Landroid/view/View;', 'getContext', '()' + CTX), [1]); a.mro(1)
a.L('unw'); a.iof(2, 1, T(ACT)); a.b21(0x39, 2, 'act')
a.iof(2, 1, T(CW)); a.b21(0x38, 2, 'noact'); a.t21(0x1f, 1, T(CW))
a.inv(0x6e, M(CW, 'getBaseContext', '()' + CTX), [1]); a.mro(1); a.go('unw')
a.L('act'); a.t21(0x1f, 1, T(ACT))
a.inv(0x71, UPT, []); a.mrw(12)                                                   # v12:v13 t0
a.raw(0x60 | 3 << 8, F('Lmod/add;', 'hdr_processing', 'I'))                       # v3 processing flag (logged)
a.inv(0x71, HCO, [1]); a.mr(4)                                                    # v4 hco result
for name in ('onPause', 'onStop', 'onStart', 'onResume'):
    a.t21(0x1c, 5, T(ACT)); a.cs(6, S(name)); a.c4(7, 0)
    a.inv(0x6e, M(CLS, 'getDeclaredMethod', '(' + STR + '[' + CLS + ')' + METH), [5, 6, 7]); a.mro(5)
    a.c4(6, 1); a.inv(0x6e, M('Ljava/lang/reflect/AccessibleObject;', 'setAccessible', '(Z)V'), [5, 6])
    a.c4(7, 0); a.inv(0x6e, M(METH, 'invoke', '(' + OBJ + '[' + OBJ + ')' + OBJ), [5, 1, 7])
a.inv(0x71, UPT, []); a.mrw(8); a.raw(0xbc | 8 << 8 | 12 << 12)                   # v8:v9 = ms
logs(a, ['X96_430 lens soft switch (no app restart): processing=', ('i', 3), ' hco=', ('i', 4),
         ' (>=0: GCam back-camera cache reset after that many objects; <0: not found) ', ('j', 8), ' ms'])
a.raw(0x0e)
a.L('nolay'); logs(a, ['X96_430 no AuxButtonsLayout instance: LMC restart']); a.go('old')
a.L('noact'); logs(a, ['X96_430 no Activity behind the lens buttons: LMC restart']); a.go('old')
a.L('t1')
a.L('h'); a.raw(0x0d | 0 << 8); logs(a, ['X96_430 soft switch failed, LMC restart: ', ('o', 0)])
a.L('old'); a.inv(0x71, LEGACY, []); a.raw(0x0e)
w = a.done(); c_on = (14, 0, 4, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

g.cls(C, OBJ, 0x1, [('onRestart', '()V', 0x9, c_on), ('hco', '(' + OBJ + ')I', 0x9, c_hco), ('legacy', '()V', 0x9, c_legacy)])
dex = g.build()
out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/classes7.dex'
open(out, 'wb').write(dex)
print(out, len(dex))
