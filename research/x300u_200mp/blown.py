"""an edge between a sunlit yellow wall and a blown window: what comes out of our sorting, line by line"""
import numpy as np; from scipy.ndimage import gaussian_filter1d; import host as lib
H,W=1024,1024; rng=np.random.default_rng(1); wall=np.array([330.,430.,150.]); win=np.array([1500.,2600.,1700.])        # raw counts over black
x=np.arange(W); e=gaussian_filter1d((x>=512).astype(float),4.0); T=wall+(win-wall)*e[:,None]; y,xx=np.mgrid[:H,:W]; c=(y>>2&1)+(xx>>2&1); v=T[xx,c]; f=np.clip(np.rint(v+rng.normal(size=v.shape)*np.sqrt(v*.06+1)+64),0,1023).astype(np.uint16)
o=lib.sort(f,2.05,1.8)[0].astype(float)-64; b=(y&1)+(xx&1); s=slice(64,-64)
print(' x  true R G B (959 = full)      | sorted R G B mean, spread of G')
for i in range(494,526):
    z=[]; 
    for k in range(3):
        q=o[s][:,i][(b[s][:,i]==k)]; z.append((q.mean(),q.std()) if len(q) else (np.nan,np.nan))
    print('%4d'%i,' '.join('%5.0f'%min(959,t) for t in T[i]),' | ',' '.join('%6.0f' %a for a,_ in z),'  spread',' '.join('%5.0f'%d for _,d in z))
