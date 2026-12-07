#!/usr/bin/env python3
"""X96_259 helper part: find out why the app dies during big / quick bursts (owner 17:16, log z28: 2 deaths).
Both deaths: the log just stops (no Java crash, so 258's handler never ran) right after 'X96_150 receive exception'
lines, i.e. the 50 MP ImageReader (32 images) could not hand out more frames, during a GR1 shot and a 20-frame HDR+e
ER shot. Most likely the system killed the app for memory (each 50 MP frame ~100 MB, plus our 100 MB ER buffers),
but the log cannot tell. This build records it:
- exit259(): once per app start (at the first camera session), Android's own record of how the app's previous run
  ended (ActivityManager.getHistoricalProcessExitReasons, last 3: reason such as LOW_MEMORY / CRASH_NATIVE / SIGNALED,
  memory at the time, description): 'X96_259 LAST EXIT #n ApplicationExitInfo(...)'.
- mem259(why): MemAvailable from /proc/meminfo, logged at every 50 MP burst ('X96_259 MEM at shot: avail=... MB') and
  at a receive exception.
- 'X96_150 receive exception: <exception>' now carries the exception text, plus the memory line and (rate limited)
  the logcat dump of 258."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_259' in src: sys.exit('already patched for 259')
assert hashlib.sha256(src.encode()).hexdigest().startswith('1199d0709da3'), 'expected the exact X96_258 helper_gen.py'
def rep(a, b):
    global src
    assert src.count(a) == 1, a[:90]; src = src.replace(a, b)
MEM = "g.M(ME,'mem259','('+STR+')V')"
# receive exception: text + memory + logcat
rep("a.L('h'); a.raw(0x0d|1<<8,0x1e); a.cs(1,S('X96_150 receive exception')); a.inv(0x71,lg,[1]); a.raw(0x000e); w=a.done(); code_oia=(4,2,1,w,",
    "a.L('h'); a.raw(0x0d|1<<8,0x1e); a.inv(0x6e,ots,[1]); a.mro(1); a.cs(0,S('X96_150 receive exception: ')); a.inv(0x6e,g.M(STR,'concat','('+STR+')'+STR),[0,1]); a.mro(1); a.inv(0x71,lg,[1])"
    "; a.cs(1,S('receive exception')); a.inv(0x71," + MEM + ",[1]); a.c4(0,0); a.inv(0x71,g.M(ME,'dump258','('+STR+'Z)V'),[1,0]); a.raw(0x000e); w=a.done(); code_oia=(4,2,2,w,")
# memory at every burst
rep("    a.L('x145burstready')\n", "    a.L('x145burstready')\n    a.cs(0, S('shot')); a.inv(0x71, " + MEM + ", [0])   # X96_259\n")
# exit reasons once per app start, next to the crash handler install
rep("    a.inv(0x71, g.M(ME,'install258','()V'), [])   # X96_258\n",
    "    a.inv(0x71, g.M(ME,'install258','()V'), [])   # X96_258\n    a.inv(0x71, g.M(ME,'exit259','()V'), [])   # X96_259\n")
CODE = r"""
    # X96_259: mem259(String why v15): MemAvailable (MB) from /proc/meminfo -> 'X96_259 MEM at <why>: avail=N MB'
    FR = 'Ljava/io/FileReader;'; BRD = 'Ljava/io/BufferedReader;'
    a=A(); a.L('t0')
    a.t21(0x22,0,g.T(FR)); a.cs(1,S('/proc/meminfo')); a.inv(0x70,g.M(FR,'<init>','('+STR+')V'),[0,1])
    a.t21(0x22,2,g.T(BRD)); a.inv(0x70,g.M(BRD,'<init>','(Ljava/io/Reader;)V'),[2,0])
    a.c4(5,0)
    a.L('lp'); a.inv(0x6e,g.M(BRD,'readLine','()'+STR),[2]); a.mro(3); a.b21(0x38,3,'dn')
    a.cs(4,S('MemAvailable:')); a.inv(0x6e,g.M(STR,'startsWith','('+STR+')Z'),[3,4]); a.mr(4); a.b21(0x38,4,'nx')
    a.cs(4,S('[^0-9]')); a.cs(6,S('')); a.inv(0x6e,g.M(STR,'replaceAll','('+STR+STR+')'+STR),[3,4,6]); a.mro(3)
    a.inv(0x71,g.M(INT,'parseInt','('+STR+')I'),[3]); a.mr(5)
    a.raw(0xd3|5<<8|5<<12,1024)                                                            # kB -> MB
    a.go('dn')
    a.L('nx'); a.go('lp')
    a.L('dn'); a.inv(0x6e,g.M(BRD,'close','()V'),[2])
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_259 MEM at '); a.inv(0x6e,sbs,[0,15]); app(a,0,1,': avail='); a.inv(0x6e,sbI,[0,5]); app(a,0,1,' MB')
    a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])
    a.L('t1'); a.raw(0x0e)
    a.L('h'); a.raw(0x0e)
    w=a.done(); code_mem259=(16,1,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_259: exit259(): once per process, the last 3 ApplicationExitInfo records of this app
    AT = 'Landroid/app/ActivityThread;'; APP = 'Landroid/app/Application;'; AMG = 'Landroid/app/ActivityManager;'; LSTi = 'Ljava/util/List;'
    a=A(); a.L('t0')
    a.inv(0x71,getp,[]); a.mro(9); a.cs(0,S('X96EXIT259')); a.inv(0x72,mget,[9,0]); a.mro(1); a.b21(0x39,1,'r'); a.inv(0x72,mput,[9,0,0])
    a.inv(0x71,g.M(AT,'currentApplication','()'+APP),[]); a.mro(2); a.b21(0x38,2,'r')
    a.cs(0,S('activity')); a.inv(0x6e,g.M(APP,'getSystemService','('+STR+')'+OBJ),[2,0]); a.mro(3); a.t21(0x1f,3,g.T(AMG))
    a.inv(0x6e,g.M(APP,'getPackageName','()'+STR),[2]); a.mro(4); a.c4(5,0); a.c4(6,3)
    a.inv(0x6e,g.M(AMG,'getHistoricalProcessExitReasons','('+STR+'II)'+LSTi),[3,4,5,6]); a.mro(7)
    a.inv(0x72,g.M(LSTi,'size','()I'),[7]); a.mr(8); a.c4(10,0)
    a.L('lp'); a.b22(0x35,10,8,'r')
    a.inv(0x72,g.M(LSTi,'get','(I)'+OBJ),[7,10]); a.mro(11)
    a.t21(0x22,12,tSB); a.inv(0x70,sbi,[12]); app(a,12,0,'X96_259 LAST EXIT #'); a.inv(0x6e,sbI,[12,10]); app(a,12,0,' '); a.inv(0x6e,sbo,[12,11])
    a.inv(0x6e,sbt,[12]); a.mro(0); a.inv(0x71,lg,[0])
    a.raw(0xd8|10<<8,10|1<<8); a.go('lp')
    a.L('r'); a.L('t1'); a.raw(0x0e)
    a.L('h'); a.raw(0x0d|0<<8); a.inv(0x6e,ots,[0]); a.mro(0); a.cs(1,S('X96_259 LAST EXIT not available: ')); a.inv(0x6e,g.M(STR,'concat','('+STR+')'+STR),[1,0]); a.mro(1); a.inv(0x71,lg,[1]); a.raw(0x0e)
    w=a.done(); code_exit259=(13,0,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
"""
rep("    code_balET254=bal254(True); code_balISO254=bal254(False)\n", "    code_balET254=bal254(True); code_balISO254=bal254(False)\n" + CODE)
rep("('install258','()V',0x9,code_install258), ",
    "('install258','()V',0x9,code_install258), ('mem259','('+STR+')V',0x9,code_mem259), ('exit259','()V',0x9,code_exit259), ")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
