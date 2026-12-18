#!/usr/bin/env python3
"""X96_282: default one discarded full-res warm-up per eligible configured session.
Restore the idea of 257, but gate it on current reader/session, activity lifetime,
no real burst, and a durable per-camera 30 s restart cooldown. The request has no
real-shot capture callback, so existing 150 timestamp join cannot admit its RAW.
"""
import hashlib, sys
from pathlib import Path
p=Path(sys.argv[1] if len(sys.argv)>1 else 'helper_gen.py'); src=p.read_text()
assert hashlib.sha256(src.encode()).hexdigest()=='93533d0a094d6068b98d56911d15f49513ba92ca000b47c14760c00c9da537ce'
def rep(old,new):
    global src
    assert src.count(old)==1,(old[:100],src.count(old)); src=src.replace(old,new)
# Lifecycle gates: mark stopped before changing key40; clear on resume. Missing flag
# is permitted at cold start, as the stock hook need not call resume before opening.
rep("    a.inv(0x71, g.M(ME, 'stopGyro205', '()V'), [])   # X96_205\n", "    a.inv(0x71, getp, []); a.mro(1); a.cs(2,S('X96STOP282')); a.inv(0x72,mput,[1,2,2])\n    a.inv(0x71, g.M(ME, 'stopGyro205', '()V'), [])   # X96_205\n")
rep("    a.cs(2, S('X96K40')); a.inv(0x72, mget, [1, 2]);", "    a.cs(2,S('X96STOP282')); a.inv(0x72,mrem,[1,2])\n    a.cs(2, S('X96K40')); a.inv(0x72, mget, [1, 2]);")
# Invalidate the warm-up binding while GCam creates any new session, even 12MP.
rep("    a.L('lst')\n    a.t21(0x1f, 14, tLST);", "    a.L('lst')\n    a.inv(0x71,getp,[]); a.mro(9); a.cs(10,S('X96WR282')); a.inv(0x72,mrem,[9,10]); a.cs(10,S('X96WS282')); a.inv(0x72,mrem,[9,10])\n    a.t21(0x1f, 14, tLST);")
rep("    a.inv(0x71, getp, []); a.mro(9); a.cs(10, S('X96R')); a.inv(0x72, mput, [9, 10, 7])\n", "    a.inv(0x71, getp, []); a.mro(9); a.cs(10, S('X96R')); a.inv(0x72, mput, [9, 10, 7])\n    a.cs(10,S('X96WR282')); a.inv(0x72,mput,[9,10,7])\n")
rep("    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96S')); a.inv(0x72, mput, [5, 6, 14]); a.cs(6, S('X96ID')); a.inv(0x72, mput, [5, 6, 1])\n", "    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96S')); a.inv(0x72, mput, [5, 6, 14]); a.cs(6, S('X96ID')); a.inv(0x72, mput, [5, 6, 1])\n    a.cs(6,S('X96WS282')); a.inv(0x72,mput,[5,6,14])\n")
rep("    a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0])\n    a.L('iret');", "    a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0])\n    a.inv(0x71,g.M(ME,'warm282','()V'),[])\n    a.L('iret');")
# No sleep or wait. Reuse existing class lock around the brief eligibility check
# and submission, so a real burst cannot begin between check and capture().
CODE=r'''
    # X96_282: persist last attempt BEFORE submitting, to prevent repeated HAL
    # failures across automatic activity/process restarts. Per physical lens.
    # Return false if the app cache cannot be used safely.
    a=A(); a.L('t0')
    a.inv(0x71,g.M('Landroid/app/ActivityThread;','currentApplication','()Landroid/app/Application;'),[]); a.mro(0); a.b21(0x38,0,'no')
    a.inv(0x6e,g.M(CTX,'getCacheDir','()'+FILE),[0]); a.mro(1); a.b21(0x38,1,'no')
    a.cs(2,S('x96_warm282_')); a.inv(0x6e,g.M(STR,'concat','('+STR+')'+STR),[2,9]); a.mro(2)
    a.t21(0x22,3,tFILE); a.inv(0x70,finit,[3,1,2])
    a.inv(0x71,now,[]); a.mrw(4)
    a.inv(0x6e,g.M(FILE,'lastModified','()J'),[3]); a.mrw(6)
    a.raw(0x16|1<<8,0); a.raw(0x31|0<<8,6|1<<8); a.b21(0x38,0,'write')
    a.raw(0x9c|6<<8,4|6<<8); a.raw(0x16|1<<8,30000); a.raw(0x31|0<<8,6|1<<8); a.b21(0x3a,0,'cool')
    a.L('write'); a.inv(0x6e,g.M(FILE,'exists','()Z'),[3]); a.mr(0); a.b21(0x39,0,'stamp')
    a.inv(0x6e,g.M(FILE,'createNewFile','()Z'),[3]); a.mr(0); a.b21(0x38,0,'no')
    a.L('stamp'); a.inv(0x6e,g.M(FILE,'setLastModified','(J)Z'),[3,4,5]); a.mr(0); a.raw(0x0f)
    a.L('cool'); a.cs(0,S('X96_282 WARMUP skipped: 30 s restart cooldown')); a.inv(0x71,lg,[0]); a.go('no')
    a.L('t1'); a.L('no'); a.c4(0,0); a.raw(0x0f)
    a.L('h'); a.raw(0x0d); a.cs(0,S('X96_282 WARMUP skipped: cooldown storage unavailable')); a.inv(0x71,lg,[0]); a.c4(0,0); a.raw(0x0f)
    w=a.done(); code_warmstamp282=(10,1,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # v9 props, v10 session, v11 reader, v12 builder, v14 device, v13 camera id.
    a=A(); a.L('t0')
    a.inv(0x71,g.M(ME,'on','()Z'),[]); a.mr(0); a.b21(0x38,0,'r')
    a.inv(0x71,getp,[]); a.mro(9)
    a.cs(0,S('X96STOP282')); a.inv(0x72,mget,[9,0]); a.mro(1); a.b21(0x39,1,'r')
    a.cs(0,S('X96S')); a.inv(0x72,mget,[9,0]); a.mro(10); a.b21(0x38,10,'r')
    a.cs(0,S('X96WS282')); a.inv(0x72,mget,[9,0]); a.mro(1); a.b22(0x33,1,10,'r')
    a.cs(0,S('X96R')); a.inv(0x72,mget,[9,0]); a.mro(11); a.b21(0x38,11,'r')
    a.cs(0,S('X96WR282')); a.inv(0x72,mget,[9,0]); a.mro(1); a.b22(0x33,1,11,'r')
    a.cs(0,S('X96WARM282')); a.inv(0x72,mget,[9,0]); a.mro(1); a.b22(0x32,1,10,'r')
    a.cs(0,S('X96T')); a.inv(0x72,mget,[9,0]); a.mro(1); a.b21(0x39,1,'r')
    a.cs(0,S('X96CB148')); a.inv(0x72,mget,[9,0]); a.mro(1); a.b21(0x39,1,'r')
    a.cs(0,S('X96WCSESSION282')); a.inv(0x72,mget,[9,0]); a.mro(1); a.b22(0x32,1,10,'cnt')
    a.inv(0x72,mput,[9,0,10]); a.c4(2,1); a.go('put')
    a.L('cnt'); a.cs(0,S('X96WC282')); a.inv(0x72,mget,[9,0]); a.mro(1); a.c4(2,0); a.b21(0x38,1,'inc'); a.t21(0x1f,1,tINTc); a.inv(0x6e,ivl,[1]); a.mr(2)
    a.L('inc'); a.raw(0xd8|2<<8,2|1<<8)
    a.L('put'); a.inv(0x71,ivo,[2]); a.mro(1); a.cs(0,S('X96WC282')); a.inv(0x72,mput,[9,0,1])
    a.c4(3,3); a.b22(0x34,2,3,'r')
    # Mark attempted before building, including skips, so no repeated request on this session.
    a.cs(0,S('X96WARM282')); a.inv(0x72,mput,[9,0,10])
    a.cs(0,S('x96_warm282_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')
    a.t21(0x1f,10,tSES); a.t21(0x1f,11,tIR); a.inv(0x6e,sesdev,[10]); a.mro(14)
    a.inv(0x6e,devid,[14]); a.mro(13); rear(a,13,1,'r')
    a.cs(0,S('X96CAM')); a.inv(0x72,mget,[9,0]); a.mro(1); a.inv(0x6e,oeq,[13,1]); a.mr(1); a.b21(0x38,1,'r')
    a.c4(8,2); a.inv(0x6e,dcr,[14,8]); a.mro(12)
    for k,v in VKEYS+[('vivo.control.is_pro_mode',1),('com.vivo.current_ui_module',74)]:
        a.t21(0x22,2,tKEY); a.cs(3,S(k)); a.t21(0x1c,4,tINTc); a.inv(0x70,kinit,[2,3,4]); a.c16(3,v); a.inv(0x71,ivo,[3]); a.mro(3); a.inv(0x6e,bset,[12,2,3])
    # Same physical mode as the real 281 burst. SR intentionally omits the key.
    a.cs(0,S('quick_save')); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[0]); a.mr(0); a.c4(1,1); a.b22(0x32,0,1,'nmode')
    a.c4(5,3); a.cs(0,S('4')); a.inv(0x6e,oeq,[0,13]); a.mr(0); a.b21(0x38,0,'mt'); a.c4(5,4); a.go('mode')
    a.L('mt'); a.cs(0,S('5')); a.inv(0x6e,oeq,[0,13]); a.mr(0); a.b21(0x39,0,'tele'); a.cs(0,S('9')); a.inv(0x6e,oeq,[0,13]); a.mr(0); a.b21(0x38,0,'mode')
    a.L('tele'); a.c4(5,1)
    a.L('mode'); a.t21(0x22,2,tKEY); a.cs(3,S('vivo.control.forceSensorMode')); a.t21(0x1c,4,tIARR); a.inv(0x70,kinit,[2,3,4]); a.c4(4,1); a.raw(0x23|3<<8|4<<12,tIARR); a.c4(4,0); a.raw(0x4b|5<<8,3|4<<8); a.inv(0x6e,bset,[12,2,3])
    a.L('nmode'); a.cs(3,S('9')); a.inv(0x6e,oeq,[3,13]); a.mr(3); a.b21(0x38,3,'n9')
    a.t21(0x22,2,tKEY); a.cs(3,S('vivo.control.extLensInfo')); a.t21(0x1c,4,tIARR); a.inv(0x70,kinit,[2,3,4]); a.c4(4,3); a.raw(0x23|3<<8|4<<12,tIARR)
    for i,v in enumerate((1,200,2)): a.c16(5,v); a.c4(4,i); a.raw(0x4b|5<<8,3|4<<8)
    a.inv(0x6e,bset,[12,2,3])
    a.L('n9')
    # Short hidden exposure only: don't touch the real shot's metering or metadata.
    a.raw(0x62|2<<8,qAE); a.c4(3,0); a.inv(0x71,ivo,[3]); a.mro(3); a.inv(0x6e,bset,[12,2,3])
    a.raw(0x62|2<<8,qET); a.raw(0x17|3<<8,10000000&65535,10000000>>16); a.inv(0x71,lvo,[3,4]); a.mro(3); a.inv(0x6e,bset,[12,2,3])
    a.raw(0x62|2<<8,qISO); a.c16(3,100); a.inv(0x71,ivo,[3]); a.mro(3); a.inv(0x6e,bset,[12,2,3])
    a.raw(0x62|2<<8,qFD); a.raw(0x17|3<<8,33333333&65535,33333333>>16); a.inv(0x71,lvo,[3,4]); a.mro(3); a.inv(0x6e,bset,[12,2,3])
    a.inv(0x6e,irs,[11]); a.mro(2); a.inv(0x6e,badd,[12,2]); a.inv(0x6e,bbuild,[12]); a.mro(12)
    a.inv(0x71,g.M(ME,'warmstamp282','('+STR+')Z'),[13]); a.mr(0); a.b21(0x38,0,'r')
    # Check again after constructing request and recording cooldown; background or
    # session replacement may have happened in another thread.
    a.cs(0,S('X96STOP282')); a.inv(0x72,mget,[9,0]); a.mro(1); a.b21(0x39,1,'r')
    a.cs(0,S('X96WS282')); a.inv(0x72,mget,[9,0]); a.mro(1); a.b22(0x33,1,10,'r')
    a.cs(0,S('X96WR282')); a.inv(0x72,mget,[9,0]); a.mro(1); a.b22(0x33,1,11,'r')
    a.cs(0,S('X96T')); a.inv(0x72,mget,[9,0]); a.mro(1); a.b21(0x39,1,'r')
    a.cs(0,S('X96_282 WARMUP submitting one discarded RAW50 frame, camera ')); a.inv(0x6e,g.M(STR,'concat','('+STR+')'+STR),[0,13]); a.mro(0); a.inv(0x71,lg,[0])
    a.c4(3,0); a.c4(4,0); a.inv(0x6e,sescap,[10,12,3,4])
    a.cs(0,S('X96_282 WARMUP submitted; no HDR+ callback, no JPEG')); a.inv(0x71,lg,[0])
    a.L('r'); a.L('t1'); a.raw(0x0e)
    a.L('h'); a.raw(0x0d); a.inv(0x6e,ots,[0]); a.mro(0); a.cs(1,S('X96_282 WARMUP failed: ')); a.inv(0x6e,g.M(STR,'concat','('+STR+')'+STR),[1,0]); a.mro(1); a.inv(0x71,lg,[1]); a.raw(0x0e)
    w=a.done(); code_warmInner282=(16,0,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    code_warm282=locked150('warmInner282','()V',0)
'''
rep("    code_balET254=bal254(True); code_balISO254=bal254(False)\n","    code_balET254=bal254(True); code_balISO254=bal254(False)\n"+CODE)
rep("('balISO254','(JII)I',0x9,code_balISO254), ","('balISO254','(JII)I',0x9,code_balISO254), ('warm282','()V',0x9,code_warm282), ('warmInner282','()V',0x9,code_warmInner282), ('warmstamp282','('+STR+')Z',0x9,code_warmstamp282), ")
p.write_text(src); print('X96_282 helper SHA256',hashlib.sha256(src.encode()).hexdigest())
