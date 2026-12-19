"""442 -> 443: one bounded full-res snapshot per armed generation.
All code-unit offsets refer to the hash-checked 442 classes5.
Queue corruption/timeout/overflow -> legacy behavior until process restart.
No writes to X96SVISO212/X96SVET251 from the RGB consumer.
"""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A,method,ops
AC='Lacquire;'; Q='Ljava/util/concurrent/ConcurrentLinkedQueue;'
MAP='Ljava/util/Map;'; PROP='Ljava/util/Properties;'; OBJ='Ljava/lang/Object;'
LONG='Ljava/lang/Long;'; INT='Ljava/lang/Integer;'; STR='Ljava/lang/String;'
ARR='[Ljava/lang/Object;'; CLOCK='Landroid/os/SystemClock;'
OFF='x96_nightsnap443_off.txt'
QUEUE='X96SQ443'; LAST='X96SQ443Last'; BAD='X96SQ443Bad'
PUSH='X96_443 NIGHT_SNAP push iso='; POP='X96_443 NIGHT_SNAP pop iso='
DUP='X96_443 NIGHT_SNAP duplicate generation, not queued'
FAIL='X96_443 NIGHT_SNAP invalid/overflow/expired; legacy until restart'
MISS='X96_443 NIGHT_SNAP missing; legacy'
SKIP='X96_443 NIGHT_SNAP non-fullres RGB; queue invalidated if pending'
ET=' et='; LENS=' lens='; GEN=' gen='; SIZE=' size='; AGE=' age_ms='; LEFT=' left='
STRINGS=[OFF,QUEUE,LAST,BAD,PUSH,POP,DUP,FAIL,MISS,SKIP,ET,LENS,GEN,SIZE,AGE,LEFT]
def get(a, props,key,out,tmp):
 a.prop(props,key,out,tmp)
def put(a,props,key,value,tmp):
 a.cs(tmp,key);a.call(MAP,'put',None,props,tmp,value,op=0x72)
def check(a,r,typ,tmp,label):
 a.iof(tmp,r,d.types.index(typ));a.ifz(tmp,label);a.cast(r,d.types.index(typ))
def index(a,out,arr,idx,tmp):
 a.c(tmp,idx);a.bin(0x46,out,arr,tmp)
def item(a,value,arr,i,tmp):
 a.c(tmp,i);a.bin(0x4d,value,arr,tmp)
def movobj(a,dst,src):
 if dst<256:a.e(0x08|dst<<8,src)
 else:raise AssertionError
def fail(a,props,tmp,obj):
 a.cs(obj,'1');put(a,props,BAD,obj,tmp);a.log(FAIL,tmp)
def fire_entry():
 a=A()
 # Original v14/v15 parameters move down from expanded file.
 movobj(a,14,20);movobj(a,15,21)
 for r in range(16,20):a.e(0x13|r<<8,0)
 return a
def freeze_local():
 a=A()
 a.skip_if_off(OFF,'end',0)
 # At old 2263, after bracket149 and before memory waits, bind the
 # snapshot to this invocation. Low v0/v1 are dead until overwritten.
 for r,key in enumerate(('X96SVISO212','X96SVET251','X96ID','X96GEN150'),16):
  get(a,9,key,1,0);movobj(a,r,1)
 a.label('end')
 return a
def push():
 # low v2/v3/v5/v9/v10 live at old 3788. Never touch these except read v9.
 a=A()
 a.skip_if_off(OFF,'end',0)
 get(a,9,BAD,0,1);a.ifz(0,'end',0x39)
 movobj(a,8,19);a.ifz(8,'bad')
 get(a,9,LAST,0,1);a.if2(0x32,0,8,'duplicate')
 movobj(a,4,16);check(a,4,INT,1,'bad')
 movobj(a,6,17);check(a,6,LONG,1,'bad')
 movobj(a,7,18);check(a,7,STR,1,'bad')
 # existing queue, atomic init if missing.
 get(a,9,QUEUE,0,1);a.ifz(0,'have',0x39)
 a.e(0x22|0<<8,d.types.index(Q));a.call(Q,'<init>',None,0,op=0x70,sig='()V')
 a.cs(1,QUEUE);a.call(PROP,'putIfAbsent',12,9,1,0)
 a.ifz(12,'have');a.mov(0,12)
 a.label('have');check(a,0,Q,1,'bad')
 # refuse overflow instead of dropping one entry and shifting pairing.
 a.call(Q,'size',12,0,kind=0);a.c(1,4);a.if2(0x35,12,1,'bad')
 # Check existing head age at push. If stale, quarantine whole queue.
 a.call(Q,'peek',11,0);a.ifz(11,'fresh')
 check(a,11,ARR,1,'bad');index(a,12,11,3,1);check(a,12,LONG,1,'bad')
 a.call(LONG,'longValue',12,12,kind=1);a.now(14);a.bin(0x9c,12,14,12)
 a.e(0x17|14<<8,60000,0);a.bin(0x31,1,12,14);a.ifz(1,'bad',0x3c)
 a.label('fresh')
 a.c(1,5);a.e(0x23|11<<8|1<<12,d.types.index(ARR))
 item(a,4,11,0,1);item(a,6,11,1,1);item(a,7,11,2,1)
 a.now(12);a.stat(LONG,'valueOf',12,12,13,sig='(J)Ljava/lang/Long;');item(a,12,11,3,1)
 item(a,8,11,4,1)
 a.call(Q,'offer',1,0,11,kind=0);a.ifz(1,'bad')
 put(a,9,LAST,8,1)
 a.stat('Ljava/lang/System;','identityHashCode',8,8,kind=0)
 a.call(Q,'size',12,0,kind=0)
 a.msg(11,1,PUSH,(OBJ,4),ET,(OBJ,6),LENS,(OBJ,7),GEN,('I',8),SIZE,('I',12))
 a.go('end')
 a.label('duplicate');a.log(DUP,1);a.go('end')
 a.label('bad');fail(a,9,1,0)
 a.label('end')
 return a
