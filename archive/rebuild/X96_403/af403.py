"""396 plus optional active landscape preview hold using 400 sample diagnostics."""
from af383 import A as Base, V,AC,TYPE,method,d,p,field,OBJ,STR,INT,FLOAT,LONG
import struct
BB='Ljava/nio/ByteBuffer;'
OFF='x96_smart400_off.txt'
F={'sm400'+k:t for k,t in [('Last','J'),('Rot','I'),('Run','I'),('Ref','I'),('Mean','I')]+[(k,OBJ) for k in 'X Y Z Stamp D Af Trigger Mode'.split()]}
labels=['X96_400 rawNs=',' fine=',' coarse=',' mean=',' sharp=',' run=',' decision=',' reason=']
states=['OBSERVE','WOULD_HOLD','WOULD_RELEASE']
why=['metadata','portrait','motion','near','AF','texture','scene','detail','stable','gap']
class A(Base):
 def inv(self,op,m,*regs):super().inv(op,m+(m>=514),*regs)
 def read(self,out,index):
  super().inv(0x6e,514,8,index);self.mr(out);self.c(0,65535);self.bin(0x95,out,out,0)
 def load(self,r,k):self.var(r,'sm400'+k,14)
 def save(self,r,k):self.store(r,'sm400'+k,14)
 def ints(self,r,v):self.c(0,v);self.bin(0x92,r,r,0)
def hook(mi,pc):
 a=A();p.IN.setdefault(mi,{})[pc]=a;return a
