import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from load import *
from reg import jpg_luma
from scipy.ndimage import gaussian_filter, uniform_filter
ROT={1:1,2:0,3:0,4:1}
def aniso(img, lum_lo=8, lum_hi=250, tile=128):
    lo=gaussian_filter(img,8); res=img-gaussian_filter(img,2.5)
    # flat mask: low large-scale gradient energy
    gy,gx=np.gradient(gaussian_filter(img,4)); g=np.hypot(gx,gy)
    m=(g<np.percentile(g,25))&(lo>lum_lo)&(lo<lum_hi)
    out={}
    for L in (1,2,4,8,16):
        h=(res[:,L:]*res[:,:-L])[m[:,L:]&m[:,:-L]].mean(); v=(res[L:,:]*res[:-L,:])[m[L:,:]&m[:-L,:]].mean()
        out[L]=(h,v)
    var=(res**2)[m].mean()
    return var, {L:(h/var,v/var) for L,(h,v) in out.items()}, m.mean()
for i in [int(a) for a in sys.argv[1:]]:
    J=np.rot90(jpg_luma(i),ROT[i]).astype(np.float32)
    var,ac,frac=aniso(J)
    print(f'shot {i} JPEG (sensor orientation) flat {100*frac:.0f}% resid sd {np.sqrt(var):.2f} | autocorr along rows(h) / along cols(v): '+' '.join(f'L{L}:{h:.2f}/{v:.2f}' for L,(h,v) in ac.items()))
