"""393. Count outstanding RAW wrappers by timestamp without changing ownership."""
import struct
from af383 import A, AC, TYPE, INT, method, d, p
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
    old,=[s for s in d.strings if s.startswith('X96_305 exact') and '; X96_392 ID3' in s]
    new=old+'; X96_393 wrapper pressure guard'
    p.strings=sorted(set(d.strings+[POOL,READER,FULL,OFF,HELD,DROP,OPEN,CLOSE,WAIT,MAX,REPORT,new]))
    p.SI={s:i for i,s in enumerate(p.strings)}
    p.remap=[p.SI[new if s==old else s] for s in d.strings]
    p.FIELDS=[(c,t,d.strings[n]) for c,t,n in
              (struct.unpack_from('<HHI',d.b,d.u4(84)+8*i) for i in range(d.u4(80)))]
    p.FREMAP=list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS={}
    p.IN,p.REPL,p.REGS,p.OUTS={},{},{},{}
    # Only track the normal GR3 and GR1 return paths. Keys and values are
    # boxed sensor timestamps, never Images, wrappers or ByteBuffers.
    for pc in (638,1307):
        a=hook('mg160',pc)
        a.stat(SYS,'getProperties',0)
        a.prop(0,'X96R',1,2)
        a.ifz(1,'out')
        a.stat(SYS,'identityHashCode',1,1,kind=0)
        a.prop(0,READER,4,2)
        a.ifz(4,'create')
        a.cast(4,TYPE(INT))
        a.call(INT,'intValue',4,4,kind=0)
        a.if2(0x33,4,1,'create')
        a.prop(0,POOL,4,2)
        a.ifz(4,'ready',0x39)
        a.label('create')
        a.e(0x422,TYPE(CHM))
        a.call(CHM,'<init>',None,4,op=0x70,sig='()V')
        put(a,0,POOL,4,2)
        a.stat(INT,'valueOf',1,1,sig='(I)'+INT)
        put(a,0,READER,1,2)
        a.label('ready')
        a.cast(4,TYPE(MAP))
        a.call('Lpng;','d',5,15,kind=1)
        a.stat(LONG,'valueOf',7,5,6,sig='(J)'+LONG)
        a.call(MAP,'put',None,4,7,7,op=0x72)
        a.call(MAP,'size',8,4,kind=0,op=0x72)
        a.msg(9,10,OPEN,('J',5),HELD,('I',8))
        a.label('out')
    for cls in ('LX96R;','LX96F;'):
        mi=method(cls,'close')
        p.REGS[mi]=9
        p.OUTS[mi]=3
        a=A()
        a.mov(1,8)
        b=A()
        p.IN[mi]={0:a,9:b}
        # v0 is the Lpng whose close just returned. Its d() reads the cached
        # timestamp field and does not access the closed android.media.Image.
        b.call('Lpng;','d',2,0,kind=1)
        b.stat(SYS,'getProperties',4)
        b.prop(4,POOL,5,6)
        b.ifz(5,'end')
        b.cast(5,TYPE(MAP))
        b.stat(LONG,'valueOf',6,2,3,sig='(J)'+LONG)
        b.call(MAP,'remove',6,5,6,op=0x72)
        b.ifz(6,'end')
        b.call(MAP,'size',6,5,kind=0,op=0x72)
        b.msg(7,4,CLOSE,('J',2),HELD,('I',6))
        b.label('end')
    # Standard 50 MP only. The 358 shutter gate runs first. Reuse the
    # session-validated 100 ms delayed-click path. Tele skips AE sampling.
    for name,pc,target,miss in [('apply',230,282,384),('run',81,133,347)]:
        a=hook(name,pc)
        a.prop(0,'X96CAM',3,2)
        a.eqstr(3,'5','main',2)
        a.prop(0,'X96ID',3,2)
        a.eqstr(3,'5',miss,2)
        if name=='apply': pressure(a,miss)
        a.go(target)
        a.label('main')
    a=hook('apply',300)
    pressure(a,'ordinary')
    a.msg(8,9,WAIT,('I',6))
    a.go(307)
    a.label('ordinary')
    a=hook('apply',317)
    # Recheck without touching the deadline registers.
    pressure(a,'ordinary',base=8)
    a.wide(6,8500)
    a.label('ordinary')
    a=hook('run',229)
    pressure(a,'normal')
    a.go(236)
    a.label('normal')
    a.prop(0,'X96CAM',3,2)
    a.eqstr(3,'5','main',2)
    a.go(310)
    a.label('main')
    # Do not submit a replacement group when acquireNextImage is blocked.
    # Mark the current reader + generation only. Skip the expensive logcat
    # dump for this exact exception. v2 (this) is dead after monitor-exit.
    p.REGS[method(AC,'onImageAvailable')]=6
    a=hook('onImageAvailable',0)
    a.mov(3,5)
    a.stat(SYS,'getProperties',2)
    a.prop(2,'X96GEN150',4,0)
    a=hook('onImageAvailable',14)
    p.OUTS[method(AC,'onImageAvailable')]=3
    a.cs(0,MAX)
    a.call('Ljava/lang/String;','contains',0,1,0,kind=0)
    a.ifz(0,'old')
    a.skip_if_off(OFF,'old',0)
    a.stat(SYS,'getProperties',2)
    a.prop(2,'X96R',0,1)
    a.if2(0x33,0,3,'stale')
    a.prop(2,'X96GEN150',0,1)
    a.ifz(0,'stale')
    a.if2(0x33,0,4,'stale')
    put(a,2,FULL,0,1)
    a.log(REPORT,1)
    a.cs(1,'receive exception')
    a.stat(AC,'mem259',None,1)
    a.label('stale')
    a.go(32)
    a.label('old')
    a=hook('receive150',18)
    a.cs(2,FULL)
    a.call(MAP,'remove',3,1,2,op=0x72)
    a.ifz(3,'done')
    a.log(DROP,2)
    a.label('done')
    a=hook('next150',111)
    a.prop(0,FULL,1,7)
    a.if2(0x33,1,2,'normal')
    a.wide(7,8000)
    a.bin(0x31,9,5,7)
    a.ifz(9,593,0x3b)
    a.stat(AC,'pump224',None)
    a.wide(5,40)
    a.go(131)
    a.label('normal')
    return bytes(p.build()),set(p.IN),(old,new)

