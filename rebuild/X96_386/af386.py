"""X300 Ultra logical vs physical preview probe on the exact 385 DEX."""
import struct
from af383 import A, AC, C2, OBJ, RS, SB, STR, TYPE, V, method, ops, d, p
OFF='x96_probe386_off.txt'
CONTROL='x96_id3_386.txt'
READY='X96_386_RAW2'
ACTUAL='X96_386_device'
BEGIN='X96_386 checking main'
ROUTE='X96_386 main camera open request ID2, RAW16 4080x3064 advertised'
DIRECT='X96_386 main camera open request ID3, matched control'
FALLBACK='X96_386 ID2 RAW16 4080x3064 unavailable, falling back to ID3 control'
RESTORE='X96_386 disabled, original main ID3'
CONF='X96_386 onConfigured device='
OUT=' X96_386 preview test, no added RAW50'
LABEL=' device386='
META=[(' active386=','LOGICAL_MULTI_CAMERA_ACTIVE_PHYSICAL_ID'),(' focal386=','LENS_FOCAL_LENGTH'),
      (' zoom386=','CONTROL_ZOOM_RATIO'),(' crop386=','SCALER_CROP_REGION')]
SYS='Ljava/lang/System;'
MAP='Ljava/util/Map;'

def prepare():
    fields=[(c,t,d.strings[n]) for c,t,n in
            (struct.unpack_from('<HHI',d.b,d.u4(84)+i*8) for i in range(d.u4(80)))]
    marker,={d.strings[x[1]] for mi in d.codes for x in ops(mi).values()
             if x[0]&255==26 and d.strings[x[1]].startswith('X96_305 exact')}
    assert 'X96_385 ID3' in marker
    new=marker.split('; X96_385 ID3')[0]+'; X96_386 logical 2 vs physical 3 preview diagnostic, inherited 385 AF; NO WARMUP'
    extra=[new,OFF,CONTROL,READY,ACTUAL,BEGIN,ROUTE,DIRECT,FALLBACK,RESTORE,CONF,OUT,LABEL,'2']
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

def sizes():
    # v8 is the unformatted Size[] returned by getOutputSizes(RAW_SENSOR).
    a=hook(AC,'sz',99)
    a.eqstr(13,'2','done')
    a.ifz(8,'done')
    a.e(0x8321)                      # array-length v3,v8
    a.label('loop')
    a.ifz(3,'done')
    a.e(0x03d8,0xff03)              # v3--
    a.bin(0x46,4,8,3)
    a.ifz(4,'loop')
    for getter,n in [('getWidth',4080),('getHeight',3064)]:
        a.call('Landroid/util/Size;',getter,2,4,kind=0)
        a.c(1,n)
        a.if2(0x33,1,2,'loop')
    a.stat(SYS,'getProperties',0)
    a.cs(1,READY)
    a.call(MAP,'put',None,0,1,13,op=0x72)
    a.label('done')

def route():
    # Keep X96CAM as the user's lens slot (3), return the real ID to both openers.
    # Recheck support in this process, at open, under the selected mode's keys.
    a=hook(AC,'apply',978)
    a.eqstr(14,'3','end')
    a.skip_if_off(OFF,'restore')
    a.skip_if_off(CONTROL,'direct')
    a.stat(SYS,'getProperties',3)
    a.cs(1,READY)
    a.call(MAP,'remove',None,3,1,op=0x72)
    a.e(0x0a22,TYPE(SB))
    a.call(SB,'<init>',None,10,op=0x70,sig='()V')
    a.cs(0,BEGIN)
    a.call(SB,'append',None,10,0,sig='('+STR+')'+SB)
    a.cs(2,'2')
    a.stat(AC,'sz',None,10,2)
    a.call(SB,'toString',0,10)
    a.stat(AC,'lg',None,0)
    a.prop(3,READY,4,1)
    a.eqstr(4,'2','fallback')
    a.log(ROUTE)
    a.cs(14,'2')
    a.go('end')
    for label,msg in [('direct',DIRECT),('fallback',FALLBACK),('restore',RESTORE)]:
        a.label(label)
        a.log(msg)
        if label!='restore': a.go('end')
    a.label('end')

def main_alias(a,device,tmp,props,cam):
    # Treat a verified main-slot logical open like ID3 for 385's existing policy.
    a.eqstr(device,'2','same',tmp)
    a.skip_if_off(OFF,'same',tmp)
    a.stat(SYS,'getProperties',props)
    a.prop(props,'X96CAM',cam,tmp)
    a.eqstr(cam,'3','same',tmp)
    a.cs(device,'3')
    a.label('same')

def session():
    a=hook(AC,'apply',4267)
    a.stat(SYS,'getProperties',5)
    a.cs(6,ACTUAL)
    a.call(MAP,'put',None,5,6,1,op=0x72)
    a.msg(7,6,CONF,(OBJ,1))
    main_alias(a,1,2,5,6)
    # Keep the device ID in the original session diagnostic. Only the policy
    # comparison below that diagnostic uses the main-slot alias.
    a=hook(AC,'apply',4571)
    main_alias(a,0,1,5,6)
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
    sizes()
    route()
    session()
    log_results()
    return bytes(p.build()),set(p.IN),marker
