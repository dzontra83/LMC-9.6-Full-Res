"""One opt-in ID3 preview tag. No new camera requests or capture alterations."""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A as Old, TYPE, method, field, BU, INT, STR, OBJ
V='LX96V;'; AC='Lacquire;'; MAP='Ljava/util/Map;'; BR='Ljava/io/BufferedReader;'; FR='Ljava/io/FileReader;'
MARK='x96_temp404_on.txt'
TAG='vivo.parameter.temperature'
TYPEPATH='/sys/class/thermal/thermal_zone95/type'
TEMPPATH='/sys/class/thermal/thermal_zone95/temp'
STAMP='X96Temp404Stamp'; VALUE='X96Temp404Value'
LOG='X96_404 tz_shell Celsius='
FAIL='X96_404 temperature unavailable or tag rejected; original preview continues'
BAD='X96_404 invalid thermal source/value; no tag sent'
SENT='X96_404 temperature builder.set succeeded'
class A(Old):
 def inv(self,op,m,*rs):super().inv(op,m+(m>=144),*rs)
def helper():
 a=A()
 a.c(0,0) # reader for best-effort cleanup
 a.label('try')
 a.cs(1,MARK);a.stat(AC,'flag154',1,1,kind=0);a.ifz(1,'done')
 a.stat('Ljava/lang/System;','getProperties',2)
 a.prop(2,'X96CAM',1,3);a.eqstr(1,'3','done',3)
 # cache a successful sample for 20s; also throttle failed sampling.
 a.c(10,0);a.now(4);a.prop(2,STAMP,1,3);a.ifz(1,'refresh')
 a.cast(1,TYPE('Ljava/lang/Long;'));a.call('Ljava/lang/Long;','longValue',6,1,kind=1)
 a.bin(0x9c,6,4,6);a.wide(8,20000);a.bin(0x31,1,6,8);a.ifz(1,'refresh',0x3b)
 a.prop(2,VALUE,1,3);a.ifz(1,'done');a.cast(1,TYPE(INT));a.go('submit')
 a.label('refresh');a.c(10,1)
 a.cs(3,VALUE);a.call(MAP,'remove',None,2,3,op=0x72)
 a.stat('Ljava/lang/Long;','valueOf',1,4,5);a.cs(3,STAMP);a.call(MAP,'put',None,2,3,1,op=0x72)
 def read(path):
  a.e(0x0322,TYPE(FR));a.cs(1,path);a.call(FR,'<init>',None,3,1,op=0x70)
  a.e(0x0122,TYPE(BR));a.call(BR,'<init>',None,1,3,op=0x70);a.mov(0,1)
  a.call(BR,'readLine',1,0);a.call(BR,'close',None,0);a.c(0,0)
 read(TYPEPATH)
 a.eqstr(1,'tz_shell','bad',3)
 read(TEMPPATH)
 a.ifz(1,'bad');a.stat(INT,'parseInt',1,1,kind=0)
 a.c(3,1000);a.bin(0x93,1,1,3)
 a.c(3,1);a.if2(0x34,1,3,'bad') # reject zero and negative diagnostic readings
 a.c(3,100);a.if2(0x36,1,3,'bad')
 a.msg(6,3,LOG,('I',1))
 a.stat(INT,'valueOf',1,1)
 a.label('submit')
 a.e(0x0322,TYPE('Landroid/hardware/camera2/CaptureRequest$Key;'));a.cs(4,TAG);a.e(0x051c,TYPE(INT))
 a.call('Landroid/hardware/camera2/CaptureRequest$Key;','<init>',None,3,4,5,op=0x70)
 a.cast(14,TYPE(BU));a.call(BU,'set',None,14,3,1)
 a.ifz(10,'done');a.cs(3,VALUE);a.call(MAP,'put',None,2,3,1,op=0x72);a.log(SENT,3)
 a.go('done')
 a.label('bad');a.log(BAD,3)
 a.label('done');a.e(0x000e)
 a.label('catch');a.e(0x010d);a.ifz(0,'report')
 a.label('cleanup');a.call(BR,'close',None,0)
 a.label('report');a.log(FAIL,3);a.e(0x000e)
 a.label('catchclose');a.e(0x010d);a.go('report')
 # catch-all ranges, independent from original code.
 w=a.done(0,{})
 out=bytearray(s.pack('<HHHHII',16,2,4,2,0,len(w))+s.pack('<%dH'%len(w),*w))
 if len(w)&1:out+=b'\0\0'
 h1=p.sleb(0)+p.uleb(a.labels['catch']);h2=p.sleb(0)+p.uleb(a.labels['catchclose'])
 out+=s.pack('<IHH',a.labels['try'],a.labels['catch']-a.labels['try'],1)
 out+=s.pack('<IHH',a.labels['cleanup'],a.labels['report']-a.labels['cleanup'],1+len(h1))
 out+=p.uleb(2)+h1+h2
 return out
def assemble():
 old,=[x for x in d.strings if x.startswith('X96_305 exact') and x.endswith('X96_403 optional Smart AF hold')]
 new=old+'; X96_404 opt-in thermal metadata diagnostic'
 p.strings=sorted(set(d.strings+[new,MARK,TAG,TYPEPATH,TEMPPATH,STAMP,VALUE,LOG,FAIL,BAD,SENT,'tz_shell','ztemp404']))
 p.SI={x:i for i,x in enumerate(p.strings)};p.remap=[p.SI[new if x==old else x] for x in d.strings]
 p.FIELDS=[(c,t,d.strings[n]) for c,t,n in (s.unpack_from('<HHI',d.b,d.u4(84)+8*i) for i in range(d.u4(80)))]
 p.FREMAP=list(range(len(p.FIELDS)));p.NEW_BY_CLASS={}
 p.IN,p.REPL,p.REGS,p.OUTS={},{},{},{}
 # ov is called by both initial preview and existing preview reissue; no capture path.
 a=A();p.A.inv(a,0x71,144,14,15)
 p.IN={133:{0:a}}
 p.HELPER=helper()
 return bytes(p.build()),{133},(old,new)