SYS='Ljava/lang/System;'
CHM='Ljava/util/concurrent/ConcurrentHashMap;'
POOL='X96Held393'
READER='X96Reader393'
FULL='X96Full393'
OFF='x96_pressure393_off.txt'
HELD=' held='
OPEN='X96_393 WRAP ts='
CLOSE='X96_393 CLOSE ts='
WAIT='X96_393 shutter queued, held='
MAX='maxImages (32) has already been acquired'
REPORT='X96_393 maxImages 32, pump only'
DROP='X96_393 acquisition resumed'

def pressure(a,miss,base=5):
    # v0 properties. Keep two slots of headroom. Use the previous plan as
    # an estimate because the new plan is not available until after click.
    x,y,z,w=range(base,base+4)
    a.prop(0,POOL,x,y)
    a.ifz(x,miss)
    a.cast(x,TYPE(MAP))
    a.call(MAP,'size',y,x,kind=0,op=0x72)
    a.ifz(y,miss)
    a.prop(0,READER,z,x)
    a.ifz(z,miss)
    a.prop(0,'X96R',w,x)
    a.ifz(w,miss)
    a.stat(SYS,'identityHashCode',w,w,kind=0)
    a.cast(z,TYPE(INT))
    a.call(INT,'intValue',z,z,kind=0)
    a.if2(0x33,z,w,miss)
    a.prop(0,'X96M358',z,x)
    a.iof(x,z,TYPE(INT))
    a.ifz(x,miss)
    a.cast(z,TYPE(INT))
    a.call(INT,'intValue',z,z,kind=0)
    a.bin(0x90,z,y,z)
    a.c(w,30)
    a.if2(0x37,z,w,miss)
    a.skip_if_off(OFF,miss,x)
