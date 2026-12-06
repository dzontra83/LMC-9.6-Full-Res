import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from load import *
from reg import jpg_luma
from scipy.ndimage import gaussian_filter
ROT={1:1,2:0,3:0,4:1}
def nps(img, T=64):
    gy,gx=np.gradient(gaussian_filter(img,4)); g=np.hypot(gx,gy); lo=gaussian_filter(img,8)
    thr=np.percentile(g,20); acc=np.zeros((T,T)); n=0
    w=np.hanning(T)[:,None]*np.hanning(T)[None,:]
    H,W=img.shape
    for y in range(0,H-T,T):
        for x in range(0,W-T,T):
            if g[y:y+T,x:x+T].max()>thr*1.5 or lo[y:y+T,x:x+T].mean()<6: continue
            t=img[y:y+T,x:x+T]; t=t-t.mean()
            # remove plane
            yy,xx=np.mgrid[:T,:T]; A=np.c_[xx.ravel(),yy.ravel(),np.ones(T*T)]; c=np.linalg.lstsq(A,t.ravel(),rcond=None)[0]; t=t-(A@c).reshape(T,T)
            acc+=np.abs(np.fft.fft2(t*w))**2; n+=1
    return np.fft.fftshift(acc/max(n,1)), n
for i in [int(a) for a in sys.argv[1:]]:
    J=np.rot90(jpg_luma(i),ROT[i]).astype(np.float32)
    P,n=nps(J); c=32
    fx=P[c,c+1:]; fy=P[c+1:,c]   # along x axis (horizontal frequencies, fy=0) and y axis
    f=np.arange(1,32)/64
    print(f'shot {i} tiles {n}: NPS along fx (horizontal freq) / fy (vertical freq), at cyc/px:')
    for k in (2,4,6,8,10,12,14,16,20,24,28,31):
        print(f'   f={k/64:.3f}  h {fx[k-1]:9.1f}   v {fy[k-1]:9.1f}   v/h {fy[k-1]/fx[k-1]:5.2f}')
