from pathlib import Path
p=Path('vf_gen.py'); s=p.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:180]); s=s.replace(a,b)
rep("('m', 'I'), ('st', 'I')", "('m', 'I'), ('exp152', 'I'), ('st', 'I')")
rep("    # ---- <init>() ----", '''    # X96_152: read-only diagnostics and main-camera AF A/B experiment.
    FILE='Ljava/io/File;'; CTX='Landroid/content/Context;'; CLS='Ljava/lang/Class;'; MTH='Ljava/lang/reflect/Method;'
    trace152=g.M(V,'trace152','('+CRQ+CRS+')V'); req152=g.M(V,'req152','('+BLD+OBJ+')V')
    opt152=g.M(V,'opt152','()I'); rot152=g.M(V,'rot152','()'+STR)
    # Default VIDEO experiment on camera 3. A marker file opts back into 151 normal AF.
    a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96CAM')); a.inv(0x72,mget,[0,1]); a.mro(0)
    a.cs(1,S('3')); a.inv(0x6e,oeq,[1,0]); a.mr(0); a.b21(0x38,0,'no')
    a.cs(0,S('Download')); a.inv(0x71,g.M('Landroid/os/Environment;','getExternalStoragePublicDirectory','('+STR+')'+FILE),[0]); a.mro(0)
    a.t21(0x22,1,g.T(FILE)); a.cs(2,S('x96_af_picture.txt')); a.inv(0x70,g.M(FILE,'<init>','('+FILE+STR+')V'),[1,0,2]); a.inv(0x6e,g.M(FILE,'exists','()Z'),[1]); a.mr(0); a.b21(0x39,0,'no')
    a.cs(0,S('X96_152 AF experiment=VIDEO main preview (marker absent)')); a.inv(0x71,lg,[0]); a.c4(0,1); a.raw(0x0f)
    a.L('no'); a.cs(0,S('X96_152 AF experiment=PICTURE/original (marker or other camera)')); a.inv(0x71,lg,[0]); a.c4(0,0); a.raw(0x0f)
    a.L('t1'); a.L('h'); a.raw(0x0d); a.c4(0,0); a.raw(0x0f); c_opt152=(3,0,3,a.done(),tries(a))
    # Android display rotation/config orientation, not physical sensor attitude.
    a=A(); a.L('t0'); a.cs(0,S('android.app.ActivityThread')); a.inv(0x71,g.M(CLS,'forName','('+STR+')'+CLS),[0]); a.mro(0)
    a.c4(1,0); a.raw(0x23|2<<8|1<<12,g.T('['+CLS)); a.cs(3,S('currentApplication')); a.inv(0x6e,g.M(CLS,'getMethod','('+STR+'['+CLS+')'+MTH),[0,3,2]); a.mro(0)
    a.raw(0x23|2<<8|1<<12,tOA); a.c4(3,0); a.inv(0x6e,g.M(MTH,'invoke','('+OBJ+'['+OBJ+')'+OBJ),[0,3,2]); a.mro(0); a.t21(0x1f,0,g.T(CTX))
    a.inv(0x6e,g.M(CTX,'getResources','()Landroid/content/res/Resources;'),[0]); a.mro(1); a.inv(0x6e,g.M('Landroid/content/res/Resources;','getConfiguration','()Landroid/content/res/Configuration;'),[1]); a.mro(1)
    a.raw(0x52|2<<8|1<<12,g.Fd('Landroid/content/res/Configuration;','orientation','I'))
    a.cs(1,S('window')); a.inv(0x6e,g.M(CTX,'getSystemService','('+STR+')'+OBJ),[0,1]); a.mro(1); a.t21(0x1f,1,g.T('Landroid/view/WindowManager;'))
    a.inv(0x72,g.M('Landroid/view/WindowManager;','getDefaultDisplay','()Landroid/view/Display;'),[1]); a.mro(1); a.inv(0x6e,g.M('Landroid/view/Display;','getRotation','()I'),[1]); a.mr(3)
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,' orientation='); a.inv(0x6e,sbI,[0,2]); app(a,0,1,' rotation='); a.inv(0x6e,sbI,[0,3]); a.inv(0x6e,sbt,[0]); a.mro(0); a.raw(0x11)
    a.L('t1'); a.L('h'); a.raw(0x0d); a.cs(0,S(' orientation/rotation=unavailable')); a.raw(0x11); c_rot152=(4,0,3,a.done(),tries(a))
    # Every builder, including non-preview trigger requests, before any override.
    a=A(); a.L('t0'); a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_152 AF_REQ tag='); a.inv(0x6e,sbo,[0,5]);
    for key in ('CONTROL_CAPTURE_INTENT','CONTROL_AF_MODE','CONTROL_AF_TRIGGER','CONTROL_AE_PRECAPTURE_TRIGGER','CONTROL_AF_REGIONS','CONTROL_AE_REGIONS','SCALER_CROP_REGION','LENS_FOCUS_DISTANCE','LENS_OPTICAL_STABILIZATION_MODE'):
        app(a,0,1,' '+key+'='); sget(a,1,qk(key)); a.inv(0x6e,bget,[4,1]); a.mro(2)
        if key.endswith('_REGIONS'):
            a.t21(0x1f,2,tOA); a.inv(0x71,g.M('Ljava/util/Arrays;','deepToString','(['+OBJ+')'+STR),[2]); a.mro(2)
        a.inv(0x6e,sbo,[0,2])
    a.inv(0x71,rot152,[]); a.mro(1); a.inv(0x6e,sbs,[0,1]); a.inv(0x6e,sbt,[0]); a.mro(1); a.inv(0x71,lg,[1]); a.L('t1'); a.raw(0x000e)
    a.L('h'); a.raw(0x0d); a.raw(0x000e); c_req152=(6,2,3,a.done(),tries(a))
    # Every preview result, with no throttle (independent of original 151 state machine).
    a=A(); a.L('t0'); a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_152 AF_FRAME tag='); a.inv(0x6e,g.M(CRQ,'getTag','()'+OBJ),[4]); a.mro(2); a.inv(0x6e,sbo,[0,2])
    for key in ('CONTROL_AF_MODE','CONTROL_AF_TRIGGER','LENS_FOCUS_DISTANCE'):
        app(a,0,1,' req_'+key+'='); sget(a,1,qk(key)); a.inv(0x6e,qget,[4,1]); a.mro(2); a.inv(0x6e,sbo,[0,2])
    for key in ('SENSOR_TIMESTAMP','CONTROL_AF_STATE','CONTROL_AF_MODE','LENS_STATE','LENS_FOCUS_DISTANCE','CONTROL_AE_STATE','SENSOR_EXPOSURE_TIME','SENSOR_SENSITIVITY','LENS_OPTICAL_STABILIZATION_MODE'):
        app(a,0,1,' '+key+'='); sget(a,1,rk(key)); a.inv(0x6e,rget,[5,1]); a.mro(2); a.inv(0x6e,sbo,[0,2])
    a.inv(0x6e,sbt,[0]); a.mro(1); a.inv(0x71,lg,[1]); a.L('t1'); a.raw(0x000e)
    a.L('h'); a.raw(0x0d); a.raw(0x000e); c_trace152=(6,2,3,a.done(),tries(a))

    # ---- <init>() ----''')
