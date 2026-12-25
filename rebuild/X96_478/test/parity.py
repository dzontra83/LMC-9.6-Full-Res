# does the noise of a row depend on its place in a pattern of 2 or 4 rows? per patch, against the same for columns
import cv2,sys,numpy as np
for f in sys.argv[1:]:
    b=cv2.imread(f); port=b.shape[0]>b.shape[1]; g=(b@np.array([.114,.587,.299],np.float32)).astype(np.float32)
    if port: g=g.T
    S=64; H,W=g.shape; ny,nx=H//S,W//S; o=f[-26:-13]+' '
    p=g[:ny*S,:nx*S].reshape(ny,S,nx,S).transpose(0,2,1,3); m=p.mean((2,3)); lo=p-cv2.blur(np.zeros((1,1),np.float32),(1,1))[0,0]
    dx=np.diff(p,axis=3,n=2)**2; dy=np.diff(p,axis=2,n=2)**2       # within a row / within a column
    e=dx.mean((2,3)); ok=(m>25)&(m<225)&(e<np.quantile(e[(m>25)&(m<225)],.5))
    for n,(d,ax) in {'rows':(dx,3),'columns':(dy,2)}.items():
        r=d.mean(ax)[ok]                    # patches x 64 (or 62) lines
        r=r[:,:60] if r.shape[1]>=60 else r
        v2=np.stack([r[:,k::2].mean(1) for k in range(2)],1); v4=np.stack([r[:,k::4].mean(1) for k in range(4)],1)
        # reference: the same with lines dealt out at random
        rng=np.random.default_rng(1); q=np.take_along_axis(r,rng.permuted(np.tile(np.arange(60),(len(r),1)),axis=1),1); w2=np.stack([q[:,k::2].mean(1) for k in range(2)],1)
        s=np.log(v2[:,0]/v2[:,1]); t=np.log(w2[:,0]/w2[:,1])
        o+='| %-7s even/odd: spread %.3f (by chance %.3f) mean %+.3f ; by place in 4: %s '%(n,np.median(np.abs(s))*1.48,np.median(np.abs(t))*1.48,np.median(s),' '.join('%.3f'%x for x in (v4/v4.mean(1,keepdims=True)).mean(0)))
    print(o,int(ok.sum()),flush=True)