def pop():
 a=A()
 # Increase original 22-register method by 9: move incoming args to v14..21.
 a.e(0x05|14<<8,23)
 for dst,src in zip(range(16,22),range(25,31)):a.e(0x02|dst<<8,src)
 a.e(0x13|22<<8,0) # local saved snapshot, null
 a.skip_if_off(OFF,'end',0)
 a.stat('Ljava/lang/System;','getProperties',0)
 get(a,0,BAD,1,2);a.ifz(1,'end',0x39)
 get(a,0,QUEUE,1,2);a.ifz(1,'end')
 check(a,1,Q,2,'bad')
 # RGB output dimensions, only >20 MP. If queue pending for smaller output,
 # cannot identify whether downscaled fullres or a separate shot: quarantine.
 a.bin(0x92,3,16,17);a.c(4,20000000);a.if2(0x34,3,4,'small')
 a.call(Q,'poll',3,1);a.ifz(3,'missing')
 check(a,3,ARR,2,'bad')
 index(a,4,3,0,2);check(a,4,INT,2,'bad')
 index(a,5,3,1,2);check(a,5,LONG,2,'bad')
 index(a,6,3,2,2);check(a,6,STR,2,'bad')
 index(a,7,3,3,2);check(a,7,LONG,2,'bad')
 a.call(LONG,'longValue',8,7,kind=1);a.now(10);a.bin(0x9c,8,10,8)
 a.wide(10,0);a.bin(0x31,2,8,10);a.ifz(2,'bad',0x3a)
 a.e(0x17|10<<8,60000,0);a.bin(0x31,2,8,10);a.ifz(2,'bad',0x3c)
 index(a,7,3,4,2);a.stat('Ljava/lang/System;','identityHashCode',7,7,kind=0)
 a.call(Q,'size',12,1,kind=0)
 a.msg(13,2,POP,(OBJ,4),ET,(OBJ,5),LENS,(OBJ,6),GEN,('I',7),AGE,('J',8),LEFT,('I',12))
 movobj(a,22,3);a.go('end')
 a.label('small');a.call(Q,'peek',3,1);a.ifz(3,'end');a.log(SKIP,2);a.go('bad')
 a.label('missing');a.log(MISS,2);a.go('end')
 a.label('bad');fail(a,0,2,1)
 a.label('end')
 return a
def snapshot_read(dst,tmp,index_,target):
 a=A();movobj(a,dst,22);a.ifz(dst,'old')
 index(a,dst,dst,index_,tmp);a.go(target)
 a.label('old')
 return a
def assemble():
 (old,)={d.strings[x[1]] for mi in d.codes for x in ops(mi).values() if x[0]&255==0x1a and d.strings[x[1]].startswith('X96_305 exact')}
 assert 'X96_442' in old
 new=old+'; X96_443 bounded fullres NIGHT snapshot'
 p.INS=False
 p.strings=sorted(set(d.strings+[new]+STRINGS));p.SI={x:i for i,x in enumerate(p.strings)}
 p.remap=[p.SI[new if x==old else x] for x in d.strings]
 p.FIELDS=[(c,t,d.strings[n]) for c,t,n in (s.unpack_from('<HHI',d.b,d.u4(84)+8*i) for i in range(d.u4(80)))]
 p.FREMAP=list(range(len(p.FIELDS)));p.NEW_BY_CLASS={};p.HELPER=b''
 fire=method(AC,'fire150');rgb=method(AC,'crg212')
 assert d.methods[ops(fire)[3785][1]][1]=='captureBurst'
 assert d.strings[ops(fire)[3788][1]]=='X96FS368'
 assert d.strings[ops(rgb)[139][1]]=='X96ID'
 assert d.strings[ops(rgb)[194][1]]=='X96SVISO212'
 assert d.strings[ops(rgb)[368][1]]=='X96SVET251'
 p.IN={fire:{0:fire_entry(),2263:freeze_local(),3788:push()},rgb:{0:pop(),139:snapshot_read(11,9,2,145),194:snapshot_read(12,9,0,200),368:snapshot_read(2,3,1,374)}}
 p.REPL={};p.REGS={rgb:31,fire:22};p.OUTS={}
 return bytes(p.build()),{fire,rgb},(old,new)
