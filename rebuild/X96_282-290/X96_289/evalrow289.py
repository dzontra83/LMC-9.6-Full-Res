import ctypes as c,numpy as np,glob,time
lib=c.CDLL(str(__import__('pathlib').Path(__file__).with_name('local289_host.so'))); f=lib.row289;f.argtypes=[c.c_void_p,c.c_int,c.c_int,c.c_int,c.c_int];f.restype=c.c_int
raw=np.memmap(__import__('sys').argv[1],'<u2',mode='r',shape=(6144,8192)).T;buf=np.array(raw.T,order="C");out=buf.T;t=time.time();print('mask',f(buf.ctypes.data,6144,8192,16384,0),'seconds',time.time()-t,flush=True)
errs=[[],[]]
for y in range(0,8192,128):
 for x in range(0,6144,128):
  for dy in [1,3]:
   for dx in [0,2]:
    r=raw[y+dy:y+128:4,x+dx:x+128:4].astype('i4');s=raw[y+dy:y+128:4,x+dx+1:x+128:4].astype('i4');v=r[:,1:-1];w=s[:,1:-1];s0=v+w-128;ls=r[:,:-2]+s[:,:-2]-128;us=r[:,2:]+s[:,2:]-128
    good=(s0>=4)&(ls>=0)&(us>=0)&(v<990)&(w<990)&(r[:,:-2]<990)&(r[:,2:]<990)&(s[:,:-2]<990)&(s[:,2:]<990)&(abs(us-ls)<=s0/2+24)&(abs(ls+us-2*s0)<=s0/3+24)&(abs(w-v)<=s0/3+24)
    if good.sum()<150 or np.mean(s0[good])<8:continue
    R=out[y+dy:y+128:4,x+dx:x+128:4].astype('i4');S=out[y+dy:y+128:4,x+dx+1:x+128:4].astype('i4')
    errs[0].append(((w-v)-(us-ls)/16)[good].mean());errs[1].append(((S[:,1:-1]-R[:,1:-1])-(us-ls)/16)[good].mean())
print('held-out tiles',len(errs[0]),'RMS raw codes',*[np.sqrt(np.mean(np.array(e)**2)) for e in errs],flush=True)
print('sum preserved', all(np.array_equal(raw[y:y+64,0::2].astype('i4')+raw[y:y+64,1::2],out[y:y+64,0::2].astype('i4')+out[y:y+64,1::2]) for y in range(0,8192,64)), 'range',out.min(),out.max())
