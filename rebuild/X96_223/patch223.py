#!/usr/bin/env python3
"""X96_223 = X96_222 + shots in a row keep the previous shot's frames + tele HDR+e burst to the plan.
Owner 16:22: 'Do both, but carefully' (log 4567e270).

1) Shots in a row (X96_223 KEEP / PREV). GCam asks for a shot's frames as it works through them; while it is still
   merging the shot before, the last requests of shot N (its Bento ultrashort slot and the post-shutter slot) can come
   after shot N+1 has started. Before, BEGIN of shot N+1 closed shot N's unused 50 MP frames, so those requests took
   shot N+1's frames (wrong moment in shot N, missing frames + 3 s waits in shot N+1: log 4567e270, 4 x 4 s).
   Now:
   - begin150 -> keep223(): the previous kept set is closed first; then up to 3 of the ending shot's unused frames
     (its Bento ultrashort frame if not given yet + the 2 oldest regular frames) move to a 'previous' store
     (X96PQ223 + its ultra set / given flag / fire time / start time); the rest are closed as before.
   - next150 -> cls223(original): a request belongs to the previous shot when its original (12 MP) timestamp is
     older than the new shot's start by more than 3.5 s, or older than the midpoint between the two starts.
     Then prevTake223() serves it from the previous store only (ultra frame for its post-shutter slot, else the
     oldest regular frame); none left -> the original 12 MP frame at once (no 3 s wait), the new shot is not touched.
   - Any other reset (session change, app stop) closes the previous store. Start time = elapsedRealtimeNanos (the
     camera clock is REALTIME, same clock as the frame timestamps).
   x96_keep223_off.txt = old behaviour (nothing kept).
2) Tele HDR+e (no short/long pair, 'BRACKET fallback'): X96_157 TRIM was skipped, so a 30-frame plan kept the 28
   burst (2 x 3 s waits). Now TRIM also runs without a pair when the plan is above 25 (26..30 -> plan + 2, max 32);
   plans up to 25 without a pair keep the old 28 burst."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_223' in src: sys.exit('already patched for 223')
assert hashlib.sha256(src.encode()).hexdigest().startswith('851b9126'), 'expected the exact X96_222 helper_gen.py'

def rep(old, new, n=1):
    global src
    assert src.count(old) == n, (src.count(old), old[:100])
    src = src.replace(old, new)

# ---- 2) tele TRIM without a bracket pair (plan > 25 only)
rep("    a.cs(3,S('X96BRACKET157')); a.inv(0x72,mget,[9,3]); a.mro(3); a.b21(0x38,3,'trimdone157')\n",
    "    # X96_223: the bracket pair is checked after the plan (below): no pair -> TRIM only for plans above 25\n")
rep("    a.raw(0x16|2<<8,30); a.raw(0x31|5<<8,6|2<<8); a.b21(0x3c,5,'trimdone157')   # X96_221: plans up to 30 get plan + 3\n",
    "    a.raw(0x16|2<<8,30); a.raw(0x31|5<<8,6|2<<8); a.b21(0x3c,5,'trimdone157')   # X96_221: plans up to 30 get plan + 3\n"
    "    a.cs(3,S('X96BRACKET157')); a.inv(0x72,mget,[9,3]); a.mro(3); a.b21(0x39,3,'br223'); a.raw(0x16|2<<8,25); a.raw(0x31|5<<8,6|2<<8); a.b21(0x3d,5,'trimdone157'); a.L('br223')   # X96_223\n")

# ---- 1) clear150: close the previous store unless keep223 just filled it; the start time goes with the generation
rep("    a=A(); a.inv(0x71,getp,[]); a.mro(0)\n    for k in ('X96GEN150',",
    "    a=A(); a.inv(0x71,getp,[]); a.mro(0)\n"
    "    a.cs(1,S('X96KEEP223')); a.inv(0x72,mrem,[0,1]); a.mro(2); a.b21(0x39,2,'kept223'); a.inv(0x71,g.M(ME,'closePrev223','()V'),[]); a.L('kept223'); a.cs(1,S('X96BT223')); a.inv(0x72,mrem,[0,1])   # X96_223\n"
    "    for k in ('X96GEN150',")

# ---- begin150: keep223 first, start time last
rep("    a=A(); a.inv(0x71,g.M(ME,'clear150','()V'),[]); a.inv(0x71,getp,[]); a.mro(0); a.t21(0x22,1,g.T(OBJ));",
    "    a=A(); a.inv(0x71,g.M(ME,'keep223','()V'),[]); a.inv(0x71,g.M(ME,'clear150','()V'),[]); a.inv(0x71,getp,[]); a.mro(0); a.t21(0x22,1,g.T(OBJ));")
rep("    a.raw(0x000e); code_begin150=(3,0,3,a.done())\n",
    "    a.inv(0x71,g.M('Landroid/os/SystemClock;','elapsedRealtimeNanos','()J'),[]); a.mrw(1); a.inv(0x71,lvo,[1,2]); a.mro(1); a.cs(2,S('X96BT223')); a.inv(0x72,mput,[0,2,1])   # X96_223\n"
    "    a.raw(0x000e); code_begin150=(3,0,3,a.done())\n")

# ---- new methods (after take150)
NEW = r'''
    # X96_223: previous-shot store. closePrev223(): close the kept frames, drop the keys.
    a=A(); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96PQ223')); a.inv(0x72,mrem,[0,1]); a.mro(2); a.b21(0x38,2,'keys'); a.t21(0x1f,2,tCLQ)
    a.L('loop'); a.inv(0x6e,clqp,[2]); a.mro(3); a.b21(0x38,3,'keys'); a.t21(0x1f,3,tPNG); a.inv(0x6e,pngc,[3]); a.go('loop')
    a.L('keys')
    for k in ('X96PU223','X96PUG223','X96PF223','X96PBT223'):
        a.cs(1,S(k)); a.inv(0x72,mrem,[0,1])
    a.raw(0x000e); code_closePrev223=(4,0,2,a.done())
    # keep223() (inside begin150, under the lock): previous set closed; the ending shot's ultra frame (not given yet)
    #   + its 2 oldest regular frames move to the previous store; the rest are closed. KEEP flag tells clear150.
    a=A(); a.inv(0x71,g.M(ME,'closePrev223','()V'),[]); a.inv(0x71,getp,[]); a.mro(0)
    a.cs(1,S('x96_keep223_off.txt')); a.inv(0x71,flag154,[1]); a.mr(2); a.b21(0x39,2,'ret')
    a.cs(1,S('X96Q')); a.inv(0x72,mget,[0,1]); a.mro(2); a.b21(0x38,2,'ret'); a.t21(0x1f,2,tCLQ)
    a.cs(1,S('X96BT223')); a.inv(0x72,mget,[0,1]); a.mro(3); a.b21(0x38,3,'ret')
    a.t21(0x22,4,tCLQ); a.inv(0x70,clqi,[4]); a.c4(5,0)
    a.cs(1,S('X96USET189')); a.inv(0x72,mget,[0,1]); a.mro(6); a.t21(0x1f,6,tCHM)   # cast before any null test (ART verifier merges types)
    a.cs(1,S('X96UGIVEN189')); a.inv(0x72,mget,[0,1]); a.mro(10)
    a.L('tl'); a.inv(0x6e,clqp,[2]); a.mro(7); a.b21(0x38,7,'tdone'); a.t21(0x1f,7,tPNG)
    a.b21(0x38,6,'reg'); a.b21(0x39,10,'reg'); a.inv(0x6e,PNGD189,[7]); a.mrw(8); a.inv(0x71,lvo,[8,9]); a.mro(8); a.inv(0x6e,CK189,[6,8]); a.mr(9); a.b21(0x39,9,'keepit')
    a.L('reg'); a.c4(9,2); a.b22(0x35,5,9,'closeit'); a.raw(0xd8|5<<8,5|1<<8)
    a.L('keepit'); a.inv(0x6e,clqo,[4,7]); a.go('tl')
    a.L('closeit'); a.inv(0x6e,pngc,[7]); a.go('tl')
    a.L('tdone'); a.inv(0x6e,clqs,[4]); a.mr(5); a.b21(0x38,5,'ret')
    a.cs(1,S('X96PQ223')); a.inv(0x72,mput,[0,1,4]); a.cs(1,S('X96PBT223')); a.inv(0x72,mput,[0,1,3])
    a.b21(0x38,6,'m1'); a.cs(1,S('X96PU223')); a.inv(0x72,mput,[0,1,6]); a.L('m1')
    a.b21(0x38,10,'m2'); a.cs(1,S('X96PUG223')); a.inv(0x72,mput,[0,1,10]); a.L('m2')
    a.cs(1,S('X96FIRETS189')); a.inv(0x72,mget,[0,1]); a.mro(7); a.b21(0x38,7,'m3'); a.cs(1,S('X96PF223')); a.inv(0x72,mput,[0,1,7]); a.L('m3')
    a.cs(1,S('X96KEEP223')); a.inv(0x72,mput,[0,1,4])
    a.t21(0x22,7,tSB); a.inv(0x70,sbi,[7]); app(a,7,1,'X96_223 KEEP '); a.inv(0x6e,sbI,[7,5]); app(a,7,1,' unused 50 MP frame(s) of the previous shot for its late requests'); a.inv(0x6e,sbt,[7]); a.mro(7); a.inv(0x71,lg,[7])
    a.L('ret'); a.raw(0x000e); code_keep223=(11,0,3,a.done())
    # cls223(original): 1 = request of the previous shot (original older than new start - 3.5 s, or than the midpoint).
    a=A(); a.inv(0x71,getp,[]); a.mro(0)
    a.cs(1,S('X96PQ223')); a.inv(0x72,mget,[0,1]); a.mro(2); a.b21(0x38,2,'no')
    a.cs(1,S('X96PBT223')); a.inv(0x72,mget,[0,1]); a.mro(3); a.b21(0x38,3,'no'); a.t21(0x1f,3,tLNG); a.inv(0x6e,llv,[3]); a.mrw(4)
    a.cs(1,S('X96BT223')); a.inv(0x72,mget,[0,1]); a.mro(3); a.b21(0x38,3,'no'); a.t21(0x1f,3,tLNG); a.inv(0x6e,llv,[3]); a.mrw(6)
    a.inv(0x72,g.M(PRW,'d','()J'),[12]); a.mrw(8)
    a.raw(0x18|10<<8, 3500000000 & 65535, (3500000000 >> 16) & 65535, 0, 0); a.raw(0x9c|10<<8, 6|10<<8); a.raw(0x31|1<<8, 8|10<<8); a.b21(0x3a,1,'yes')
    a.raw(0x9b|10<<8, 4|6<<8); a.raw(0x9b|2<<8, 8|8<<8); a.raw(0x31|1<<8, 2|10<<8); a.b21(0x3a,1,'yes')
    a.L('no'); a.c4(0,0); a.raw(0x0f); a.L('yes'); a.c4(0,1); a.raw(0x0f); code_cls223=(13,1,2,a.done())
    # prevTakeInner223(original): from the previous store only. Post-shutter slot + ultra not given -> ultra frame,
    #   else the oldest regular frame; none -> null (original kept at once).
    a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0)
    a.cs(1,S('X96PQ223')); a.inv(0x72,mget,[0,1]); a.mro(2); a.b21(0x38,2,'none'); a.t21(0x1f,2,tCLQ)
    a.cs(1,S('X96PU223')); a.inv(0x72,mget,[0,1]); a.mro(3); a.t21(0x1f,3,tCHM); a.b21(0x38,3,'regular')   # cast first (ART verifier)
    a.cs(1,S('X96PUG223')); a.inv(0x72,mget,[0,1]); a.mro(4); a.b21(0x39,4,'regular')
    a.cs(1,S('X96PF223')); a.inv(0x72,mget,[0,1]); a.mro(4); a.iof(5,4,tLNG); a.b21(0x38,5,'regular'); a.t21(0x1f,4,tLNG); a.inv(0x6e,llv,[4]); a.mrw(4)
    a.inv(0x72,g.M(PRW,'d','()J'),[13]); a.mrw(6); a.raw(0x31|8<<8,6|4<<8); a.b21(0x3d,8,'regular')
    a.inv(0x6e,CLQIT189,[2]); a.mro(8)
    a.L('uloop'); a.inv(0x72,ITER189,[8]); a.mr(9); a.b21(0x38,9,'regular'); a.inv(0x72,NEXT189,[8]); a.mro(10); a.t21(0x1f,10,tPNG); a.inv(0x6e,PNGD189,[10]); a.mrw(11); a.inv(0x71,lvo,[11,12]); a.mro(11); a.inv(0x6e,CK189,[3,11]); a.mr(9); a.b21(0x38,9,'uloop')
    a.inv(0x6e,CLQREM189,[2,10]); a.mr(9); a.b21(0x38,9,'uloop'); a.cs(1,S('X96PUG223')); a.inv(0x72,mput,[0,1,11]); a.inv(0x71,map148,[13,10])
    a.cs(1,S('X96_223 PREV late post-shutter slot of the previous shot: its Bento ultrashort frame')); a.inv(0x71,lg,[1]); a.raw(0x11|10<<8)
    a.L('regular'); a.inv(0x6e,CLQIT189,[2]); a.mro(8)
    a.L('rloop'); a.inv(0x72,ITER189,[8]); a.mr(9); a.b21(0x38,9,'none'); a.inv(0x72,NEXT189,[8]); a.mro(10); a.t21(0x1f,10,tPNG); a.b21(0x38,3,'take')
    a.inv(0x6e,PNGD189,[10]); a.mrw(11); a.inv(0x71,lvo,[11,12]); a.mro(11); a.inv(0x6e,CK189,[3,11]); a.mr(9); a.b21(0x39,9,'rloop')
    a.L('take'); a.inv(0x6e,CLQREM189,[2,10]); a.mr(9); a.b21(0x38,9,'rloop'); a.inv(0x71,map148,[13,10])
    a.cs(1,S('X96_223 PREV late request of the previous shot served from its own frames')); a.inv(0x71,lg,[1]); a.raw(0x11|10<<8)
    a.L('t1'); a.L('none'); a.c4(10,0); a.raw(0x11|10<<8)
    a.L('h'); a.raw(0x0d|1<<8); a.cs(1,S('X96_223 prevTake exception; original kept')); a.inv(0x71,lg,[1]); a.c4(10,0); a.raw(0x11|10<<8)
    w=a.done(); code_prevTakeInner223=(14,1,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    code_prevTake223=locked150('prevTakeInner223','('+PRW+')'+PNG,1,True)
'''
rep("    code_take150=locked150('takeInner150','('+OBJ+PRW+')'+PNG,2,True)\n",
    "    code_take150=locked150('takeInner150','('+OBJ+PRW+')'+PNG,2,True)\n" + NEW)

# ---- next150: previous-shot requests first, never touching the new shot
rep("    a=A(); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96GEN150')); a.inv(0x72,mget,[0,1]); a.mro(2); a.b21(0x38,2,'none')\n    a.cs(1,S('X96H'));",
    "    a=A(); a.inv(0x71,g.M(ME,'cls223','('+PRW+')Z'),[10]); a.mr(1); a.b21(0x38,1,'cur223')   # X96_223\n"
    "    a.inv(0x71,g.M(ME,'prevTake223','('+PRW+')'+PNG),[10]); a.mro(1); a.b21(0x39,1,'got')\n"
    "    a.cs(1,S('X96_223 PREV late request of the previous shot: none of its frames left, original kept')); a.inv(0x71,lg,[1]); a.c4(1,0); a.raw(0x11|1<<8)\n"
    "    a.L('cur223'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96GEN150')); a.inv(0x72,mget,[0,1]); a.mro(2); a.b21(0x38,2,'none')\n    a.cs(1,S('X96H'));")

# ---- method table
rep("('next150','('+PRW+')'+PNG,0x9,code_next150),",
    "('next150','('+PRW+')'+PNG,0x9,code_next150), ('closePrev223','()V',0x9,code_closePrev223), ('keep223','()V',0x9,code_keep223), ('cls223','('+PRW+')Z',0x9,code_cls223), ('prevTakeInner223','('+PRW+')'+PNG,0x9,code_prevTakeInner223), ('prevTake223','('+PRW+')'+PNG,0x9,code_prevTake223),")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest())
