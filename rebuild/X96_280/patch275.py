#!/usr/bin/env python3
"""X96_275 helper part. Owner 12:45-12:51: an ER portrait in front of an orange-beige curtain came out grey (whole image
average 75/75/74; GR3 of the same scene 77/66/57): 250's automatic local white balance (dark, no light source) took the
curtain and skin for a colour cast. Owner: "Let's all be off as default", and asked for switches in the app.
- 250 automatic white balance: off by default; Download/x96_wb250_auto.txt (or the app switch) turns it on.
  x96_wb247_on.txt (0.7) and x96_wb247_strong.txt (1.0) work as before.
- 213 shadow tint: off by default; x96_tint213_on.txt turns it on (was x96_tint213_off.txt).
- marker153: a marker counts as present when its Download/*.txt exists OR the LMC pref 'x96x_<marker name>' is 1.
- The panel's 50 MP mode dialog gets an 'Experimental' button: a checklist (LX96E;) of the colour switches + RAW dump;
  each tap stores the pref, refreshes flag154's cache and logs 'X96_275 experimental switch'. Applies from the next
  shot. A txt file in Download still turns a switch on (unticking cannot override a file)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_275' in src: sys.exit('already patched for 275')
assert hashlib.sha256(src.encode()).hexdigest().startswith('9a5e9f232969'), 'expected the exact X96_274 helper_gen.py'
def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:90], src.count(old)); src = src.replace(old, new)
# 213 opt-in
rep("a.L('nohl'); a.cs(9,S('x96_tint213_off.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x39,9,'notint');",
    "a.L('nohl'); a.cs(9,S('x96_tint213_on.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x38,9,'notint');   # X96_275: opt-in\n   ")
# 250 automatic WB opt-in
rep("a.L('wb1247'); a.cs(9,S('x96_wb247_on.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x38,9,'wb3250');",
    "a.L('wb1247'); a.cs(9,S('x96_wb247_on.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x38,9,'au275');")
rep("    a.L('wb3250'); a.cs(1,S('X96SVET251'));",
    "    a.L('au275'); a.cs(9,S('x96_wb250_auto.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x38,9,'wb2247')   # X96_275: automatic WB opt-in\n"
    "    a.L('wb3250'); a.cs(1,S('X96SVET251'));")
# marker153: file OR pref x96x_<name> == 1
old153 = ("    a=A(); a.L('t0'); a.cs(0,S('Download')); a.inv(0x71,pubdir,[0]); a.mro(0); a.t21(0x22,1,tFILE); a.inv(0x70,finit,[1,0,3]); a.inv(0x6e,g.M(FILE,'exists','()Z'),[1]); a.mr(0); a.L('t1'); a.raw(0x0f); a.L('h'); a.raw(0x0d|1<<8); a.c4(0,1); a.raw(0x0f)\n"
          "    w=a.done(); code_marker153=(4,1,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])\n")
rep(old153,
    "    # X96_275: p0 = v5; file in Download (old semantics, exception = present) OR LMC pref x96x_<name> == 1\n"
    "    a=A(); a.L('t0'); a.cs(0,S('Download')); a.inv(0x71,pubdir,[0]); a.mro(0); a.t21(0x22,1,tFILE); a.inv(0x70,finit,[1,0,5]); a.inv(0x6e,g.M(FILE,'exists','()Z'),[1]); a.mr(0); a.L('t1'); a.b21(0x39,0,'yes')\n"
    "    a.L('t2'); a.cs(1,S('x96x_')); a.inv(0x6e,g.M(STR,'concat','('+STR+')'+STR),[1,5]); a.mro(1); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[1]); a.mr(0)\n"
    "    a.c4(2,1); a.b22(0x32,0,2,'yes'); a.L('t3'); a.c4(0,0); a.raw(0x0f)\n"
    "    a.L('yes'); a.c4(0,1); a.raw(0x0f)\n"
    "    a.L('h'); a.raw(0x0d|1<<8); a.c4(0,1); a.raw(0x0f)\n"
    "    a.L('h2'); a.raw(0x0d|1<<8); a.c4(0,0); a.raw(0x0f)\n"
    "    w=a.done(); code_marker153=(6,1,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h']),(a.lab['t2'],a.lab['t3']-a.lab['t2'],a.lab['h2'])])\n")
# Experimental button in the 50 MP mode dialog
rep("    a.cs(1,S('Cancel')); a.c4(2,0); a.inv(0x6e,g.M(ADB,'setNegativeButton','('+CSQ+DOCL+')'+ADB),[0,1,2])\n",
    "    a.cs(1,S('Experimental')); a.t21(0x22,5,g.T('LX96E;')); a.inv(0x70,g.M('LX96E;','<init>','()V'),[5]); a.inv(0x6e,g.M(ADB,'setPositiveButton','('+CSQ+DOCL+')'+ADB),[0,1,5])   # X96_275\n"
    "    a.cs(1,S('Cancel')); a.c4(2,0); a.inv(0x6e,g.M(ADB,'setNegativeButton','('+CSQ+DOCL+')'+ADB),[0,1,2])\n")
CLS = r'''
    # X96_275: LX96E; - 'Experimental' checklist (DialogInterface.OnClickListener + OnMultiChoiceClickListener)
    EXP275 = [('x96_wb250_auto.txt', 'Auto white balance in dark scenes (250)'),
              ('x96_wb247_on.txt', 'White balance shift 0.7 (247)'),
              ('x96_wb247_strong.txt', 'White balance shift 1.0 (247)'),
              ('x96_tint213_on.txt', 'Shadow tint fix (213)'),
              ('x96_neutral244_on.txt', 'Neutral dark whites (244)'),
              ('x96_tint268_on.txt', 'Green tint fix (268)'),
              ('x96_rawdump214_on.txt', 'RAW dump to Download (214)')]
    MCL = 'Landroid/content/DialogInterface$OnMultiChoiceClickListener;'; DLG = 'Landroid/app/Dialog;'
    a=A(); a.inv(0x70,g.M(OBJ,'<init>','()V'),[0]); a.raw(0x0e); c_e_init=(1,1,1,a.done())
    a=A(); a.L('t0'); a.b21(0x38,10,'r'); a.iof(0,10,g.T(DLG)); a.b21(0x38,0,'r'); a.t21(0x1f,10,g.T(DLG))
    a.inv(0x6e,g.M(DLG,'getContext','()Landroid/content/Context;'),[10]); a.mro(1)
    a.t21(0x22,2,g.T(ADB)); a.c32(3,2132083138); a.inv(0x70,g.M(ADB,'<init>','(Landroid/content/Context;I)V'),[2,1,3])
    a.cs(3,S('Experimental (from the next shot; a Download txt also turns it on)')); a.inv(0x6e,g.M(ADB,'setTitle','('+CSQ+')'+ADB),[2,3])
    a.c4(3,len(EXP275)); a.raw(0x23|4<<8|3<<12,g.T('['+CSQ)); a.raw(0x23|5<<8|3<<12,g.T('[Z'))
    for i_,(nm_,lb_) in enumerate(EXP275):
        a.c4(6,i_); a.cs(7,S(lb_)); a.raw(0x4d|7<<8,4|6<<8); a.cs(7,S(nm_)); a.inv(0x71,flag154,[7]); a.mr(8); a.raw(0x4e|8<<8,5|6<<8)
    a.inv(0x6e,g.M(ADB,'setMultiChoiceItems','(['+CSQ+'[Z'+MCL+')'+ADB),[2,4,5,9])
    a.cs(6,S('Done')); a.c4(7,0); a.inv(0x6e,g.M(ADB,'setPositiveButton','('+CSQ+DOCL+')'+ADB),[2,6,7])
    a.inv(0x6e,g.M(ADB,'show','()Landroid/app/AlertDialog;'),[2])
    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d|0<<8); a.raw(0x0e)
    w=a.done(); c_e_click=(12,3,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    a=A(); a.L('t0'); a.c4(0,len(EXP275)); a.raw(0x23|1<<8|0<<12,g.T('['+STR))
    for i_,(nm_,lb_) in enumerate(EXP275):
        a.c4(2,i_); a.cs(3,S(nm_)); a.raw(0x4d|3<<8,1|2<<8)
    a.raw(0x46|2<<8,1|8<<8)                                                                    # v2 = names[which]
    a.cs(3,S('x96x_')); a.inv(0x6e,g.M(STR,'concat','('+STR+')'+STR),[3,2]); a.mro(3)
    a.cs(4,S('1')); a.b21(0x39,9,'s'); a.cs(4,S('0')); a.L('s')
    a.inv(0x71,g.M('Lmod/Fix/Pref;','setKeyStringSync','('+STR+STR+')V'),[3,4])
    a.inv(0x71,getp,[]); a.mro(0); a.inv(0x72,g.M(MAP,'remove','('+OBJ+')'+OBJ),[0,2]); a.inv(0x71,flag154,[2])
    a.cs(3,S('X96_275 experimental switch ')); a.inv(0x6e,g.M(STR,'concat','('+STR+')'+STR),[3,2]); a.mro(3)
    a.cs(5,S(' = ')); a.inv(0x6e,g.M(STR,'concat','('+STR+')'+STR),[3,5]); a.mro(3); a.inv(0x6e,g.M(STR,'concat','('+STR+')'+STR),[3,4]); a.mro(3); a.inv(0x71,lg,[3])
    a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d|0<<8); a.raw(0x0e)
    w=a.done(); c_e_multi=(10,4,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    g.cls('LX96E;', OBJ, 0x1, [('<init>','()V',0x10001,c_e_init)],
          [('onClick','(Landroid/content/DialogInterface;I)V',0x1,c_e_click), ('onClick','(Landroid/content/DialogInterface;IZ)V',0x1,c_e_multi)],
          ['Landroid/content/DialogInterface$OnClickListener;', MCL], [])
'''
anchor = "    w=a.done(); code_mode217=(9,1,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])\n"
rep(anchor, anchor + CLS)
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
