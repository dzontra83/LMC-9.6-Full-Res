import ctypes as c,numpy as np,sys,time
from pathlib import Path
D=Path(__file__).resolve().parent
lib=c.CDLL(str(D/'local289_host.so')); old=c.CDLL(str(sys.argv[2])) if len(sys.argv)>2 else None
for fn in [lib.local285,lib.row289,lib.combined289]+([old.local285] if old else []):
 fn.argtypes=[c.c_void_p,c.c_int,c.c_int,c.c_int,c.c_int];fn.restype=c.c_int
raw=np.memmap(sys.argv[1],'<u2',mode='r',shape=(6144,8192))
def run(f,arr,w=8192,h=6144):
 t=time.monotonic(); m=f(arr.ctypes.data,w,h,16384,-1);print(f.__name__,m,round(time.monotonic()-t,3),'seconds',flush=True);return m
col=np.array(raw);assert run(lib.local285,col)==15
if old:
 ref=np.array(raw);assert run(old.local285,ref)==15;assert np.array_equal(col,ref);del ref;print('column pass bit-exact to 285',flush=True)
out=np.array(raw);assert run(lib.combined289,out)==255
for y in range(0,6144,64):
 a=raw[y:y+64].astype('i4');b=out[y:y+64].astype('i4');cc=col[y:y+64].astype('i4')
 assert np.array_equal(a[:,0::2]+a[:,1::2],cc[:,0::2]+cc[:,1::2]);assert np.array_equal(cc[0::2]+cc[1::2],b[0::2]+b[1::2]);assert np.array_equal(a.reshape(32,2,4096,2).sum((1,3)),b.reshape(32,2,4096,2).sum((1,3)))
 assert np.array_equal(a[(a<=64)|(a>=1023)],b[(a<=64)|(a>=1023)])
print('all original 2x2 CFA group sums and original black/clipped samples preserved',flush=True)
# Descriptive in-sample tile RMS, across both subrows. Use evaluation helper's original held-out mask logic, both parities.
def metric(src,dst):
 e=[[],[]]
 for y in range(0,src.shape[0],128):
  for x in range(0,src.shape[1],128):
   for dy in range(4):
    for dx in [0,2]:
     a=src[y+dy:y+128:4,x+dx:x+128:4].astype('i4');b=src[y+dy:y+128:4,x+dx+1:x+128:4].astype('i4');v=a[:,1:-1];w=b[:,1:-1];ss=v+w-128;ls=a[:,:-2]+b[:,:-2]-128;us=a[:,2:]+b[:,2:]-128
     good=(ss>=4)&(ls>=0)&(us>=0)&(v<990)&(w<990)&(a[:,:-2]<990)&(a[:,2:]<990)&(b[:,:-2]<990)&(b[:,2:]<990)&(abs(us-ls)<=ss/2+24)&(abs(ls+us-2*ss)<=ss/3+24)&(abs(w-v)<=ss/3+24)
     if good.sum()<150 or ss[good].mean()<8:continue
     A=dst[y+dy:y+128:4,x+dx:x+128:4].astype('i4');B=dst[y+dy:y+128:4,x+dx+1:x+128:4].astype('i4')
     e[0].append(((w-v)-(us-ls)/16)[good].mean());e[1].append(((B[:,1:-1]-A[:,1:-1])-(us-ls)/16)[good].mean())
 return len(e[0]),*[round(float(np.sqrt(np.mean(np.array(z)**2))),5) for z in e]
print('combined column RMS',metric(raw,out),flush=True);print('combined row RMS',metric(raw.T,out.T),flush=True)
del col,out
flat=np.full((6144,8192),200,dtype='u2'); assert run(lib.combined289,flat)==0;assert np.all(flat==200)
x=np.arange(8192);dx=np.where(x<4096,1,-1);px=np.where(x%2,1,-1)
for y in range(6144):flat[y,:]=200+8*(1 if y%2 else -1)*dx+10*(1 if y<3072 else -1)*px
assert run(lib.combined289,flat)==255
for y,x in [(1000,1000),(1000,6000),(4500,1000),(4500,6000)]:
 a=flat[y:y+256,x:x+256].astype('i4');v=(a[:,1::2]-a[:,0::2]).mean();h=(a[1::2]-a[0::2]).mean();print('synthetic residual',v,h,flush=True);assert abs(v)<1 and abs(h)<1
assert lib.combined289(flat.ctypes.data,8191,6144,16384,-1)==-1
print('synthetic checks passed',flush=True)
