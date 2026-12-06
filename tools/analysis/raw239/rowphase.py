import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from load import *
from reg import jpg_luma
from scipy.ndimage import gaussian_filter, uniform_filter
ROT={1:1,2:0,3:0,4:1}
def flatmask(img, pct=25, lummin=2):
    gy,gx=np.gradient(gaussian_filter(img,4)); g=np.hypot(gx,gy); lo=gaussian_filter(img,8)
    return (g<np.percentile(g,pct))&(lo>lummin)
for i in [int(a) for a in sys.argv[1:]]:
    J=np.rot90(jpg_luma(i),ROT[i]).astype(np.float32)
    m=flatmask(J); res=J-uniform_filter(J,(9,1))   # vertical-only high-pass (rows)
    H,W=J.shape
    # per 512x512 tile: mean residual by row phase mod 4, measured relative to tile
    ph=np.arange(H)%4
    tiles=[]
    for y in range(0,H-512,512):
        for x in range(0,W-512,512):
            mm=m[y:y+512,x:x+512]
            if mm.mean()<0.3: continue
            r=res[y:y+512,x:x+512]; p=ph[y:y+512,None]*np.ones((1,512),int)
            tiles.append([r[mm&(p==k)].mean() for k in range(4)])
    T=np.array(tiles)
    # also: row-to-row difference energy vs column-to-column
    dy=np.diff(J,axis=0)[:-0 or None,:-1]; dx=np.diff(J,axis=1)[:-1,:]
    mm=m[:-1,:-1]
    print(f'shot {i}: tiles {len(T)} | mean resid by row%4: {T.mean(0).round(2)} | tile std of those: {T.std(0).round(2)} | rms d/dy {np.sqrt((dy[mm]**2).mean()):.2f} vs d/dx {np.sqrt((dx[mm]**2).mean()):.2f}')
