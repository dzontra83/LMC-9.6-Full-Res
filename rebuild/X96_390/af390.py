"""X96 390. Offsets refer to hash-checked 388 classes5.dex."""
import struct
from af383 import A, AC, CLOCK, LONG, TYPE, method, ops, d, p
SYS="Ljava/lang/System;"
PAIR='x96_gfirst358_on.txt'
OFF='x96_gfirst390_off.txt'
PROBE='x96_rawprobe390_on.txt'
FIRST='X96_390 FIRST_PICK_MS='
LAST='X96_390 LAST_PICK_MS='
ORDER='X96_390 ID3 GCam-first enabled for standard HDR+'
NORMAL='X96_390 ID3 GCam-first disabled by marker'

def hook(name,pc):
    a=A()
    p.IN.setdefault(method(AC,name),{})[pc]=a
    return a

def timer(a,label):
    # next150 uses v0 (properties), v1 (image), v2 (generation) and v5 (count).
    # v6..9 dead here. Use the parent's monotonic shot origin, no per-frame I/O.
    a.prop(0,'X96GEN150',4,3)
    a.if2(0x33,4,2,'done')
    a.prop(0,'X96BT223',4,3)
    a.iof(3,4,TYPE(LONG))
    a.ifz(3,'done')
    a.cast(4,TYPE(LONG))
    a.call(LONG,'longValue',8,4,kind=1)
    a.stat(CLOCK,'elapsedRealtimeNanos',6,kind=1)
    a.bin(0x9c,6,6,8)
    a.e(0x0817,0x4240,0xf) # const-wide/32 v8, 1000000
    a.bin(0x9e,6,6,8)
    a.msg(3,4,label,('J',6))
    a.label('done')

def assemble():
    old,=[s for s in d.strings if s.startswith('X96_305 exact') and '; X96_388 ID3' in s]
    new=old+'; X96_390 ID3 standard HDR+ GCam-first trial, RAW probe opt-in, pick timings'
    p.strings=sorted(set(d.strings+[PAIR,OFF,PROBE,FIRST,LAST,ORDER,NORMAL,new]))
    p.SI={s:i for i,s in enumerate(p.strings)}
    p.remap=[p.SI[new if s==old else s] for s in d.strings]
    p.FIELDS=[(c,t,d.strings[n]) for c,t,n in
              (struct.unpack_from('<HHI',d.b,d.u4(84)+8*i) for i in range(d.u4(80)))]
    p.FREMAP=list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS={}
    p.IN,p.REPL,p.REGS,p.OUTS={},{},{},{}
    # set_progress$Order.take in classes6 still owns the HDR+e exclusion,
    # list/session checks, handler and fallback. Do not modify the burst itself.
    # Resolve this one flag before the per-process cache, since cameras can change.
    a=hook('flag154',0)
    a.eqstr(4,PAIR,'original',1)
    a.stat(SYS,'getProperties',0)
    a.prop(0,'X96CAM',2,1)
    a.eqstr(2,'3','original',1)
    a.skip_if_off(OFF,'rollback',1)  # distinct filename -> unmodified flag path
    a.log(ORDER,1)
    a.c(1,1)
    a.e(0x010f)
    a.label('rollback')
    a.log(NORMAL,1)
    a.c(1,0)
    a.e(0x010f)
    a.label('original')
    a=hook('probe213',0)
    a.skip_if_off(PROBE,'original',0)
    a.e(0x000e)
    a.label('original')
    a=hook('next150',183)
    a.c(3,1)
    a.if2(0x33,5,3,'done')
    timer(a,FIRST)
    timer(hook('next150',224),LAST)
    return bytes(p.build()),set(p.IN),(old,new)
