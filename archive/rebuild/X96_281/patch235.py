#!/usr/bin/env python3
"""X96_235 = X96_234 + GPU priority for GCam's GL processing contexts (helper_gen.py; native x217gl.c).
Owner: 'viewfinder is really choppy after GR1 taken shot, and while it's processing ..... GR3 is fine' (video + log
b2f25fc3). Video frame times: after the GR1 shot 66-161 ms display gaps until ~2 s before the JPEG; after the GR3 shot
none over 50 ms. Camera frames keep arriving in both (AF_VF lines), so the stalls are the GPU: GR1's Sabre merge
(merge 1, GLES) on 50 MP frames vs GR3's merge 3.
Native (libx96cfa187.so, x217gl.c): GCam's eglCreateContext import gets EGL_CONTEXT_PRIORITY_LEVEL_IMG = LOW when the
display lists EGL_IMG_context_priority (configs chosen with an explicit EGL_WINDOW_BIT and contexts that already ask
for a priority keep theirs; failed creation is repeated without it). JNI w(I mode).
Java: gpu235() - on by default, off with x96_gpulow235_off.txt; installs at every activity resume (X96_142 site,
before the camera opens) and at sq217; logs 'X96_235 GPU_PRIO hook rc=' when the rc changes. The GR1 SABRE_QUAD line
(sqlog217) gets the context counters."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_235' in src: sys.exit('already patched for 235')
assert hashlib.sha256(src.encode()).hexdigest().startswith('d0bcb840'), 'expected the exact X96_234 helper_gen.py'
def rep(a, b, n=1):
    global src
    assert src.count(a) == n, (src.count(a), a[:90]); src = src.replace(a, b)
# class method w(I)I
rep("('s','(I)I',0x109,None),('u','(I)I',0x109,None),('t','(II)I',0x109,None)])",
    "('s','(I)I',0x109,None),('u','(I)I',0x109,None),('t','(II)I',0x109,None),('w','(I)I',0x109,None)])   # X96_235 w")
# gpu235() after sq217's code
anchor = "    w=a.done(); code_sq217=(5,0,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])\n"
rep(anchor, anchor + """
    # X96_235: gpu235() - GCam GL contexts at LOW GPU priority (default) / off (x96_gpulow235_off.txt); logs rc changes.
    w235n=g.M('LX96Cfa187;','w','(I)I')
    a=A(); a.L('t0'); a.c4(1,1)
    a.cs(0,S('x96_gpulow235_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'on'); a.c4(1,0)
    a.L('on'); a.c16(2,21); a.inv(0x71,u217n,[2]); a.mr(2)   # previous rc
    a.inv(0x71,w235n,[1]); a.mr(3); a.b22(0x32,2,3,'r')
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,4,'X96_235 GPU_PRIO hook rc='); a.inv(0x6e,sbI,[0,3]); app(a,0,4,' mode='); a.inv(0x6e,sbI,[0,1])
    app(a,0,4,' (rc 1: GCam eglCreateContext -> EGL_CONTEXT_PRIORITY LOW; -2 GCam lib not loaded yet, retried; 0 off)'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])
    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_gpu235=(5,0,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
""")
# sq217 calls gpu235 first (retry point after the GCam lib is loaded)
rep("    a=A(); a.L('t0'); a.c4(1,0)\n    a.cs(0,S('quick_save')); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[0]); a.mr(0); a.c4(2,3); a.b22(0x33,0,2,'sh')\n",
    "    a=A(); a.inv(0x71,g.M(ME,'gpu235','()V'),[]); a.L('t0'); a.c4(1,0)   # X96_235\n    a.cs(0,S('quick_save')); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[0]); a.mr(0); a.c4(2,3); a.b22(0x33,0,2,'sh')\n")
# activity resume (X96_142 site, before the camera opens)
rep("a.inv(0x71, g.M(ME, 'startGyro205', '(' + STR + ')V'), [2])   # X96_205\n",
    "a.inv(0x71, g.M(ME, 'startGyro205', '(' + STR + ')V'), [2])   # X96_205\n    a.inv(0x71, g.M(ME, 'gpu235', '()V'), [])   # X96_235: hook GCam's eglCreateContext before the camera opens\n")
# GR1 counters line
rep("    a.c4(2,5); a.inv(0x71,u217n,[2]); a.mr(2); a.b21(0x38,2,'out')\n",
    "    for lab,idx in ((' | X96_235 GPU_PRIO gcamContexts=',16),(' lowered=',17),(' windowKept=',18),(' retriedPlain=',19),(' ext=',20),(' granted=',22),(' hadPrio=',23),(' rc=',21)):   # granted 12547 LOW, 12546 MEDIUM\n"
    "        app(a,0,1,lab); a.c16(2,idx); a.inv(0x71,u217n,[2]); a.mr(2); a.inv(0x6e,sbI,[0,2])\n"
    "    a.c4(2,5); a.inv(0x71,u217n,[2]); a.mr(2); a.b21(0x38,2,'out')\n")
rep("('sq217','()V',0x9,code_sq217),", "('sq217','()V',0x9,code_sq217), ('gpu235','()V',0x9,code_gpu235),")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
