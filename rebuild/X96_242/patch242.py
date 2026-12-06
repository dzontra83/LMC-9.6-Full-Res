#!/usr/bin/env python3
"""X96_242 = X96_241 + GPU night denoise (helper_gen.py part; native: x242gpu.inc / x242_nr.glsl).
crg212 (GCam's final RGB): flags |= 16 (GPU path, off with x96_gpunr242_off.txt) and bits 8-15 = luma NR strength
L = Lmax * (viewfinder ISO - 400) / 1200 in 0..Lmax, Lmax 128 (0.5, "light"), 205 with x96_lumanr242_strong.txt,
0 with x96_lumanr242_off.txt. Log: X96_242 GPU_NR line (native n(0..16)) when the GPU path was asked for."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_242' in src: sys.exit('already patched for 242')
assert hashlib.sha256(src.encode()).hexdigest().startswith('be894a5e'), 'expected the exact X96_241 helper_gen.py'
def rep(a, b):
    global src
    assert src.count(a) == 1, a[:80]; src = src.replace(a, b)
# 1 luma strength + GPU flag, right before "return if flags == 0"
rep("    a.L('noshadow'); a.b21(0x38,8,'ret')\n",
"""    a.L('noshadow')
    # X96_242: GPU night denoise; luma NR strength L = Lmax * (ISO - 400) / 1200 in 0..Lmax (ISO v12), flags |= 16 | L << 8
    a.cs(9,S('x96_gpunr242_off.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x39,9,'nogpu242')
    a.c16(11,128); a.cs(9,S('x96_lumanr242_strong.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x38,9,'lm242'); a.c16(11,205)
    a.L('lm242'); a.cs(9,S('x96_lumanr242_off.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x38,9,'lo242'); a.c4(11,0)
    a.L('lo242'); a.raw(0xd0|9<<8|12<<12,(-400)&0xffff); a.raw(0x92|9<<8,9|11<<8); a.raw(0xd3|9<<8|9<<12,1200)
    a.b21(0x3b,9,'l0242'); a.c4(9,0); a.L('l0242'); a.b22(0x37,9,11,'l1242'); a.raw(0x01|9<<8|11<<12)
    a.L('l1242'); a.raw(0xe0|9<<8,9|8<<8); a.raw(0xb6|8<<8|9<<12); a.raw(0xde|8<<8,8|16<<8)
    a.L('nogpu242'); a.b21(0x38,8,'ret')
""")
# 2 log line after the 213 tint line
rep("""    a.cs(0,S('X96_213 TINT dU32 dV32 dU64 dV64 (x1/16 level) neutral ref applied, white point (B-Y)/Y (R-Y)/Y x1000:')); a.c16(1,30); a.c16(2,9); a.inv(0x71,g.M(ME,'dlog213','('+STR+'II)V'),[0,1,2])
    a.L('ret');""",
"""    a.cs(0,S('X96_213 TINT dU32 dV32 dU64 dV64 (x1/16 level) neutral ref applied, white point (B-Y)/Y (R-Y)/Y x1000:')); a.c16(1,30); a.c16(2,9); a.inv(0x71,g.M(ME,'dlog213','('+STR+'II)V'),[0,1,2])
    a.c16(1,24); a.inv(0x71,g.M('LX96Cfa187;','n','(I)I'),[1]); a.mr(1); a.b21(0x38,1,'ret')   # X96_242: GPU path asked for
    a.cs(0,S('X96_242 GPU_NR rc ms strips luma chroma (Q8) | luma sigma x100 per 32-level bin x8 | ctx (1 surfaceless, 2 pbuffer) priority failed-stage GL-error (rc < 0: CPU path used):'))
    a.c4(1,0); a.c16(2,17); a.inv(0x71,g.M(ME,'dlog242','('+STR+'II)V'),[0,1,2])
    a.L('ret');""")
# 3 dlog242 = dlog213 reading native n() instead of d()
rep("""    w=a.done(); code_dlog213=(9,3,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
""", """    w=a.done(); code_dlog213=(9,3,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_242: dlog242(String head v6, I from v7, I n v8): lg(head + ' ' + n(from) + ...)
    n242n=g.M('LX96Cfa187;','n','(I)I')
    a=A(); a.L('t0'); a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); a.inv(0x6e,sbs,[0,6]); a.raw(0x01|2<<8|7<<12); a.raw(0x90|3<<8,7|8<<8)
    a.L('lp'); a.b22(0x35,2,3,'end'); a.cs(1,S(' ')); a.inv(0x6e,sbs,[0,1]); a.inv(0x71,n242n,[2]); a.mr(4); a.inv(0x6e,sbI,[0,4]); a.raw(0xd8|2<<8,2|1<<8); a.go('lp')
    a.L('end'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0]); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_dlog242=(9,3,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
""")
rep("('dlog213','('+STR+'II)V',0x9,code_dlog213), ", "('dlog213','('+STR+'II)V',0x9,code_dlog213), ('dlog242','('+STR+'II)V',0x9,code_dlog242), ")
rep("('s','(I)I',0x109,None),('u','(I)I',0x109,None)", "('s','(I)I',0x109,None),('u','(I)I',0x109,None),('n','(I)I',0x109,None)")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
