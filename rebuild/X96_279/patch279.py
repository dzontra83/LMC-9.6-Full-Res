#!/usr/bin/env python3
"""X96_279 helper part. Owner 14:44-14:46 (log a12c9861): 278 worked (ON before each lamp shot, shot EV -1.36 / -1.7),
but switching it off at 14:42:47 did not reach the 14:42:52 shot: the 230/231 EV offset is only recomputed when GCam
asks for the AE spec again (no EV line between the switch and the shot, last offset -1.7). "Make new build, double
check is on/off switch working".
- LX96E; gets fields m (0 = mode-dialog button, 1 = the checklist's own Done) and d (a switch changed).
- Done with a change: log 'X96_279 experimental switches changed: camera restart' and the same fast restart as a 50 MP
  mode change (Lmod/add;->camera_fast_restart = 1, onRestart()), so GCam re-meters and every switch (incl. the EV
  offset) applies to the very next shot. Done without a change: just closes.
- Each tick also drops the highlight-priority state (X96HP278 / X96HI278), so a re-enabled 278 starts from a fresh
  measurement instead of an old ON."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_279' in src: sys.exit('already patched for 279')
assert hashlib.sha256(src.encode()).hexdigest().startswith('bbc8dc46a61f'), 'expected the exact X96_278 helper_gen.py'
def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:90], src.count(old)); src = src.replace(old, new)
rep("    a=A(); a.L('t0'); a.b21(0x38,10,'r'); a.iof(0,10,g.T(DLG)); a.b21(0x38,0,'r'); a.t21(0x1f,10,g.T(DLG))\n",
    "    fEm = g.Fd('LX96E;','m','I'); fEd = g.Fd('LX96E;','d','I')   # X96_279\n"
    "    a=A(); a.L('t0'); a.raw(0x52|0<<8|9<<12,fEm); a.b21(0x38,0,'open')\n"
    "    a.raw(0x52|0<<8|9<<12,fEd); a.b21(0x38,0,'dis')\n"
    "    a.cs(0,S('X96_279 experimental switches changed: camera restart (applies to the next shot)')); a.inv(0x71,lg,[0])\n"
    "    a.c4(0,1); a.raw(0x67|0<<8,g.Fd('Lmod/add;','camera_fast_restart','I')); a.inv(0x71,g.M('Lmod/add;','onRestart','()I'),[])\n"
    "    a.L('dis'); a.b21(0x38,10,'r'); a.inv(0x72,g.M('Landroid/content/DialogInterface;','dismiss','()V'),[10]); a.go('r')\n"
    "    a.L('open'); a.b21(0x38,10,'r'); a.iof(0,10,g.T(DLG)); a.b21(0x38,0,'r'); a.t21(0x1f,10,g.T(DLG))\n")
rep("a.cs(3,S('Experimental (from the next shot; a Download txt also turns it on)'))",
    "a.cs(3,S('Experimental (Done restarts the camera to apply; a Download txt also turns a switch on)'))")
rep("    a.cs(6,S('Done')); a.c4(7,0); a.inv(0x6e,g.M(ADB,'setPositiveButton','('+CSQ+DOCL+')'+ADB),[2,6,7])\n",
    "    a.c4(6,1); a.raw(0x59|6<<8|9<<12,fEm)   # X96_279: this instance now serves the checklist's Done\n"
    "    a.cs(6,S('Done')); a.inv(0x6e,g.M(ADB,'setPositiveButton','('+CSQ+DOCL+')'+ADB),[2,6,9])\n")
rep("    a.inv(0x71,getp,[]); a.mro(0); a.inv(0x72,g.M(MAP,'remove','('+OBJ+')'+OBJ),[0,2]); a.inv(0x71,flag154,[2])\n",
    "    a.inv(0x71,getp,[]); a.mro(0); a.inv(0x72,g.M(MAP,'remove','('+OBJ+')'+OBJ),[0,2]); a.inv(0x71,flag154,[2])\n"
    "    a.c4(5,1); a.raw(0x59|5<<8|6<<12,fEd)   # X96_279: changed\n"
    "    for k_ in ('X96HP278','X96HI278'): a.cs(5,S(k_)); a.inv(0x72,g.M(MAP,'remove','('+OBJ+')'+OBJ),[0,5])\n")
rep("          ['Landroid/content/DialogInterface$OnClickListener;', MCL], [])",
    "          ['Landroid/content/DialogInterface$OnClickListener;', MCL], [('m','I'),('d','I')])")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
