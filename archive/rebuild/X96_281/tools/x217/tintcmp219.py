import sys,numpy as np
from PIL import Image
def load(f): return np.asarray(Image.open(f).convert('RGB')).astype(np.float64)
def shift(A,B,f=8):
    a=A.mean(2)[::f,::f];b=B.mean(2)[::f,::f];a=a-a.mean();b=b-b.mean()
    F=np.fft.fft2(a)*np.conj(np.fft.fft2(b));r=np.fft.ifft2(F/(abs(F)+1e-9)).real
    y,x=np.unravel_index(r.argmax(),r.shape);h,w=r.shape
    if y>h//2:y-=h
    if x>w//2:x-=w
    return x*f,y*f
A=load(sys.argv[1]);B=load(sys.argv[2]);dx,dy=shift(A,B);print('shift',dx,dy)
H,W=A.shape[:2]
ys=slice(max(dy,0),H+min(dy,0));xs=slice(max(dx,0),W+min(dx,0))
yb=slice(max(-dy,0),H+min(-dy,0));xb=slice(max(-dx,0),W+min(-dx,0))
a=A[ys,xs];b=B[yb,xb];bs=32;h=(a.shape[0]//bs)*bs;w=(a.shape[1]//bs)*bs
R=lambda x:x[:h,:w].reshape(h//bs,bs,w//bs,bs,3)
ma=R(a).mean((1,3)).reshape(-1,3);mb=R(b).mean((1,3)).reshape(-1,3);sa=R(a).std((1,3)).mean(-1).reshape(-1)
Lb=mb.mean(1);ok=(sa<6)&((mb.max(1)-mb.min(1))<14)&(np.abs(ma.mean(1)-Lb)<0.25*Lb+4)
for lo,hi in [(5,15),(15,25),(25,40),(40,60),(60,90),(90,130),(130,180),(180,240)]:
    m=ok&(Lb>=lo)&(Lb<hi)
    if m.sum()<20: continue
    d=(ma[m]-mb[m]).mean(0)
    print('L %3d-%3d n=%5d GR1-GR3 dR %+.1f dG %+.1f dB %+.1f'%(lo,hi,m.sum(),*d))
