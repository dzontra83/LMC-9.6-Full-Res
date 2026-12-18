"""Main camera preview and burst AF probe, exact X96_384 parent only."""
import struct
from af383 import A, AC, ARR, BU, C2, INT, OBJ, RS, SB, STR, TYPE, V, method, ops, d, p
OFF='x96_stockaf385_off.txt'
AB='CONTROL_AE_ANTIBANDING_MODE'
AF='CONTROL_AF_MODE'
LOG='X96_385 main preview continuous picture, AUTO antibanding'
SHOT='X96_385 main burst retaining incoming AF'
RESULT=[(' res_trigger=', 'CONTROL_AF_TRIGGER'), (' frame_ns=', 'SENSOR_FRAME_DURATION'), (' res_regions=', 'CONTROL_AF_REGIONS')]

def prepare():
    old=[(c,t,d.strings[n]) for c,t,n in
        (struct.unpack_from('<HHI',d.b,d.u4(84)+i*8) for i in range(d.u4(80)))]
    marker,={d.strings[x[1]] for mi in d.codes for x in ops(mi).values()
             if x[0]&255==26 and d.strings[x[1]].startswith('X96_305 exact')}
    new=marker.split('; X96_383 stable')[0]+'; X96_385 ID3 picture AF, AUTO AB, no forced main holds (opt out: '+OFF+'); NO WARMUP'
    p.strings=sorted(set(d.strings+[new,OFF,LOG,SHOT]+[k for k,_ in RESULT]))
    p.SI={s:i for i,s in enumerate(p.strings)}
    p.remap=[p.SI[new if s==marker else s] for s in d.strings]
    extra={(TYPE(RS),TYPE(C2+'CaptureResult$Key;'),n) for _,n in RESULT}
    p.FIELDS=sorted(set(old)|extra,key=lambda x:(x[0],x[2],x[1]))
    p.FREMAP=[p.FIELDS.index(x) for x in old]
    p.NEW_BY_CLASS={}
    p.IN,p.REPL,p.REGS,p.OUTS={},{},{},{}
    return marker,new

def main(a):
    a.stat('Ljava/lang/System;','getProperties',2)
    a.prop(2,'X96CAM',1,0)
    a.eqstr(1,'3','legacy')
    a.skip_if_off(OFF,'legacy')

def set_int(a,builder,key,value):
    a.c(0,value)
    a.stat(INT,'valueOf',1,0,sig='(I)'+INT)
    a.setkey(builder,key,1)

def assemble():
    marker=prepare()
    def hook(name,pc,cls=V):
        a=A()
        p.IN[method(cls,name)]={pc:a}
        return a
    # pv has already screened explicit triggers and precapture. Skip forced 50 Hz.
    a=hook('pv',1554)
    main(a)
    a.stat('Ljava/lang/System;','getProperties',2)
    a.prop(2,'X96MANUALNS',1,0)
    a.ifz(1,1654,0x39)
    a.getkey(BU,6,'CONTROL_AE_MODE',1)
    a.unbox(1,INT,1654)
    a.ifz(1,1654,0x3d)
    a.getkey(BU,6,AF,1)
    a.unbox(1,INT,1654)
    a.continuous(1,1654,'caf')
    set_int(a,6,AB,3)
    a.log(LOG)
    a.go(1654)
    a.label('legacy')
    # Also covers resubmissions. Only upgrade idle VIDEO. Preserve saved builder.
    a=hook('ov',112)
    main(a)
    a.cast(14,TYPE(BU))
    a.idle(BU,14,'CONTROL_AF_TRIGGER',349,'idle')
    a.getkey(BU,14,AF,1)
    a.unbox(1,INT,349)
    a.c(0,3)
    a.if2(0x33,1,0,349)
    set_int(a,14,AF,4)
    a.go(349)
    a.label('legacy')
    # Reuse the original reset/return. Never schedule a dark hold on ID3.
    a=hook('sm',325)
    main(a)
    a.go(333)
    a.label('legacy')
    # Original v0 is the ID3 comparison. Clear samples before normal telemetry.
    a=hook('vf',74)
    a.ifz(0,76)
    a.skip_if_off(OFF,84)
    a.go(744)
    # After manual guard, before both the 383 sampler and older forced-lock paths.
    a=hook('fire150',1677,AC)
    a.call(C2+'CameraDevice;','getId',3,14)
    a.eqstr(3,'3','legacy')
    a.skip_if_off(OFF,'legacy')
    a.log(SHOT)
    a.go(2197)
    a.label('legacy')
    # CaptureResult keys are external references only. No new methods or types.
    a=hook('trace152',213)
    for label,key in RESULT:
        a.cs(1,label)
        a.call(SB,'append',None,0,1,sig='('+STR+')'+SB)
        a.getkey(RS,5,key,2,1)
        if key=='CONTROL_AF_REGIONS':
            a.cast(2,TYPE(ARR))
            a.stat('Ljava/util/Arrays;','deepToString',2,2)
        a.call(SB,'append',None,0,2,sig='('+OBJ+')'+SB)
    return bytes(p.build()),set(p.IN),marker
