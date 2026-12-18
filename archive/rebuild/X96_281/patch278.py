#!/usr/bin/env python3
"""X96_278 helper part. Owner 14:34 ("Try, let's see"): highlight priority the RawR way (X200U owner 14:22: RawR
shoots every 50 MP frame at the same, darker exposure (~-2 EV) and lifts it with tone mapping; no bracketing).
- hp278(Object)V on GCam's 'raw' frames (viewfinder / ZSL ring): with the switch on, every 8th RAW_SENSOR frame is
  sampled by N.lf (share of samples >= 1000 of 1023, x 1e5) into X96HI278.
- ev278(F)F at the end of the 230/231 ZSL EV curve (main 3 / tele 5): state X96HP278 turns on at >= 10 (0.01 %
  clipped, a lamp in the frame) and off below 3 (hysteresis: the darker viewfinder still shows a clipped lamp); while
  on, the offset gets -1.0 EV more (indoor -0.5 -> -1.5). GCam's HDR+ lifts the shadows. Logged on each change.
- Switch: Download/x96_hp278_on.txt or 'Highlight priority (278)' in the Experimental list. Off by default."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_278' in src: sys.exit('already patched for 278')
assert hashlib.sha256(src.encode()).hexdigest().startswith('da7a81ba4a7d'), 'expected the exact X96_277 helper_gen.py'
def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:90], src.count(old)); src = src.replace(old, new)
rep("('hl', '(' + BB + 'III)I', 0x109, None)", "('hl', '(' + BB + 'III)I', 0x109, None), ('lf', '(' + BB + 'III)I', 0x109, None)")
# 'raw' frames -> sample
rep("    a.cs(1, S('raw')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'out')\n",
    "    a.cs(1, S('raw')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'out')\n"
    "    a.inv(0x71, g.M(ME, 'hp278', '(' + OBJ + ')V'), [14])   # X96_278\n")
# EV curve end
rep("    a.L('cv231')\n", "    a.L('cv231')\n    a.inv(0x71, g.M(ME, 'ev278', '(F)F'), [9]); a.mr(9)   # X96_278: highlight priority\n")
CODE = r'''
    # X96_278: hp278(Object)V (p0 = v9) - sample every 8th GCam 'raw' frame for clipped light sources
    a=A(); a.L('t0'); a.cs(0,S('x96_hp278_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'r')
    a.iof(0,9,tPRW); a.b21(0x38,0,'r'); a.t21(0x1f,9,tPRW)
    a.inv(0x71,getp,[]); a.mro(1); a.cs(2,S('X96HC278')); a.inv(0x72,mget,[1,2]); a.mro(3); a.c4(4,0); a.b21(0x38,3,'c0')
    a.t21(0x1f,3,tINTc); a.inv(0x6e,ivl,[3]); a.mr(4)
    a.L('c0'); a.raw(0xd8|4<<8,4|1<<8); a.inv(0x71,ivo,[4]); a.mro(3); a.inv(0x72,mput,[1,2,3])
    a.raw(0xdd|5<<8,4|7<<8); a.b21(0x39,5,'r')                                                  # and-int/lit8: every 8th
    a.inv(0x72,g.M(PRW,'a','()I'),[9]); a.mr(5); a.c16(6,32); a.b22(0x33,5,6,'r')                # RAW_SENSOR only
    a.inv(0x72,prwg,[9]); a.mro(3); a.c4(4,0); a.inv(0x72,lget,[3,4]); a.mro(3); a.t21(0x1f,3,tPLV)
    a.inv(0x72,prvb,[3]); a.mro(4); a.inv(0x72,prvr,[3]); a.mr(5)
    a.inv(0x72,g.M(PRW,'c','()I'),[9]); a.mr(6); a.inv(0x72,g.M(PRW,'b','()I'),[9]); a.mr(7)
    a.inv(0x71,g.M(NCL,'lf','('+BB+'III)I'),[4,5,6,7]); a.mr(8); a.b21(0x3a,8,'r')
    a.inv(0x71,ivo,[8]); a.mro(3); a.cs(2,S('X96HI278')); a.inv(0x72,mput,[1,2,3])
    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d|0<<8); a.raw(0x0e)
    w=a.done(); code_hp278=(10,1,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_278: ev278(F)F (p0 = v7) - -1.0 EV more while a clipped light source is in the viewfinder (hysteresis 10 / 3)
    a=A(); a.L('t0'); a.cs(0,S('x96_hp278_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'ret')
    a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96HI278')); a.inv(0x72,mget,[0,1]); a.mro(2); a.b21(0x38,2,'ret')
    a.t21(0x1f,2,tINTc); a.inv(0x6e,ivl,[2]); a.mr(2)
    a.cs(1,S('X96HP278')); a.inv(0x72,mget,[0,1]); a.mro(3); a.c4(4,0); a.b21(0x38,3,'st'); a.t21(0x1f,3,tINTc); a.inv(0x6e,ivl,[3]); a.mr(4)
    a.L('st'); a.b21(0x39,4,'chkoff')
    a.c16(5,10); a.b22(0x34,2,5,'ret')
    a.c4(4,1); a.inv(0x71,ivo,[4]); a.mro(3); a.inv(0x72,mput,[0,1,3])
    a.cs(3,S('X96_278 highlight priority ON: light source in the viewfinder (clipped share x1e5 >= 10), ZSL EV -1.0 more')); a.inv(0x71,lg,[3]); a.go('apply')
    a.L('chkoff'); a.c4(5,3); a.b22(0x35,2,5,'apply')
    a.c4(4,0); a.inv(0x71,ivo,[4]); a.mro(3); a.inv(0x72,mput,[0,1,3])
    a.cs(3,S('X96_278 highlight priority OFF: no clipped light source (share x1e5 < 3)')); a.inv(0x71,lg,[3]); a.go('ret')
    a.L('apply'); a.raw(0x15|5<<8,0xbf80); a.raw(0xc6|7<<8|5<<12)
    a.L('ret'); a.L('t1'); a.raw(0x0f|7<<8)
    a.L('h'); a.raw(0x0d|0<<8); a.raw(0x0f|7<<8)
    w=a.done(); code_ev278=(8,1,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
'''
rep("    code_balET254=bal254(True); code_balISO254=bal254(False)\n", "    code_balET254=bal254(True); code_balISO254=bal254(False)\n" + CODE)
rep("('hl276','('+BB+'III)V',0x9,code_hl276),", "('hl276','('+BB+'III)V',0x9,code_hl276), ('hp278','('+OBJ+')V',0x9,code_hp278), ('ev278','(F)F',0x9,code_ev278),")
# Experimental list + app prefs
rep("              ('x96_rawdump214_on.txt', 'RAW dump to Download (214)')]\n",
    "              ('x96_hp278_on.txt', 'Highlight priority: -1 EV with a lamp in the frame (278)'),\n              ('x96_rawdump214_on.txt', 'RAW dump to Download (214)')]\n")
rep("for nm_ in ('x96_wb250_auto.txt', 'x96_rawdump214_on.txt'):", "for nm_ in ('x96_wb250_auto.txt', 'x96_hp278_on.txt', 'x96_rawdump214_on.txt'):")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
