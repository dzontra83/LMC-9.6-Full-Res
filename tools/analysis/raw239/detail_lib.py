import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from load import *
from reg import jpg_luma, register
from scipy.ndimage import gaussian_filter, shift as ndshift, zoom
import cv2
ROT={1:1,2:0,3:0,4:1}
def wbraw(i):
    a=raw(i).astype(np.float32)-64; wb=META[i]['wb']
    g=np.ones((4,4),np.float32); g[0:2,0:2]=wb[0]; g[2:4,2:4]=wb[1]
    return a*np.tile(g,(1536,2048))
def srgbish(x, s):  # rough tone to compare with JPEG luma: gamma on normalized
    return 255*np.clip(x/s,0,1)**(1/2.2)
def band_coh(A,B,T=256):
    w=np.hanning(T)[:,None]*np.hanning(T)[None,:]
    FA=np.fft.fft2((A-A.mean())*w); FB=np.fft.fft2((B-B.mean())*w)
    fy=np.fft.fftfreq(T)[:,None]; fx=np.fft.fftfreq(T)[None,:]; r=np.hypot(fx,fy)
    out=[]
    for lo,hi in ((0.05,0.12),(0.12,0.2),(0.2,0.25),(0.25,0.32),(0.32,0.4),(0.4,0.5)):
        m=(r>=lo)&(r<hi)
        sab=(FA[m]*np.conj(FB[m])).sum(); saa=(np.abs(FA[m])**2).sum(); sbb=(np.abs(FB[m])**2).sum()
        out.append((np.abs(sab)/np.sqrt(saa*sbb+1e-9), np.sqrt(saa), np.sqrt(sbb)))
    return out
def prep(i):
    k,n,A=register(i)
    J=np.rot90(jpg_luma(i),k).astype(np.float32)
    R=wbraw(i); s=np.percentile(R,99.5); Rt=srgbish(gaussian_filter(R,0.7),s)
    M=A.copy(); M[:,2]*=4
    Jr=cv2.warpAffine(J,cv2.invertAffineTransform(M),(8192,6144),flags=cv2.INTER_CUBIC)
    return Jr,Rt,R,s
