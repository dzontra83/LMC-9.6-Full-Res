#!/usr/bin/env python3
"""Exact X96_307 -> 308: cap main automatic ZSL EV at -0.3. No other tuning changes."""
import sys,struct as s,hashlib,zipfile,copy,zlib,math
from pathlib import Path
D=Path(__file__).resolve().parent
BASE,OUT=map(Path,sys.argv[1:3]);assert hashlib.file_digest(BASE.open('rb'),'sha256').hexdigest()=='c37bc0f380e88c6314dc1a3466a8a879e975362081876e85386dbf39e87ca1e2'
with zipfile.ZipFile(BASE) as z:(D/'base.dex').write_bytes(z.read('classes5.dex'))
import dexinfo as d
assert hashlib.sha256(d.b).hexdigest()=='f4cfa31d79e54f68081db76ebb0a3849eaf4f4a6577fe7c524880a2473617cff'
b=bytearray(d.b);mi=d.methods.index(('Lacquire;','ev230','(J)F'));co=d.codes[mi];n=d.u4(co+12);assert n==121
w=list(s.unpack_from('<%dH'%n,d.b,co+16));changes={}
def const(pos,fmt,old,new):
 k=s.calcsize(fmt)//2;assert w[pos]&255==({'<d':0x18,'<f':0x14}[fmt]);off=co+16+(pos+1)*2
 assert b[off:off+k*2]==s.pack(fmt,old),(pos,s.unpack_from(fmt,b,off)[0],old)
 b[off:off+k*2]=s.pack(fmt,new);changes[pos]=(old,new)
x0=9.;x1=math.log10(2.5e9);x2=math.log10(9e9);x3=math.log10(1.2e10);x4=math.log10(1.2e11);x5=math.log10(3.5e11)
k=(-.3+.2)/(x1-x0);c=-.2-k*x0
const(27,'<d',-0.7538824784196182,k);const(34,'<d',6.584942305776564,c)
const(52,'<f',-.5,-.3)
const(65,'<d',-1.600784555930219,0.);const(72,'<d',15.434597675094539,-.3)
const(90,'<f',-.7,-.3)
k=.3/(x5-x4);c=-.3-k*x4
const(103,'<d',1.505742908931318,k);const(110,'<d',-17.382398598001053,c)
# Distinct startup identification; keep string length, DEX sort and offsets intact.
old=next(v for v in d.strings if v.startswith('X96_305 exact 306 base; X96_307 NO WARMUP'))
msg='X96_305 exact 307 base; X96_308 main ZSL EV cap -0.3; NO WARMUP'.ljust(len(old));assert len(msg)==len(old)
i=d.strings.index(old);assert d.strings[i-1]<msg<d.strings[i+1];p=d.u4(d.u4(60)+i*4);q,t=d.leb(p);assert q==len(old) and b[t:t+q]==old.encode();b[t:t+q]=msg.encode()
b[12:32]=hashlib.sha1(b[32:]).digest();s.pack_into('<I',b,8,zlib.adler32(b[12:])&0xffffffff);new=bytes(b);(D/'new.dex').write_bytes(new)
# Interpret the exact ev230 bytecode, not a separate hand-coded formula. Method has no branches or invokes changed.
def ev(tet):
 ww=list(s.unpack_from('<%dH'%n,new,co+16));r={6:tet};pc=0
 for _ in range(200):
  x=ww[pc];op=x&255;a=x>>8;lo=a&15;hi=a>>4;step=d.lens[op]
  if op==0x86:r[lo]=float(r[hi])
  elif op==0x71:assert d.methods[ww[pc+1]]==('Ljava/lang/Math;','log10','(D)D');res=math.log10(r[ww[pc+2]&15])
  elif op==0x0b:r[a]=res
  elif op==0x18:r[a]=s.unpack('<d',s.pack('<4H',*ww[pc+1:pc+5]))[0]
  elif op==0x14:r[a]=s.unpack('<f',s.pack('<2H',*ww[pc+1:pc+3]))[0]
  elif op==0x30:
   z=ww[pc+1];v,y=r[z&255],r[z>>8];r[a]=(v>y)-(v<y)
  elif op in (0x3b,0x3c):
   if (r[a]>=0 if op==0x3b else r[a]>0):step=s.unpack('<h',s.pack('<H',ww[pc+1]))[0]
  elif op in (0xad,0xab):
   z=ww[pc+1];v,y=r[z&255],r[z>>8];r[a]=v*y if op==0xad else v+y
  elif op==0x8c:r[lo]=s.unpack('<f',s.pack('<f',r[hi]))[0]
  elif op==0x12:r[lo]=hi if hi<8 else hi-16
  elif op==0x0f:return r[a]
  else:raise AssertionError((pc,hex(op)))
  pc+=step
 raise AssertionError('no return')
for i in range(10001):
 v=ev(10**(6+i*7/10000));assert -.300001<=v<=.000001,v
for t,e in [(1e8,-.2),(1e9,-.2),(2.5e9,-.3),(9e9,-.3),(1.2e10,-.3),(1.2e11,-.3),(3.5e11,0),(1e12,0)]:assert abs(ev(t)-e)<1e-6,(t,ev(t),e);print('EV',t,ev(t))
# No instruction changes beyond constant operands; only one method changed.
assert {i for i,o in d.codes.items() if new[o+16:o+16+d.u4(o+12)*2]!=d.b[o+16:o+16+d.u4(o+12)*2]}=={mi}
ww=list(s.unpack_from('<%dH'%n,new,co+16));assert [(p,x[0]) for p,x in d.ins(w)]==[(p,x[0]) for p,x in d.ins(ww)]
assert len(new)==len(d.b) and new[12:32]==hashlib.sha1(new[32:]).digest() and s.unpack_from('<I',new,8)[0]==zlib.adler32(new[12:])&0xffffffff
print('PASS: 10001 EV values + band edges; only ev230 constants modified; method structure/checksums unchanged')
exec('def header(z,i):'+(D/'build_x96_284.py').read_text().split('def header(z,i):',1)[1].split('with zipfile.ZipFile(BASE) as a:',1)[0])
with zipfile.ZipFile(BASE) as src,zipfile.ZipFile(OUT,'w',allowZip64=False,compresslevel=6) as dst:
 for entry in src.infolist():
  i=copy.copy(entry);i._compresslevel=6
  if i.filename=='classes5.dex':header(dst,i);dst.writestr(i,new)
  else:copyraw(dst,src,i,entry)
with zipfile.ZipFile(BASE) as src,zipfile.ZipFile(OUT) as dst,OUT.open('rb') as f:
 assert dst.testzip() is None and src.namelist()==dst.namelist()
 for i in dst.infolist():
  assert dst.read(i.filename)==(new if i.filename=='classes5.dex' else src.read(i.filename)),i.filename
  if i.compress_type==0:
   f.seek(i.header_offset+26);n,e=s.unpack('<HH',f.read(4));assert (i.header_offset+30+n+e)%(16384 if i.filename.startswith('lib/') else 4)==0,i.filename
 print('PASS: APK CRC, alignment, all',len(dst.infolist()),'entries; only classes5.dex changed')
print('APK SHA256',hashlib.file_digest(OUT.open('rb'),'sha256').hexdigest());print('DEX SHA256',hashlib.sha256(new).hexdigest())
