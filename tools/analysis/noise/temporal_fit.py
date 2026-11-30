import numpy as np, glob
from scipy.ndimage import uniform_filter, sobel
def colour_planes(F):
    # quad: same-colour 2x2 blocks; build block-mean image (256x256 per 4x4 tile region -> use 512x512 of 2x2 blocks)
    return F.reshape(512,2,512,2).mean((1,3))
res={}
for b in range(8):
    fs=sorted(glob.glob(f'tb_{b}_*.raw'))
    if not fs: continue
    F=np.stack([np.fromfile(f,np.uint16).reshape(1024,1024).astype(np.float32)-64 for f in fs])
    m=F.mean(0); v=F.var(0,ddof=1)
    # gradient of the 2x2-block mean image (same colour within a block), upsampled to pixels
    B=colour_planes(m); g=np.hypot(sobel(B,0),sobel(B,1)); g=np.kron(g,np.ones((2,2)))
    mb=np.kron(B,np.ones((2,2)))
    bins=np.unique(np.percentile(mb,np.linspace(2,99.5,30))); X=[];Y=[]
    for lo,hi in zip(bins[:-1],bins[1:]):
        s=(mb>=lo)&(mb<hi)
        if s.sum()<4000: continue
        gs=g[s]; sel=gs<=np.percentile(gs,25)
        X.append(m[s][sel].mean()); Y.append(v[s][sel].mean())
    X=np.array(X);Y=np.array(Y)
    S,O=np.linalg.lstsq(np.c_[X,np.ones_like(X)],Y,rcond=None)[0]
    res[b]=(S,O)
    print(f'burst {b}: temporal S {S:.3f} DN/DN  O {O:.2f} DN^2 (read {np.sqrt(max(O,0)):.2f} DN) | GCam S {S/959:.3e} O {O/959**2:.3e} | pts '+' '.join(f'{x:.0f}:{y:.1f}' for x,y in list(zip(X,Y))[::4]))
np.save('fit_raw.npy',res)
