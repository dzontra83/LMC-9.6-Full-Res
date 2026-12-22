"""X96_449d classes8.dex = 449c + Lx96probe; (once per app start: all characteristics of cameras 3 / 4 / 5 / 9 to x96.txt, X96_450)
X96_449c classes8.dex (449b; zoom set again only when GCam put the lens back to 1.0x): Lx96zoom; - zoom chain UW (14 mm) <-> main (35 mm) <-> tele (85 mm) with the soft lens switch.

acquire.apply 'open' (classes5) calls x96zoom.start() by reflection at every camera open. start() posts a poller to the
main looper. The poller finds GCam's zoom controller (Lnvu;) with a bounded breadth-first walk from the activity, then
every 50 ms reads the current zoom (nvu.f), the lens (LensValue.CurrentLensID) and:
  UW  (4): zoom >= 2.50 -> main, zoom / 2.50
  main(3): zoom >= 2.43 -> tele, zoom / 2.43;   at 1.0x and pinching out, or slider held at its left end 0.6 s -> UW 2.40
  tele(5): at 1.0x and pinching out, or slider held at its left end 0.6 s -> main 2.35
200 mm (9) and front: nothing. The switch is LMC's own button path: AuxButtonsLayout.activateButtonByIndex(index of the
lens in IdentifyIds) + camera_fast_restart.onRestart(). The new lens's zoom is set with nvu.ab(F) once its zoom UI
exists, and set again (up to 1.5 s) if GCam resets it to 1.0x. 1.5 s between switches. Off: Download/x96_zoom449_off.txt.
"""
import os, sys, struct
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools', 'dex'))
from xasm import DexGen, A

g = DexGen(); M = g.M; S = g.S; T = g.T; F = g.Fd
C = 'Lx96zoom;'
OBJ = 'Ljava/lang/Object;'; STR = 'Ljava/lang/String;'; CLS = 'Ljava/lang/Class;'; SB = 'Ljava/lang/StringBuilder;'
ACT = 'Landroid/app/Activity;'; CW = 'Landroid/content/ContextWrapper;'; CTX = 'Landroid/content/Context;'
FLD = 'Ljava/lang/reflect/Field;'; AL = 'Ljava/util/ArrayList;'; IHM = 'Ljava/util/IdentityHashMap;'; MAP = 'Ljava/util/Map;'
COL = 'Ljava/util/Collection;'; FLT = 'Ljava/lang/Float;'; LNG = 'Ljava/lang/Long;'; INT = 'Ljava/lang/Integer;'
AUX = 'Lmod/lens/mdmitriev/AuxButtonsLayout;'; IDS = 'Lmod/lens/IdentifyIds;'; NVU = 'Lnvu;'; NPA = 'Lnpa;'; OYN = 'Loyn;'
HND = 'Landroid/os/Handler;'; LOOP = 'Landroid/os/Looper;'; SEEK = 'Landroid/widget/SeekBar;'; VIEW = 'Landroid/view/View;'
LG = M('Lacquire;', 'lg', '(' + STR + ')V'); FLAG = M('Lacquire;', 'flag154', '(' + STR + ')Z')
UPT = M('Landroid/os/SystemClock;', 'uptimeMillis', '()J')
GP = M('Ljava/lang/System;', 'getProperties', '()Ljava/util/Properties;')
MGET = M(MAP, 'get', '(' + OBJ + ')' + OBJ); MPUT = M(MAP, 'put', '(' + OBJ + OBJ + ')' + OBJ); MREM = M(MAP, 'remove', '(' + OBJ + ')' + OBJ)
SEQ = M(STR, 'equals', '(' + OBJ + ')Z')
SB_INIT = M(SB, '<init>', '()V'); SBS = M(SB, 'append', '(' + STR + ')' + SB); SBO = M(SB, 'append', '(' + OBJ + ')' + SB)
SBF = M(SB, 'append', '(F)' + SB); SBJ = M(SB, 'append', '(J)' + SB); SBT = M(SB, 'toString', '()' + STR)
FIND = M(C, 'find', '(' + OBJ + STR + ')' + OBJ); SW = M(C, 'sw', '(' + STR + ')Z'); POST = M(C, 'post', '(J)V')
INIT = M(C, '<init>', '()V')
F_GEN = F(C, 'gen', OBJ); F_NVU = F(C, 'nvu', OBJ); F_ACT = F(C, 'act', OBJ); F_AJ = F(C, 'ajf', OBJ); F_PEND = F(C, 'pend', OBJ)
F_TRY = F(C, 'tries', 'I'); F_LA = F(C, 'lastA', 'F'); F_PUSH = F(C, 'push', 'F'); F_PT = F(C, 'pendT', 'J'); F_PR = F(C, 'pressT', 'J')
F_RA = F(C, 'reapply', 'I'); F_NSN = F(C, 'nsn', OBJ); F_SS = F(C, 'ss', 'F'); NSN = 'Lnsn;'; SGD = 'Landroid/view/ScaleGestureDetector;'


