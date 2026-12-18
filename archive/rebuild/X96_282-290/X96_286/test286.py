"""Execute the actual DEX noise subroutine in a small host interpreter, comparing old/new routing.
Not an ART verifier or a substitute for a device test."""
from dexinfo import *
import itertools,math
base=list(s.unpack_from('<3789H',b,codes[146]+16));new=list(s.unpack_from('<3789H',Path('patched.dex').read_bytes(),codes[146]+16))
def run(w,cam,mode,he,iso,offz,offh,scale):
 p={'X96ID':cam,'X96RISO':iso};r=[None]*15;r[5]=p;r[14]=[(.012,.003),(.021,.007),None,(.03,.005)];pc=2069;ret=None;logs=[]
 while True:
  if pc==2657:return r[14],logs
  x=w[pc];op=x&255;A=(x>>8)&15;B=x>>12;AA=x>>8;n=lens[op];v=w[pc:pc+n];nxt=pc+n
  if op==0x12:r[A]=B if B<8 else B-16
  elif op==0x13:r[AA]=s.unpack('<h',s.pack('<H',v[1]))[0]
  elif op==0x18:r[AA]=s.unpack('<d',s.pack('<4H',*v[1:]))[0]
  elif op==0x1a:r[AA]=strings[v[1]]
  elif op==0x20:r[A]=int(isinstance(r[B],list) if types[v[1]].startswith('[') else isinstance(r[B],int))
  elif op==0x1f:pass
  elif op==0x21:r[A]=len(r[B])
  elif op==0x23:r[A]=[None]*r[B]
  elif op==0x22:r[AA]=[]
  elif op in (0x07,0x04):r[A]=r[B]
  elif op in (0x0a,0x0b,0x0c):r[AA]=ret
  elif op==0x46:r[AA]=r[v[1]&255][r[v[1]>>8]]
  elif op==0x4d:r[v[1]&255][r[v[1]>>8]]=tuple(r[AA]) if isinstance(r[AA],list) else r[AA]
  elif op==0x54:r[A]=r[B][int(v[1]==0x6a)]
  elif op==0xcd:r[A]*=r[B]
  elif op==0xd8:r[AA]=r[v[1]&255]+(v[1]>>8)
  elif op==0x29:nxt=pc+s.unpack('<h',s.pack('<H',v[1]))[0]
  elif op in (0x33,0x34,0x35,0x38,0x39):
   yes={0x33:lambda:r[A]!=r[B],0x34:lambda:r[A]<r[B],0x35:lambda:r[A]>=r[B],0x38:lambda:not r[AA],0x39:lambda:bool(r[AA])}[op]()
   if yes:nxt=pc+s.unpack('<h',s.pack('<H',v[1]))[0]
  elif op in (0x6e,0x70,0x71,0x72):
   count=B;regs=[v[2]&15,(v[2]>>4)&15,(v[2]>>8)&15,v[2]>>12,A][:count];args=[r[k] for k in regs];cl,m,proto=methods[v[1]]
   if m=='get':ret=args[0].get(args[1])
   elif m=='put':args[0][args[1]]=args[2];ret=None
   elif m=='equals':ret=int(args[0]==args[1])
   elif m=='MenuValue':ret=mode
   elif m=='he':ret=he
   elif m=='flag154':ret=offz if 'zslnoise' in args[0] else offh
   elif m=='nzw267':ret=args[0]*(scale**(1+args[2]))
   elif m in ('doubleValue','intValue','valueOf'):ret=args[0]
   elif m=='<init>':args[0].extend(args[1:]);ret=None
   elif m=='append':args[0].append(str(args[1]));ret=args[0]
   elif m=='toString':ret=''.join(args[0]) if cl=='Ljava/lang/StringBuilder;' else str(args[0])
   elif m=='lg':logs.append(args[0]);ret=None
   else:raise ValueError((pc,m,args))
  elif op==0x11:return r[AA],logs
  else:raise ValueError((pc,hex(op)))
  pc=nxt
# exhaustive test mode/lens and HDR / ZSL flag routing, thresholds, both ISO scale ratios.
for cam,mode,he,iso,offz,offh,scale in itertools.product(['3','4','5','9',None],range(4),[False,True],[None,100,199,200,799,800,1200],[False,True],[False,True],[.5,1.,2.]):
 old,oldlog=run(base,cam,mode,he,iso,offz,offh,scale);out,log=run(new,cam,mode,he,iso,offz,offh,scale)
 active=cam=='4' and mode==3 and (he or offz or iso is None or iso<800)
 if active:
  S,O=(.75,.75) if he else (.65*scale,.60*scale**2)
  for (raw,actual) in zip([(.012,.003),(.021,.007),None,(.03,.005)],out):
   if raw is None:assert actual is None
   else:assert math.isclose(actual[0],raw[0]*S) and math.isclose(actual[1],raw[1]*O),(cam,mode,he,iso,actual,S,O)
  assert any('GR1 noise' in x for x in log),log
 else:assert old==out and oldlog==log,(cam,mode,he,iso,old,out,oldlog,log)
print('PASS: 3360 routing combinations (lens/mode/HDR/ISO/markers/ISO scale); all non-target paths exactly match original model and logs')
