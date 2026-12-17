"""391 applies to the hash-checked 390 helper. No timeout or frame budget changes."""
import struct
from af383 import A, AC, TYPE, INT, method, d, p
GEN='X96Order391Gen'
LEFT='X96Order391Left'
ARM='X96_391 ID3 GCam-first Bento, buffered slots='
MAP='Ljava/util/Map;'

def hook(name,pc):
    a=A()
    p.IN.setdefault(method(AC,name),{})[pc]=a
    return a

def put(a,r,key,value,tmp):
    a.cs(tmp,key)
    a.call(MAP,'put',None,r,tmp,value,op=0x72)

def assemble():
    old,=[s for s in d.strings if s.startswith('X96_305 exact') and '; X96_390 ID3' in s]
    new=old+'; X96_391 first still slot for GCam-first Bento'
    p.strings=sorted(set(d.strings+[GEN,LEFT,ARM,new]))
    p.SI={s:i for i,s in enumerate(p.strings)}
    p.remap=[p.SI[new if s==old else s] for s in d.strings]
    p.FIELDS=[(c,t,d.strings[n]) for c,t,n in
              (struct.unpack_from('<HHI',d.b,d.u4(84)+8*i) for i in range(d.u4(80)))]
    p.FREMAP=list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS={}
    p.IN,p.REPL,p.REGS,p.OUTS={},{},{},{}
    a=hook('clear150',4)
    for key in (GEN,LEFT):
        a.cs(1,key)
        a.call(MAP,'remove',None,0,1,op=0x72)
    # Only reached after set_progress$Order.take returned true. The class6
    # implementation excludes Enhanced and defers the first RAW group by 60 ms.
    a=hook('fire150',3243)
    a.prop(9,'X96CAM',4,3)
    a.eqstr(4,'3','out',3)
    a.prop(9,'X96UREQ189',4,3)
    a.ifz(4,'out')
    a.prop(9,'X96GEN150',6,3)
    a.ifz(6,'out')
    a.prop(9,'X96M358',4,3)
    a.iof(3,4,TYPE(INT))
    a.ifz(3,'out')
    a.cast(4,TYPE(INT))
    a.call(INT,'intValue',4,4,kind=0)
    a.c(3,2)
    a.if2(0x34,4,3,'out')
    a.bin(0x91,4,4,3)
    a.stat(INT,'valueOf',7,4,sig='(I)'+INT)
    put(a,9,LEFT,7,3)
    put(a,9,GEN,6,3)
    a.msg(7,3,ARM,('I',4))
    a.label('out')
    # Within synchronized take150 and after the existing checks for live
    # generation, callback, queue, USET, !UGIVEN and valid FIRETS.
    a=hook('takeInner150',68)
    a.prop(0,GEN,9,8)
    a.if2(0x33,9,14,'original')
    a.prop(0,LEFT,9,8)
    a.iof(8,9,TYPE(INT))
    a.ifz(8,'original')
    a.cast(9,TYPE(INT))
    a.call(INT,'intValue',9,9,kind=0)
    a.ifz(9,72) # first post-ZSL input uses the existing tagged RAW selector
    a.go(192)
    a.label('original')
    # Decrement only after a regular frame was actually removed. No dependency
    # on the progress toast, retry count, queue depth, or a particular XML.
    a=hook('takeInner150',228)
    a.prop(0,GEN,9,8)
    a.if2(0x33,9,14,'out')
    a.prop(0,LEFT,9,8)
    a.iof(8,9,TYPE(INT))
    a.ifz(8,'out')
    a.cast(9,TYPE(INT))
    a.call(INT,'intValue',9,9,kind=0)
    a.ifz(9,'out',0x3d)
    a.c(8,1)
    a.bin(0x91,9,9,8)
    a.stat(INT,'valueOf',9,9,sig='(I)'+INT)
    put(a,0,LEFT,9,8)
    a.label('out')
    return bytes(p.build()),set(p.IN),(old,new)
