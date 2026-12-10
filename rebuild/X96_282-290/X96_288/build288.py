#!/usr/bin/env python3
"""X96_288: UW GR1 Sabre gain 1.000 at session refresh and shot. Exact X96_287 base."""
import hashlib, zlib, struct as s, zipfile, copy, sys
from pathlib import Path
BASE,OUT=map(Path,sys.argv[1:3]); D=Path(__file__).resolve().parent
assert hashlib.file_digest(BASE.open('rb'),'sha256').hexdigest()=='469966a00df99c1d9ceba60b81a4fdcef67ea0cd80b1096175b436ad9f388ab2'
class A:
 def __init__(self,start): self.start=start;self.w=[];self.labels={};self.fix=[]
 def emit(self,*x):self.w.extend(x)
 def label(self,k):self.labels[k]=self.start+len(self.w)
 def branch(self,op,target):self.fix.append((len(self.w),target));self.emit(op,0)
 def const(self,r,v):self.emit(0x13|(r<<8),v)
 def string(self,r,i):self.emit(0x1a|(r<<8),i)
 def inv(self,op,mi,regs):
  assert len(regs)<=4
  self.emit(op|(len(regs)<<12),mi,sum(r<<(4*i) for i,r in enumerate(regs)))
 def mr(self,r,obj=False):self.emit((0x0c if obj else 0x0a)|(r<<8))
 def id4(self,obj,tmp): # authoritative session id, null safe
  self.inv(0x71,0x1e3,[]);self.mr(obj,True)
  self.string(tmp,0x294);self.inv(0x72,0x21f,[obj,tmp]);self.mr(obj,True)
  self.string(tmp,0x10c);self.inv(0x6e,0x1c7,[tmp,obj]);self.mr(obj)
 def logint(self,reg,st,tmp=0):
  self.inv(0x71,0x1d7,[reg]);self.mr(reg,True)
  self.string(tmp,st);self.inv(0x6e,0x1d0,[tmp,reg]);self.mr(tmp,True)
  self.inv(0x71,0xcd,[tmp])
 def finish(self,end):
  for i,k in self.fix:
   t=self.labels[k] if isinstance(k,str) else k
   delta=t-(self.start+i);assert delta and -32768<=delta<=32767;self.w[i+1]=delta&65535
  assert len(self.w)<=end-self.start,(len(self.w),end-self.start)
  return self.w+[0]*(end-self.start-len(self.w))
def dex(data):
 b=bytearray(data)
 # sq217: same registers, same try/catch, same hook tail. v1=enable.
 co=0x9154
 assert s.unpack_from('<HHHHII',b,co)==(5,0,2,1,0,212)
 w=list(s.unpack_from('<212H',b,co+16))
 assert w[28:36]==[0x0213,1100,0x2071,0x27,0x21,0x020a,0x0238,0x29]
 a=A(28);a.const(4,1100);a.branch(0x0138,'set')
 a.id4(0,3);a.branch(0x0038,'set');a.const(4,1000)
 a.label('set');a.inv(0x71,0x27,[1,4]);a.mr(2)
 a.branch(0x0138,75);a.branch(0x0238,75)
 a.logint(4,0x3c2) # SABRE_SHARP 1000 or 1100 (per mille)
 w[28:75]=a.finish(75)
 s.pack_into('<212H',b,co+16,*w)
 # sh219: after both existing override switches, route UW ->1000; other cameras retain per-ISO factors.
 co=0x93d8
 assert s.unpack_from('<HHHHII',b,co)==(6,1,2,1,0,126)
 w=list(s.unpack_from('<126H',b,co+16))
 assert w[36:55]==[0x0213,1100,0x0113,800,0x1534,10,0x0213,1050,0x0113,1600,0x1534,4,0x0213,1000,0x1112,0x2071,0x27,0x21,0x030a]
 a=A(36);a.id4(0,1);a.branch(0x0039,'unity')
 a.const(2,1100);a.const(1,800);a.branch(0x1534,'set')
 a.const(2,1050);a.const(1,1600);a.branch(0x1534,'set')
 a.label('unity');a.const(2,1000);a.label('set');a.emit(0x1112)
 a.inv(0x71,0x27,[1,2]);a.mr(3)
 # concise existing log strings. Both skipped-override branches retain their original behavior (no t call).
 a.label('log');a.emit(0x0422,0x79);a.inv(0x70,0x1d8,[4])
 a.string(0,0x3c4);a.inv(0x6e,0x1df,[4,0]);a.inv(0x6e,0x1dc,[4,5])
 a.branch(0x0238,'out')
 a.label('factor');a.string(0,0xf1);a.inv(0x6e,0x1df,[4,0]);a.inv(0x6e,0x1dc,[4,2])
 a.string(0,0x106);a.inv(0x6e,0x1df,[4,0]);a.inv(0x6e,0x1dc,[4,3])
 a.label('out');a.inv(0x6e,0x1e1,[4]);a.mr(0,True);a.inv(0x71,0xcd,[0])
 w[36:123]=a.finish(123)
 for pos in (26,34):w[pos+1]=a.labels['log']-pos
 s.pack_into('<126H',b,co+16,*w)
 b[12:32]=hashlib.sha1(b[32:]).digest();s.pack_into('<I',b,8,zlib.adler32(b[12:])&0xffffffff)
 return bytes(b)
exec((D/'build_x96_284.py').read_text().split('def header(z,i):',1)[1].split('with zipfile.ZipFile(BASE) as a:',1)[0].join(['def header(z,i):','']))
with zipfile.ZipFile(BASE) as a:
 new={'classes5.dex':dex(a.read('classes5.dex'))}
 with zipfile.ZipFile(OUT,'w',allowZip64=False,compresslevel=6) as z:
  for entry in a.infolist():
   i=copy.copy(entry);i._compresslevel=6
   if i.filename in new:header(z,i);z.writestr(i,new[i.filename])
   else:copyraw(z,a,i,entry)
with zipfile.ZipFile(BASE) as a,zipfile.ZipFile(OUT) as z,OUT.open('rb') as f:
 assert z.testzip() is None and a.namelist()==z.namelist()
 for i in z.infolist():
  name=i.filename
  if name in new:assert z.read(name)==new[name]
  else:assert a.read(name)==z.read(name),name
  if i.compress_type==0:
   f.seek(i.header_offset+26);n,e=s.unpack('<HH',f.read(4));assert (i.header_offset+30+n+e)%(16384 if name.startswith('lib/') else 4)==0,name
 print('ZIP CRC & byte comparison PASS:',len(z.namelist()),'entries; only classes5.dex changed')
print('APK SHA256',hashlib.file_digest(OUT.open('rb'),'sha256').hexdigest())
