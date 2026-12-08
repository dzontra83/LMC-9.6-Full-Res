#!/usr/bin/env python3
"""X96_276 helper part. Owner 11:02-13:43: match Ray's highlight control. The 11:22 RAW dump of the lamp: the filament
core is clipped in all four CFA cells (260 4x4 blocks), the glow around it is a clean warm colour (cells about
620/700/710/243 raw); GCam renders the clipped core (and twice its area) white, Ray paints it gold.
hl276(BB,rs,w,h)V: with Download/x96_hl276_on.txt (or the app's Experimental list) N.hl rebuilds clipped quad blocks
with the colour of the surrounding glow, kept just below white (tbin/hl276.h), on GR frames and on ER's quad input,
after the hot-pixel pass. Off by default. Host test on the dump: 548 blocks rebuilt, core B/G 0.75 -> 0.31 (glow
0.28), 2 s on the host incl. file IO. Log: 'X96_276 highlight rebuild blocks=N' when N != 0."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_276' in src: sys.exit('already patched for 276')
assert hashlib.sha256(src.encode()).hexdigest().startswith('64a32decee56'), 'expected the exact X96_275 helper_gen.py'
def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:90], src.count(old)); src = src.replace(old, new)
rep("('t', '()I', 0x109, None), ('u', '(' + BB + 'III' + BB + ')I', 0x109, None)",
    "('t', '()I', 0x109, None), ('u', '(' + BB + 'III' + BB + ')I', 0x109, None), ('hl', '(' + BB + 'III)I', 0x109, None)")
HL = "a.inv(0x71, g.M(ME, 'hl276', '(' + BB + 'III)V'), [6, 7, 9, 10])   # X96_276"
rep("    a.inv(0x71, g.M(ME, 'hotq210', '(' + BB + 'III)V'), [6, 7, 9, 10])   # X96_217: hot photosites / stuck pairs on GR too\n",
    "    a.inv(0x71, g.M(ME, 'hotq210', '(' + BB + 'III)V'), [6, 7, 9, 10])   # X96_217: hot photosites / stuck pairs on GR too\n    " + HL + "\n")
rep("    a.inv(0x71, g.M(ME, 'hotq210', '(' + BB + 'III)V'), [6, 7, 9, 10]); a.c4(13, 0)   # X96_210 hot photosites (quad, before ER)\n",
    "    a.inv(0x71, g.M(ME, 'hotq210', '(' + BB + 'III)V'), [6, 7, 9, 10]); a.c4(13, 0)   # X96_210 hot photosites (quad, before ER)\n    " + HL + "\n")
CODE = r'''
    # X96_276: hl276(BB,rs,w,h)V - p0..p3 = v4..v7
    a=A(); a.L('t0'); a.cs(0,S('x96_hl276_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'r')
    a.inv(0x71,g.M(NCL,'hl','('+BB+'III)I'),[4,5,6,7]); a.mr(0); a.b21(0x38,0,'r')
    a.inv(0x71,g.M(STR,'valueOf','(I)'+STR),[0]); a.mro(0); a.cs(1,S('X96_276 highlight rebuild blocks=')); a.inv(0x6e,g.M(STR,'concat','('+STR+')'+STR),[1,0]); a.mro(1); a.inv(0x71,lg,[1])
    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d|0<<8); a.raw(0x0e)
    w=a.done(); code_hl276=(8,4,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
'''
rep("    code_balET254=bal254(True); code_balISO254=bal254(False)\n", "    code_balET254=bal254(True); code_balISO254=bal254(False)\n" + CODE)
rep("('sb273','('+PRW+')'+PRW,0x9,code_sb273),", "('sb273','('+PRW+')'+PRW,0x9,code_sb273), ('hl276','('+BB+'III)V',0x9,code_hl276),")
# Experimental list: 8 entries -> const/16 for the count
rep("              ('x96_rawdump214_on.txt', 'RAW dump to Download (214)')]",
    "              ('x96_hl276_on.txt', 'Highlight colour rebuild (276)'),\n              ('x96_rawdump214_on.txt', 'RAW dump to Download (214)')]")
rep("a.c4(3,len(EXP275)); a.raw(0x23|4<<8|3<<12", "a.c16(3,len(EXP275)); a.raw(0x23|4<<8|3<<12")
rep("a=A(); a.L('t0'); a.c4(0,len(EXP275)); a.raw(0x23|1<<8|0<<12", "a=A(); a.L('t0'); a.c16(0,len(EXP275)); a.raw(0x23|1<<8|0<<12")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
