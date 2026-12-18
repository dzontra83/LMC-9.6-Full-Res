#!/usr/bin/env python3
"""X96_272 helper part. Owner 07:21 / 07:42 (after a clean force stop, so not the dirty-install case): the first GR1 ZSL
shot's 28-frame 50 MP captureBurst produced nothing for 12 s (no frames, no failures, no lost buffers, 3.0 GB free);
GCam got 12 MP stand-ins (4 s each) and its native code crashed (SIGSEGV, GcamTasks) after the activity restart. The
next shot, in the new process, got frames 0.5 s after the burst. 'Happening more often' -> do something, without
touching the viewfinder.
retry272()V: when GCam waits for a 50 MP frame, 2 s have passed, no 50 MP frame of this shot was taken yet
(X96TAKEN264 absent) and no retry was done for this shot (X96RT272), the shot's burst (X96BL272, kept by fire150 with
its session X96SES272) is submitted once more with the shot's own callback and handler. Normal shots never reach it
(first frame ~0.5-0.7 s); nothing runs on the viewfinder path; no abortCaptures (it would flush the preview). Log:
'X96_272 RETRY …' with free memory."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_272' in src: sys.exit('already patched for 272')
assert hashlib.sha256(src.encode()).hexdigest().startswith('c3a9d0089e40'), 'expected the exact X96_271 helper_gen.py'
def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:90], src.count(old)); src = src.replace(old, new)
# fire150: keep the burst and its session for the retry
rep("    a.inv(0x6e, g.M(SES, 'captureBurst', '(' + LST + CB + HND + ')I'), [10, 2, 0, 5])\n",
    "    a.inv(0x6e, g.M(SES, 'captureBurst', '(' + LST + CB + HND + ')I'), [10, 2, 0, 5])\n"
    "    a.cs(3, S('X96BL272')); a.inv(0x72, mput, [9, 3, 2]); a.cs(3, S('X96SES272')); a.inv(0x72, mput, [9, 3, 10])   # X96_272\n")
# per-shot reset
rep("    for k in ('X96TAKEN264','X96GEN150',", "    for k in ('X96BL272','X96SES272','X96RT272','X96TAKEN264','X96GEN150',")
# wait loop: retry after 2 s without any 50 MP frame
rep("a.L('shortwait'); a.raw(0x16|7<<8,4000);",
    "a.L('shortwait'); a.raw(0x16|7<<8,2000); a.raw(0x31|9<<8,5|7<<8); a.b21(0x3a,9,'nort272'); a.inv(0x71,g.M(ME,'retry272','()V'),[]); a.L('nort272'); a.raw(0x16|7<<8,4000);")
CODE = r'''
    # X96_272: retry272()V - see patch272.py
    a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0)
    a.cs(1,S('X96RT272')); a.inv(0x72,mget,[0,1]); a.mro(2); a.b21(0x39,2,'ret')
    a.cs(2,S('X96TAKEN264')); a.inv(0x72,mget,[0,2]); a.mro(3); a.b21(0x39,3,'ret')
    a.inv(0x72,mput,[0,1,1])
    a.cs(1,S('X96BL272')); a.inv(0x72,mget,[0,1]); a.mro(2); a.b21(0x38,2,'ret'); a.t21(0x1f,2,tLST)
    a.cs(1,S('X96SES272')); a.inv(0x72,mget,[0,1]); a.mro(3); a.b21(0x38,3,'ret'); a.t21(0x1f,3,g.T(SES))
    a.cs(1,S('X96CB148')); a.inv(0x72,mget,[0,1]); a.mro(4); a.b21(0x38,4,'ret'); a.t21(0x1f,4,g.T(CB))
    a.cs(1,S('X96H')); a.inv(0x72,mget,[0,1]); a.mro(5); a.b21(0x38,5,'ret'); a.t21(0x1f,5,tHND)
    a.inv(0x6e,g.M(SES,'captureBurst','('+LST+CB+HND+')I'),[3,2,4,5])
    a.cs(1,S('X96_272 RETRY: no 50 MP frame 2 s into the shot, its 50 MP burst sent again (once per shot)')); a.inv(0x71,lg,[1])
    a.cs(1,S('retry272')); a.inv(0x71,g.M(ME,'mem259','('+STR+')V'),[1])
    a.L('t1'); a.L('ret'); a.raw(0x0e)
    a.L('h'); a.raw(0x0d|0<<8); a.inv(0x6e,ots,[0]); a.mro(0); a.cs(1,S('X96_272 RETRY failed: ')); a.inv(0x6e,g.M(STR,'concat','('+STR+')'+STR),[1,0]); a.mro(1); a.inv(0x71,lg,[1]); a.raw(0x0e)
    w=a.done(); code_retry272=(8,0,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
'''
rep("    code_balET254=bal254(True); code_balISO254=bal254(False)\n", "    code_balET254=bal254(True); code_balISO254=bal254(False)\n" + CODE)
rep("('nzw267','(DI)D',0x9,code_nzw267),", "('nzw267','(DI)D',0x9,code_nzw267), ('retry272','()V',0x9,code_retry272),")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
