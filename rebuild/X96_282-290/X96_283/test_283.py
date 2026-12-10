#!/usr/bin/env python3
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
src=(here/'test_200.py').read_text().split('# ---------------- X96_199')[0]
src=src.replace("        elif op == 'int-to-long': R[r[0]] = R[r[1]]\n", "        elif op in ('int-to-long','long-to-int'): R[r[0]] = R[r[1]]\n        elif op == 'div-long/2addr': R[r[0]] = int(R[r[0]] / R[r[1]])\n        elif op == 'or-int/2addr': R[r[0]] = R[r[0]] | R[r[1]]\n        elif op == 'mul-int/lit8': R[r[0]] = R[r[1]] * int(a.split(', ')[2])\n")
g={'__file__':str(here/'test_200.py'),'__name__':'t283','Prw':type('Prw',(),{})}
sys.argv=[sys.argv[0],sys.argv[1] if len(sys.argv)>1 else str(here/'classes5_283.dex')]
exec(compile(src,'test_200_core','exec'),g)
run,World=g['run'],g['World']; old=g['call']; n=0
class Buf:
 def __init__(self,cap=16384*6144,direct=True,ro=False):self.cap,self.direct,self.ro=cap,direct,ro

def call(w,sig,v):
 if 'Lacquire;->on()' in sig:return int(w.on50)
 if 'LX96Cfa187;->t(' in sig:w.native.append(tuple(v));return 54
 if 'LX96Cfa187;->z(' in sig:w.native.append(tuple(v));return 3
 if 'ByteBuffer;->isDirect' in sig:return int(v[0].direct)
 if 'ByteBuffer;->isReadOnly' in sig:return int(v[0].ro)
 if 'Buffer;->capacity' in sig:return v[0].cap
 if 'BufferUtils;->a(' in sig:return 12345
 return old(w,sig,v)
g['call']=call

def ck(x,desc):
 global n;assert x,desc;n+=1;print('PASS',desc)
def world(cam='4',mode=3,on=True,markers=(),props=None):
 p={'X96ID':cam};p.update(props or {});w=World(p,markers=set(markers));w.mode=mode;w.on50=on;w.native=[];return w
def both(et,iso,cam='4',mode=0,markers=(),props=None,qs=3):
 w=world(cam,qs,markers=markers,props=props);i=run(w,'balISO254',[et,None,iso,mode]);e=run(w,'balET254',[et,None,iso,mode]);return e,i
ck(both(4_900_000,72)==(7_056_000,50),'UW reported shot -> 7.056 ms ISO 50')
ck(both(10_000_000,250)==(33_333_333,75),'UW 33.3 ms cap preserves product')
ck(both(8_000_000,144,cam='3')==(23_040_000,50),'main unchanged')
ck(both(8_000_000,144,cam='5')==(8_000_000,144),'tele unchanged')
ck(both(8_000_000,144,mode=1)==(8_000_000,144),'HDR+e unchanged')
ck(both(8_000_000,144,props={'X96MANUALNS':8_000_000})==(8_000_000,144),'manual unchanged')
ck(both(8_000_000,144,markers={'x96_zslslow254_off.txt'})==(8_000_000,144),'exposure off marker')
ck(both(40_000_000,72)==(40_000_000,72),'never shortens existing long shutter')
for q in range(4):ck(both(4_900_000,72,qs=q)==(7_056_000,50),f'UW mode {q}')
for iso,f in [(50,1100),(799,1100),(800,1050),(1599,1050),(1600,1000),(6400,1000)]:
 w=world();run(w,'sh219',[iso]);ck(w.native==[(1,f)],f'GR1 ISO {iso} factor {f}')
for cam,ww,hh in [('3',8160,6128),('4',8192,6144),('5',8160,6144)]:
 for mode in (0,3):
  w=world(cam,mode);run(w,'stripe283',[Buf(),16384]);ck(w.native and w.native[0]==(12345,None,ww,hh,16384),f'RAW {cam} mode {mode} geometry')
for q in [1,2]:
 w=world(mode=q);run(w,'stripe283',[Buf(),16384]);ck(not w.native,f'stripe skip mode {q}')
for w,buf,rs,name in [(world(on=False),Buf(),16384,'12MP'),(world(markers={'x96_stripe283_off.txt'}),Buf(),16384,'off marker'),(world('1'),Buf(),16384,'front'),(world(),Buf(cap=100),16384,'capacity'),(world(),Buf(direct=False),16384,'indirect'),(world(),Buf(ro=True),16384,'readonly'),(world(),Buf(),8192,'short stride'),(world(),Buf(),32768,'excess stride')]:
 run(w,'stripe283',[buf,rs]);ck(not w.native,'stripe skip '+name)
# verify the two raw processing call sites (one before ER remosaic, other GR; helper gate excludes GR3).
mg=g['METHODS']['mg160'][3]; calls=[pc for pc,(op,s) in mg.items() if op.startswith('invoke') and 'stripe283(' in s];ck(len(calls)==2,'two emitted mg160 correction hooks')
print('test_283:',n,'checks PASS')