from af383 import RQ
P='Lmod/Fix/Pref;'
E='LX96E;'
D='Landroid/app/AlertDialog$Builder;'
K='x96_smart402_mode'
ESC='x96_smart402_off.txt'
button='Smart AF'
title='Main 50 MP preview - tap to restart'
items=['Off - native autofocus','On - landscape hold (2 s max)']
logs=['X96_403 Smart AF enabled','X96_403 request hold','X96_403 restore continuous']
F.update(sm400Enabled='I',sm400Bad='I',sm400Since='J')
def active():
 assert d.methods[46]==(E,'onClick','(Landroid/content/DialogInterface;I)V')
 a=hook(46,252);a.cs(6,button);a.call(D,'setNeutralButton',None,2,6,9)
 a=hook(46,4)
 a.c(1,2);a.if2(0x33,0,1,'neutral')
 a.ifz(11,19,0x3a);a.c(1,1);a.if2(0x36,11,1,19)
 a.cs(1,K);a.stat(STR,'valueOf',2,11,sig='(I)'+STR)
 a.stat(P,'setKeyStringSync',None,1,2);a.go(8)
 a.label('neutral');a.c(1,-3);a.if2(0x33,11,1,'done')
 a.cast(10,TYPE('Landroid/app/Dialog;'));a.call('Landroid/app/Dialog;','getContext',1,10)
 a.e(0x0222,TYPE(D));a.c(3,2132083138)
 a.call(D,'<init>',None,2,1,3,op=0x70,sig='(Landroid/content/Context;I)V')
 a.cs(3,title);a.call(D,'setTitle',None,2,3)
 a.c(3,2);a.e(0x3423,TYPE('[Ljava/lang/CharSequence;'))
 for i,v in enumerate(items):
  a.c(6,i);a.cs(7,v);a.e(0x074d,0x0604)
 a.cs(3,K);a.stat(P,'MenuValue',3,3,kind=0)
 a.c(5,1);a.if2(0x32,3,5,'valid');a.c(3,0)
 a.label('valid');a.c(5,2);a.e(0x9559,field(E,'m'))
 a.call(D,'setSingleChoiceItems',None,2,4,3,9)
 a.call(D,'show',None,2);a.go(255);a.label('done')
 # All changes below use the ID3 opt-in latched at open.
 a=p.IN[146][1231];a.c(5,0)
 for k in ['sm400Enabled','sm400Bad']:a.store(5,k,4)
 a.eqstr(14,'3','done',1);a.stat(AC,'on',1,kind=0);a.ifz(1,'done')
 for k in [ESC,OFF,'x96_far395_on.txt','x96_stockaf385_off.txt','x96_afhold383_off.txt']:
  a.skip_if_off(k,'done',1)
 a.cs(1,K);a.stat(P,'MenuValue',1,1,kind=0);a.c(5,1);a.if2(0x33,1,5,'done')
 a.store(5,'sm400Enabled',4);a.cs(1,logs[0]);a.stat(AC,'lg',None,1);a.label('done')
 a=hook(143,84);a.var(0,'sm400Enabled');a.ifz(0,104,0x39)
 # Frame watchdog: use timestamp of most recent raw decision, not wall time.
 a=hook(143,250);a.var(0,'sm400Enabled');a.ifz(0,'legacy')
 a.var(0,'sm400Run');a.c(1,4);a.if2(0x34,0,1,880)
 a.var(0,'sm400Rot');a.c(1,1);a.bin(0x95,0,0,1);a.ifz(0,880)
 a.var(0,'af383Sensor');a.var(2,'sm400Last');a.bin(0x9c,0,0,2)
 for val,op in [(550000000,0x3c),(-200000000,0x3a)]:
  a.e(0x0217,val,val>>16);a.bin(0x31,2,0,2);a.ifz(2,880,op)
 a.label('legacy')
 # Require a current passive-focused, far sample. Reuse trigger, manual,
 # region, session, motion-profile, and original builder checks.
 a=hook(143,380);a.var(0,'sm400Enabled');a.ifz(0,'legacy')
 a.c(0,2);a.if2(0x33,14,0,912)
 a.getkey(RQ,6,'CONTROL_AF_MODE',1);a.unbox(1,INT,912)
 a.c(0,4);a.if2(0x33,1,0,912)
 a.c(0,0);a.bin(0x2d,0,15,0);a.ifz(0,912,0x3a)
 a.cf(0,.1);a.bin(0x2e,0,15,0);a.ifz(0,912,0x3c)
 a.store(15,'af383Anchor');a.store(10,'af383Light');a.go(633);a.label('legacy')
 a=hook(143,724);a.var(0,'sm400Enabled');a.ifz(0,'legacy')
 a.var(1,'af383Anchor');a.stat(FLOAT,'valueOf',4,1)
 a.cs(0,logs[1]);a.stat(AC,'lg',None,0)
 a.wide(0,2000);a.go(753);a.label('legacy')
 a=hook(143,893);a.var(0,'sm400Enabled');a.ifz(0,'legacy')
 a.c(0,0);a.store(0,'sm400Run');a.store(0,'sm400Bad')
 a.wide(0,450);a.bin(0x9b,0,8,0);a.store(0,'af383Pause')
 a.cs(0,logs[2]);a.stat(AC,'lg',None,0);a.label('legacy')
 # Leave the existing tap/cancel path and its 300 ms pause intact.
 a=hook(134,1417);a.store(0,'sm400Run',13);a.store(0,'sm400Bad',13)
 # Suppress new holds for 3 seconds after each shutter entry. Let the VF
 # callback restore the preview; don't submit requests on the UI thread.
 a=hook(146,175);a.stat(V,'g',4);a.var(0,'sm400Enabled',4);a.ifz(0,'end')
 a.now(0);a.wide(2,3000);a.bin(0x9b,0,0,2);a.store(0,'af383Pause',4);a.label('end')
