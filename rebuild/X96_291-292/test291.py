import ctypes as C, subprocess, struct as s, random, hashlib,zlib
from pathlib import Path
import dex291 as q
import dexinfo as d
# Real native sampler, built for host from same source. Verify original positive path + 4 CFA phases.
subprocess.run(['cc','-shared','-fPIC','-O2','bright291.c','-o','bright291_host.so'],check=True)
f=C.CDLL(str(Path('bright291_host.so').resolve())).bright291_count
f.argtypes=[C.c_void_p,C.c_int,C.c_int,C.c_int,C.c_int];f.restype=C.c_int
w,h,rs=64,64,144
buf=(C.c_ushort*(rs//2*h))();random.seed(291)
for i in range(len(buf)):buf[i]=random.randrange(1024)
for bright in (0,1):
 step=8 if bright else 4;xs=[buf[(y+dy)*(rs//2)+x+dx] for y in range(0,h,step) for x in range(0,w,step) for dy in range(2 if bright else 1) for dx in range(2 if bright else 1)]
 assert f(buf,rs,w,h,bright)==sum(v>=(688 if bright else 1000) for v in xs)*100000//len(xs)
for val in (64,687,688,999,1000,1023,1024):
 for i in range(len(buf)):buf[i]=val
 assert f(buf,rs,w,h,1)==(-1 if val>1023 else 100000 if val>=688 else 0)
 assert f(buf,rs,w,h,0)==(100000 if val>=1000 else 0)
for i in range(len(buf)):buf[i]=64
for y in range(0,h,8):
 for x in range(0,w,8):buf[(y+1)*(rs//2)+x+1]=800
assert f(buf,rs,w,h,1)==25000 and f(buf,rs,w,h,0)==0
print('Native sampler: original positive-stride count, all four phases, threshold boundary, clip, invalid RAW and padded rows PASS')
# Interpret emitted instructions, not just a reimplementation of the algorithm.
# For wide values this models two register words and an implicit wide pair at first register.
def int32(n):return (n+2**31)%2**32-2**31
def signed(v,n):return v-(1<<n) if v&(1<<(n-1)) else v
def fp(v):return s.unpack('<f',s.pack('<I',v&0xffffffff))[0] if isinstance(v,int) else v
class VM:
 def __init__(self,props=None,now=0,on=True,enabled=True,hp=False,share=0):
  self.p={} if props is None else props;self.now=now;self.on=on;self.enabled=enabled;self.hp=hp;self.share=share;self.r=[None]*16;self.logs=[];self.last=None
 def call(self,m,args):
  if m==0xbc:return int(self.enabled if args[0]==q.MARK else self.hp)
  if m==0xde:return int(self.on)
  if m==0x1e3:return self.p
  if m==0x21f:return args[0].get(args[1])
  if m==0x221:return args[0].setdefault(args[1],None) if False else args[0].__setitem__(args[1],args[2])
  if m==0x222:return args[0].pop(args[1],None)
  if m in (0x1be,0x1c2,0x1ba,0x1bf,0x1bb,0x1b9):return args[0]
  if m==0x168:return self.now
  if m==0x1c7:return int(args[0]==args[1])
  if m==7:assert args[1]<0;return self.share
  if m==0x1d8:return None
  if m in (0x1df,0x1dc):args[0].append(str(args[1]));return args[0]
  if m==0x1e1:return ''.join(args[0])
  if m==0xcd:self.logs.append(args[0]);return None
  if m==0x1c4:return int(fp(args[0])+0.5)//1 if fp(args[0])>=0 else __import__('math').floor(fp(args[0])+0.5)
  raise ValueError(hex(m))
 def run(self,w):
  r=self.r;pc=0;steps=0
  while pc<len(w):
   steps+=1;assert steps<2000
   x=w[pc];op=x&255;A=(x>>8)&255;lo=A&15;hi=A>>4;n=d.lens[op];y=w[pc+1] if n>1 else 0;z=w[pc+2] if n>2 else 0;nextpc=pc+n
   if op==0x12:r[lo]=signed(hi,4)
   elif op==0x13:r[A]=signed(y,16)
   elif op==0x14:r[A]=signed(y|z<<16,32)
   elif op==0x16:r[A]=signed(y,16);r[A+1]=None
   elif op==0x17:r[A]=signed(y|z<<16,32);r[A+1]=None
   elif op==0x1a:r[A]=q.strings[y]
   elif op==0x1f:assert r[A] is not None
   elif op==0x20:r[lo]=int(isinstance(r[hi],float)) if y==0x6f else int(r[hi] is not None)
   elif op==0x22:r[A]=[]
   elif op in (0x70,0x71,0x72,0x6e):self.last=self.call(y,[r[(z>>(i*4))&15] for i in range(hi)])
   elif op in (0xa,0xb,0xc):r[A]=self.last
   elif op==0x29:nextpc=pc+signed(y,16)
   elif 0x32<=op<=0x3d:
    a,b=(r[lo],r[hi]) if op<0x38 else (r[A],0);a=0 if a is None else a;b=0 if b is None else b
    k=(op-0x32)%6;test=[lambda:a==b,lambda:a!=b,lambda:a<b,lambda:a>=b,lambda:a>b,lambda:a<=b][k]()
    if test:nextpc=pc+signed(y,16)
   elif op==0x31:a,b=r[y&255],r[y>>8];r[A]=(a>b)-(a<b)
   elif op==0x7b:r[lo]=-r[hi]
   elif op==0x81:r[lo]=r[hi];r[lo+1]=None
   elif op==0x82:r[lo]=float(r[hi])
   elif op in (0x91,0x9c,0x9d,0xa6,0xa8):
    a,b=r[y&255],r[y>>8];r[A]=a-b if op in (0x91,0x9c) else a*b if op==0x9d else fp(a)+fp(b) if op==0xa6 else fp(a)*fp(b)
   elif op==0xd8:r[A]=int32(r[y&255]+signed(y>>8,8))
   else:raise ValueError((pc,hex(op)))
   pc=nextpc
  return r
sample=q.h.done(0,{123:len(q.h.w)+1});apply=q.a.done(0,{})
def feed(p,share,now,enabled=True):
 vm=VM(p,now,enabled=enabled,share=share);vm.r[1]=p;vm.r[4]='buf';vm.r[5]=8192;vm.r[6]=4096;vm.r[7]=3072;vm.r[10]=int(enabled);vm.run(sample);return vm
p={}
for x,ev in [(0,0),(20000,0),(30000,-1/6),(40000,-1/3),(50000,-.5),(100000,-.5)]:
 p={};feed(p,x,1000);assert p.get('X96BA291Held',20000)==min(50000,max(20000,x))
 for lens in ('3','4','5','9','1','6'):
  for t in (0,1,2_000_000_000,2_000_000_001):
   for manual in (False,True):
    for enabled in (False,True):
     for fresh in (True,False):
      v=dict(p,X96ID=lens,X96VET=t,X96VISO=1);v.pop('X96BA291Log',None)
      if manual:v['X96MANUALNS']=100
      vm=VM(v,1000 if fresh else 6001,enabled=enabled);vm.r[14]=-0.2;vm.run(apply)
      target=-.2+(ev if lens in ('3','4','5','9') and 0<t<=2_000_000_000 and not manual and enabled and fresh else 0)
      assert abs(vm.r[14]-target)<1e-7,(x,lens,t,manual,enabled,fresh,vm.r[14],target)
p={};feed(p,50000,1000)
for x,t,held in [(40000,1500,50000),(40000,2000,50000),(40000,2500,50000),(40000,4000,40000),(41000,4100,41000),(40000,8000,41000),(40000,8100,41000),(20000,8200,41000),(20000,8300,41000),(20000,8400,20000)]:
 feed(p,x,t);assert p['X96BA291Held']==held,(x,t,p)
print('Emitted DEX instructions: 1152 AE routing combinations and hysteresis sequence PASS')
# Re-open rebuilt DEX independently with the original parser, check all untouched methods semantically identical.
ns={'__file__':str(Path('dexinfo.py').resolve()),'__name__':'newdex'};exec(Path('dexinfo.py').read_text().replace("'base.dex'","'new.dex'"),ns)
assert ns['methods']==d.methods and ns['types']==d.types and set(ns['codes'])==set(d.codes)
for mi,co in d.codes.items():
 co2=ns['codes'][mi];b=ns['b'];w=list(s.unpack_from('<%dH'%d.u4(co+12),d.b,co+16));w2=list(s.unpack_from('<%dH'%ns['u4'](co2+12),b,co2+16))
 if mi not in q.IN:
  for i,x in d.ins(w):
   if x[0]&255==0x1a:w[i+1]=q.remap[x[1]]
  assert w==w2,mi
 else:
  starts={i for i,x in d.ins(w2)}
  for i,x in d.ins(w2):
   op=x[0]&255
   if op==0x29 or 0x32<=op<=0x3d:assert i+signed(x[1],16) in starts,(mi,i,x)
 assert ns['u4'](co2+8)==0
assert b[12:32]==hashlib.sha1(b[32:]).digest() and ns['u4'](8)==zlib.adler32(b[12:])&0xffffffff
print('DEX: 247 code items, 242 unchanged after string-ID remap; five modified methods; branch targets and checksums PASS')
