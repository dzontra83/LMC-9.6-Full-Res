#!/usr/bin/env python3
"""X96_258 helper part: crash and freeze diagnostics (owner 17:07: stability first, "Ok start").
- install258(): at every camera session start (onConfigured) wraps the process's default uncaught-exception handler
  (once; again if someone replaced it) with LX96Ueh258: a Java crash writes 'X96_258 CRASH thread=... + stack' and this
  app's logcat to x96.txt, then hands over to the previous handler (normal crash).
- dump258(why, force): this app's last 400 logcat lines (our X96 tag left out) appended to x96.txt as one entry, at
  most every 5 s unless forced. Called on a capture failure with reason 0 (ERROR), on the first 'no 50 MP frame in 3 s'
  of a freeze (rate limit) and, forced, on a crash. Off: Download/x96_logcat258_off.txt.
Shows what GCam and the camera service said when a shot freezes or the app closes, so the recovery (owner's item 2)
can be built on what really happens."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_258' in src: sys.exit('already patched for 258')
assert hashlib.sha256(src.encode()).hexdigest().startswith('c2e157a05956'), 'expected the exact X96_257 helper_gen.py'
def rep(a, b):
    global src
    assert src.count(a) == 1, a[:90]; src = src.replace(a, b)
DUMP = "g.M(ME,'dump258','('+STR+'Z)V')"
# call sites
rep("    a.inv(0x71, g.M(ME,'reset150','()V'), [])\n",
    "    a.inv(0x71, g.M(ME,'reset150','()V'), [])\n    a.inv(0x71, g.M(ME,'install258','()V'), [])   # X96_258\n")
rep("    a.L('out'); a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0])\n",
    "    a.L('out'); a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0])\n"
    "    a.iof(1, 14, tCF); a.b21(0x38, 1, 'rx2'); a.t21(0x1f, 14, tCF); a.inv(0x6e, cfr, [14]); a.mr(1); a.b21(0x39, 1, 'rx2')   # X96_258: reason 0\n"
    "    a.cs(1, S('capture failed, reason 0 (ERROR)')); a.c4(2, 0); a.inv(0x71, " + DUMP + ", [1, 2])\n")
rep("    a.inv(0x6e, sbo, [10, 14]); a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0]); a.raw(0x11 | 14 << 8)\n    a.L('hret')",
    "    a.inv(0x6e, sbo, [10, 14]); a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0])\n"
    "    a.cs(0, S('no 50 MP frame in 3 s')); a.c4(1, 0); a.inv(0x71, " + DUMP + ", [0, 1])   # X96_258\n"
    "    a.raw(0x11 | 14 << 8)\n    a.L('hret')")
CODE = r"""
    # X96_258: dump258(String why v14, Z force v15): this app's logcat (X96 tag out) into x96.txt, <= 1 per 5 s unless forced
    RT = 'Ljava/lang/Runtime;'; PROC = 'Ljava/lang/Process;'; ISR = 'Ljava/io/InputStreamReader;'; BR = 'Ljava/io/BufferedReader;'
    a=A(); a.L('t0')
    a.cs(0,S('x96_logcat258_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')
    a.inv(0x71,getp,[]); a.mro(9); a.inv(0x71,now,[]); a.mrw(2)
    a.b21(0x39,15,'go')
    a.cs(0,S('X96LC258')); a.inv(0x72,mget,[9,0]); a.mro(1); a.b21(0x38,1,'go'); a.t21(0x1f,1,tLNG); a.inv(0x6e,llv,[1]); a.mrw(4)
    a.raw(0x9c|4<<8,2|4<<8); a.raw(0x16|6<<8,5000); a.raw(0x31|0<<8,4|6<<8); a.b21(0x3a,0,'r')
    a.L('go'); a.inv(0x71,lvo,[2,3]); a.mro(1); a.cs(0,S('X96LC258')); a.inv(0x72,mput,[9,0,1])
    a.inv(0x71,g.M(RT,'getRuntime','()'+RT),[]); a.mro(5)
    args = ('logcat','-d','-t','400','-v','threadtime','X96:S')
    a.c4(0,len(args)); a.raw(0x23|6<<8|0<<12,g.T('['+STR))
    for i,s_ in enumerate(args): a.cs(1,S(s_)); a.c4(0,i); a.raw(0x4d|1<<8,6|0<<8)
    a.inv(0x6e,g.M(RT,'exec','(['+STR+')'+PROC),[5,6]); a.mro(7)
    a.inv(0x6e,g.M(PROC,'getInputStream','()Ljava/io/InputStream;'),[7]); a.mro(8)
    a.t21(0x22,10,g.T(ISR)); a.inv(0x70,g.M(ISR,'<init>','(Ljava/io/InputStream;)V'),[10,8])
    a.t21(0x22,11,g.T(BR)); a.inv(0x70,g.M(BR,'<init>','(Ljava/io/Reader;)V'),[11,10])
    a.t21(0x22,12,tSB); a.inv(0x70,sbi,[12]); app(a,12,0,'X96_258 LOGCAT ('); a.inv(0x6e,sbs,[12,14]); app(a,12,0,'; last 400 lines of this app, X96 tag left out):\n')
    a.c4(13,0)
    a.L('lp'); a.inv(0x6e,g.M(BR,'readLine','()'+STR),[11]); a.mro(1); a.b21(0x38,1,'dn')
    a.inv(0x6e,sbs,[12,1]); app(a,12,0,'\n'); a.raw(0xd8|13<<8,13|1<<8); a.c16(0,600); a.b22(0x34,13,0,'lp')
    a.L('dn'); a.inv(0x6e,g.M(BR,'close','()V'),[11]); a.inv(0x6e,g.M(PROC,'destroy','()V'),[7])
    a.inv(0x6e,sbt,[12]); a.mro(0); a.inv(0x71,lg,[0])
    a.L('r'); a.L('t1'); a.raw(0x0e)
    a.L('h'); a.raw(0x0d|0<<8); a.inv(0x6e,ots,[0]); a.mro(0); a.cs(1,S('X96_258 LOGCAT failed: ')); a.inv(0x6e,g.M(STR,'concat','('+STR+')'+STR),[1,0]); a.mro(1); a.inv(0x71,lg,[1]); a.raw(0x0e)
    w=a.done(); code_dump258=(16,2,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_258: install258(): default uncaught-exception handler wrapped once (again if replaced)
    UEH = 'LX96Ueh258;'; TUEH = 'Ljava/lang/Thread$UncaughtExceptionHandler;'; THR = 'Ljava/lang/Thread;'
    a=A(); a.L('t0')
    a.inv(0x71,g.M(THR,'getDefaultUncaughtExceptionHandler','()'+TUEH),[]); a.mro(0)
    a.iof(1,0,g.T(UEH)); a.b21(0x39,1,'r')
    a.t21(0x22,2,g.T(UEH)); a.inv(0x70,g.M(UEH,'<init>','('+TUEH+')V'),[2,0])
    a.inv(0x71,g.M(THR,'setDefaultUncaughtExceptionHandler','('+TUEH+')V'),[2])
    a.cs(3,S('X96_258 crash handler installed (a crash writes its stack and the logcat of this app here first)')); a.inv(0x71,lg,[3])
    a.L('r'); a.L('t1'); a.raw(0x0e)
    a.L('h'); a.raw(0x0e)
    w=a.done(); code_install258=(4,0,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # LX96Ueh258: <init>(prev) v0 this v1 prev; uncaughtException(Thread v6, Throwable v7), this v5
    fPREV258 = g.Fd(UEH,'prev',TUEH)
    a=A(); a.inv(0x70,g.M(OBJ,'<init>','()V'),[0]); a.raw(0x5b|1<<8|0<<12,fPREV258); a.raw(0x0e); code_ueh_init258=(2,2,1,a.done())
    a=A(); a.L('t0')
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_258 CRASH thread='); a.inv(0x6e,g.M(THR,'getName','()'+STR),[6]); a.mro(1); a.inv(0x6e,sbs,[0,1])
    app(a,0,1,'\n'); a.inv(0x71,g.M('Landroid/util/Log;','getStackTraceString','(Ljava/lang/Throwable;)'+STR),[7]); a.mro(1); a.inv(0x6e,sbs,[0,1])
    a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])
    a.cs(0,S('crash')); a.c4(1,1); a.inv(0x71,""" + DUMP + r""",[0,1])
    a.L('t1')
    a.L('after'); a.raw(0x54|0<<8|5<<12,fPREV258); a.b21(0x38,0,'r'); a.inv(0x72,g.M(TUEH,'uncaughtException','('+THR+'Ljava/lang/Throwable;)V'),[0,6,7])
    a.L('r'); a.raw(0x0e)
    a.L('h'); a.raw(0x0d|0<<8); a.go('after')
    w=a.done(); code_ueh_run258=(8,3,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
"""
rep("    code_balET254=bal254(True); code_balISO254=bal254(False)\n", "    code_balET254=bal254(True); code_balISO254=bal254(False)\n" + CODE)
rep("('warm257','()V',0x9,code_warm257), ",
    "('warm257','()V',0x9,code_warm257), ('dump258','('+STR+'Z)V',0x9,code_dump258), ('install258','()V',0x9,code_install258), ")
rep("    g.cls(LIFT154,OBJ,0x1,",
    "    g.cls('LX96Ueh258;', OBJ, 0x1, [('<init>', '(Ljava/lang/Thread$UncaughtExceptionHandler;)V', 0x10001, code_ueh_init258)],\n"
    "          [('uncaughtException', '(Ljava/lang/Thread;Ljava/lang/Throwable;)V', 0x1, code_ueh_run258)],\n"
    "          ['Ljava/lang/Thread$UncaughtExceptionHandler;'], [('prev', 'Ljava/lang/Thread$UncaughtExceptionHandler;')])   # X96_258\n"
    "    g.cls(LIFT154,OBJ,0x1,")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
