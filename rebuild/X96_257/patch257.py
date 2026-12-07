#!/usr/bin/env python3
"""X96_257 helper part: 50 MP warm-up after the camera opens (owner 16:46: "do number 1").
Two logs (z8 main, z27 tele) show the first 50 MP shot after a fresh start freezing the whole camera for ~7 s (no
50 MP frame, viewfinder stops), then GCam's own still request fails and GCam closes. Later shots work.
warm257() runs on GCam's viewfinder ZSL result ('ISO' hook, after the 'X96 zsl exposure' line): in 50 MP mode, with a
rear 50 MP session (X96S) and reader (X96R), on the 3rd viewfinder result of each session, with no burst in progress
(X96T) and no Download/x96_warm257_off.txt, it sends ONE still request (TEMPLATE_STILL_CAPTURE, the same vivo keys as
the burst, AE as the template) to the 50 MP reader only, no callback. The camera does its first full-size switch
before the user's first shot; the frame arrives with no active burst and receive150 drops it
('X96_150 DROP image without active reader/burst'). Once per session (X96WARM257 = the session).
Log: 'X96_257 50 MP warm-up capture sent (once per camera session; the frame is dropped)'."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_257' in src: sys.exit('already patched for 257')
assert hashlib.sha256(src.encode()).hexdigest().startswith('c5f1b9a8ad7f'), 'expected the exact X96_256 helper_gen.py'
def rep(a, b):
    global src
    assert src.count(a) == 1, a[:90]; src = src.replace(a, b)
# call site: end of the ZSL viewfinder result handler
rep("    a.raw(0x62 | 7 << 8, cAES); a.inv(0x72, proa, [14, 7]); a.mro(7); app(a, 10, 0, ' aeState='); a.inv(0x6e, sbo, [10, 7])\n"
    "    a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0])\n    a.L('iret')",
    "    a.raw(0x62 | 7 << 8, cAES); a.inv(0x72, proa, [14, 7]); a.mro(7); app(a, 10, 0, ' aeState='); a.inv(0x6e, sbo, [10, 7])\n"
    "    a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0])\n"
    "    a.inv(0x71, g.M(ME, 'warm257', '()V'), [])   # X96_257: 50 MP warm-up once per session\n    a.L('iret')")
CODE = r"""
    # X96_257: warm257(): one 50 MP still request per camera session, on the 3rd viewfinder result, frame dropped
    a=A(); a.L('t0')
    a.inv(0x71,g.M(ME,'on','()Z'),[]); a.mr(0); a.b21(0x38,0,'r')
    a.inv(0x71,getp,[]); a.mro(9); a.cs(0,S('X96S')); a.inv(0x72,mget,[9,0]); a.mro(10); a.b21(0x38,10,'r')
    a.cs(0,S('X96R')); a.inv(0x72,mget,[9,0]); a.mro(11); a.b21(0x38,11,'r')
    a.cs(0,S('X96WARM257')); a.inv(0x72,mget,[9,0]); a.mro(1); a.b22(0x32,1,10,'r')                 # done for this session
    a.cs(0,S('X96T')); a.inv(0x72,mget,[9,0]); a.mro(1); a.b21(0x39,1,'r')                         # burst in progress
    a.cs(0,S('X96WS257')); a.inv(0x72,mget,[9,0]); a.mro(1); a.b22(0x32,1,10,'cnt')
    a.inv(0x72,mput,[9,0,10]); a.c4(2,1); a.go('put')                                               # new session: first result
    a.L('cnt'); a.cs(0,S('X96WC257')); a.inv(0x72,mget,[9,0]); a.mro(1); a.c4(2,0); a.b21(0x38,1,'inc'); a.t21(0x1f,1,tINT2); a.inv(0x6e,ivl,[1]); a.mr(2)
    a.L('inc'); a.raw(0xd8|2<<8,2|1<<8)
    a.L('put'); a.inv(0x71,ivo,[2]); a.mro(1); a.cs(0,S('X96WC257')); a.inv(0x72,mput,[9,0,1])
    a.c4(3,3); a.b22(0x34,2,3,'r')                                                                   # wait for the 3rd result
    a.cs(0,S('x96_warm257_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')
    a.cs(0,S('X96WARM257')); a.inv(0x72,mput,[9,0,10])                                              # once, even if it fails
    a.t21(0x1f,10,tSES); a.t21(0x1f,11,tIR); a.inv(0x6e,sesdev,[10]); a.mro(14)
    a.c4(8,2); a.inv(0x6e,dcr,[14,8]); a.mro(12)
    for k, v in VKEYS + [('vivo.control.is_pro_mode', 1), ('com.vivo.current_ui_module', 74)]:
        a.t21(0x22,2,tKEY); a.cs(3,S(k)); a.t21(0x1c,4,tINTc); a.inv(0x70,kinit,[2,3,4])
        a.c16(3,v); a.inv(0x71,ivo,[3]); a.mro(3); a.inv(0x6e,bset,[12,2,3])
    a.inv(0x6e,devid,[14]); a.mro(2); a.cs(3,S('9')); a.inv(0x6e,oeq,[3,2]); a.mr(3); a.b21(0x38,3,'n9')
    a.t21(0x22,2,tKEY); a.cs(3,S('vivo.control.extLensInfo')); a.t21(0x1c,4,tIARR); a.inv(0x70,kinit,[2,3,4])
    a.c4(4,3); a.raw(0x23|3<<8|4<<12,tIARR)
    for i, v in enumerate((1, 200, 2)): a.c16(5,v); a.c4(4,i); a.raw(0x4b|5<<8,3|4<<8)
    a.inv(0x6e,bset,[12,2,3])
    a.L('n9')
    a.inv(0x6e,irs,[11]); a.mro(2); a.inv(0x6e,badd,[12,2]); a.inv(0x6e,bbuild,[12]); a.mro(2)
    a.c4(3,0); a.c4(4,0); a.inv(0x6e,sescap,[10,2,3,4])
    a.cs(0,S('X96_257 50 MP warm-up capture sent (once per camera session; the frame is dropped)')); a.inv(0x71,lg,[0])
    a.L('r'); a.L('t1'); a.raw(0x0e)
    a.L('h'); a.raw(0x0d|0<<8); a.inv(0x6e,ots,[0]); a.mro(0); a.cs(1,S('X96_257 warm-up failed: ')); a.inv(0x6e,g.M(STR,'concat','('+STR+')'+STR),[1,0]); a.mro(1); a.inv(0x71,lg,[1]); a.raw(0x0e)
    w=a.done(); code_warm257=(16,0,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
"""
rep("    code_balET254=bal254(True); code_balISO254=bal254(False)\n", "    code_balET254=bal254(True); code_balISO254=bal254(False)\n" + CODE)
rep("('balISO254','(JII)I',0x9,code_balISO254), ", "('balISO254','(JII)I',0x9,code_balISO254), ('warm257','()V',0x9,code_warm257), ")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