def fb(x): return struct.unpack('<i', struct.pack('<f', x))[0]


def logs(a, parts, sb=13, t=14):
    a.t21(0x22, sb, T(SB)); a.inv(0x70, SB_INIT, [sb])
    for p in parts:
        if isinstance(p, str): a.cs(t, S(p)); a.inv(0x6e, SBS, [sb, t])
        elif p[0] == 'f': a.inv(0x6e, SBF, [sb, p[1]])
        elif p[0] == 'j': a.inv(0x6e, SBJ, [sb, p[1], p[1] + 1])
        elif p[0] == 'i': a.inv(0x6e, M(SB, 'append', '(I)' + SB), [sb, p[1]])
        else: a.inv(0x6e, SBO, [sb, p[1]])
    a.inv(0x6e, SBT, [sb]); a.mro(sb); a.inv(0x71, LG, [sb])


# ---- <init>()V ----
a = A(); a.inv(0x70, M(OBJ, '<init>', '()V'), [0]); a.raw(0x0e); c_init = (1, 1, 1, a.done())

# ---- static start()V ----
a = A()
a.inv(0x71, M('Lx96probe;', 'once', '()V'), [])
a.cs(0, S('x96_zoom449_off.txt')); a.inv(0x71, FLAG, [0]); a.mr(0); a.b21(0x39, 0, 'off')
a.inv(0x71, GP, []); a.mro(0)
a.t21(0x22, 1, T(OBJ)); a.inv(0x70, M(OBJ, '<init>', '()V'), [1])
a.cs(2, S('X96Z449G')); a.inv(0x72, MPUT, [0, 2, 1])
a.t21(0x22, 2, T(C)); a.inv(0x70, INIT, [2]); a.raw(0x5b | 1 << 8 | 2 << 12, F_GEN)
a.raw(0x16 | 3 << 8, 400); a.inv(0x6e, POST, [2, 3, 4]); a.raw(0x0e)
a.L('off'); a.raw(0x0e)
c_start = (5, 0, 3, a.done())

# ---- post(J)V: new Handler(Looper.getMainLooper()).postDelayed(this, ms) ----
a = A()   # v3 this, v4:v5 ms
a.inv(0x71, M(LOOP, 'getMainLooper', '()' + LOOP), []); a.mro(0)
a.t21(0x22, 1, T(HND)); a.inv(0x70, M(HND, '<init>', '(' + LOOP + ')V'), [1, 0])
a.inv(0x6e, M(HND, 'postDelayed', '(Ljava/lang/Runnable;J)Z'), [1, 3, 4, 5]); a.raw(0x0e)
c_post = (6, 3, 4, a.done())

# ---- static sw(String id)Z: LMC lens button path ----
a = A(); a.L('t0')   # v6 id
a.inv(0x71, M(INT, 'parseInt', '(' + STR + ')I'), [6]); a.mr(0)
for k, fn in enumerate(('GetBackId_Main', 'GetBackId_2', 'GetBackId_3', 'GetBackId_4', 'GetBackId_5')):
    a.raw(0x60 | 1 << 8, F(IDS, fn, 'I')); a.b22(0x33, 0, 1, 'n%d' % k); a.c4(2, k); a.go('found'); a.L('n%d' % k)
