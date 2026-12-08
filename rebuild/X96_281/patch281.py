#!/usr/bin/env python3
"""X96_281 helper part. Owner 15:00 / 15:02 (log 7829f2c1): 280 works in ZSL and HDR+e (blown-out area / 3-4 with the
switch on), but in ZSL the state flapped ON/OFF every ~1.5 s while framing (the darker viewfinder clips the lamp less).
"Ok, and maybe put like -1.3ev on HDR+e".
- hp278 also counts consecutive samples below 3 (X96LS278; a sample >= 3 resets it).
- ev278: once ON (time stored in X96HT278), it only turns OFF when the share is below 3 for >= 3 samples in a row
  AND it has been ON for >= 3 s. ON still needs >= 10.
- HDR+e: -1.3 EV while ON (ZSL keeps -1.0 on top of the curve).
- Each tick in the Experimental list also drops X96LS278 / X96HT278."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_281' in src: sys.exit('already patched for 281')
assert hashlib.sha256(src.encode()).hexdigest().startswith('077976bb88b3'), 'expected the exact X96_280 helper_gen.py'
def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:90], src.count(old)); src = src.replace(old, new)
# hp278: low-sample streak
rep("    a.inv(0x71,ivo,[8]); a.mro(3); a.cs(2,S('X96HI278')); a.inv(0x72,mput,[1,2,3])\n",
    "    a.inv(0x71,ivo,[8]); a.mro(3); a.cs(2,S('X96HI278')); a.inv(0x72,mput,[1,2,3])\n"
    "    a.cs(2,S('X96LS278')); a.c4(4,0); a.c4(5,3); a.b22(0x35,8,5,'ls0'); a.inv(0x72,mget,[1,2]); a.mro(3); a.b21(0x38,3,'ls1')   # X96_281\n"
    "    a.t21(0x1f,3,tINTc); a.inv(0x6e,ivl,[3]); a.mr(4); a.L('ls1'); a.raw(0xd8|4<<8,4|1<<8)\n"
    "    a.L('ls0'); a.inv(0x71,ivo,[4]); a.mro(3); a.inv(0x72,mput,[1,2,3])\n")
# ev278 rewritten
i = src.index('    # X96_278: ev278(F)F (p0 = v7)'); j = src.index('\n', src.index('code_ev278=(8,1,3', i)) + 1
src = src[:i] + r'''    # X96_278/281: ev278(F)F (p0 = v11) - -1.0 EV while a clipped light source is in the viewfinder: ON at >= 10,
    #   OFF only below 3 for >= 3 samples in a row (X96LS278) and >= 3 s after ON (X96HT278)
    clk281 = g.M('Landroid/os/SystemClock;','elapsedRealtime','()J')
    a=A(); a.L('t0'); a.cs(0,S('x96_hp278_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'ret')
    a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96HI278')); a.inv(0x72,mget,[0,1]); a.mro(2); a.b21(0x38,2,'ret')
    a.t21(0x1f,2,tINTc); a.inv(0x6e,ivl,[2]); a.mr(2)
    a.cs(1,S('X96HP278')); a.inv(0x72,mget,[0,1]); a.mro(3); a.c4(4,0); a.b21(0x38,3,'st'); a.t21(0x1f,3,tINTc); a.inv(0x6e,ivl,[3]); a.mr(4)
    a.L('st'); a.b21(0x39,4,'chkoff')
    a.c16(5,10); a.b22(0x34,2,5,'ret')
    a.c4(4,1); a.inv(0x71,ivo,[4]); a.mro(3); a.inv(0x72,mput,[0,1,3])
    a.inv(0x71,clk281,[]); a.mrw(6); a.inv(0x71,lvo,[6,7]); a.mro(3); a.cs(1,S('X96HT278')); a.inv(0x72,mput,[0,1,3])
    a.cs(3,S('X96_278 highlight priority ON: light source in the viewfinder (clipped share x1e5 >= 10), EV -1.0 more (HDR+e -1.3)')); a.inv(0x71,lg,[3]); a.go('apply')
    a.L('chkoff'); a.c4(5,3); a.b22(0x35,2,5,'apply')
    a.cs(1,S('X96LS278')); a.inv(0x72,mget,[0,1]); a.mro(3); a.b21(0x38,3,'apply'); a.t21(0x1f,3,tINTc); a.inv(0x6e,ivl,[3]); a.mr(6); a.c4(5,3); a.b22(0x34,6,5,'apply')
    a.cs(1,S('X96HT278')); a.inv(0x72,mget,[0,1]); a.mro(3); a.b21(0x38,3,'off'); a.t21(0x1f,3,tLNG); a.inv(0x6e,llv,[3]); a.mrw(8)
    a.inv(0x71,clk281,[]); a.mrw(6); a.raw(0x9c|6<<8,6|8<<8); a.raw(0x16|8<<8,3000); a.raw(0x31|5<<8,6|8<<8); a.b21(0x3a,5,'apply')
    a.L('off'); a.cs(1,S('X96HP278')); a.c4(4,0); a.inv(0x71,ivo,[4]); a.mro(3); a.inv(0x72,mput,[0,1,3])
    a.cs(3,S('X96_278 highlight priority OFF: no clipped light source (share x1e5 < 3, 3 samples, ON >= 3 s)')); a.inv(0x71,lg,[3]); a.go('ret')
    a.L('apply'); a.raw(0x15|5<<8,0xbf80); a.raw(0xc6|11<<8|5<<12)
    a.L('ret'); a.L('t1'); a.raw(0x0f|11<<8)
    a.L('h'); a.raw(0x0d|0<<8); a.raw(0x0f|11<<8)
    w=a.done(); code_ev278=(12,1,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
''' + src[j:]
# HDR+e: -0.3 more when ON (-1.3 total)
rep("a.c4(8, 0); a.raw(0x2d | 8 << 8, 9 | 8 << 8); a.b21(0x38, 8, 'aer'); a.go('cv280')",
    "a.c4(8, 0); a.raw(0x2d | 8 << 8, 9 | 8 << 8); a.b21(0x38, 8, 'aer'); a.raw(0x14 | 8 << 8, 0x999a, 0xbe99); a.raw(0xc6 | 9 << 8 | 8 << 12); a.go('cv280')   # X96_281: HDR+e -1.3")
rep("for k_ in ('X96HP278','X96HI278'):", "for k_ in ('X96HP278','X96HI278','X96LS278','X96HT278'):")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
