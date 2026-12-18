"""392. Change movement cue timing only for verified GCam-first ID3 shots."""
import struct
from af383 import A, AC, TYPE, INT, method, d, p
GEN='X96Order391Gen'
LEFT='X96Order391Left'
COUNT,LAST,SENT="X96Count392","X96Last392","X96Sent392"
OFF="x96_early392_off.txt"
EARLY="X96_392 RAW set retained, cue at pick="
POST="X96_365 done toast posted"
LONG="Ljava/lang/Long;"
MAP='Ljava/util/Map;'

def hook(name,pc):
    a=A()
    p.IN.setdefault(method(AC,name),{})[pc]=a
    return a

def put(a,r,key,value,tmp):
    a.cs(tmp,key)
    a.call(MAP,'put',None,r,tmp,value,op=0x72)

def assemble():
    old,=[s for s in d.strings if s.startswith('X96_305 exact') and '; X96_391 first' in s]
    new=old+'; X96_392 ID3 retained RAW cue'
    p.strings=sorted(set(d.strings+[COUNT,LAST,SENT,OFF,EARLY,new,POST]))
    p.SI={s:i for i,s in enumerate(p.strings)}
    p.remap=[p.SI[new if s==old else POST if s.startswith("X96_365 all frames") else s] for s in d.strings]
    p.FIELDS=[(c,t,d.strings[n]) for c,t,n in
              (struct.unpack_from('<HHI',d.b,d.u4(84)+8*i) for i in range(d.u4(80)))]
    p.FREMAP=list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS={}
    p.IN,p.REPL,p.REGS,p.OUTS={},{},{},{}
    a=hook('clear150',14)
    for key in (COUNT,LAST,SENT):
        a.cs(1,key)
        a.call(MAP,'remove',None,0,1,op=0x72)
    # After queue offer and capacity enforcement. Never read or close an image.
    a=hook('accept150',188)
    a.prop(4,GEN,8,5)
    a.ifz(8,'end')
    a.prop(4,'X96GEN150',9,5)
    a.if2(0x33,8,9,'end')
    a.c(8,28)
    a.if2(0x35,2,8,'bad')
    a.prop(4,'X96LTS',8,5)
    a.ifz(8,'bad')
    a.cast(8,TYPE(LONG))
    a.call(LONG,'longValue',9,8,kind=1)
    a.prop(4,COUNT,3,5)
    a.ifz(3,'first')
    a.cast(3,TYPE(INT))
    a.call(INT,'intValue',3,3,kind=0)
    a.ifz(3,'end',0x3d)
    a.prop(4,LAST,11,5)
    a.ifz(11,'bad')
    a.cast(11,TYPE(LONG))
    a.call(LONG,'longValue',11,11,kind=1)
    a.bin(0x31,5,9,11)
    a.ifz(5,'bad',0x3d)
    a.go('ok')
    a.label('first')
    a.prop(4,'X96FIRETS189',11,5)
    a.ifz(11,'bad')
    a.cast(11,TYPE(LONG))
    a.call(LONG,'longValue',11,11,kind=1)
    a.bin(0x31,5,9,11)
    a.ifz(5,'bad',0x39)
    a.c(3,0)
    a.label('ok')
    put(a,4,LAST,8,5)
    a.c(5,1)
    a.bin(0x90,3,3,5)
    a.go('store')
    a.label('bad')
    a.c(3,-1)
    a.label('store')
    a.stat(INT,'valueOf',8,3,sig='(I)'+INT)
    put(a,4,COUNT,8,5)
    a.label('end')
    # Run on the original consumer, after successful pick and the 365 opt-out.
    a=hook('next150',280)
    a.if2(0x32,5,6,'normal')
    a.if2(0x35,5,6,404)
    for key in (GEN,'X96GEN150'):
        a.prop(0,key,4,3)
        a.if2(0x33,4,2,404)
    a.prop(0,SENT,4,3)
    a.if2(0x32,4,2,404)
    for key in (COUNT,'X96M358','X96N'):
        a.prop(0,key,4,3)
        a.iof(3,4,TYPE(INT))
        a.ifz(3,404)
        a.cast(4,TYPE(INT))
        a.call(INT,'intValue',4,4,kind=0)
        if key=='X96N':a.ifz(4,404,0x39)
        else:a.if2(0x33,4,6,404)
    for key in ('X96RT272','X96UGIVEN189','X96SB273','X96LOST199'):
        a.prop(0,key,4,3)
        a.ifz(4,404,0x39)
    Q='Ljava/util/concurrent/ConcurrentLinkedQueue;'
    a.prop(0,'X96Q',4,3)
    a.ifz(4,404)
    a.cast(4,TYPE(Q))
    a.call(Q,'size',4,4,kind=0)
    a.bin(0x90,4,4,5)
    a.if2(0x33,4,6,404)
    a.skip_if_off(OFF,404,3)
    a.prop(0,'X96GEN150',4,3)
    a.if2(0x33,4,2,404)
    put(a,0,SENT,2,3)
    a.msg(7,3,EARLY,('I',5))
    a.cs(3,'X96TOAST365')
    a.go(339)
    a.label('normal')
    a=hook('next150',337)
    a.prop(0,SENT,4,3)
    a.if2(0x32,4,2,404)
    return bytes(p.build()),set(p.IN),(old,new)
