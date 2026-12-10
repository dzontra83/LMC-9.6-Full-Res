"""Execute the changed geometry bytecode against host mock buffers; NOT an ART verifier."""
import tempfile, pathlib, shutil, importlib.util, struct as s
D=pathlib.Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
 p=pathlib.Path(tmp);shutil.copy(D/'dexinfo.py',p/'dexinfo.py');shutil.copy(D/'new.dex',p/'base.dex');sp=importlib.util.spec_from_file_location('newinfo',p/'dexinfo.py');d=importlib.util.module_from_spec(sp);sp.loader.exec_module(d)
 def ins(mi):
  c=d.codes[mi];return dict(d.ins(list(s.unpack_from('<%dH'%d.u4(c+12),d.b,c+16))))
 def field(i):
  c,t,n=s.unpack_from('<HHI',d.b,d.u4(84)+8*i);return d.strings[n]
 class Buffer:
  def __init__(self,cap,offset=0):self.cap=cap;self.offset=offset;self.pos=0;self.end=cap
  def duplicate(self):return Buffer(self.cap,self.offset)
  def clear(self):self.pos=0;self.end=self.cap;return self
  def position(self,x):assert 0<=x<=self.end;self.pos=x;return self
  def limit(self,x):assert 0<=x<=self.cap;self.end=x;return self
  def slice(self):return Buffer(self.end-self.pos,self.offset+self.pos)
 def run(mi,args,cam,initial=None,start=0,stop=None):
  r,ni,*_=s.unpack_from('<HHHHII',d.b,d.codes[mi]);v=[None]*r
  if ni:v[-ni:]=args
  if initial:
   for k,x in initial.items():v[k]=x
  code=ins(mi);ip=start;res=None
  for _ in range(500):
   if ip==stop:return v
   x=code[ip];op=x[0]&255;aa=x[0]>>8;lo=aa&15;hi=aa>>4;delta=len(x)
   if op==0:pass
   elif op==0x12:v[lo]=hi if hi<8 else hi-16
   elif op==0x13:v[aa]=s.unpack('<h',s.pack('<H',x[1]))[0]
   elif op==0x1a:v[aa]=d.strings[x[1]]
   elif op==0x22:v[aa]={}
   elif op in (0x0a,0x0c):v[aa]=res
   elif op in (0x0f,0x11):return v[aa]
   elif op==0x0e:return None
   elif op in (0x52,0x54):v[lo]=v[hi][field(x[1])]
   elif op in (0x59,0x5b):v[hi][field(x[1])]=v[lo]
   elif op in (0x6e,0x70,0x71,0x72):
    count=x[0]>>12;rr=[v[(x[2]>>(4*i))&15] for i in range(min(count,4))]+([v[x[0]>>8&15]] if count==5 else [])
    cls,n,proto=d.methods[x[1]]
    if n=='<init>':
     if cls=='Ljava/lang/Object;':pass
     elif cls=='Landroid/graphics/Rect;':rr[0]['rect']=tuple(rr[1:])
     else:run(x[1],rr,cam)
    elif n=='getProperties':res={'X96ID':cam}
    elif n=='get':res=rr[0].get(rr[1])
    elif n=='equals':res=int(rr[0]==rr[1])
    elif n=='capacity':res=rr[0].cap
    elif n in ('duplicate','clear','position','limit','slice'):res=getattr(rr[0],n)(*rr[1:])
    elif n=='singletonList':res=[rr[0]]
    else:raise AssertionError((cls,n,proto))
   elif op==0x29:delta=s.unpack('<h',s.pack('<H',x[1]))[0]
   elif op in (0x38,0x39,0x32,0x34,0x37):
    take={0x38:lambda:not v[aa],0x39:lambda:bool(v[aa]),0x32:lambda:v[lo]==v[hi],0x34:lambda:v[lo]<v[hi],0x37:lambda:v[lo]<=v[hi]}[op]()
    if take:delta=s.unpack('<h',s.pack('<H',x[1]))[0]
   elif op in (0x90,0x91,0x92):
    a,b=v[x[1]&255],v[x[1]>>8];v[aa]={0x90:a+b,0x91:a-b,0x92:a*b}[op]
   elif op in (0xd8,0xda,0xe0,0xe1,0xe2):
    a=v[x[1]&255];b=s.unpack('b',bytes([x[1]>>8]))[0];v[aa]={0xd8:lambda:a+b,0xda:lambda:a*b,0xe0:lambda:a<<b,0xe1:lambda:a>>b,0xe2:lambda:(a&0xffffffff)>>b}[op]()
   elif op==0xb0:v[lo]+=v[hi]
   else:raise AssertionError((mi,ip,x))
   ip+=delta
  raise AssertionError('loop')
 cap=8192*6144*2
 for cam,w,h in [('3',8160,6128),('4',8192,6144),('5',8160,6144),('9',8160,6144)]:
  for ctor,b,c,e,g,stride,packed in [(0x30,0x32,0x33,0x36,0x38,16384,False),(0x63,0x65,0x66,0x69,0x6b,w*5//4,True),(0x70,0x72,0x73,0x76,0x78,16384,False)]:
   frame={};run(ctor,[frame,{},Buffer(cap)],cam)
   assert run(b,[frame],cam)==h and run(c,[frame],cam)==w
   assert run(e,[frame],cam)['rect']==(0,0,w,h)
   plane=run(g,[frame],cam)[0];assert plane['geomStride306']==stride
   assert plane['b'].cap==(stride*h if packed else stride*(h-1)+2*w)
   offset=((8192-w)//2)*2+((6144-h)//2)*16384 if ctor==0x70 else 0
   assert plane['b'].offset==offset
   # Frame fields must remain stable even after camera switches.
   assert run(b,[frame],'4')==h and run(c,[frame],'4')==w
  print(f'ID {cam}: {w}x{h}; RAW16/RAW10 dimensions, rect, row stride, buffer length, stand-in origin PASS')
