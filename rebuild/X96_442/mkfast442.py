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
HCO = M(C, 'hco', '(' + OBJ + ')' + STR); LEGACY = M(C, 'legacy', '()V')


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
a.t21(0x1f, 15, T(ACT)); a.inv(0x6e, M(ACT, 'getApplication', '()Landroid/app/Application;'), [15]); a.mro(3)
a.b21(0x38, 3, 'noapp'); a.inv(0x6e, M(AL, 'add', '(' + OBJ + ')Z'), [0, 3]); a.inv(0x6e, M(IHM, 'put', '(' + OBJ + OBJ + ')' + OBJ), [1, 3, 3])
a.L('noapp')
a.c4(2, 0)                                                                      # v2 i
a.t21(0x22, 14, T(AL)); a.inv(0x70, M(AL, '<init>', '()V'), [14])               # v14 hits
a.L('loop')
a.inv(0x6e, M(AL, 'size', '()I'), [0]); a.mr(3); a.b22(0x35, 2, 3, 'nf')        # if i >= size
a.c16(3, 3000); a.b22(0x35, 2, 3, 'nf')
a.inv(0x6e, M(AL, 'size', '()I'), [14]); a.mr(3); a.c4(7, 6); a.b22(0x35, 3, 7, 'nf')          # enough hits                                         # cap
a.inv(0x6e, M(AL, 'get', '(I)' + OBJ), [0, 2]); a.mro(4); a.raw(0xd8 | 2 << 8, 2 | 1 << 8)   # v4 = o; i++
a.inv(0x6e, M(OBJ, 'getClass', '()' + CLS), [4]); a.mro(5)                      # v5 class
a.inv(0x6e, M(CLS, 'getName', '()' + STR), [5]); a.mro(6)
for _i, _nm in enumerate(('hco', 'poi', 'poh')):
    a.cs(7, S(_nm)); a.inv(0x6e, M(STR, 'equals', '(' + OBJ + ')Z'), [6, 7]); a.mr(7); a.b21(0x38, 7, 'nh%d' % _i)
    a.inv(0x6e, M(AL, 'add', '(' + OBJ + ')Z'), [14, 4]); a.L('nh%d' % _i)
