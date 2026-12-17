"""X300 Ultra main vendor keys preview probe on the exact 385 DEX."""
import struct
from af383 import A, AC, C2, OBJ, RS, SB, STR, TYPE, V, method, ops, d, p
OFF='x96_probe387_off.txt'
CONTROL='x96_keys387_on.txt'
ACTUAL='X96_387_device'
CLEAN='X96_387 ID3 omitting ai_highresolution, ultra_highresolution, is_ProRaw_on and echo.mode'
BASE='X96_387 ID3 comparison with four original keys'
CONF='X96_387 onConfigured device='
OUT=' X96_387 preview test, no added RAW50'
LABEL=' device387='
META=[(' active387=','LOGICAL_MULTI_CAMERA_ACTIVE_PHYSICAL_ID'),(' focal387=','LENS_FOCAL_LENGTH'),
      (' zoom387=','CONTROL_ZOOM_RATIO'),(' crop387=','SCALER_CROP_REGION')]
SYS='Ljava/lang/System;'
MAP='Ljava/util/Map;'

def prepare():
    fields=[(c,t,d.strings[n]) for c,t,n in
            (struct.unpack_from('<HHI',d.b,d.u4(84)+i*8) for i in range(d.u4(80)))]
    marker,={d.strings[x[1]] for mi in d.codes for x in ops(mi).values()
             if x[0]&255==26 and d.strings[x[1]].startswith('X96_305 exact')}
    assert 'X96_385 ID3' in marker
    new=marker.split('; X96_385 ID3')[0]+'; X96_387 ID3 vendor keys preview diagnostic, inherited 385 AF; NO WARMUP'
    extra=[new,OFF,CONTROL,ACTUAL,CLEAN,BASE,CONF,OUT,LABEL,'2']
    p.strings=sorted(set(d.strings+extra+[s for pair in META for s in pair]))
    p.SI={s:i for i,s in enumerate(p.strings)}
    p.remap=[p.SI[new if s==marker else s] for s in d.strings]
    add={(TYPE(RS),TYPE(C2+'CaptureResult$Key;'),key) for _,key in META}
    p.FIELDS=sorted(set(fields)|add,key=lambda x:(x[0],x[2],x[1]))
    p.FREMAP=[p.FIELDS.index(x) for x in fields]
    p.NEW_BY_CLASS={}
    p.IN,p.REPL,p.REGS,p.OUTS={},{},{},{}
    return marker,new

def hook(cls,name,pc):
    a=A()
    p.IN.setdefault(method(cls,name),{})[pc]=a
    return a

def main_guard(a):
    a.eqstr(0,'3','original',1)
    a.skip_if_off(OFF,'original',1)

def session():
    a=hook(AC,'apply',4267)
    a.stat(SYS,'getProperties',5)
    a.cs(6,ACTUAL)
    a.call(MAP,'put',None,5,6,1,op=0x72)
    a.msg(7,6,CONF,(OBJ,1))
    # On the high-resolution session/repeating builder path only. Leave the
    # DCG path alone. Use the same Photo keys in both arms, including if an
    # obsolete x96_keys310_on marker was left in Download.
    a=hook(AC,'apply',4719)
    main_guard(a)
    a.skip_if_off(CONTROL,'control',1)
    a.log(CLEAN,1)
    a.go(4787)
    a.label('control')
    a.log(BASE,1)
    a.label('original')
    a=hook(AC,'apply',4787)
    main_guard(a)
    a.go(4834)
    a.label('original')
    a=hook(AC,'apply',4843)
    main_guard(a)
    a.go(4859)
    a.label('original')
    # Preserve the existing capture handler. Avoid its generic 'high-res keys'
    # log for the probe, which logs its own key decision above.
    a=hook(AC,'apply',5010)
    main_guard(a)
    a.go(5037)
    a.label('original')
    a=hook(AC,'apply',5076)
    a.eqstr(0,'3','original',1)
    a.skip_if_off(OFF,'original',1)
    a.cs(2,OUT)
    a.call(SB,'append',None,11,2,sig='('+STR+')'+SB)
    a.go(5283)
    a.label('original')
    # Never enter custom full-resolution firing on the matched main previews.
    a=hook(AC,'fire150',175)
    a.stat(SYS,'getProperties',9)
    a.prop(9,'X96CAM',13,0)
    a.eqstr(13,'3','original')
    a.skip_if_off(OFF,'original')
    a.go(3591)
    a.label('original')

def log_results():
    a=hook(V,'trace152',261)
    for label,key in [(LABEL,None)]+META:
        a.cs(1,label)
        a.call(SB,'append',None,0,1,sig='('+STR+')'+SB)
        if key:
            a.getkey(RS,5,key,2,1)
        else:
            a.stat(SYS,'getProperties',3)
            a.prop(3,ACTUAL,2,1)
        a.call(SB,'append',None,0,2,sig='('+OBJ+')'+SB)

def assemble():
    marker=prepare()
    session()
    log_results()
    return bytes(p.build()),set(p.IN),marker
