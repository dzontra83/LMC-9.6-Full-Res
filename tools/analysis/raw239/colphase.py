import sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
for fn in sys.argv[1:]:
    J=np.asarray(Image.open(fn).convert('L'),dtype=np.float32)
    if J.shape[0]>J.shape[1]: J=np.rot90(J,1)
    gy,gx=np.gradient(gaussian_filter(J,4)); g=np.hypot(gx,gy); lo=gaussian_filter(J,8)
    m=(g<np.percentile(g,25))&(lo>2)&(lo<250)
    res=J-gaussian_filter(J,2.5)
    pm=m[:,1:]&m[:,:-1]; prod=np.where(pm,res[:,1:]*res[:,:-1],0); sq=np.where(pm,res[:,:-1]**2,0)
    c=prod.sum(0)/np.maximum(sq.sum(0),1)          # per-column lag-1 horizontal correlation
    # same vertically per row
    pv=m[1:,:]&m[:-1,:]; cv=np.where(pv,res[1:]*res[:-1],0).sum(1)/np.maximum(np.where(pv,res[:-1]**2,0).sum(1),1)
    def per(a,N): return [a[k::N].mean() for k in range(N)]
    F=np.abs(np.fft.rfft(c-c.mean())); f=np.fft.rfftfreq(len(c)); top=np.argsort(F[5:])[-4:][::-1]+5
    print(fn.split('_')[-1], 'h-corr by col%4',np.round(per(c,4),2),'col%8',np.round(per(c,8),2),'| v-corr by row%4',np.round(per(cv,4),2),'| strongest periods (px):',[round(1/f[k],1) for k in top])
