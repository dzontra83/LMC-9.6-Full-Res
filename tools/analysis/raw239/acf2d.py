import sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
for fn in sys.argv[1:]:
    I=np.asarray(Image.open(fn),dtype=np.float32)
    if I.shape[0]>I.shape[1]: I=np.rot90(I,1)
    L=I.mean(-1)
    gy,gx=np.gradient(gaussian_filter(L,4)); g=np.hypot(gx,gy); lo=gaussian_filter(L,8)
    m=(g<np.percentile(g,25))&(lo>2)&(lo<250)
    print(fn.split('_')[-2][-6:],fn.split('_')[-1])
    for ch,nm in ((L,'luma'),(I[...,0]-I[...,1],'R-G'),(I[...,2]-I[...,1],'B-G')):
        r=ch-gaussian_filter(ch,3); var=(r[m]**2).mean()
        A=np.zeros((5,5))
        for dy in range(-2,3):
            for dx in range(-2,3):
                a=r[2+dy:r.shape[0]-2+dy,2+dx:r.shape[1]-2+dx]; b=r[2:-2,2:-2]; mm=m[2+dy:m.shape[0]-2+dy,2+dx:m.shape[1]-2+dx]&m[2:-2,2:-2]
                A[dy+2,dx+2]=(a*b)[mm].mean()/var
        print(f'  {nm} sd {np.sqrt(var):.2f}  acf rows dy=-2..2, cols dx=-2..2:'); print('   '+np.array2string(A,precision=2,suppress_small=True).replace('\n','\n   '))