def assemble():
 old,=[s for s in d.strings if s.startswith('X96_305 exact') and s.endswith('X96_396 ID3 one-shot setup keys')]
 new=old+'; X96_400 Smart AF diagnostic only; X96_403 optional Smart AF hold'
 p.strings=sorted(set(d.strings+[new,OFF,'getInt',*F,*labels,*states,*why,K,ESC,button,title,*logs,*items]))
 p.SI={s:i for i,s in enumerate(p.strings)}
 p.remap=[p.SI[new if s==old else s] for s in d.strings]
 fs=[(c,t,d.strings[n]) for c,t,n in (struct.unpack_from('<HHI',d.b,d.u4(84)+8*i) for i in range(d.u4(80)))]
 p.FIELDS=sorted(fs+[(TYPE(V),TYPE(t),k) for k,t in F.items()],key=lambda x:(x[0],x[2],x[1]))
 p.FREMAP=[p.FIELDS.index(x) for x in fs]
 p.NEW_BY_CLASS={TYPE(V):[(field(V,k),0x41) for k in F]}
 p.IN,p.REPL,p.REGS,p.OUTS={},{},{},{}
 for pc,k in [(28,'Mode'),(42,'Trigger'),(70,'Stamp'),(84,'Af'),(126,'D')]:
  a=hook(142,pc);a.stat(V,'g',1);a.store(2,'sm400'+k,1)
 for pc,k,r in [(71,'Rot',3),(210,'X',7),(236,'Y',7),(262,'Z',7)]:
  a=hook(137,pc);a.stat(V,'g',1);a.store(r,'sm400'+k,1)
 a=hook(146,1231);a.stat(V,'g',4);a.c(5,0)
 for k in ['Run','Stamp','Rot','X','Y','Z','D']:a.store(5,'sm400'+k,4)
 a.wide(5,0);a.store(5,'sm400Last',4)
 a=hook(201,0)
 a.stat(AC,'on',0,kind=0);a.ifz(0,'out');a.skip_if_off(OFF,'out')
 a.stat('Ljava/lang/System;','getProperties',1);a.prop(1,'X96CAM',2,0);a.eqstr(2,'3','out')
 a.iof(0,15,TYPE('Lprw;'));a.ifz(0,'out');a.mov(9,15);a.cast(9,TYPE('Lprw;'))
 for n,value in [('a',32),('c',4080),('b',3064)]:
  a.call('Lprw;',n,1,9,op=0x72,kind=0);a.c(0,value);a.if2(0x33,1,0,'out')
 a.stat(V,'g',14);a.call('Lprw;','d',12,9,op=0x72,kind=1)
 a.load(2,'Last');a.bin(0x9c,2,12,2)
 a.load(0,'Enabled');a.ifz(0,'orig');a.e(0x0417,32000000,32000000>>16);a.go('dt');a.label('orig');a.e(0x0417,90000000,90000000>>16);a.label('dt');a.bin(0x31,0,2,4);a.ifz(0,'out',0x3a)
 a.e(0x0417,550000000,550000000>>16);a.bin(0x31,0,2,4);a.ifz(0,'fresh',0x3d)
 a.c(0,0);a.save(0,'Run');a.label('fresh');a.save(12,'Last')
 a.call('Lprw;','g',3,9,op=0x72);a.c(0,0);a.call('Ljava/util/List;','get',3,3,0,op=0x72)
 a.cast(3,TYPE('Lprv;'));a.call('Lprv;','getRowStride',9,3,op=0x72,kind=0)
 a.c(0,8160);a.if2(0x34,9,0,'out');a.c(0,32768);a.if2(0x36,9,0,'out')
 a.call('Lprv;','getBuffer',8,3,op=0x72);a.call(BB,'duplicate',8,8)
 a.stat('Ljava/nio/ByteOrder;','nativeOrder',1);a.call(BB,'order',8,8,1)
 a.call(BB,'remaining',1,8,kind=0);a.c(0,2100);a.bin(0x92,0,0,9);a.if2(0x34,1,0,'out')
 # 24 x 16 center grid, same Bayer phase at 4 and 16 pixels in both axes
 for r in [5,6,7]:a.c(r,0)
 a.c(11,1052);a.label('row');a.c(10,2546);a.label('col')
 a.bin(0x92,4,11,9);a.bin(0x90,4,4,10);a.read(3,4);a.bin(0x90,5,5,3)
 for span in [4,16]:
  for vert in [0,1]:
   a.c(1,span if vert else span*2)
   if vert:a.bin(0x92,1,1,9)
   a.bin(0x90,1,1,4);a.read(2,1);a.bin(0x91,2,2,3)
   pos='pos%d%d'%(span,vert);a.ifz(2,pos,0x3b);a.e(0x227b);a.label(pos)
   r=7 if span==4 else 6;a.bin(0x90,r,r,2)
 a.bin(0xd8,10,10,124);a.c(0,5522);a.if2(0x34,10,0,'col')
 a.bin(0xd8,11,11,62);a.c(0,2044);a.if2(0x34,11,0,'row')
 a.c(0,384);a.bin(0x93,5,5,0);a.c(0,768);a.bin(0x93,7,7,0);a.bin(0x93,6,6,0)
 a.c(0,1000);a.bin(0x92,4,7,0);a.bin(0xd8,1,6,1);a.bin(0x93,4,4,1)
 a.load(8,'Run');a.cs(9,states[0]);a.cs(10,'metadata')
 a.load(1,'Stamp');a.unbox(1,LONG,'reject');a.bin(0x9c,1,12,1)
 for val,op in [(200000000,0x3c),(-200000000,0x3a)]:
  a.e(0x0a17,val,val>>16);a.bin(0x31,0,1,10);a.cs(10,'metadata');a.ifz(0,'reject',op)
 a.cs(10,'portrait');a.load(1,'Rot');a.c(0,1);a.bin(0x95,1,1,0);a.ifz(1,'reject')
 a.cs(10,'metadata');a.c(3,0)
 for k in 'XYZ':
  a.load(1,k);a.unbox(1,FLOAT,'reject');a.bin(0xa8,1,1,1);a.bin(0xa6,3,3,1)
 a.cs(10,'motion');a.cf(0,0.0625);a.bin(0x2e,1,3,0);a.ifz(1,'reject',0x3c)
 a.cs(10,'AF')
 for k,expected in [('Trigger',0),('Mode',4),('Af',2)]:
  a.load(1,k);a.unbox(1,INT,'reject');a.c(0,expected)
  if k=='Mode':
   a.ifz(1,'normalMode',0x39);a.load(0,'Enabled');a.ifz(0,'reject');a.var(0,'af383Held',14);a.ifz(0,'reject');a.go('focus');a.label('normalMode');a.c(0,4)
  if k=='Af':
   a.if2(0x32,1,0,'focus');a.c(0,1);a.if2(0x33,1,0,'reject');a.c(0,4);a.if2(0x34,8,0,'reject')
  else:a.if2(0x33,1,0,'reject')
 a.label('focus');a.load(1,'D');a.unbox(1,FLOAT,'reject');a.cs(10,'near')
 a.cf(0,.10);a.bin(0x2e,1,1,0);a.ifz(1,'reject',0x3c)
 a.cs(10,'texture');a.c(0,3);a.if2(0x34,6,0,'reject')
 a.ifz(8,'seed');a.cs(10,'scene');a.load(1,'Mean')
 a.c(0,2);a.bin(0x92,2,5,0);a.if2(0x34,2,1,'reject');a.bin(0x92,2,1,0);a.if2(0x36,5,2,'reject')
 a.cs(10,'detail');a.load(1,'Ref');a.bin(0xda,1,1,7);a.bin(0xda,2,4,10);a.if2(0x35,2,1,'ok')
 a.load(0,'Enabled');a.ifz(0,'reject');a.load(0,'Bad');a.ifz(0,'reject',0x39)
 a.c(0,1);a.save(0,'Bad');a.go('report')
 a.label('ok');a.c(0,0);a.save(0,'Bad');a.go('inc');a.label('seed');a.c(0,0);a.save(0,'Bad');a.save(12,'Since');a.save(4,'Ref');a.save(5,'Mean')
 a.label('inc');a.cs(10,'stable');a.c(0,3);a.if2(0x33,8,0,'count');a.load(1,'Since');a.bin(0x9c,1,12,1);a.e(0x0a17,290000000,290000000>>16);a.bin(0x31,0,1,10);a.cs(10,'stable');a.ifz(0,'report',0x3a);a.label('count');a.bin(0xd8,8,8,1);a.c(0,4);a.if2(0x34,8,0,'report')
 a.cs(9,states[1]);a.go('report');a.label('reject');a.c(0,4);a.if2(0x34,8,0,'zero');a.cs(9,states[2])
 a.label('zero');a.c(8,0);a.label('report');a.save(8,'Run')
 parts=[]
 for label,r,t in zip(labels,[12,7,6,5,4,8,9,10],['J','I','I','I','I','I',STR,STR]):parts += [label,(t,r)]
 a.msg(0,1,*parts);a.label('out')
 active()
 return bytes(p.build()),set(p.IN),(old,new)
