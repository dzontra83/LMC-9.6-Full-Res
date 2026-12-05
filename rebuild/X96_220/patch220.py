#!/usr/bin/env python3
"""X96_220 = X96_219 rev 2 + GR1 with LMC's Sabre MTK fix off, like GR3 (test).
Owner 13:34: 'Try making it off as in GR3, to test'. GR3 turns the fix off since X96_116: LMC's
RamPatcher.NoiseModelLock asks acquire.equals() and writes the stock bytes when it returns true. GR1 kept the user's
setting (X96_116 note 'merge 1 needs it' - never tested for GR1). The same equals() also drives Lmod/add.
merge_method_set (merge 3 for GR3), so for GR1 equals() only answers true when called from NoiseModelLock (stack
check, helper nml220): GR1 keeps merge 1. Marker x96_gr1_mtkfix220_on.txt = GR1 keeps the user's setting (219).
NoiseModelLock runs when the app starts: after switching to GR1, fully close and reopen the app.
Log: 'X96_220 GR1 (50 MP): Sabre MTK fix off (RamPatcher.NoiseModelLock)'; the 219 per-shot line now says
'Sabre MTK fix pref=N (GR1: off)' or '(GR1: pref kept)'."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_220' in src: sys.exit('already patched for 220')
assert hashlib.sha256(src.encode()).hexdigest() == '5406eb1c1e29accf206f534e9b22fb0f3c2d9e4e46a947467e709b16b4d698bf', 'expected the exact X96_219 rev 2 helper_gen.py'

def rep(old, new, n=1):
    global src
    assert src.count(old) == n, (src.count(old), old[:100])
    src = src.replace(old, new)

# equals(): GR3 as before; GR1 -> true only inside RamPatcher.NoiseModelLock (MTK fix off), never for merge_method_set
rep("    a.cs(0, S('quick_save')); a.inv(0x71, MVg, [0]); a.mr(0); a.c4(1, 2); a.b22(0x32, 0, 1, 'y')   # X96_217: GR3 only\n"
    "    a.L('n'); a.c4(0, 0); a.raw(0x0f)\n",
    "    a.cs(0, S('quick_save')); a.inv(0x71, MVg, [0]); a.mr(0); a.c4(1, 2); a.b22(0x32, 0, 1, 'y')   # X96_217: GR3 only\n"
    "    a.c4(1, 3); a.b22(0x33, 0, 1, 'n'); a.inv(0x71, g.M(ME, 'nml220', '()Z'), []); a.mr(0); a.b21(0x38, 0, 'n')   # X96_220: GR1 -> MTK fix off only\n"
    "    a.cs(0, S('X96_220 GR1 (50 MP): Sabre MTK fix off (RamPatcher.NoiseModelLock)')); a.inv(0x71, g.M(ME, 'lg', '(' + STR + ')V'), [0]); a.c4(0, 1); a.raw(0x0f)\n"
    "    a.L('n'); a.c4(0, 0); a.raw(0x0f)\n")
# 219 per-shot GR1 line: pref and what GR1 applies
rep("    app(a,4,0,' Sabre MTK fix='); a.cs(0,S('lib_merge3_sabre_fix_key')); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[0]); a.mr(0); a.inv(0x6e,sbI,[4,0])\n",
    "    app(a,4,0,' Sabre MTK fix pref='); a.cs(0,S('lib_merge3_sabre_fix_key')); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[0]); a.mr(0); a.inv(0x6e,sbI,[4,0])\n"
    "    a.cs(0,S('x96_gr1_mtkfix220_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'mk220'); app(a,4,0,' (GR1: off)'); a.go('mk220e')   # X96_220\n"
    "    a.L('mk220'); app(a,4,0,' (GR1: pref kept)'); a.L('mk220e')\n")
# helper nml220()Z: GR1 MTK fix off unless the marker; true only when RamPatcher.NoiseModelLock is on the stack
rep("    code_balET212=bal212(True); code_balISO212=bal212(False)\n",
    "    code_balET212=bal212(True); code_balISO212=bal212(False)\n" + r'''
    # X96_220: nml220()Z - true when x96_gr1_mtkfix220_on.txt is absent and the caller is RamPatcher.NoiseModelLock
    STE220='Ljava/lang/StackTraceElement;'
    a=A(); a.L('t0'); a.cs(0,S('x96_gr1_mtkfix220_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'no')
    a.inv(0x71,g.M('Ljava/lang/Thread;','currentThread','()Ljava/lang/Thread;'),[]); a.mro(1)
    a.inv(0x6e,g.M('Ljava/lang/Thread;','getStackTrace','()['+STE220),[1]); a.mro(1)
    a.raw(0x21|2<<8|1<<12); a.c4(3,0)
    a.L('lp'); a.b22(0x35,3,2,'no'); a.raw(0x46|0<<8,1|3<<8)
    a.inv(0x6e,g.M(STE220,'getMethodName','()'+STR),[0]); a.mro(0); a.b21(0x38,0,'nx')
    a.cs(4,S('NoiseModelLock')); a.inv(0x6e,g.M(STR,'equals','('+OBJ+')Z'),[0,4]); a.mr(0); a.b21(0x39,0,'yes')
    a.L('nx'); a.raw(0xd8|3<<8,3|1<<8); a.go('lp')
    a.L('yes'); a.c4(0,1); a.raw(0x0f)
    a.L('no'); a.c4(0,0); a.raw(0x0f)
    a.L('t1'); a.L('h'); a.raw(0x0d); a.c4(0,0); a.raw(0x0f)
    w=a.done(); code_nml220=(5,0,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
''')
rep("('sh219','(I)V',0x9,code_sh219),", "('sh219','(I)V',0x9,code_sh219), ('nml220','()Z',0x9,code_nml220),")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest())