a.c4(0, 0); a.raw(0x0f | 0 << 8)
a.L('found')
a.raw(0x62 | 3 << 8, F(AUX, 'GetInstance', AUX)); a.b21(0x38, 3, 'no')
a.inv(0x6e, M(AUX, 'activateButtonByIndex', '(I)V'), [3, 2])
a.inv(0x71, M('Lcamera_fast_restart;', 'onRestart', '()V'), [])
a.c4(0, 1); a.raw(0x0f | 0 << 8)
a.L('no'); a.c4(0, 0); a.raw(0x0f | 0 << 8)
a.L('t1')
a.L('h'); a.raw(0x0d | 0 << 8); logs(a, ['X96_449 lens switch failed: ', ('o', 0)], sb=1, t=2); a.c4(0, 0); a.raw(0x0f | 0 << 8)
w = a.done(); c_sw = (7, 1, 2, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

# ---- static find(Object act, String name)Object: breadth-first over GCam instance fields (as camera_fast_restart.hco) ----
a = A(); a.L('t0')   # v14 act, v15 name
a.t21(0x22, 0, T(AL)); a.inv(0x70, M(AL, '<init>', '()V'), [0])
a.t21(0x22, 1, T(IHM)); a.inv(0x70, M(IHM, '<init>', '()V'), [1])
a.inv(0x6e, M(AL, 'add', '(' + OBJ + ')Z'), [0, 14]); a.inv(0x6e, M(IHM, 'put', '(' + OBJ + OBJ + ')' + OBJ), [1, 14, 14])
a.t21(0x1f, 14, T(ACT)); a.inv(0x6e, M(ACT, 'getApplication', '()Landroid/app/Application;'), [14]); a.mro(3)
a.b21(0x38, 3, 'noapp'); a.inv(0x6e, M(AL, 'add', '(' + OBJ + ')Z'), [0, 3]); a.inv(0x6e, M(IHM, 'put', '(' + OBJ + OBJ + ')' + OBJ), [1, 3, 3])
a.L('noapp'); a.c4(2, 0)
a.L('loop')
a.inv(0x6e, M(AL, 'size', '()I'), [0]); a.mr(3); a.b22(0x35, 2, 3, 'nf')
a.c16(3, 25000); a.b22(0x35, 2, 3, 'nf')
a.inv(0x6e, M(AL, 'get', '(I)' + OBJ), [0, 2]); a.mro(4); a.raw(0xd8 | 2 << 8, 2 | 1 << 8)
a.inv(0x6e, M(OBJ, 'getClass', '()' + CLS), [4]); a.mro(5); a.inv(0x6e, M(CLS, 'getName', '()' + STR), [5]); a.mro(6)
a.inv(0x6e, SEQ, [6, 15]); a.mr(7); a.b21(0x38, 7, 'nothit'); a.raw(0x11 | 4 << 8)
a.L('nothit')
a.iof(7, 4, T(MAP)); a.b21(0x38, 7, 'nomap'); a.t21(0x1f, 4, T(MAP))
a.inv(0x72, M(MAP, 'values', '()' + COL), [4]); a.mro(4); a.go('col')
a.L('nomap'); a.iof(7, 4, T(COL)); a.b21(0x38, 7, 'nocol')
a.L('col'); a.t21(0x1f, 4, T(COL)); a.inv(0x72, M(COL, 'toArray', '()[' + OBJ), [4]); a.mro(8); a.go('arr')
a.L('nocol'); a.iof(7, 4, T('[' + OBJ)); a.b21(0x38, 7, 'noarr'); a.raw(0x07 | 8 << 8 | 4 << 12); a.t21(0x1f, 8, T('[' + OBJ))
a.L('arr'); a.raw(0x21 | 9 << 8 | 8 << 12); a.c4(10, 0)
a.L('aloop'); a.b22(0x35, 10, 9, 'loop'); a.raw(0x46 | 12 << 8, 8 | 10 << 8); a.raw(0xd8 | 10 << 8, 10 | 1 << 8)
a.b21(0x38, 12, 'aloop'); a.inv(0x6e, M(IHM, 'containsKey', '(' + OBJ + ')Z'), [1, 12]); a.mr(13); a.b21(0x39, 13, 'aloop')
a.inv(0x6e, M(IHM, 'put', '(' + OBJ + OBJ + ')' + OBJ), [1, 12, 12]); a.inv(0x6e, M(AL, 'add', '(' + OBJ + ')Z'), [0, 12]); a.go('aloop')
a.L('noarr')
a.c16(7, ord('.')); a.inv(0x6e, M(STR, 'indexOf', '(I)I'), [6, 7]); a.mr(7); a.b21(0x3a, 7, 'kloop')
a.cs(7, S('com.google.android.apps.camera')); a.inv(0x6e, M(STR, 'startsWith', '(' + STR + ')Z'), [6, 7]); a.mr(7)
a.b21(0x38, 7, 'loop')
a.L('kloop'); a.b21(0x38, 5, 'loop')
a.inv(0x6e, M(CLS, 'getName', '()' + STR), [5]); a.mro(6)
for pre in ('android.', 'androidx.', 'java.', 'kotlin.'):
    a.cs(7, S(pre)); a.inv(0x6e, M(STR, 'startsWith', '(' + STR + ')Z'), [6, 7]); a.mr(7); a.b21(0x39, 7, 'loop')
a.inv(0x6e, M(CLS, 'getDeclaredFields', '()[' + FLD), [5]); a.mro(8); a.raw(0x21 | 9 << 8 | 8 << 12); a.c4(10, 0)
a.L('floop'); a.b22(0x35, 10, 9, 'next')
a.raw(0x46 | 11 << 8, 8 | 10 << 8); a.raw(0xd8 | 10 << 8, 10 | 1 << 8)
a.inv(0x6e, M(FLD, 'getModifiers', '()I'), [11]); a.mr(12); a.raw(0xdd | 12 << 8, 12 | 8 << 8); a.b21(0x39, 12, 'floop')
a.inv(0x6e, M(FLD, 'getType', '()' + CLS), [11]); a.mro(12); a.inv(0x6e, M(CLS, 'isPrimitive', '()Z'), [12]); a.mr(12); a.b21(0x39, 12, 'floop')
a.c4(12, 1); a.inv(0x6e, M('Ljava/lang/reflect/AccessibleObject;', 'setAccessible', '(Z)V'), [11, 12])
a.inv(0x6e, M(FLD, 'get', '(' + OBJ + ')' + OBJ), [11, 4]); a.mro(12); a.b21(0x38, 12, 'floop')
a.inv(0x6e, M(IHM, 'containsKey', '(' + OBJ + ')Z'), [1, 12]); a.mr(13); a.b21(0x39, 13, 'floop')
a.inv(0x6e, M(IHM, 'put', '(' + OBJ + OBJ + ')' + OBJ), [1, 12, 12]); a.inv(0x6e, M(AL, 'add', '(' + OBJ + ')Z'), [0, 12]); a.go('floop')
a.L('next'); a.inv(0x6e, M(CLS, 'getSuperclass', '()' + CLS), [5]); a.mro(5); a.go('kloop')
a.L('nf'); a.c4(0, 0); a.raw(0x11 | 0 << 8)
a.L('t1')
a.L('h'); a.raw(0x0d | 0 << 8); logs(a, ['X96_449 zoom UI walk failed: ', ('o', 0)], sb=1, t=2); a.c4(0, 0); a.raw(0x11 | 0 << 8)
w = a.done(); c_find = (16, 2, 3, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

# ---- run()V (main thread). v15 this. v0 props, v1 nvu, v2 lens id, v5 z, v6 min, v8:v9 now ----
TH = 15
a = A(); a.L('t0')
a.inv(0x71, GP, []); a.mro(0)
a.cs(1, S('X96Z449G')); a.inv(0x72, MGET, [0, 1]); a.mro(1)
a.raw(0x54 | 2 << 8 | TH << 12, F_GEN); a.b22(0x33, 1, 2, 'ret')                       # superseded by a newer open
a.raw(0x54 | 1 << 8 | TH << 12, F_NVU); a.b21(0x39, 1, 'have')
a.raw(0x62 | 1 << 8, F(AUX, 'GetInstance', AUX)); a.b21(0x38, 1, 'retry')
a.inv(0x6e, M(VIEW, 'getContext', '()' + CTX), [1]); a.mro(1)
a.L('unw'); a.iof(2, 1, T(ACT)); a.b21(0x39, 2, 'act')
a.iof(2, 1, T(CW)); a.b21(0x38, 2, 'retry'); a.t21(0x1f, 1, T(CW))
a.inv(0x6e, M(CW, 'getBaseContext', '()' + CTX), [1]); a.mro(1); a.go('unw')
a.L('act'); a.raw(0x5b | 1 << 8 | TH << 12, F_ACT)
a.inv(0x71, UPT, []); a.raw(0x0b | 10 << 8)
a.cs(2, S('nvu')); a.inv(0x71, FIND, [1, 2]); a.mro(1)
a.inv(0x71, UPT, []); a.raw(0x0b | 8 << 8); a.raw(0x9c | 8 << 8, 8 | 10 << 8)
a.b21(0x38, 1, 'retry')
a.raw(0x5b | 1 << 8 | TH << 12, F_NVU)
a.raw(0x54 | 3 << 8 | TH << 12, F_ACT); a.cs(2, S('nsn')); a.inv(0x71, FIND, [3, 2]); a.mro(3)
a.raw(0x5b | 3 << 8 | TH << 12, F_NSN)
logs(a, ['X96_449c zoom chain ready (zoom UI found in ', ('j', 8), ' ms, pinch detector ', ('o', 3), ')'])
a.L('have')
a.raw(0x54 | 1 << 8 | TH << 12, F_NVU); a.t21(0x1f, 1, T(NVU))
a.raw(0x54 | 3 << 8 | TH << 12, F_ACT); a.t21(0x1f, 3, T(ACT))
a.inv(0x6e, M(ACT, 'isDestroyed', '()Z'), [3]); a.mr(4); a.b21(0x39, 4, 'ret')
a.inv(0x71, UPT, []); a.raw(0x0b | 8 << 8)
# pending zoom for this lens (set before the switch)
a.cs(3, S('X96Z449P')); a.inv(0x72, MGET, [0, 3]); a.mro(4); a.b21(0x38, 4, 'nopend')
a.inv(0x72, MREM, [0, 3]); a.t21(0x1f, 4, T(FLT)); a.inv(0x6e, M(FLT, 'floatValue', '()F'), [4]); a.mr(5)
a.raw(0x5b | 4 << 8 | TH << 12, F_PEND); a.raw(0x5a | 8 << 8 | TH << 12, F_PT); a.c4(6, 0); a.raw(0x59 | 6 << 8 | TH << 12, F_RA)
a.inv(0x6e, M(NVU, 'ab', '(F)V'), [1, 5])
logs(a, ['X96_449 zoom set to ', ('f', 5), ' on the new lens'])
a.raw(0x16 | 10 << 8, 150); a.inv(0x6e, POST, [TH, 10, 11]); a.raw(0x0e)
a.L('nopend')
a.raw(0x54 | 4 << 8 | 1 << 12, F(NVU, 'f', OYN)); a.inv(0x72, M(OYN, 'cM', '()' + OBJ), [4]); a.mro(4)
a.b21(0x38, 4, 'poll'); a.t21(0x1f, 4, T(FLT)); a.inv(0x6e, M(FLT, 'floatValue', '()F'), [4]); a.mr(5)
a.inv(0x6e, M(NVU, 'c', '()F'), [1]); a.mr(6)
# GCam may reset the new lens to 1.0x after our set: set again for up to 1.5 s (max 3 times)
a.raw(0x54 | 3 << 8 | TH << 12, F_PEND); a.b21(0x38, 3, 'nore')
a.raw(0x53 | 10 << 8 | TH << 12, F_PT); a.raw(0x9c | 12 << 8, 8 | 10 << 8); a.raw(0x16 | 10 << 8, 1500)
a.raw(0x31 | 14 << 8, 12 | 10 << 8); a.b21(0x3b, 14, 'clrpend')
a.t21(0x1f, 3, T(FLT)); a.inv(0x6e, M(FLT, 'floatValue', '()F'), [3]); a.mr(7)
a.c32(10, fb(0.01)); a.raw(0xa6 | 10 << 8, 6 | 10 << 8); a.raw(0x2e | 14 << 8, 5 | 10 << 8); a.b21(0x3c, 14, 'poll')
a.raw(0x52 | 10 << 8 | TH << 12, F_RA); a.c4(11, 3); a.b22(0x35, 10, 11, 'clrpend'); a.raw(0xd8 | 10 << 8, 10 | 1 << 8); a.raw(0x59 | 10 << 8 | TH << 12, F_RA)
a.inv(0x6e, M(NVU, 'ab', '(F)V'), [1, 7])
logs(a, ['X96_449 zoom set again to ', ('f', 7), ' (GCam had ', ('f', 5), ')'])
a.go('poll')
a.L('clrpend'); a.c4(3, 0); a.raw(0x5b | 3 << 8 | TH << 12, F_PEND)
a.L('nore')
# 1.5 s between switches
a.cs(3, S('X96Z449T')); a.inv(0x72, MGET, [0, 3]); a.mro(3); a.b21(0x38, 3, 'cool')
a.t21(0x1f, 3, T(LNG)); a.inv(0x6e, M(LNG, 'longValue', '()J'), [3]); a.raw(0x0b | 10 << 8)
a.raw(0x9c | 12 << 8, 8 | 10 << 8); a.raw(0x16 | 10 << 8, 1500); a.raw(0x31 | 14 << 8, 12 | 10 << 8); a.b21(0x3a, 14, 'poll')
a.L('cool')
a.inv(0x71, M('Lmod/lens/LensValue;', 'CurrentLensID', '()' + STR), []); a.mro(2); a.b21(0x38, 2, 'ret')
a.cs(3, S('4')); a.inv(0x6e, SEQ, [3, 2]); a.mr(3); a.b21(0x38, 3, 'nuw')
a.c32(7, fb(2.5)); a.raw(0x2e | 14 << 8, 5 | 7 << 8); a.b21(0x3a, 14, 'poll')
a.raw(0xa9 | 7 << 8, 5 | 7 << 8); a.cs(2, S('3')); a.go('switch')
a.L('nuw'); a.cs(3, S('3')); a.inv(0x6e, SEQ, [3, 2]); a.mr(3); a.b21(0x38, 3, 'nmain')
a.c32(7, fb(2.43)); a.raw(0x2e | 14 << 8, 5 | 7 << 8); a.b21(0x3a, 14, 'mdown')
a.raw(0xa9 | 7 << 8, 5 | 7 << 8); a.cs(2, S('5')); a.go('switch')
a.L('mdown'); a.cs(2, S('4')); a.c32(7, fb(2.4)); a.go('down')
a.L('nmain'); a.cs(3, S('5')); a.inv(0x6e, SEQ, [3, 2]); a.mr(3); a.b21(0x38, 3, 'ret')
a.cs(2, S('3')); a.c32(7, fb(2.35))
# down: v2 target, v7 zoom there. At 1.0x: pinch-out events (npa.a < 0.985, changing) or slider held at the left end
a.L('down')
a.c32(10, fb(0.01)); a.raw(0xa6 | 10 << 8, 6 | 10 << 8); a.raw(0x2e | 14 << 8, 5 | 10 << 8); a.b21(0x3c, 14, 'notmin')
a.raw(0x54 | 3 << 8 | TH << 12, F_NSN); a.b21(0x38, 3, 'slider'); a.t21(0x1f, 3, T(NSN))
a.raw(0x54 | 3 << 8 | 3 << 12, F(NSN, 'd', SGD)); a.b21(0x38, 3, 'slider')
a.inv(0x6e, M(SGD, 'isInProgress', '()Z'), [3]); a.mr(4); a.b21(0x38, 4, 'nopinch')
a.inv(0x6e, M(SGD, 'getCurrentSpan', '()F'), [3]); a.mr(10)
a.raw(0x52 | 11 << 8 | TH << 12, F_SS); a.c4(12, 0); a.raw(0x2d | 14 << 8, 11 | 12 << 8); a.b21(0x39, 14, 'hasspan')
a.raw(0x59 | 10 << 8 | TH << 12, F_SS); a.go('slider')
a.L('hasspan'); a.c32(12, fb(0.85)); a.raw(0xa8 | 12 << 8, 11 | 12 << 8); a.raw(0x2e | 14 << 8, 10 | 12 << 8); a.b21(0x3a, 14, 'pinchdown')
a.go('slider')
a.L('nopinch'); a.c4(10, 0); a.raw(0x59 | 10 << 8 | TH << 12, F_SS)
a.L('slider')
a.raw(0x54 | 3 << 8 | 1 << 12, F(NVU, 'y', SEEK)); a.b21(0x38, 3, 'poll')
a.inv(0x6e, M(VIEW, 'isPressed', '()Z'), [3]); a.mr(3); a.b21(0x38, 3, 'nopress')
a.raw(0x53 | 10 << 8 | TH << 12, F_PR); a.raw(0x16 | 12 << 8, 0); a.raw(0x31 | 14 << 8, 10 | 12 << 8); a.b21(0x39, 14, 'held')
a.raw(0x5a | 8 << 8 | TH << 12, F_PR); a.go('poll')
a.L('held'); a.raw(0x9c | 12 << 8, 8 | 10 << 8); a.raw(0x16 | 10 << 8, 600); a.raw(0x31 | 14 << 8, 12 | 10 << 8); a.b21(0x3a, 14, 'poll')
logs(a, ['X96_449 slider held at 1.0x'])
a.go('switch')
a.L('pinchdown'); logs(a, ['X96_449b pinch out at 1.0x (finger span -15 %)'])
a.go('switch')
a.L('nopress'); a.raw(0x16 | 10 << 8, 0); a.raw(0x5a | 10 << 8 | TH << 12, F_PR); a.go('poll')
a.L('notmin'); a.c4(10, 0); a.raw(0x59 | 10 << 8 | TH << 12, F_SS); a.raw(0x16 | 10 << 8, 0); a.raw(0x5a | 10 << 8 | TH << 12, F_PR)
a.go('poll')
# switch: v2 target id, v7 zoom on it
a.L('switch')
a.inv(0x71, M(LNG, 'valueOf', '(J)' + LNG), [8, 9]); a.mro(3); a.cs(4, S('X96Z449T')); a.inv(0x72, MPUT, [0, 4, 3])
a.inv(0x71, M(FLT, 'valueOf', '(F)' + FLT), [7]); a.mro(3); a.cs(4, S('X96Z449P')); a.inv(0x72, MPUT, [0, 4, 3])
a.inv(0x71, M('Lmod/lens/LensValue;', 'CurrentLensID', '()' + STR), []); a.mro(4)
logs(a, ['X96_449 zoom ', ('f', 5), ' on lens ', ('o', 4), ' -> lens ', ('o', 2), ' at ', ('f', 7)])
a.inv(0x71, SW, [2]); a.mr(3); a.b21(0x39, 3, 'ret')
a.cs(4, S('X96Z449P')); a.inv(0x72, MREM, [0, 4])
logs(a, ['X96_449 no lens button for lens ', ('o', 2)])
a.go('ret')
a.L('poll')
a.raw(0x54 | 3 << 8 | TH << 12, F_ACT); a.t21(0x1f, 3, T(ACT))
a.inv(0x6e, M(ACT, 'hasWindowFocus', '()Z'), [3]); a.mr(3)
a.raw(0x16 | 10 << 8, 50); a.b21(0x39, 3, 'p2'); a.raw(0x16 | 10 << 8, 500)
a.L('p2'); a.inv(0x6e, POST, [TH, 10, 11]); a.raw(0x0e)
a.L('retry')
a.raw(0x52 | 3 << 8 | TH << 12, F_TRY); a.raw(0xd8 | 3 << 8, 3 | 1 << 8); a.raw(0x59 | 3 << 8 | TH << 12, F_TRY)
a.c16(4, 12); a.b22(0x35, 3, 4, 'giveup')
a.raw(0x16 | 10 << 8, 300); a.inv(0x6e, POST, [TH, 10, 11]); a.raw(0x0e)
a.L('giveup'); logs(a, ['X96_449 zoom UI not found, zoom chain off for this lens']); a.raw(0x0e)
a.L('ret'); a.raw(0x0e)
a.L('t1')
a.L('h'); a.raw(0x0d | 0 << 8); logs(a, ['X96_449 zoom chain error: ', ('o', 0)], sb=1, t=2); a.raw(0x0e)
w = a.done(); c_run = (16, 1, 4, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

g.cls(C, OBJ, 0x1,
      [('<init>', '()V', 0x10001, c_init), ('start', '()V', 0x9, c_start), ('sw', '(' + STR + ')Z', 0x9, c_sw),
       ('find', '(' + OBJ + STR + ')' + OBJ, 0x9, c_find)],
      [('run', '()V', 0x1, c_run), ('post', '(J)V', 0x1, c_post)],
      ['Ljava/lang/Runnable;'],
      [('gen', OBJ), ('nvu', OBJ), ('act', OBJ), ('ajf', OBJ), ('pend', OBJ), ('tries', 'I'), ('lastA', 'F'),
       ('push', 'F'), ('nsn', OBJ), ('ss', 'F'), ('pendT', 'J'), ('pressT', 'J'), ('reapply', 'I')])

# ---- Lx96probe; ----
P = 'Lx96probe;'; CC = 'Landroid/hardware/camera2/CameraCharacteristics;'; CK = 'Landroid/hardware/camera2/CameraCharacteristics$Key;'
CM = 'Landroid/hardware/camera2/CameraManager;'; LST = 'Ljava/util/List;'; THR = 'Ljava/lang/Thread;'
a = A()   # once()V
a.inv(0x71, GP, []); a.mro(0); a.cs(1, S('X96P450')); a.inv(0x72, MGET, [0, 1]); a.mro(2); a.b21(0x39, 2, 'done')
a.inv(0x72, MPUT, [0, 1, 1])
a.t21(0x22, 2, T(P)); a.inv(0x70, M(P, '<init>', '()V'), [2])
a.t21(0x22, 3, T(THR)); a.inv(0x70, M(THR, '<init>', '(Ljava/lang/Runnable;)V'), [3, 2]); a.inv(0x6e, M(THR, 'start', '()V'), [3])
a.L('done'); a.raw(0x0e)
p_once = (4, 0, 3, a.done())
a = A(); a.inv(0x70, M(OBJ, '<init>', '()V'), [0]); a.raw(0x0e); p_init = (1, 1, 1, a.done())
# run()V on its own thread. v15 this. v0 ctx / cm, v1 id index, v2 ids, v3 id, v4 chars, v5 keys, v6 n, v7 i, v8 key, v9 name, v10 val str, v11 limit
a = A(); a.L('t0')
a.c4(1, 0)
a.L('wait')
a.raw(0x62 | 0 << 8, F(AUX, 'GetInstance', AUX)); a.b21(0x39, 0, 'ctx')
a.c16(2, 10); a.b22(0x35, 1, 2, 'out'); a.raw(0xd8 | 1 << 8, 1 | 1 << 8)
a.raw(0x16 | 2 << 8, 1000); a.inv(0x71, M(THR, 'sleep', '(J)V'), [2, 3]); a.go('wait')
a.L('ctx')
a.inv(0x6e, M(VIEW, 'getContext', '()' + CTX), [0]); a.mro(0)
a.cs(1, S('camera')); a.inv(0x6e, M(CTX, 'getSystemService', '(' + STR + ')' + OBJ), [0, 1]); a.mro(0); a.t21(0x1f, 0, T(CM))
a.c4(1, 0)
a.L('idloop'); a.c4(2, 4); a.b22(0x35, 1, 2, 'out')
for k, cid in enumerate('3459'):
    a.c4(2, k); a.b22(0x33, 1, 2, 'i%d' % k); a.cs(3, S(cid)); a.go('have'); a.L('i%d' % k)
a.go('out')
a.L('have'); a.raw(0xd8 | 1 << 8, 1 | 1 << 8)
a.L('tc0')
a.inv(0x6e, M(CM, 'getCameraCharacteristics', '(' + STR + ')' + CC), [0, 3]); a.mro(4)
a.inv(0x6e, M(CC, 'getKeys', '()' + LST), [4]); a.mro(5); a.inv(0x72, M(LST, 'size', '()I'), [5]); a.mr(6)
logs(a, ['X96_450 probe camera ', ('o', 3), ': ', ('i', 6), ' characteristics'], sb=12, t=13)
a.c4(7, 0)
a.L('kloop'); a.b22(0x35, 7, 6, 'idloop')
a.inv(0x72, M(LST, 'get', '(I)' + OBJ), [5, 7]); a.mro(8); a.raw(0xd8 | 7 << 8, 7 | 1 << 8); a.t21(0x1f, 8, T(CK))
a.inv(0x6e, M(CK, 'getName', '()' + STR), [8]); a.mro(9)
a.inv(0x6e, M(CC, 'get', '(' + CK + ')' + OBJ), [4, 8]); a.mro(10)
a.c4(11, 1); a.t21(0x23, 11, T('[' + OBJ)) if False else None
a.raw(0x23 | 12 << 8 | 11 << 12, T('[' + OBJ)); a.c4(11, 0); a.raw(0x4d | 10 << 8, 12 | 11 << 8)
a.inv(0x71, M('Ljava/util/Arrays;', 'deepToString', '([' + OBJ + ')' + STR), [12]); a.mro(10)
a.c16(11, 1500)
a.cs(12, S('StreamConfigurationMap')); a.inv(0x6e, M(STR, 'contains', '(Ljava/lang/CharSequence;)Z'), [10, 12]); a.mr(12)
a.b21(0x38, 12, 'lim'); a.c16(11, 30000)
a.L('lim'); a.inv(0x6e, M(STR, 'length', '()I'), [10]); a.mr(12); a.b22(0x37, 12, 11, 'short')
a.c4(12, 0); a.inv(0x6e, M(STR, 'substring', '(II)' + STR), [10, 12, 11]); a.mro(10)
a.L('short')
logs(a, ['X96_450 cam ', ('o', 3), ' ', ('o', 9), ' = ', ('o', 10)], sb=12, t=13)
a.go('kloop')
a.L('tc1')
a.L('hc'); a.raw(0x0d | 10 << 8); logs(a, ['X96_450 probe camera ', ('o', 3), ' failed: ', ('o', 10)], sb=12, t=13); a.go('idloop')
a.L('out'); logs(a, ['X96_450 probe done'], sb=12, t=13); a.raw(0x0e)
a.L('t1')
a.L('h'); a.raw(0x0d | 0 << 8); logs(a, ['X96_450 probe failed: ', ('o', 0)], sb=1, t=2); a.raw(0x0e)
w = a.done()
L_ = a.lab
p_run = (16, 1, 4, w, [(L_['t0'], L_['tc0'] - L_['t0'], L_['h']), (L_['tc0'], L_['tc1'] - L_['tc0'], L_['hc']),
                       (L_['tc1'], L_['t1'] - L_['tc1'], L_['h'])])
g.cls(P, OBJ, 0x1, [('<init>', '()V', 0x10001, p_init), ('once', '()V', 0x9, p_once)], [('run', '()V', 0x1, p_run)],
      ['Ljava/lang/Runnable;'], [])
dex = g.build()
out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/classes8.dex'
open(out, 'wb').write(dex)
print(out, len(dex))