COL = 'Ljava/util/Collection;'; MAPI = 'Ljava/util/Map;'
a.iof(7, 4, T(MAPI)); a.b21(0x38, 7, 'nomap'); a.t21(0x1f, 4, T(MAPI))
a.inv(0x72, M(MAPI, 'values', '()' + COL), [4]); a.mro(4); a.go('col')
a.L('nomap'); a.iof(7, 4, T(COL)); a.b21(0x38, 7, 'nocol')
a.L('col'); a.t21(0x1f, 4, T(COL)); a.inv(0x72, M(COL, 'toArray', '()[' + OBJ), [4]); a.mro(8); a.go('arr')
a.L('nocol'); a.iof(7, 4, T('[' + OBJ)); a.b21(0x38, 7, 'noarr'); a.raw(0x07 | 8 << 8 | 4 << 12); a.t21(0x1f, 8, T('[' + OBJ))
a.L('arr'); a.raw(0x21 | 9 << 8 | 8 << 12); a.c4(10, 0)
a.L('aloop'); a.b22(0x35, 10, 9, 'loop'); a.raw(0x46 | 12 << 8, 8 | 10 << 8); a.raw(0xd8 | 10 << 8, 10 | 1 << 8)
a.b21(0x38, 12, 'aloop'); a.inv(0x6e, M(IHM, 'containsKey', '(' + OBJ + ')Z'), [1, 12]); a.mr(13); a.b21(0x39, 13, 'aloop')
a.inv(0x6e, M(IHM, 'put', '(' + OBJ + OBJ + ')' + OBJ), [1, 12, 12]); a.inv(0x6e, M(AL, 'add', '(' + OBJ + ')Z'), [0, 12]); a.go('aloop')
a.L('noarr')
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
a.L('nf'); a.inv(0x71, M(C, 'fix', '(' + AL + ')' + STR), [14]); a.mro(0)
a.t21(0x22, 1, T(SB)); a.inv(0x70, SB_INIT, [1]); a.inv(0x6e, SBO, [1, 0]); a.cs(0, S(' scanned=')); a.inv(0x6e, SBS, [1, 0])
a.inv(0x6e, SBI, [1, 2]); a.inv(0x6e, SBT, [1]); a.mro(0); a.raw(0x11 | 0 << 8)
a.L('t1')
a.L('h'); a.raw(0x0d | 0 << 8); a.inv(0x71, M(STR, 'valueOf', '(' + OBJ + ')' + STR), [0]); a.mro(0); a.raw(0x11 | 0 << 8)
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
a.inv(0x71, HCO, [1]); a.mro(4)                                                   # v4 walk / fix summary
a.inv(0x6e, M(ACT, 'recreate', '()V'), [1])                                     # 436: new activity graph, same process
a.inv(0x71, UPT, []); a.mrw(8); a.raw(0xbc | 8 << 8 | 12 << 12)                   # v8:v9 = ms
logs(a, ['X96_442 lens switch by activity recreate (no app restart): processing=', ('i', 3), ' ', ('o', 4), ' ', ('j', 8), ' ms'])
a.raw(0x0e)
a.L('nolay'); logs(a, ['X96_430 no AuxButtonsLayout instance: LMC restart']); a.go('old')
a.L('noact'); logs(a, ['X96_430 no Activity behind the lens buttons: LMC restart']); a.go('old')
a.L('t1')
a.L('h'); a.raw(0x0d | 0 << 8); logs(a, ['X96_430 soft switch failed, LMC restart: ', ('o', 0)])
a.L('old'); a.inv(0x71, LEGACY, []); a.raw(0x0e)
w = a.done(); c_on = (14, 0, 4, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

# ---- fix(ArrayList hits)String: hco.g = false; back-facing poh.a = poi.a(pnx.b(CurrentLensID())) ----
a = A(); a.L('t0')                                    # v15 hits
a.cs(14, S('-'))                                      # 438: relist result
a.c4(0, 0); a.c4(1, 0); a.c4(2, 0); a.c4(3, 0)        # v0 k, v1 hco count, v2 poh swapped, v3 poi
a.inv(0x6e, M(AL, 'size', '()I'), [15]); a.mr(4)      # v4 n
a.L('l1'); a.b22(0x35, 0, 4, 'd1')
a.inv(0x6e, M(AL, 'get', '(I)' + OBJ), [15, 0]); a.mro(5); a.raw(0xd8 | 0 << 8, 0 | 1 << 8)
a.inv(0x6e, M(OBJ, 'getClass', '()' + CLS), [5]); a.mro(6); a.inv(0x6e, M(CLS, 'getName', '()' + STR), [6]); a.mro(7)
a.cs(8, S('poi')); a.inv(0x6e, M(STR, 'equals', '(' + OBJ + ')Z'), [7, 8]); a.mr(8); a.b21(0x38, 8, 'nhc')
a.raw(0x07 | 3 << 8 | 5 << 12); a.go('l1')
a.L('nhc'); a.cs(8, S('hco')); a.inv(0x6e, M(STR, 'equals', '(' + OBJ + ')Z'), [7, 8]); a.mr(8); a.b21(0x38, 8, 'l1')
a.cs(8, S('g')); a.inv(0x6e, M(CLS, 'getDeclaredField', '(' + STR + ')' + FLD), [6, 8]); a.mro(8)
a.c4(9, 1); a.inv(0x6e, M('Ljava/lang/reflect/AccessibleObject;', 'setAccessible', '(Z)V'), [8, 9])
a.c4(9, 0); a.inv(0x6e, M(FLD, 'setBoolean', '(' + OBJ + 'Z)V'), [8, 5, 9]); a.raw(0xd8 | 1 << 8, 1 | 1 << 8)
a.cs(8, S('n')); a.inv(0x6e, M(CLS, 'getDeclaredField', '(' + STR + ')' + FLD), [6, 8]); a.mro(8)          # 439: poi = hco.n
a.c4(9, 1); a.inv(0x6e, M('Ljava/lang/reflect/AccessibleObject;', 'setAccessible', '(Z)V'), [8, 9])
a.inv(0x6e, M(FLD, 'get', '(' + OBJ + ')' + OBJ), [8, 5]); a.mro(8); a.b21(0x38, 8, 'l1'); a.raw(0x07 | 3 << 8 | 8 << 12); a.go('l1')
a.L('d1')
a.inv(0x71, M('Lmod/lens/LensValue;', 'CurrentLensID', '()' + STR), []); a.mro(10)          # v10 id
a.b21(0x38, 10, 'noprop'); a.inv(0x71, M('Ljava/lang/System;', 'getProperties', '()Ljava/util/Properties;'), []); a.mro(8); a.cs(9, S('GetCurrentLens'))
a.inv(0x72, M('Ljava/util/Map;', 'put', '(' + OBJ + OBJ + ')' + OBJ), [8, 9, 10])          # 433: open hook reads this
a.L('noprop')
a.b21(0x38, 3, 'norl'); a.b21(0x38, 10, 'norl')
a.inv(0x71, M(C, 'relist', '(' + OBJ + STR + ')' + STR), [3, 10]); a.mro(14)              # 438: current lens first in GCam's cached list
a.inv(0x71, M(C, 'gidx', '(' + STR + ')' + STR), [10]); a.mro(8); a.inv(0x6e, M(STR, 'concat', '(' + STR + ')' + STR), [14, 8]); a.mro(14)
a.inv(0x71, M('Ljava/lang/System;', 'getProperties', '()Ljava/util/Properties;'), []); a.mro(11)
a.t21(0x22, 12, T(OBJ)); a.inv(0x70, M(OBJ, '<init>', '()V'), [12]); a.cs(13, S('X96LP441'))
a.inv(0x72, M('Ljava/util/Map;', 'put', '(' + OBJ + OBJ + ')' + OBJ), [11, 13, 12])                     # 441: newest switch token
a.raw(0x60 | 8 << 8, F('Lmod/add;', 'hdr_processing', 'I')); a.b21(0x39, 8, 'lpdef')
a.cs(9, S('now')); a.inv(0x71, M(C, 'lmc', '(' + OBJ + STR + STR + ')' + STR), [3, 10, 9]); a.mro(8)
a.inv(0x6e, M(STR, 'concat', '(' + STR + ')' + STR), [14, 8]); a.mro(14); a.go('norl')
a.L('lpdef')
a.cs(13, S('X96PT')); a.inv(0x72, M('Ljava/util/Map;', 'get', '(' + OBJ + ')' + OBJ), [11, 13]); a.mro(11)   # v11 plan stamp now
a.t21(0x22, 13, T('Lcamera_lens_patch;'))
a.inv(0x70, M('Lcamera_lens_patch;', '<init>', '(' + OBJ + STR + OBJ + OBJ + ')V'), [13, 3, 10, 11, 12])
a.inv(0x71, M('Ljava/lang/System;', 'getProperties', '()Ljava/util/Properties;'), []); a.mro(11); a.cs(9, S('X96RG442'))
a.inv(0x72, M('Ljava/util/Map;', 'get', '(' + OBJ + ')' + OBJ), [11, 9]); a.mro(11)                       # 442: final-RGB stamp now
a.raw(0x5b | 11 << 8 | 13 << 12, F('Lcamera_lens_patch;', 'rg', OBJ))
a.t21(0x22, 9, T('Ljava/lang/Thread;')); a.cs(8, S('x96lens442'))
a.inv(0x70, M('Ljava/lang/Thread;', '<init>', '(Ljava/lang/Runnable;' + STR + ')V'), [9, 13, 8]); a.inv(0x6e, M('Ljava/lang/Thread;', 'start', '()V'), [9])
a.cs(8, S(' lmc deferred (photo processing)')); a.inv(0x6e, M(STR, 'concat', '(' + STR + ')' + STR), [14, 8]); a.mro(14)
a.L('norl')
a.b21(0x38, 3, 'done'); a.b21(0x38, 10, 'done')
a.cs(8, S('pnx')); a.inv(0x71, M(CLS, 'forName', '(' + STR + ')' + CLS), [8]); a.mro(11)       # v11 pnx class
a.c4(8, 1); a.raw(0x23 | 9 << 8 | 8 << 12, T('[' + CLS)); a.t21(0x1c, 12, T(STR)); a.c4(13, 0); a.raw(0x4d | 12 << 8, 9 | 13 << 8)
a.cs(8, S('b')); a.inv(0x6e, M(CLS, 'getDeclaredMethod', '(' + STR + '[' + CLS + ')' + METH), [11, 8, 9]); a.mro(8)
a.c4(9, 1); a.inv(0x6e, M('Ljava/lang/reflect/AccessibleObject;', 'setAccessible', '(Z)V'), [8, 9])
a.c4(9, 1); a.raw(0x23 | 9 << 8 | 9 << 12, T('[' + OBJ)); a.c4(12, 0); a.raw(0x4d | 10 << 8, 9 | 12 << 8)
a.c4(12, 0); a.inv(0x6e, M(METH, 'invoke', '(' + OBJ + '[' + OBJ + ')' + OBJ), [8, 12, 9]); a.mro(12)   # v12 pnx
a.c4(8, 1); a.raw(0x23 | 9 << 8 | 8 << 12, T('[' + CLS)); a.c4(13, 0); a.raw(0x4d | 11 << 8, 9 | 13 << 8)
a.inv(0x6e, M(OBJ, 'getClass', '()' + CLS), [3]); a.mro(13); a.cs(8, S('a'))
a.inv(0x6e, M(CLS, 'getDeclaredMethod', '(' + STR + '[' + CLS + ')' + METH), [13, 8, 9]); a.mro(8)
a.c4(9, 1); a.inv(0x6e, M('Ljava/lang/reflect/AccessibleObject;', 'setAccessible', '(Z)V'), [8, 9])
a.c4(9, 1); a.raw(0x23 | 9 << 8 | 9 << 12, T('[' + OBJ)); a.c4(13, 0); a.raw(0x4d | 12 << 8, 9 | 13 << 8)
a.inv(0x6e, M(METH, 'invoke', '(' + OBJ + '[' + OBJ + ')' + OBJ), [8, 3, 9]); a.mro(11)          # v11 new pnu
a.b21(0x38, 11, 'done')
a.cs(8, S('pog')); a.inv(0x71, M(CLS, 'forName', '(' + STR + ')' + CLS), [8]); a.mro(8); a.cs(9, S('b'))
a.inv(0x6e, M(CLS, 'getDeclaredField', '(' + STR + ')' + FLD), [8, 9]); a.mro(8)
a.c4(9, 1); a.inv(0x6e, M('Ljava/lang/reflect/AccessibleObject;', 'setAccessible', '(Z)V'), [8, 9])
a.c4(9, 0); a.inv(0x6e, M(FLD, 'get', '(' + OBJ + ')' + OBJ), [8, 9]); a.mro(12)                   # v12 BACK
a.cs(8, S('pnu')); a.inv(0x71, M(CLS, 'forName', '(' + STR + ')' + CLS), [8]); a.mro(8); a.cs(9, S('l')); a.c4(13, 0)
a.inv(0x6e, M(CLS, 'getMethod', '(' + STR + '[' + CLS + ')' + METH), [8, 9, 13]); a.mro(13)        # v13 pnu.l()
a.c4(0, 0)
a.L('l2'); a.b22(0x35, 0, 4, 'done')
a.inv(0x6e, M(AL, 'get', '(I)' + OBJ), [15, 0]); a.mro(5); a.raw(0xd8 | 0 << 8, 0 | 1 << 8)
a.inv(0x6e, M(OBJ, 'getClass', '()' + CLS), [5]); a.mro(6); a.inv(0x6e, M(CLS, 'getName', '()' + STR), [6]); a.mro(7)
a.cs(8, S('poh')); a.inv(0x6e, M(STR, 'equals', '(' + OBJ + ')Z'), [7, 8]); a.mr(8); a.b21(0x38, 8, 'l2')
a.cs(8, S('a')); a.inv(0x6e, M(CLS, 'getDeclaredField', '(' + STR + ')' + FLD), [6, 8]); a.mro(6)
a.c4(8, 1); a.inv(0x6e, M('Ljava/lang/reflect/AccessibleObject;', 'setAccessible', '(Z)V'), [6, 8])
a.inv(0x6e, M(FLD, 'get', '(' + OBJ + ')' + OBJ), [6, 5]); a.mro(7); a.b21(0x38, 7, 'l2')
a.c4(9, 0); a.inv(0x6e, M(METH, 'invoke', '(' + OBJ + '[' + OBJ + ')' + OBJ), [13, 7, 9]); a.mro(8)
a.b22(0x33, 8, 12, 'l2')                                                                            # if-ne facing != BACK
a.inv(0x6e, M(FLD, 'set', '(' + OBJ + OBJ + ')V'), [6, 5, 11]); a.raw(0xd8 | 2 << 8, 2 | 1 << 8); a.go('l2')
a.L('done')
a.t21(0x22, 6, T(SB)); a.inv(0x70, SB_INIT, [6])
for part in ('hco reset=', 1, ' poh->new lens=', 2, '/', 4, ' hits, id=', 10, ' ', 14):
    if isinstance(part, str): a.cs(7, S(part)); a.inv(0x6e, SBS, [6, 7])
    elif part in (10, 14): a.inv(0x6e, SBO, [6, part])
    else: a.inv(0x6e, SBI, [6, part])
a.inv(0x6e, SBT, [6]); a.mro(6); a.raw(0x11 | 6 << 8)
a.L('t1')
a.L('h'); a.raw(0x0d | 0 << 8); a.inv(0x71, M(STR, 'valueOf', '(' + OBJ + ')' + STR), [0]); a.mro(0)
a.cs(1, S('fix failed: ')); a.inv(0x6e, M(STR, 'concat', '(' + STR + ')' + STR), [1, 0]); a.mro(0); a.raw(0x11 | 0 << 8)
w = a.done(); c_fix = (16, 1, 5, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

# ---- 437: getCameraIdList()[String - LMC IdentifyIds list (current back, current front) + other rear lenses when the
#      soft-switch marker is on, so GCam's app-wide setup (Gcam static metadata, stream sizes) knows every rear lens ----
IDI = 'Lmod/lens/IdentifyIds;'
a = A(); a.L('t0')
a.cs(4, S('pref_aux_key')); a.inv(0x71, M('Lmod/lens/utils;', 'MenuValue', '(' + STR + ')I'), [4]); a.mr(0)
a.raw(0x60 | 1 << 8, F(IDI, 'GetBackId_Main', 'I')); a.raw(0x60 | 2 << 8, F(IDI, 'GetFrontId_Main', 'I'))
for k, sfx in ((1, '2'), (2, '3'), (3, '4'), (4, '5')):
    a.c4(4, k); a.b22(0x33, 0, 4, 'n' + sfx)
    a.raw(0x60 | 1 << 8, F(IDI, 'GetBackId_' + sfx, 'I')); a.raw(0x60 | 2 << 8, F(IDI, 'GetFrontId_' + sfx, 'I')); a.go('sel')
    a.L('n' + sfx)
a.L('sel')
a.t21(0x22, 3, T(AL)); a.inv(0x70, M(AL, '<init>', '()V'), [3])
for r in (1, 2):
    a.inv(0x71, M(STR, 'valueOf', '(I)' + STR), [r]); a.mro(5); a.inv(0x6e, M(AL, 'add', '(' + OBJ + ')Z'), [3, 5])
a.cs(4, S('x96_lens430_on.txt')); a.inv(0x71, FLAG, [4]); a.mr(4); a.b21(0x38, 4, 'done')
for sfx in ('Main', '2', '3', '4', '5'):
    a.raw(0x60 | 4 << 8, F(IDI, 'GetBackId_' + sfx, 'I')); a.b21(0x3a, 4, 's' + sfx)
    a.b22(0x32, 4, 1, 's' + sfx); a.b22(0x32, 4, 2, 's' + sfx)
    a.inv(0x71, M(STR, 'valueOf', '(I)' + STR), [4]); a.mro(5)
    a.inv(0x6e, M(AL, 'contains', '(' + OBJ + ')Z'), [3, 5]); a.mr(6); a.b21(0x39, 6, 's' + sfx)
    a.inv(0x6e, M(AL, 'add', '(' + OBJ + ')Z'), [3, 5])
    a.L('s' + sfx)
a.L('done'); a.c4(4, 0); a.raw(0x23 | 4 << 8 | 4 << 12, T('[' + STR))
a.inv(0x6e, M(AL, 'toArray', '([' + OBJ + ')[' + OBJ), [3, 4]); a.mro(4); a.t21(0x1f, 4, T('[' + STR))
a.inv(0x71, M('Ljava/lang/System;', 'getProperties', '()Ljava/util/Properties;'), []); a.mro(5); a.cs(6, S('X96L1')); a.inv(0x72, M('Ljava/util/Map;', 'get', '(' + OBJ + ')' + OBJ), [5, 6]); a.mro(7)   # 440: first list = Gcam order
a.b21(0x39, 7, 'had'); a.inv(0x72, M('Ljava/util/Map;', 'put', '(' + OBJ + OBJ + ')' + OBJ), [5, 6, 4])
a.L('had'); a.raw(0x11 | 4 << 8)
a.L('t1')
a.L('h'); a.raw(0x0d | 0 << 8); a.c4(0, 2); a.raw(0x23 | 0 << 8 | 0 << 12, T('[' + STR))
a.cs(1, S('0')); a.c4(2, 0); a.raw(0x4d | 1 << 8, 0 | 2 << 8); a.cs(1, S('1')); a.c4(2, 1); a.raw(0x4d | 1 << 8, 0 | 2 << 8)
a.raw(0x11 | 0 << 8)
w = a.done(); c_ids = (8, 0, 3, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

# ---- 438: relist(Object poi, String id)String: GCam caches the camera list once per process (Lpoj.c lazy -> Lnar.a);
#      pbs.e(BACK) takes the first rear camera of it. Put the selected lens first so hco.o() rebuilds kog for it. ----
LIST = 'Ljava/util/List;'; COLL = 'Ljava/util/Collection;'
def gf(a, dst, o, name):
    a.inv(0x6e, M(OBJ, 'getClass', '()' + CLS), [o]); a.mro(0); a.cs(1, S(name))
    a.inv(0x6e, M(CLS, 'getDeclaredField', '(' + STR + ')' + FLD), [0, 1]); a.mro(0)
    a.c4(1, 1); a.inv(0x6e, M('Ljava/lang/reflect/AccessibleObject;', 'setAccessible', '(Z)V'), [0, 1])
    a.inv(0x6e, M(FLD, 'get', '(' + OBJ + ')' + OBJ), [0, o]); a.mro(dst)
a = A(); a.L('t0')                                    # v10 poi, v11 id
gf(a, 2, 10, 'a'); gf(a, 3, 2, 'b')                   # v2 pbs, v3 camera list provider
a.inv(0x6e, M(OBJ, 'getClass', '()' + CLS), [3]); a.mro(0); a.inv(0x6e, M(CLS, 'getName', '()' + STR), [0]); a.mro(0)
a.cs(1, S('poj')); a.inv(0x6e, M(STR, 'equals', '(' + OBJ + ')Z'), [1, 0]); a.mr(1); a.b21(0x39, 1, 'ispoj'); a.raw(0x11 | 0 << 8)
a.L('ispoj')
gf(a, 4, 3, 'c')                                      # v4 lazy
a.cs(0, S('txs')); a.inv(0x71, M(CLS, 'forName', '(' + STR + ')' + CLS), [0]); a.mro(0); a.cs(1, S('a')); a.c4(5, 0)
a.inv(0x6e, M(CLS, 'getMethod', '(' + STR + '[' + CLS + ')' + METH), [0, 1, 5]); a.mro(0)
a.inv(0x6e, M(METH, 'invoke', '(' + OBJ + '[' + OBJ + ')' + OBJ), [0, 4, 5]); a.mro(4)     # v4 nar
gf(a, 5, 4, 'a'); a.t21(0x1f, 5, T(LIST))             # v5 cached list
a.t21(0x22, 6, T(AL)); a.inv(0x70, M(AL, '<init>', '()V'), [6])
a.inv(0x72, M(LIST, 'size', '()I'), [5]); a.mr(7); a.c4(8, 0); a.c4(3, 0)
a.L('lp'); a.b22(0x35, 8, 7, 'le')
a.inv(0x72, M(LIST, 'get', '(I)' + OBJ), [5, 8]); a.mro(9); a.raw(0xd8 | 8 << 8, 8 | 1 << 8)
gf(a, 2, 9, 'a'); a.inv(0x6e, M(STR, 'equals', '(' + OBJ + ')Z'), [11, 2]); a.mr(0); a.b21(0x39, 0, 'first')
a.inv(0x6e, M(AL, 'add', '(' + OBJ + ')Z'), [6, 9]); a.go('lp')
a.L('first'); a.c4(0, 0); a.inv(0x6e, M(AL, 'add', '(I' + OBJ + ')V'), [6, 0, 9]); a.raw(0xd8 | 3 << 8, 3 | 1 << 8); a.go('lp')
a.L('le'); a.b21(0x39, 3, 'has'); a.cs(0, S('relist: id not in list')); a.raw(0x11 | 0 << 8)
a.L('has')
a.cs(0, S('ryb')); a.inv(0x71, M(CLS, 'forName', '(' + STR + ')' + CLS), [0]); a.mro(0); a.cs(1, S('j'))
a.c4(2, 1); a.raw(0x23 | 2 << 8 | 2 << 12, T('[' + CLS)); a.t21(0x1c, 9, T(COLL)); a.c4(8, 0); a.raw(0x4d | 9 << 8, 2 | 8 << 8)
a.inv(0x6e, M(CLS, 'getDeclaredMethod', '(' + STR + '[' + CLS + ')' + METH), [0, 1, 2]); a.mro(0)
a.c4(1, 1); a.inv(0x6e, M('Ljava/lang/reflect/AccessibleObject;', 'setAccessible', '(Z)V'), [0, 1])
a.c4(2, 1); a.raw(0x23 | 2 << 8 | 2 << 12, T('[' + OBJ)); a.c4(8, 0); a.raw(0x4d | 6 << 8, 2 | 8 << 8)
a.c4(1, 0); a.inv(0x6e, M(METH, 'invoke', '(' + OBJ + '[' + OBJ + ')' + OBJ), [0, 1, 2]); a.mro(6)   # v6 ImmutableList
a.inv(0x6e, M(OBJ, 'getClass', '()' + CLS), [4]); a.mro(0); a.cs(1, S('a'))
a.inv(0x6e, M(CLS, 'getDeclaredField', '(' + STR + ')' + FLD), [0, 1]); a.mro(0)
a.c4(1, 1); a.inv(0x6e, M('Ljava/lang/reflect/AccessibleObject;', 'setAccessible', '(Z)V'), [0, 1])
a.inv(0x6e, M(FLD, 'set', '(' + OBJ + OBJ + ')V'), [0, 4, 6])
a.cs(0, S('relist ok')); a.raw(0x11 | 0 << 8)
a.L('t1')
a.L('h'); a.raw(0x0d | 0 << 8); a.inv(0x71, M(STR, 'valueOf', '(' + OBJ + ')' + STR), [0]); a.mro(0)
a.cs(1, S('relist failed: ')); a.inv(0x6e, M(STR, 'concat', '(' + STR + ')' + STR), [1, 0]); a.mro(0); a.raw(0x11 | 0 << 8)
w = a.done(); c_rel = (12, 2, 3, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

# ---- 440: gidx(String id)String: index of id in Gcam's static metadata vector (first list without the front id, front last)
#      -> System property 'Gcam#provide', read by classes.dex Lila.b via Lgf.x ----
a = A(); a.L('t0')                                    # v9 id
a.inv(0x71, M('Ljava/lang/System;', 'getProperties', '()Ljava/util/Properties;'), []); a.mro(0); a.cs(1, S('X96L1'))
a.inv(0x72, M('Ljava/util/Map;', 'get', '(' + OBJ + ')' + OBJ), [0, 1]); a.mro(0); a.b21(0x39, 0, 'hl'); a.cs(0, S(' gidx: no list')); a.raw(0x11 | 0 << 8)
a.L('hl'); a.t21(0x1f, 0, T('[' + STR)); a.raw(0x21 | 1 << 8 | 0 << 12)            # v1 len
a.c4(2, 1); a.raw(0x46 | 3 << 8, 0 | 2 << 8)                                       # v3 front = arr[1]
a.inv(0x6e, M(STR, 'equals', '(' + OBJ + ')Z'), [9, 3]); a.mr(4); a.b21(0x38, 4, 'nf')
a.raw(0xd8 | 5 << 8, 1 | 0xff << 8); a.go('set')                                   # front -> len - 1
a.L('nf'); a.c4(5, 0); a.c4(6, 0)                                                  # v5 k, v6 i
a.L('gl'); a.b22(0x35, 6, 1, 'gnf')
a.b22(0x32, 6, 2, 'skip')
a.raw(0x46 | 7 << 8, 0 | 6 << 8); a.inv(0x6e, M(STR, 'equals', '(' + OBJ + ')Z'), [9, 7]); a.mr(4); a.b21(0x39, 4, 'set')
a.raw(0xd8 | 5 << 8, 5 | 1 << 8)
a.L('skip'); a.raw(0xd8 | 6 << 8, 6 | 1 << 8); a.go('gl')
a.L('gnf'); a.cs(0, S(' gidx: id not in first list')); a.raw(0x11 | 0 << 8)
a.L('set'); a.inv(0x71, M(STR, 'valueOf', '(I)' + STR), [5]); a.mro(7); a.cs(8, S('Gcam#provide'))
a.inv(0x71, M('Ljava/lang/System;', 'setProperty', '(' + STR + STR + ')' + STR), [8, 7])
a.cs(8, S(' gidx=')); a.inv(0x6e, M(STR, 'concat', '(' + STR + ')' + STR), [8, 7]); a.mro(8); a.raw(0x11 | 8 << 8)
a.L('t1')
a.L('h'); a.raw(0x0d | 0 << 8); a.inv(0x71, M(STR, 'valueOf', '(' + OBJ + ')' + STR), [0]); a.mro(0)
a.cs(1, S(' gidx failed: ')); a.inv(0x6e, M(STR, 'concat', '(' + STR + ')' + STR), [1, 0]); a.mro(0); a.raw(0x11 | 0 << 8)
w = a.done(); c_gidx = (10, 1, 2, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

# ---- 441: lmc(Object poi, String id, String why)String: LMC per-lens state for the selected lens, as at app start:
#      new mod.lens.utils() (LensValue.suffix_back / suffix_front / sAuxKey), then mod.update_data.UpdateData(pnu)
#      (sCam, aperture, screen data, colour transform, AWB gains, black level key, noise model prefs, RamPatcher(1) =
#      lib patches + noise model lock + tone / gamma curves + LDR preset for this lens) ----
LP = 'Lcamera_lens_patch;'
a = A(); a.L('t0')                                    # v10 poi, v11 id, v12 why
a.inv(0x71, UPT, []); a.mrw(8)
a.cs(0, S('mod.lens.utils')); a.inv(0x71, M(CLS, 'forName', '(' + STR + ')' + CLS), [0]); a.mro(0); a.c4(1, 0); a.raw(0x23 | 1 << 8 | 1 << 12, T('[' + CLS))
a.inv(0x6e, M(CLS, 'getDeclaredConstructor', '([' + CLS + ')Ljava/lang/reflect/Constructor;'), [0, 1]); a.mro(0)
a.c4(2, 1); a.inv(0x6e, M('Ljava/lang/reflect/AccessibleObject;', 'setAccessible', '(Z)V'), [0, 2]); a.c4(1, 0); a.raw(0x23 | 1 << 8 | 1 << 12, T('[' + OBJ))
a.inv(0x6e, M('Ljava/lang/reflect/Constructor;', 'newInstance', '([' + OBJ + ')' + OBJ), [0, 1])
a.cs(0, S('pnx')); a.inv(0x71, M(CLS, 'forName', '(' + STR + ')' + CLS), [0]); a.mro(3)              # v3 pnx class
a.c4(1, 1); a.raw(0x23 | 1 << 8 | 1 << 12, T('[' + CLS)); a.t21(0x1c, 2, T(STR)); a.c4(4, 0); a.raw(0x4d | 2 << 8, 1 | 4 << 8)
a.cs(0, S('b')); a.inv(0x6e, M(CLS, 'getDeclaredMethod', '(' + STR + '[' + CLS + ')' + METH), [3, 0, 1]); a.mro(0)
a.c4(2, 1); a.inv(0x6e, M('Ljava/lang/reflect/AccessibleObject;', 'setAccessible', '(Z)V'), [0, 2])
a.c4(1, 1); a.raw(0x23 | 1 << 8 | 1 << 12, T('[' + OBJ)); a.c4(4, 0); a.raw(0x4d | 11 << 8, 1 | 4 << 8)
a.c4(2, 0); a.inv(0x6e, M(METH, 'invoke', '(' + OBJ + '[' + OBJ + ')' + OBJ), [0, 2, 1]); a.mro(5)    # v5 pnx
a.c4(1, 1); a.raw(0x23 | 1 << 8 | 1 << 12, T('[' + CLS)); a.c4(4, 0); a.raw(0x4d | 3 << 8, 1 | 4 << 8)
a.inv(0x6e, M(OBJ, 'getClass', '()' + CLS), [10]); a.mro(0); a.cs(2, S('a'))
a.inv(0x6e, M(CLS, 'getDeclaredMethod', '(' + STR + '[' + CLS + ')' + METH), [0, 2, 1]); a.mro(0)
a.c4(2, 1); a.inv(0x6e, M('Ljava/lang/reflect/AccessibleObject;', 'setAccessible', '(Z)V'), [0, 2])
a.c4(1, 1); a.raw(0x23 | 1 << 8 | 1 << 12, T('[' + OBJ)); a.c4(4, 0); a.raw(0x4d | 5 << 8, 1 | 4 << 8)
a.inv(0x6e, M(METH, 'invoke', '(' + OBJ + '[' + OBJ + ')' + OBJ), [0, 10, 1]); a.mro(6)               # v6 pnu
a.b21(0x39, 6, 'hp'); a.cs(0, S(' lmc: no characteristics')); a.raw(0x11 | 0 << 8)
a.L('hp')
a.cs(0, S('pnu')); a.inv(0x71, M(CLS, 'forName', '(' + STR + ')' + CLS), [0]); a.mro(3)
a.c4(1, 1); a.raw(0x23 | 1 << 8 | 1 << 12, T('[' + CLS)); a.c4(4, 0); a.raw(0x4d | 3 << 8, 1 | 4 << 8)
a.cs(0, S('mod.update_data')); a.inv(0x71, M(CLS, 'forName', '(' + STR + ')' + CLS), [0]); a.mro(0); a.cs(2, S('UpdateData'))
a.inv(0x6e, M(CLS, 'getDeclaredMethod', '(' + STR + '[' + CLS + ')' + METH), [0, 2, 1]); a.mro(0)
a.c4(2, 1); a.inv(0x6e, M('Ljava/lang/reflect/AccessibleObject;', 'setAccessible', '(Z)V'), [0, 2])
a.c4(1, 1); a.raw(0x23 | 1 << 8 | 1 << 12, T('[' + OBJ)); a.c4(4, 0); a.raw(0x4d | 6 << 8, 1 | 4 << 8)
a.c4(2, 0); a.inv(0x6e, M(METH, 'invoke', '(' + OBJ + '[' + OBJ + ')' + OBJ), [0, 2, 1])
a.inv(0x71, M('Lmod/lens/LensValue;', 'GetCurrentLens', '()' + STR), []); a.mro(7)
a.inv(0x71, UPT, []); a.mrw(0); a.raw(0xbc | 0 << 8 | 8 << 12)                                         # v0:v1 = ms
a.t21(0x22, 2, T(SB)); a.inv(0x70, SB_INIT, [2])
for part in ("X96_442 LMC lens data + libgcam patches (RamPatcher) for lens ", 11, " suffix '", 7, "' (", 12, ") ", 'J', " ms"):
    if part == 'J': a.inv(0x6e, SBJ, [2, 0, 1])
    elif isinstance(part, str): a.cs(3, S(part)); a.inv(0x6e, SBS, [2, 3])
    else: a.inv(0x6e, SBS, [2, part])
a.inv(0x6e, SBT, [2]); a.mro(2); a.inv(0x71, LG, [2])
a.cs(0, S(' lmc ok')); a.raw(0x11 | 0 << 8)
a.L('t1')
a.L('h'); a.raw(0x0d | 0 << 8); a.inv(0x71, M(STR, 'valueOf', '(' + OBJ + ')' + STR), [0]); a.mro(0)
a.cs(1, S('X96_441 LMC lens data failed: ')); a.inv(0x6e, M(STR, 'concat', '(' + STR + ')' + STR), [1, 0]); a.mro(0); a.inv(0x71, LG, [0])
a.cs(0, S(' lmc failed')); a.raw(0x11 | 0 << 8)
w = a.done(); c_lmc = (13, 3, 4, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

# ---- 441: camera_lens_patch implements Runnable: waits while the previous photo is still processing; applies lmc() when
#      ProcessingService is gone (hdr_processing 0) or the next shot is planned (X96PT changes), whichever first; a newer
#      switch supersedes it (X96LP441 token) ----
PROPS = M('Ljava/lang/System;', 'getProperties', '()Ljava/util/Properties;'); MGET = M('Ljava/util/Map;', 'get', '(' + OBJ + ')' + OBJ)
a = A()                                               # <init>(Object poi, String id, Object pt, Object tok): v1 this, v2..v5
a.inv(0x70, M(OBJ, '<init>', '()V'), [1])
a.raw(0x5b | 2 << 8 | 1 << 12, F(LP, 'poi', OBJ)); a.raw(0x5b | 3 << 8 | 1 << 12, F(LP, 'id', STR))
a.raw(0x5b | 4 << 8 | 1 << 12, F(LP, 'pt', OBJ)); a.raw(0x5b | 5 << 8 | 1 << 12, F(LP, 'tok', OBJ)); a.raw(0x0e)
w = a.done(); c_lpi = (6, 5, 1, w, [])
a = A(); a.L('t0')                                    # run(): v9 this, v8 frame data done
a.c16(5, 12000); a.c4(8, 0)                           # 12000 x 10 ms
a.L('lp')
a.inv(0x71, PROPS, []); a.mro(0); a.cs(1, S('X96LP441')); a.inv(0x72, MGET, [0, 1]); a.mro(1)
a.raw(0x54 | 2 << 8 | 9 << 12, F(LP, 'tok', OBJ)); a.b22(0x33, 1, 2, 'out')                         # superseded
a.raw(0x60 | 1 << 8, F('Lmod/add;', 'hdr_processing', 'I')); a.b21(0x38, 1, 'idle')
a.cs(1, S('X96RG442')); a.inv(0x72, MGET, [0, 1]); a.mro(1); a.b21(0x38, 1, 'nrg')
a.raw(0x54 | 2 << 8 | 9 << 12, F(LP, 'rg', OBJ)); a.b22(0x33, 1, 2, 'rgd')                          # previous photo reached final RGB
a.L('nrg'); a.b21(0x39, 8, 'wait')
a.cs(1, S('X96PT')); a.inv(0x72, MGET, [0, 1]); a.mro(1); a.b21(0x38, 1, 'wait')
a.raw(0x54 | 2 << 8 | 9 << 12, F(LP, 'pt', OBJ)); a.b22(0x32, 1, 2, 'wait')
a.raw(0x54 | 2 << 8 | 9 << 12, F(LP, 'id', STR)); a.inv(0x71, M(C, 'lmcj', '(' + STR + ')V'), [2]); a.c4(8, 1)   # next shot: frame data now
a.L('wait')
a.raw(0xd8 | 5 << 8, 5 | 0xff << 8); a.b21(0x3d, 5, 'tmo')
a.c16(6, 10); a.raw(0x81 | 6 << 8 | 6 << 12)                                                         # int-to-long v6:v7
a.inv(0x71, M('Ljava/lang/Thread;', 'sleep', '(J)V'), [6, 7]); a.go('lp')
a.L('idle'); a.cs(3, S('deferred, previous photo processed')); a.go('ap')
a.L('rgd'); a.cs(3, S('deferred, previous photo finished')); a.go('ap')
a.L('tmo'); a.cs(3, S('deferred, 120 s timeout'))
a.L('ap')
a.raw(0x54 | 1 << 8 | 9 << 12, F(LP, 'poi', OBJ)); a.raw(0x54 | 2 << 8 | 9 << 12, F(LP, 'id', STR))
a.inv(0x71, M(C, 'lmc', '(' + OBJ + STR + STR + ')' + STR), [1, 2, 3])
a.L('out'); a.raw(0x0e)
a.L('t1')
a.L('h'); a.raw(0x0d | 0 << 8); a.raw(0x0e)
w = a.done(); c_lpr = (10, 1, 3, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

# ---- 442: lmcj(String id)V: the frame-metadata half of update_data.UpdateData for the selected lens (lens suffix, colour
#      transform, AWB gains, black level key, noise model prefs) without RamPatcher, for a shot taken while the previous
#      photo is still in libgcam ----
a = A(); a.L('t0')                                    # v6 id
a.t21(0x22, 0, T('Lmod/lens/utils;')); a.inv(0x70, M('Lmod/lens/utils;', '<init>', '()V'), [0])
a.inv(0x71, M('Lmod/lens/LensValue;', 'GetCurrentLens', '()' + STR), []); a.mro(1)
a.cs(0, S('pref_color_transform_key')); a.inv(0x71, M('Lmod/Fix/Pref;', 'MenuValueLens', '(' + STR + ')I'), [0]); a.mr(2)
a.raw(0x67 | 2 << 8, F('Lmod/update_data;', 'sColorTransform', 'I'))
a.t21(0x22, 0, T('Lmod/Color/ColorTransformKeys;')); a.inv(0x70, M('Lmod/Color/ColorTransformKeys;', '<init>', '()V'), [0])
a.cs(0, S('pref_fix_awbgains_key')); a.inv(0x6e, M(STR, 'concat', '(' + STR + ')' + STR), [0, 1]); a.mro(0)
a.inv(0x71, M('Lmod/Fix/Pref;', 'MenuValue', '(' + STR + ')I'), [0]); a.mr(2); a.raw(0x67 | 2 << 8, F('Lmod/update_data;', 'sAwbGains', 'I'))
a.inv(0x71, M('Lmod/update_data;', 'setBlackLevelKey', '(' + STR + ')V'), [1])
a.inv(0x71, M('Lmod/deeznutz/NoiseMODELer;', 'NoiseModelPref', '()V'), [])
a.t21(0x22, 2, T(SB)); a.inv(0x70, SB_INIT, [2])
for part in ("X96_442 LMC frame data for lens ", 6, " suffix '", 1, "' (next shot planned; libgcam patches wait for the previous photo)"):
    if isinstance(part, str): a.cs(3, S(part)); a.inv(0x6e, SBS, [2, 3])
    else: a.inv(0x6e, SBS, [2, part])
a.inv(0x6e, SBT, [2]); a.mro(2); a.inv(0x71, LG, [2]); a.raw(0x0e)
a.L('t1')
a.L('h'); a.raw(0x0d | 0 << 8); a.inv(0x71, M(STR, 'valueOf', '(' + OBJ + ')' + STR), [0]); a.mro(0)
a.cs(1, S('X96_442 LMC frame data failed: ')); a.inv(0x6e, M(STR, 'concat', '(' + STR + ')' + STR), [1, 0]); a.mro(0); a.inv(0x71, LG, [0]); a.raw(0x0e)
w = a.done(); c_lmcj = (7, 1, 2, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])
g.cls(LP, OBJ, 0x1, [('<init>', '(' + OBJ + STR + OBJ + OBJ + ')V', 0x10001, c_lpi)], [('run', '()V', 0x1, c_lpr)],
      ['Ljava/lang/Runnable;'], [('poi', OBJ), ('id', STR), ('pt', OBJ), ('tok', OBJ), ('rg', OBJ)])
g.cls(C, OBJ, 0x1, [('onRestart', '()V', 0x9, c_on), ('hco', '(' + OBJ + ')' + STR, 0x9, c_hco), ('fix', '(' + AL + ')' + STR, 0x9, c_fix), ('legacy', '()V', 0x9, c_legacy), ('getCameraIdList', '()[' + STR, 0x9, c_ids), ('relist', '(' + OBJ + STR + ')' + STR, 0x9, c_rel), ('gidx', '(' + STR + ')' + STR, 0x9, c_gidx), ('lmc', '(' + OBJ + STR + STR + ')' + STR, 0x9, c_lmc), ('lmcj', '(' + STR + ')V', 0x9, c_lmcj)])
dex = g.build()
out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/classes7.dex'
open(out, 'wb').write(dex)
print(out, len(dex))