rep("    a.inv(0x71, now, []); a.mrw(1); ipw(a, 1, 5, 'tt')\n    a.raw(0x000e)","    a.inv(0x71, now, []); a.mrw(1); ipw(a, 1, 5, 'tt')\n    a.inv(0x71,opt152,[]); a.mr(0); ip(a,0,5,'exp152')\n    a.raw(0x000e)")
rep("a.t21(0x1f, 6, tBLD)\n    sget(a, 1, qINT)","a.t21(0x1f, 6, tBLD)\n    a.inv(0x71,req152,[6,15])\n    sget(a, 1, qINT)")
rep("    ig(a, 0, 13, 'm'); a.b21(0x38, 0, 'ret')\n    a.t21(0x1f, 14, tBLD); a.t21(0x1f, 15, tOA)",'''    ig(a, 0, 13, 'm'); a.b21(0x39, 0, 'dark152')
    # Normal-light experiment: only continuous PICTURE, empty AF region, idle trigger.
    # No new trigger; preserve AUTO/MACRO/OFF and weighted tap regions; dark path unchanged.
    ig(a,0,13,'exp152'); a.b21(0x38,0,'ret'); a.t21(0x1f,14,tBLD); a.t21(0x1f,15,tOA)
    a.c4(1,0); a.raw(0x46|2<<8,15|1<<8); a.iof(4,2,tINT); a.b21(0x38,4,'ret'); a.t21(0x1f,2,tINT); a.inv(0x6e,ivl,[2]); a.mr(2); a.c4(4,4); a.b22(0x33,2,4,'ret')
    sget(a,1,qAFT); a.inv(0x6e,bget,[14,1]); a.mro(2); a.b21(0x38,2,'idle152'); a.iof(4,2,tINT); a.b21(0x38,4,'ret'); a.t21(0x1f,2,tINT); a.inv(0x6e,ivl,[2]); a.mr(2); a.b21(0x39,2,'ret')
    a.L('idle152'); a.c4(1,2); a.raw(0x46|2<<8,15|1<<8); a.inv(0x71,ee,[2]); a.mr(4); a.b21(0x38,4,'ret')
    a.c4(6,3); a.inv(0x71,ivo,[6]); a.mro(6); sget(a,1,qAFM); a.inv(0x6e,bset,[14,1,6]); a.cs(0,S('X96_152 AF_OVERRIDE picture->video (idle, empty region)')); a.inv(0x71,lg,[0]); a.go('ret')
    a.L('dark152'); a.t21(0x1f, 14, tBLD); a.t21(0x1f, 15, tOA)''')
rep("    a.L('iok'); ip(a, 1, 5, 'ci')", "    a.L('iok'); ip(a, 1, 5, 'ci'); a.inv(0x71,trace152,[6,7])")
rep("('ee', '(' + OBJ + ')Z', 0x9, c_ee)],", "('ee', '(' + OBJ + ')Z', 0x9, c_ee), ('opt152','()I',0x9,c_opt152), ('rot152','()'+STR,0x9,c_rot152), ('req152','('+BLD+OBJ+')V',0x9,c_req152), ('trace152','('+CRQ+CRS+')V',0x9,c_trace152)],")
p.write_text(s)
