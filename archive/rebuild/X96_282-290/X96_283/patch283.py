#!/usr/bin/env python3
"""X96_283 on exact ChatGPT 282. Adjust GR1 sharpness, extend 255 to UW, and add guarded raw column gain correction."""
import hashlib,sys
from pathlib import Path
p=Path(sys.argv[1] if len(sys.argv)>1 else 'helper_gen.py'); src=p.read_text()
assert hashlib.sha256(src.encode()).hexdigest()=='0f11e9be1b77fd8da4bb82be4a95766d578a220b2c60138cd9dc16bae8c8c040'
def rep(a,b,n=1):
 global src
 assert src.count(a)==n,(a[:120],src.count(a));src=src.replace(a,b)
rep('a.c16(2,1150)','a.c16(2,1100)',2);rep('a.c16(2,1075)','a.c16(2,1050)');rep('x1.15','x1.10',4);rep('x1.075','x1.05')
rep("        a.cs(5,S('3')); a.inv(0x6e,oeq,[5,4]); a.mr(5); a.b21(0x38,5,'keep')                  # main camera only", "        a.cs(5,S('3')); a.inv(0x6e,oeq,[5,4]); a.mr(5); a.b21(0x39,5,'lens283')\n        a.cs(5,S('4')); a.inv(0x6e,oeq,[5,4]); a.mr(5); a.b21(0x38,5,'keep')\n        a.L('lens283')   # X96_283: extend existing auto-ZSL balancing to UW only; tele and HDR+e untouched")
rep('X96_255 main ZSL longer shutter ET=', 'X96_283 main/UW ZSL longer shutter ET=')
# Use a separate method to keep register pressure and branch targets in mg160 unchanged. Both hooks call it; mode is checked inside.
rep("    a.inv(0x71, g.M(ME, 'hotq210', '(' + BB + 'III)V'), [6, 7, 9, 10])   # X96_217: hot photosites / stuck pairs on GR too", "    a.inv(0x71, g.M(ME, 'hotq210', '(' + BB + 'III)V'), [6, 7, 9, 10])   # X96_217: hot photosites / stuck pairs on GR too\n    a.inv(0x71, g.M(ME, 'stripe283', '('+BB+'I)V'), [6,7])   # X96_283: GR1 only (method gates mode)")
rep("    a.inv(0x71, g.M(ME, 'hotq210', '(' + BB + 'III)V'), [6, 7, 9, 10]); a.c4(13, 0)   # X96_210 hot photosites (quad, before ER)", "    a.inv(0x71, g.M(ME, 'hotq210', '(' + BB + 'III)V'), [6, 7, 9, 10]); a.c4(13, 0)   # X96_210 hot photosites (quad, before ER)\n    a.inv(0x71, g.M(ME, 'stripe283', '('+BB+'I)V'), [6,7])   # X96_283: before ER remosaic")
code=r'''
    # X96_283: guarded direct RAW16 buffer; active dimensions from the established ER lens geometry.
    # BB v16, stride v17. Return/log a mask of corrected Quad Bayer phases, not a correction of colour balance.
    a=A(); a.raw(0x08|9<<8,16); a.raw(0x02|14<<8,17); a.L('t0')
    a.inv(0x71,g.M(ME,'on','()Z'),[]); a.mr(0); a.b21(0x38,0,'r')
    a.cs(0,S('x96_stripe283_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')
    a.cs(0,S('quick_save')); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[0]); a.mr(0); a.b21(0x38,0,'modeok'); a.c4(1,3); a.b22(0x33,0,1,'r'); a.L('modeok')
    a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96ID')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b21(0x38,1,'r')
    a.cs(2,S('3')); a.inv(0x6e,oeq,[2,1]); a.mr(2); a.c16(12,8160); a.c16(13,6128); a.b21(0x39,2,'dimok')
    a.cs(2,S('5')); a.inv(0x6e,oeq,[2,1]); a.mr(2); a.c16(13,6144); a.b21(0x39,2,'dimok')
    a.cs(2,S('4')); a.inv(0x6e,oeq,[2,1]); a.mr(2); a.b21(0x38,2,'r'); a.c16(12,8192)
    a.L('dimok'); a.b21(0x38,9,'r'); a.inv(0x6e,g.M(BB,'isDirect','()Z'),[9]); a.mr(2); a.b21(0x38,2,'r'); a.inv(0x6e,g.M(BB,'isReadOnly','()Z'),[9]); a.mr(2); a.b21(0x39,2,'r')
    a.raw(0xda|2<<8,12|2<<8); a.b22(0x34,14,2,'r')  # stride >= 2*w
    a.c16(3,16384); a.b22(0x37,3,14,'r') # bound stride before multiplication (allow up to 16384 only, current reader)
    a.raw(0x92|2<<8,14|13<<8); a.inv(0x6e,g.M('Ljava/nio/Buffer;','capacity','()I'),[9]); a.mr(3); a.b22(0x34,3,2,'r')
    a.inv(0x71,BU187,[9]); a.mrw(10); a.invr(0x77,g.M('LX96Cfa187;','z','(JIII)I'),10,5); a.mr(2); a.b21(0x3d,2,'r')
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_283 RAW_COLUMN phases mask='); a.inv(0x6e,sbI,[0,2]); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])
    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_stripe283=(18,2,5,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
'''
# stride branch: if max < stride, reject, using if-lt (0x34).
code=code.replace("a.b22(0x37,3,14,'r')", "a.b22(0x34,3,14,'r')")
rep('    # X96_210: initial burst size for the 199 pace gate.',code+'\n    # X96_210: initial burst size for the 199 pace gate.')
rep("('hotq210','('+BB+'III)V',0x9,code_hotq210),", "('hotq210','('+BB+'III)V',0x9,code_hotq210), ('stripe283','('+BB+'I)V',0x9,code_stripe283),")
rep("('w','(I)I',0x109,None)])   # X96_235", "('w','(I)I',0x109,None),('z','(JIII)I',0x109,None)])   # X96_235")
p.write_text(src); print('X96_283 helper',hashlib.sha256(src.encode()).hexdigest())
