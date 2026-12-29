"""tint of a thin dark line by where it falls on the cell of 8 pixels (upright lines, 24 apart so that all keep their place)"""
import numpy as np, host as lib
wb=np.array([1/2.05,1,1/1.8])
H=W=768; wall=np.array([.55,.45,.18]); y,x=np.mgrid[:H,:W]; c=(y&1)+(x&1); rng=np.random.default_rng(3)
def run(p0,w,wl=wall,q=1.):
    p=(x-p0)%24; d=np.exp(-((p-12)/w)**2); T=wl*q*(1-.6*d)[...,None]; L=(T[0::2,0::2]+T[1::2,0::2]+T[0::2,1::2]+T[1::2,1::2])/4*wb*600; h,_,_=L.shape; a,b=np.mgrid[:h,:h]; k=(a>>1&1)+(b>>1&1); u=np.take_along_axis(L,k[...,None],2)[...,0]; F=np.kron(u,np.ones((2,2))); f=np.clip(np.rint(F+rng.normal(size=F.shape)*np.sqrt(F*.05+1)+64),0,1023).astype(np.uint16)
    o=lib.sort(f,2.05,1.8)[0]-64.; P=np.take_along_axis(T*wb*600,c[...,None],2)[...,0]; b=(slice(64,-64),)*2; m=abs(p-12)<2.5; r=[o[b][(m&(c==i))[b]].sum()/P[b][(m&(c==i))[b]].sum() for i in range(3)]; return r[0]/r[1],r[2]/r[1]
for nm,wl in (('yellow wall',wall),('grey wall',np.array([.4,.4,.4]))):
    for w in (1.,1.6,2.5,4.):
        v=np.array([run(p,w,wl) for p in range(8)]); print('%-12s line %.1f px wide: red/green %s   blue/green %s'%(nm,w*1.7,' '.join('%.2f'%a for a in v[:,0]),' '.join('%.2f'%a for a in v[:,1])))
