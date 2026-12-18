from dex import Dex,uleb
from zipfile import ZipFile
import re,hashlib,zlib
with ZipFile('XENIUS_X96_420_UNSIGNED.apk') as z:
 for n,ids in [(2,[13805,13811]),(5,[148,160,189])]:
  p='420_classes%d.dex'%n;d=Dex(p);b=d.b
  assert b==z.read(p[4:]) and len(b)==d.u32(32)
  assert d.u32(8)==zlib.adler32(b[12:]) and b[12:32]==hashlib.sha1(b[32:]).digest()
  for i in ids:
   dis=d.dis(i)
   pcs=set(map(int,re.findall(r'^\s*(\d+):',dis,re.M)))
   for dst in re.findall(r'^ *[0-9]+: (?:if-|goto|packed-switch|sparse-switch|fill-array-data).*? -> ([0-9]+)',dis,re.M):assert int(dst) in pcs,(i,dst)
   h,w=d.insns(i)
   if h[3]:
    q=d.code[i]+16+((len(w)+1)//2)*4
    assert d.u32(q) in pcs and d.u32(q)+d.u16(q+4)<=len(w)
    assert b[q+8:q+10]==bytes([1,0])
    handler,_=uleb(b,q+10);assert handler in pcs and w[handler]&255==13
   print('checked',i)
# Replay fire150 selection using decoded register moves and branches
def replay(ss,iso):
 r={2:33333333,3:381,7:381,9:{'X96MANUALNS':ss,'x96_manualiso238_off.txt':iso,'X96MISO':None}}
 w=d.insns(189)[1];pc=1242
 for _ in range(50):
  if pc in (1282,1312):return pc,r[2],r[3]
  a=w[pc]>>8;op=w[pc]&255
  if op==0x1a:r[a]=d.strings[w[pc+1]];pc+=2
  elif op==0x72:
   assert w[pc+1:pc+3]==(546,9)
   v=r[9][r[0]];pc+=3
  elif op==12:r[a]=v;pc+=1
  elif op==7:r[a%16]=r[a//16];pc+=1
  elif op in (0x38,0x39):pc+=w[pc+1] if (r[a] is None)==(op==0x38) else 2
  elif op==0x29:pc+=w[pc+1]
  elif op==0:pc+=1
  else:raise ValueError(pc)
w=d.insns(148)[1]
assert w[817:822]==(0x418,0,0,0,0) and w[824]&255==0x3c
for ss in (9999999,100000000,200000018):
 assert replay(ss,400)==(1282,ss,400)
 assert replay(ss,None)==(1282,ss,381)
assert replay(None,400)==(1282,33333333,400)
assert replay(None,None)[0]==1312
print('selection replay passed')
