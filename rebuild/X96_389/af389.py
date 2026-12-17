"""X300 Ultra main vendor keys native RAW50 trial on the exact 385 DEX."""
import struct
from af383 import A, AC, C2, OBJ, RS, SB, STR, TYPE, V, method, ops, d, p
PAIR='x96_pair389_on.txt'
PAIRLOG='X96_389 ID3 PAIR ultra_highresolution=0 echo.mode=2'
OFF='x96_probe389_off.txt'
CONTROL='x96_keys389_on.txt'
ACTUAL='X96_389_device'
CLEAN='X96_389 ID3 omitting ai_highresolution, ultra_highresolution, is_ProRaw_on and echo.mode'
BASE='X96_389 ID3 comparison with four original keys'
CONF='X96_389 onConfigured device='
OUT='X96_389 ID3 RAW50 MISS: dropping input, no stand-in'
LABEL=' device389='
META=[(' active389=','LOGICAL_MULTI_CAMERA_ACTIVE_PHYSICAL_ID'),(' focal389=','LENS_FOCAL_LENGTH'),
      (' zoom389=','CONTROL_ZOOM_RATIO'),(' crop389=','SCALER_CROP_REGION')]
SYS='Ljava/lang/System;'
MAP='Ljava/util/Map;'

def prepare():
    fields=[(c,t,d.strings[n]) for c,t,n in
            (struct.unpack_from('<HHI',d.b,d.u4(84)+i*8) for i in range(d.u4(80)))]
    marker,={d.strings[x[1]] for mi in d.codes for x in ops(mi).values()
             if x[0]&255==26 and d.strings[x[1]].startswith('X96_305 exact')}
    assert 'X96_385 ID3' in marker
    new=marker.split('; X96_385 ID3')[0]+'; X96_389 ID3 RAW50 restored, stand-in disabled on ID3, inherited 385 AF; NO WARMUP'
    extra=[PAIR,PAIRLOG,new,OFF,CONTROL,ACTUAL,CLEAN,BASE,CONF,OUT,LABEL,'2']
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
    a.skip_if_off(PAIR,'pair',1)
    a.skip_if_off(CONTROL,'control',1)
    a.log(CLEAN,1)
    a.go(4787)
    a.label('pair')
    a.log(PAIRLOG,1)
    # Duplicate only the original ultra write, then jump to the echo write.
    for pc,x in ops(method(AC,'apply')).items():
        if 4736 <= pc < 4753:
            x=list(x)
            if x[0]&255 == 26: x[1]=p.remap[x[1]]
            a.e(*x)
    a.go(4770)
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
    # On a failed next150 lookup the caller accepts an absent primary RAW.
    # Close the original once as on successful substitution. Other cameras
    # keep the parent fallback. The native reader and fire150 are unmodified.
    a=hook(AC,'apply',2628)
    a.stat(SYS,'getProperties',5)
    a.prop(5,'X96CAM',7,6)
    a.eqstr(7,'3','original')
    a.log(OUT)
    a.call('Lprw;','close',None,14,op=0x72,sig='()V')
    a.c(14,0)
    a.e(0x0e11)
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
