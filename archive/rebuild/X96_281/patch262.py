#!/usr/bin/env python3
"""X96_262 helper part (owner 18:41: "do both, but safely preserve 30 frames in ZSL and HDR+e").

Idea credited to MSL (his changelog: hold few camera frames, cancel instead of crash; no MSL code is used here).

1. Keep every planned frame. 260's HDR+e frame cut (12 / 8 frames when memory was low) is now off unless
   Download/x96_framecut262_on.txt exists. Instead of cutting, a new 50 MP shot waits until the previous shot has given
   its frames back:
   - hold262(Image): every 50 MP frame accepted for GCam is remembered (X96HELD262; not cleared by clear150).
   - alive262(Image)Z / live262()I: how many of them GCam still holds (a closed Image throws on getTimestamp()).
   - wait262(): before the burst, while the previous shot still holds frames and free memory is below 3500 MB, wait
     (100 ms steps, at most 15 s; 2 s if called on the main thread). Logs held / left frames and free memory.
     Off: Download/x96_wait262_off.txt.
   - The wait now runs before the burst lock (new fi() -> wait262() -> fiL262(), the old locked fire150). 260 waited
     inside the lock, which also blocked the image listener, reset and frame hand-over to GCam.
2. Why the app quit by itself (z31 18:23: EXIT_SELF, no crash line). prev262(info, index): when the newest exit record
   is EXIT_SELF (1), a Java crash (4), a native crash (5) or an ANR (6) from the last 3 minutes, dump262 writes this
   app's logcat from 8 s before that exit (up to 1500 lines, X96 tag left out). GCam's own fatal-error handler logs
   'Activity received a fatal error. Finishing activity' there. Off with Download/x96_logcat258_off.txt."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_262' in src: sys.exit('already patched for 262')
assert hashlib.sha256(src.encode()).hexdigest().startswith('2754ab8b3b6f'), 'expected the exact X96_261 helper_gen.py'
def rep(a, b):
    global src
    assert src.count(a) == 1, a[:90]; src = src.replace(a, b)
# (1a) the old in-lock wait goes; the new wait sits in front of the lock
rep("    a.inv(0x71, g.M(ME,'wait260','()V'), [])   # X96_260\n", "")
rep("('fi', '(' + OBJ + OBJ + ')V', 0x9, code_fi), ",
    "('fiL262', '(' + OBJ + OBJ + ')V', 0x9, code_fi), ('fi', '(' + OBJ + OBJ + ')V', 0x9, code_fi262), ")
# (1b) frame cut opt-in
rep("    a.cs(1,S('x96_memguard260_off.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x39,1,'r')",
    "    a.cs(1,S('x96_framecut262_on.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x38,1,'r')   # X96_262: opt-in")
# (1c) remember every frame accepted for GCam
rep("    a.L('accept'); a.inv(0x6e,clqp,[1]); a.inv(0x71,g.M(ME,'accept150','('+IMG+')V'),[3]); a.go('loop')",
    "    a.L('accept'); a.inv(0x6e,clqp,[1]); a.inv(0x71,g.M(ME,'hold262','('+IMG+')V'),[3]); a.inv(0x71,g.M(ME,'accept150','('+IMG+')V'),[3]); a.go('loop')")
# (2) previous run's end
rep("    a.inv(0x71,g.M(ME,'crash261','('+OBJ+')V'),[11])   # X96_261\n",
    "    a.inv(0x71,g.M(ME,'crash261','('+OBJ+')V'),[11])   # X96_261\n    a.inv(0x71,g.M(ME,'prev262','('+OBJ+'I)V'),[11,10])   # X96_262\n")
CODE = r"""
    # ---- X96_262 ----
    HKEY = 'X96HELD262'; ITR = 'Ljava/util/Iterator;'
    # alive262(Image v2)Z: false once the Image is closed (getTimestamp throws)
    a=A(); a.L('t0'); a.inv(0x6e,imts,[2]); a.mrw(0); a.L('t1'); a.c4(0,1); a.raw(0x0f)
    a.L('h'); a.c4(0,0); a.raw(0x0f)
    w=a.done(); code_alive262=(3,1,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # hold262(Image v3)V
    a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S(HKEY)); a.inv(0x72,mget,[0,1]); a.mro(2); a.b21(0x39,2,'have')
    a.t21(0x22,2,tCLQ); a.inv(0x70,clqi,[2]); a.inv(0x72,mput,[0,1,2])
    a.L('have'); a.t21(0x1f,2,tCLQ); a.inv(0x6e,clqo,[2,3]); a.L('t1'); a.raw(0x0e)
    a.L('h'); a.raw(0x0e)
    w=a.done(); code_hold262=(4,1,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # live262()I: frames GCam still holds; closed ones are forgotten
    a=A(); a.c4(3,0); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S(HKEY)); a.inv(0x72,mget,[0,1]); a.mro(2); a.b21(0x38,2,'dn')
    a.t21(0x1f,2,tCLQ); a.inv(0x6e,g.M(CLQ,'iterator','()'+ITR),[2]); a.mro(4)
    a.L('lp'); a.inv(0x72,g.M(ITR,'hasNext','()Z'),[4]); a.mr(5); a.b21(0x38,5,'dn')
    a.inv(0x72,g.M(ITR,'next','()'+OBJ),[4]); a.mro(6); a.t21(0x1f,6,g.T(IMG)); a.inv(0x71,g.M(ME,'alive262','('+IMG+')Z'),[6]); a.mr(5); a.b21(0x38,5,'rm')
    a.raw(0xd8|3<<8,3|1<<8); a.go('lp')
    a.L('rm'); a.inv(0x72,g.M(ITR,'remove','()V'),[4]); a.go('lp')
    a.L('dn'); a.L('t1'); a.raw(0x0f|3<<8)
    a.L('h'); a.raw(0x0f|3<<8)
    w=a.done(); code_live262=(7,0,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # wait262()V
    LV=g.M(ME,'live262','()I'); MV2=g.M(ME,'memv260','()I'); LOOP='Landroid/os/Looper;'
    a=A(); a.L('t0')
    a.cs(0,S('x96_wait262_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')
    a.inv(0x71,g.M(ME,'on','()Z'),[]); a.mr(0); a.b21(0x38,0,'r')
    a.inv(0x71,getp,[]); a.mro(1); a.cs(2,S('X96S')); a.inv(0x72,mget,[1,2]); a.mro(2); a.b21(0x38,2,'r')
    a.inv(0x71,LV,[]); a.mr(3); a.b21(0x38,3,'r')
    a.inv(0x71,MV2,[]); a.mr(4); a.c16(5,3500); a.b22(0x35,4,5,'r')
    a.inv(0x71,g.M(LOOP,'myLooper','()'+LOOP),[]); a.mro(7); a.inv(0x71,g.M(LOOP,'getMainLooper','()'+LOOP),[]); a.mro(8)
    a.c16(6,150); a.b22(0x33,7,8,'st'); a.c16(6,20)
    a.L('st'); a.c4(9,0)
    a.L('lp'); a.b22(0x35,9,6,'dn')
    a.raw(0x16|10<<8,100); a.inv(0x71,sleep,[10,11]); a.raw(0xd8|9<<8,9|1<<8)
    a.inv(0x71,LV,[]); a.mr(12); a.b21(0x38,12,'dn')
    a.inv(0x71,MV2,[]); a.mr(13); a.b22(0x34,13,5,'lp')
    a.L('dn'); a.inv(0x71,LV,[]); a.mr(12); a.inv(0x71,MV2,[]); a.mr(13)
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_262 waited '); a.raw(0xda|1<<8,9|100<<8); a.inv(0x6e,sbI,[0,1])
    app(a,0,1,' ms for the previous shot: frames held '); a.inv(0x6e,sbI,[0,3]); app(a,0,1,' -> '); a.inv(0x6e,sbI,[0,12])
    app(a,0,1,', avail '); a.inv(0x6e,sbI,[0,4]); app(a,0,1,' -> '); a.inv(0x6e,sbI,[0,13]); app(a,0,1,' MB (all planned frames kept)')
    a.c16(1,20); a.b22(0x33,6,1,'lg'); app(a,0,1,' main thread, max 2 s')
    a.L('lg'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])
    a.L('r'); a.L('t1'); a.raw(0x0e)
    a.L('h'); a.raw(0x0e)
    w=a.done(); code_wait262=(14,0,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # fi(Object v0, Object v1): wait first, then the locked fire150
    a=A(); a.inv(0x71,g.M(ME,'wait262','()V'),[]); a.inv(0x71,g.M(ME,'fiL262','('+OBJ+OBJ+')V'),[0,1]); a.raw(0x0e)
    code_fi262=(2,2,2,a.done())
    # dump262(String why v13, long since v14/v15): this app's logcat since 'since' (ms, wall clock)
    RT2='Ljava/lang/Runtime;'; PROC2='Ljava/lang/Process;'; ISR2='Ljava/io/InputStreamReader;'; BR2='Ljava/io/BufferedReader;'
    a=A(); a.L('t0')
    a.inv(0x71,g.M(RT2,'getRuntime','()'+RT2),[]); a.mro(5)
    a.raw(0x16|0<<8,1000); a.raw(0x9e|2<<8,14|0<<8)
    a.t21(0x22,4,tSB); a.inv(0x70,sbi,[4]); a.inv(0x6e,sbj,[4,2,3]); app(a,4,1,'.000'); a.inv(0x6e,sbt,[4]); a.mro(4)
    args=('logcat','-d','-v','threadtime','-t',None,'X96:S')
    a.c4(0,len(args)); a.raw(0x23|6<<8|0<<12,g.T('['+STR))
    for i,s_ in enumerate(args):
        r_=4
        if s_ is not None: a.cs(1,S(s_)); r_=1
        a.c4(0,i); a.raw(0x4d|r_<<8,6|0<<8)
    a.inv(0x6e,g.M(RT2,'exec','(['+STR+')'+PROC2),[5,6]); a.mro(7)
    a.inv(0x6e,g.M(PROC2,'getInputStream','()Ljava/io/InputStream;'),[7]); a.mro(8)
    a.t21(0x22,10,g.T(ISR2)); a.inv(0x70,g.M(ISR2,'<init>','(Ljava/io/InputStream;)V'),[10,8])
    a.t21(0x22,11,g.T(BR2)); a.inv(0x70,g.M(BR2,'<init>','(Ljava/io/Reader;)V'),[11,10])
    a.t21(0x22,12,tSB); a.inv(0x70,sbi,[12]); app(a,12,1,'X96_262 LOGCAT ('); a.inv(0x6e,sbs,[12,13]); app(a,12,1,'; this app from 8 s before, X96 tag left out):\n')
    a.c4(9,0)
    a.L('lp'); a.inv(0x6e,g.M(BR2,'readLine','()'+STR),[11]); a.mro(1); a.b21(0x38,1,'dn')
    a.inv(0x6e,sbs,[12,1]); app(a,12,1,'\n'); a.raw(0xd8|9<<8,9|1<<8); a.c16(0,1500); a.b22(0x34,9,0,'lp')
    a.L('dn'); a.inv(0x6e,g.M(BR2,'close','()V'),[11]); a.inv(0x6e,g.M(PROC2,'destroy','()V'),[7])
    a.inv(0x6e,sbt,[12]); a.mro(0); a.inv(0x71,lg,[0])
    a.L('t1'); a.raw(0x0e)
    a.L('h'); a.raw(0x0d|0<<8); a.inv(0x6e,ots,[0]); a.mro(0); a.cs(1,S('X96_262 LOGCAT failed: ')); a.inv(0x6e,g.M(STR,'concat','('+STR+')'+STR),[1,0]); a.mro(1); a.inv(0x71,lg,[1]); a.raw(0x0e)
    w=a.done(); code_dump262=(16,3,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # prev262(Object info v10, int index v11)
    AEI2='Landroid/app/ApplicationExitInfo;'
    a=A(); a.L('t0'); a.b21(0x39,11,'r')
    a.cs(0,S('x96_logcat258_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')
    a.t21(0x1f,10,g.T(AEI2)); a.inv(0x6e,g.M(AEI2,'getReason','()I'),[10]); a.mr(0)
    for k in (1,4,5,6): a.c4(1,k); a.b22(0x32,0,1,'go')
    a.go('r')
    a.L('go'); a.inv(0x6e,g.M(AEI2,'getTimestamp','()J'),[10]); a.mrw(2); a.inv(0x71,now,[]); a.mrw(4)
    a.raw(0x9c|6<<8,4|2<<8); a.raw(0x17|8<<8,180000&0xffff,180000>>16); a.raw(0x31|1<<8,6|8<<8); a.b21(0x3c,1,'r')
    a.raw(0x16|8<<8,8000); a.raw(0x9c|6<<8,2|8<<8)
    a.t21(0x22,4,tSB); a.inv(0x70,sbi,[4]); app(a,4,1,'previous run ended by itself or crashed, reason '); a.inv(0x6e,sbI,[4,0]); a.inv(0x6e,sbt,[4]); a.mro(5)
    a.inv(0x71,g.M(ME,'dump262','('+STR+'J)V'),[5,6,7])
    a.L('r'); a.L('t1'); a.raw(0x0e)
    a.L('h'); a.raw(0x0e)
    w=a.done(); code_prev262=(12,2,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
"""
rep("    code_balET254=bal254(True); code_balISO254=bal254(False)\n", "    code_balET254=bal254(True); code_balISO254=bal254(False)\n" + CODE)
rep("('crash261','('+OBJ+')V',0x9,code_crash261), ",
    "('crash261','('+OBJ+')V',0x9,code_crash261), ('alive262','('+IMG+')Z',0x9,code_alive262), ('hold262','('+IMG+')V',0x9,code_hold262), "
    "('live262','()I',0x9,code_live262), ('wait262','()V',0x9,code_wait262), ('dump262','('+STR+'J)V',0x9,code_dump262), "
    "('prev262','('+OBJ+'I)V',0x9,code_prev262), ")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
