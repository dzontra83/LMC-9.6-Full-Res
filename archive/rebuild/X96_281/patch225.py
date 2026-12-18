#!/usr/bin/env python3
"""X96_225 = X96_224 + log level setting in the app (Light / Full / Off).
Owner 17:00: 'Maybe implement in the app main settings toggle for logging... And for example light and full log'.

- The X96 mode list (panel button, X96_217) gets a third button 'Log: <level>'. Tapping it cycles
  Light -> Full -> Off -> Light, stores LMC pref x96_log_level (0 Light, 1 Full, 2 Off; setKeyStringSync like
  quick_save), shows a toast. No camera restart; takes effect at once (cached in Properties X96LOG224).
- lg(): Off = nothing written (no logcat, no file). Full = every line, incl. the 224 per-frame traces and the 173
  preview traces. Light (default, also when the pref is unset or unreadable) = 224 behaviour. The markers keep
  working on top: x96_verbose_log.txt = Full traces, x96_lean_log.txt = logcat only.
- X96_213 RAW probe: on with Full log or x96_diag_on.txt."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_225' in src: sys.exit('already patched for 225')
assert hashlib.sha256(src.encode()).hexdigest().startswith('c8949d9f'), 'expected the exact X96_224 helper_gen.py'

def rep(old, new, n=1):
    global src
    assert src.count(old) == n, (src.count(old), old[:100])
    src = src.replace(old, new)

# lg(): level first. Off -> return; Full -> emit (skips the quiet filter)
rep("    a.L('t0')\n    for prefix in ('X96 zsl exposure ',",
    "    a.L('t0')\n"
    "    a.inv(0x71,g.M(ME,'lvl225','()I'),[]); a.mr(0); a.c4(1,2); a.b22(0x32,0,1,'t1'); a.c4(1,1); a.b22(0x32,0,1,'emit173')   # X96_225: Off / Full\n"
    "    for prefix in ('X96 zsl exposure ',")

# probe213: Full log or x96_diag_on.txt
rep("    a=A(); a.L('t0'); a.cs(0,S('x96_diag_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'r')   # X96_224: RAW probe opt-in\n",
    "    a=A(); a.L('t0'); a.inv(0x71,g.M(ME,'lvl225','()I'),[]); a.mr(0); a.c4(1,1); a.b22(0x32,0,1,'pr225')   # X96_225: Full log -> probe\n"
    "    a.cs(0,S('x96_diag_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'r'); a.L('pr225')   # X96_224: RAW probe opt-in\n")

# mode list: neutral button 'Log: <level>' (same listener object v6)
rep("    a.cs(1,S('Cancel')); a.c4(2,0); a.inv(0x6e,g.M(ADB,'setNegativeButton'",
    "    a.inv(0x71,g.M(ME,'lvl225','()I'),[]); a.mr(2); a.cs(1,S('Log: Light')); a.b21(0x38,2,'lb225'); a.cs(1,S('Log: Off')); a.c4(5,1); a.b22(0x33,2,5,'lb225'); a.cs(1,S('Log: Full')); a.L('lb225')   # X96_225\n"
    "    a.inv(0x6e,g.M(ADB,'setNeutralButton','('+CSQ+DOCL+')'+ADB),[0,1,6])\n"
    "    a.cs(1,S('Cancel')); a.c4(2,0); a.inv(0x6e,g.M(ADB,'setNegativeButton'")

# onClick: which == BUTTON_NEUTRAL (-3) -> log225(dialog)
rep("    a=A(); a.L('t0'); a.b21(0x3a,5,'r'); a.c4(0,3); a.b22(0x36,5,0,'r')",
    "    a=A(); a.L('t0'); a.c4(0,-3); a.b22(0x33,5,0,'nn225'); a.inv(0x71,g.M(ME,'log225','(Landroid/content/DialogInterface;)V'),[4]); a.go('r'); a.L('nn225')   # X96_225\n"
    "    a.b21(0x3a,5,'r'); a.c4(0,3); a.b22(0x36,5,0,'r')")

NEW = r'''
    # X96_225: lvl225() - log level 0 Light (default) / 1 Full / 2 Off; Properties cache X96LOG224, else LMC pref.
    a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96LOG224')); a.inv(0x72,mget,[0,1]); a.mro(2); a.b21(0x38,2,'read')
    a.t21(0x1f,2,g.T('Ljava/lang/Integer;')); a.inv(0x6e,g.M('Ljava/lang/Integer;','intValue','()I'),[2]); a.mr(3); a.raw(0x0f|3<<8)
    a.L('read'); a.cs(1,S('x96_log_level')); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[1]); a.mr(3)
    a.b21(0x3a,3,'zero'); a.c4(4,2); a.b22(0x37,3,4,'put'); a.L('zero'); a.c4(3,0)
    a.L('put'); a.inv(0x71,ivo,[3]); a.mro(2); a.cs(1,S('X96LOG224')); a.inv(0x72,mput,[0,1,2]); a.raw(0x0f|3<<8)
    a.L('t1'); a.L('h'); a.raw(0x0d|1<<8); a.c4(3,0); a.raw(0x0f|3<<8)
    w=a.done(); code_lvl225=(5,0,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_225: log225(DialogInterface) - Light -> Full -> Off -> Light, pref + cache, toast.
    TOAST='Landroid/widget/Toast;'
    a=A(); a.L('t0'); a.inv(0x71,g.M(ME,'lvl225','()I'),[]); a.mr(0); a.raw(0xd8|0<<8,0|1<<8); a.c4(1,3); a.b22(0x34,0,1,'ok'); a.c4(0,0); a.L('ok')
    a.cs(1,S('x96_log_level')); a.inv(0x71,g.M(STR,'valueOf','(I)'+STR),[0]); a.mro(2); a.inv(0x71,g.M('Lmod/Fix/Pref;','setKeyStringSync','('+STR+STR+')V'),[1,2])
    a.inv(0x71,getp,[]); a.mro(3); a.inv(0x71,ivo,[0]); a.mro(4); a.cs(1,S('X96LOG224')); a.inv(0x72,mput,[3,1,4])
    a.cs(2,S('X96 log: Light (shots and frames, no per-frame traces)')); a.b21(0x38,0,'tx'); a.cs(2,S('X96 log: Off')); a.c4(1,1); a.b22(0x33,0,1,'tx'); a.cs(2,S('X96 log: Full (all traces + RAW probe)'))
    a.L('tx'); a.inv(0x71,lg,[2])
    a.b21(0x38,7,'r'); a.iof(1,7,g.T('Landroid/app/Dialog;')); a.b21(0x38,1,'r'); a.t21(0x1f,7,g.T('Landroid/app/Dialog;'))
    a.inv(0x6e,g.M('Landroid/app/Dialog;','getContext','()Landroid/content/Context;'),[7]); a.mro(5); a.c4(1,0)
    a.inv(0x71,g.M(TOAST,'makeText','(Landroid/content/Context;'+CSQ+'I)'+TOAST),[5,2,1]); a.mro(6); a.inv(0x6e,g.M(TOAST,'show','()V'),[6])
    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d|1<<8); a.raw(0x0e)
    w=a.done(); code_log225=(8,1,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
'''
rep("    # X96_217: mode217(Activity) - the panel's 50 MP mode list (ER / SR / GR3 / GR1), LMC's dialog theme\n    ADB='Landroid/app/AlertDialog$Builder;'; CSQ='Ljava/lang/CharSequence;'; DOCL='Landroid/content/DialogInterface$OnClickListener;'\n",
    "    # X96_217: mode217(Activity) - the panel's 50 MP mode list (ER / SR / GR3 / GR1), LMC's dialog theme\n    ADB='Landroid/app/AlertDialog$Builder;'; CSQ='Ljava/lang/CharSequence;'; DOCL='Landroid/content/DialogInterface$OnClickListener;'\n" + NEW)
rep("('closePrev223','()V',0x9,code_closePrev223),", "('closePrev223','()V',0x9,code_closePrev223), ('lvl225','()I',0x9,code_lvl225), ('log225','(Landroid/content/DialogInterface;)V',0x9,code_log225),")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest())
