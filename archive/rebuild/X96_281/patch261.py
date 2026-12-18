#!/usr/bin/env python3
"""X96_261 helper part: (1) the 50 MP warm-up (257) is now opt-in: Download/x96_warm257_on.txt. (2) save Android's crash report of a native crash (owner 18:23: stutter + 'crashed without reason';
log z31: the previous run ended with reason=5 APP CRASH(NATIVE), status=11 (SIGSEGV), 2 s after a fresh start, right
after the run before it had quit itself (EXIT_SELF); no Java stack, no logcat).
crash261(info): for each previous-run record that exit259 logs with reason 5 (native crash), 4 (Java crash) or 6 (ANR),
copy ApplicationExitInfo.getTraceInputStream() (the tombstone / stack report Android keeps) to
Download/x96_crash_<pid>.pb once; log 'X96_261 saved crash report …'. Off: Download/x96_logcat258_off.txt."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_261' in src: sys.exit('already patched for 261')
assert hashlib.sha256(src.encode()).hexdigest().startswith('2769a461a2cc'), 'expected the exact X96_260 helper_gen.py'
def rep(a, b):
    global src
    assert src.count(a) == 1, a[:90]; src = src.replace(a, b)
rep("    a.inv(0x6e,sbt,[12]); a.mro(0); a.inv(0x71,lg,[0])\n    a.raw(0xd8|10<<8,10|1<<8); a.go('lp')\n",
    "    a.inv(0x6e,sbt,[12]); a.mro(0); a.inv(0x71,lg,[0])\n    a.inv(0x71,g.M(ME,'crash261','('+OBJ+')V'),[11])   # X96_261\n    a.raw(0xd8|10<<8,10|1<<8); a.go('lp')\n")
CODE = r"""
    # X96_261: crash261(Object info v11): save getTraceInputStream() of a crash / ANR record to Download/x96_crash_<pid>.pb
    AEI = 'Landroid/app/ApplicationExitInfo;'; INS = 'Ljava/io/InputStream;'; FOS = 'Ljava/io/FileOutputStream;'
    a=A(); a.L('t0')
    a.cs(0,S('x96_logcat258_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')
    a.t21(0x1f,11,g.T(AEI)); a.inv(0x6e,g.M(AEI,'getReason','()I'),[11]); a.mr(10)
    a.c4(1,5); a.b22(0x32,10,1,'go'); a.c4(1,4); a.b22(0x32,10,1,'go'); a.c4(1,6); a.b22(0x32,10,1,'go'); a.go('r')
    a.L('go'); a.inv(0x6e,g.M(AEI,'getPid','()I'),[11]); a.mr(2)
    a.t21(0x22,3,tSB); a.inv(0x70,sbi,[3]); app(a,3,0,'x96_crash_'); a.inv(0x6e,sbI,[3,2]); app(a,3,0,'.pb'); a.inv(0x6e,sbt,[3]); a.mro(3)
    a.cs(0,S('Download')); a.inv(0x71,pubdir,[0]); a.mro(0); a.t21(0x22,4,g.T(FILE)); a.inv(0x70,finit,[4,0,3])
    a.inv(0x6e,g.M(FILE,'exists','()Z'),[4]); a.mr(0); a.b21(0x39,0,'r')
    a.inv(0x6e,g.M(AEI,'getTraceInputStream','()'+INS),[11]); a.mro(5); a.b21(0x39,5,'have')
    a.cs(0,S('X96_261 no crash report kept by Android for this record')); a.inv(0x71,lg,[0]); a.go('r')
    a.L('have'); a.t21(0x22,6,g.T(FOS)); a.inv(0x70,g.M(FOS,'<init>','('+FILE+')V'),[6,4])
    a.c16(0,16384); a.raw(0x23|7<<8|0<<12,g.T('[B')); a.c4(8,0)
    a.L('lp'); a.inv(0x6e,g.M(INS,'read','([B)I'),[5,7]); a.mr(9); a.b21(0x3d,9,'dn')
    a.c4(0,0); a.inv(0x6e,g.M(FOS,'write','([BII)V'),[6,7,0,9]); a.raw(0xb0|8<<8|9<<12); a.go('lp')
    a.L('dn'); a.inv(0x6e,g.M(INS,'close','()V'),[5]); a.inv(0x6e,g.M(FOS,'close','()V'),[6])
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_261 saved crash report Download/'); a.inv(0x6e,sbs,[0,3]); app(a,0,1,' (')
    a.inv(0x6e,sbI,[0,8]); app(a,0,1,' bytes, reason '); a.inv(0x6e,sbI,[0,10]); app(a,0,1,')'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])
    a.L('r'); a.L('t1'); a.raw(0x0e)
    a.L('h'); a.raw(0x0d|0<<8); a.inv(0x6e,ots,[0]); a.mro(0); a.cs(1,S('X96_261 crash report not saved: ')); a.inv(0x6e,g.M(STR,'concat','('+STR+')'+STR),[1,0]); a.mro(1); a.inv(0x71,lg,[1]); a.raw(0x0e)
    w=a.done(); code_crash261=(12,1,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
"""
rep("    code_balET254=bal254(True); code_balISO254=bal254(False)\n", "    code_balET254=bal254(True); code_balISO254=bal254(False)\n" + CODE)
rep("('cap260','(I)I',0x9,code_cap260), ", "('cap260','(I)I',0x9,code_cap260), ('crash261','('+OBJ+')V',0x9,code_crash261), ")
# X96_261: the 257 warm-up stalled the camera in log z31 (sent 50 ms after the activity stopped -> 9 s of almost no frames;
# sent 0.7 s before a stop -> the next open failed for 3 s with a black screen). Now off unless Download/x96_warm257_on.txt exists.
rep("    a.cs(0,S('x96_warm257_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')",
    "    a.cs(0,S('x96_warm257_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'r')   # X96_261: opt-in")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
