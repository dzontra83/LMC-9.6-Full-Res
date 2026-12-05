#!/usr/bin/env python3
"""X96_219 = X96_218 (= 217 rev 3 helper) + GR1 per-ISO Sabre sharpness option + GR1 diagnostics.
Owner 13:12 'Do all 3' (after the 218 tele test: GR1 vs GR3 at ISO 1250):
1 Colour detail in the GR1 merge: native/x217_merge.glsl (native lib only, no helper change).
2 Warm shadows in GR1 (neutral counter GR1 58/57/54 vs GR3 59/59/59): the merge has no colour bias (Mesa test with
  the owner's WB gains and black level: < 0.1/1000 on every channel); the shift varies shot to shot and also shows at
  ISO 50 (main 09:49 pair), so it is GCam's own white balance landing differently, not a black level. Diagnostics so
  the next GR1 / GR3 pair can be compared from the log: the 213 TINT line now also logs the white point of the bright
  near-neutral pixels ((B-Y)/Y, (R-Y)/Y x1000, native c213_vals[37..38]), and every GR1 shot logs LMC's Sabre MTK fix
  setting (lib_merge3_sabre_fix_key, left as set for GR1 since X96_116).
3 GR1 Sabre sharpness by the shot's requested ISO (X96RISO, the X96_076 per-ISO sharpening site): < 800 x1.15,
  800-1599 x1.075, >= 1600 x1.0. Rev 2 (owner 13:29 'put option 3 as default'): on by default;
  x96_gr1_sharpiso219_off.txt = x1.15 at every ISO (217 / 218 behaviour).
  Native t() now rescales from the original when the factor changes while GR1 is on (was: kept the first factor).
  The open-time x1.15 write (sq217) stays; the shot-time write comes after it, before GCam processes the shot."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_219' in src: sys.exit('already patched for 219')
assert hashlib.sha256(src.encode()).hexdigest() == '032f30494dff88b18f0839dddf26e75509460d07fe8668b9ea8a57e4a52a8c34', 'expected the exact X96_217 rev 3 helper_gen.py'

def rep(old, new, n=1):
    global src
    assert src.count(old) == n, (src.count(old), old[:100])
    src = src.replace(old, new)

# 3: shot-time GR1 sharpness from the requested ISO (v13 = X96RISO as int at the X96_076 per-ISO sharpening site)
rep("    a.inv(0x71, getp, []); a.mro(12); a.cs(8, S('X96RISO')); a.inv(0x72, mget, [12, 8]); a.mro(13); a.b21(0x38, 13, 't1')\n"
    "    a.t21(0x1f, 13, tINTc); a.inv(0x6e, ivl, [13]); a.mr(13)\n",
    "    a.inv(0x71, getp, []); a.mro(12); a.cs(8, S('X96RISO')); a.inv(0x72, mget, [12, 8]); a.mro(13); a.b21(0x38, 13, 't1')\n"
    "    a.t21(0x1f, 13, tINTc); a.inv(0x6e, ivl, [13]); a.mr(13)\n"
    "    a.inv(0x71, g.M(ME, 'sh219', '(I)V'), [13])   # X96_219: GR1 shot: per-ISO Sabre sharpness option, MTK fix in the log\n")
# 2: white point in the 213 TINT line (2 more native values)
rep("a.cs(0,S('X96_213 TINT dU32 dV32 dU64 dV64 (x1/16 level) neutral ref applied:')); a.c16(1,30); a.c4(2,7);",
    "a.cs(0,S('X96_213 TINT dU32 dV32 dU64 dV64 (x1/16 level) neutral ref applied, white point (B-Y)/Y (R-Y)/Y x1000:')); a.c16(1,30); a.c16(2,9);")
# helper sh219(I iso v5)
rep("    code_balET212=bal212(True); code_balISO212=bal212(False)\n",
    "    code_balET212=bal212(True); code_balISO212=bal212(False)\n" + r'''
    # X96_219: sh219(I iso v5) - GR1 (50 MP) shot: with x96_gr1_sharpiso219_on.txt the Sabre sharpness factor from the
    #   requested ISO (< 800 x1.15, 800-1599 x1.075, >= 1600 x1.0; native t()); logs the ISO, the factor and LMC's
    #   Sabre MTK fix setting (warm-shadow diagnostics).
    t219n=g.M('LX96Cfa187;','t','(II)I')
    a=A(); a.L('t0')
    a.cs(0,S('quick_save')); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[0]); a.mr(0); a.c4(1,3); a.b22(0x33,0,1,'r')
    a.inv(0x71,g.M(ME,'on','()Z'),[]); a.mr(0); a.b21(0x38,0,'r')
    a.c4(2,0); a.c4(3,0)
    a.cs(0,S('x96_sabresharp217_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'chk'); a.c4(3,-1); a.go('lg')
    a.L('chk')
    a.cs(0,S('x96_gr1_sharpiso219_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'lg')   # rev 2: per-ISO is the default
    a.c16(2,1150); a.c16(1,800); a.b22(0x34,5,1,'set'); a.c16(2,1075); a.c16(1,1600); a.b22(0x34,5,1,'set'); a.c16(2,1000)
    a.L('set'); a.c4(1,1); a.inv(0x71,t219n,[1,2]); a.mr(3)
    a.L('lg'); a.t21(0x22,4,tSB); a.inv(0x70,sbi,[4]); app(a,4,0,'X96_219 GR1 shot iso='); a.inv(0x6e,sbI,[4,5])
    app(a,4,0,' Sabre MTK fix='); a.cs(0,S('lib_merge3_sabre_fix_key')); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[0]); a.mr(0); a.inv(0x6e,sbI,[4,0])
    a.b21(0x39,2,'opt'); a.b21(0x3a,3,'noff'); app(a,4,0,' | sharpness x1.15 from open (per-ISO off: x96_gr1_sharpiso219_off.txt)'); a.go('out')
    a.L('noff'); app(a,4,0,' | GR1 sharpness off (x96_sabresharp217_off.txt)'); a.go('out')
    a.L('opt'); app(a,4,0,' | per-ISO sharpness x'); a.inv(0x6e,sbI,[4,2]); app(a,4,0,'/1000, values changed: '); a.inv(0x6e,sbI,[4,3])
    a.L('out'); a.inv(0x6e,sbt,[4]); a.mro(0); a.inv(0x71,lg,[0])
    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_sh219=(6,1,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
''')
rep("('sq217','()V',0x9,code_sq217),", "('sq217','()V',0x9,code_sq217), ('sh219','(I)V',0x9,code_sh219),")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest())
