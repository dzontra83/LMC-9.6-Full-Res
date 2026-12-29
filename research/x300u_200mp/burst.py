"""what can 3, 6, 15 frames give? One lens over 2 x 2 pixels, cells of 4 x 4, hand moves. A: each frame put in order alone (513), then averaged at the right place (what GCam's merge does at best). B: every real value of every frame goes to its true place, each colour by itself"""
import numpy as np, sys
from scipy.ndimage import gaussian_filter, map_coordinates, zoom, shift as nshift
import host as lib; from PIL import Image
Image.MAX_IMAGE_PIXELS=None
wb=np.array([1/2.05,1,1/1.8]); rng=np.random.default_rng(5); NOISE=1.
def crops(n):                       # photos on the command line (50 MP ones), made 1.33 times smaller so that their edges are sharp: the scenes
    for f in sys.argv[1:]:
        im=Image.open(f).convert('RGB'); W,H=im.size
        for x,y in ((.5,.5),(.3,.35),(.7,.6)): m=n*2//3; c=im.crop((int(W*x)-m,int(H*y)-m,int(W*x)+m,int(H*y)+m)).resize((n,n),Image.LANCZOS); yield f,(np.asarray(c).astype(float)/255)**2.2
def lens(T,d):                      # T: light on the grid of pixels; frame moved by d pixels -> sums of 2 x 2
    S=np.stack([nshift(T[...,k],d,order=3,mode='nearest') for k in range(3)],-1); return (S[0::2,0::2]+S[1::2,0::2]+S[0::2,1::2]+S[1::2,1::2])/4
def frame(T,d):
    L=lens(T,d)*wb*600; H,W,_=L.shape; y,x=np.mgrid[:H,:W]; c=(y>>1&1)+(x>>1&1); u=np.take_along_axis(L,c[...,None],2)[...,0]; F=np.kron(u,np.ones((2,2))); F=F+rng.normal(size=F.shape)*np.sqrt(np.maximum(F,0)*.05+1.0)*NOISE; return np.clip(np.rint(F+64),0,1023).astype(np.uint16)
def bay(H,W): y,x=np.mgrid[:H,:W]; return (y&1)+(x&1)
def full(o):                        # R G / G B on the pixel grid -> colours (a good usual way)
    a=(o.astype(float)-64)/600; H,W=a.shape; c=bay(H,W); a=a/wb[c]; P=[]
    for k in range(3): m=(c==k).astype(float); P.append(gaussian_filter(a*m,1.2)/gaussian_filter(m,1.2))
    g=np.where(c==1,a,a-np.where(c==0,P[0],P[2])+P[1]); G=g; out=[]
    for k in (0,2): m=(c==k).astype(float); out.append(G+gaussian_filter((a-G)*m,1.5)/gaussian_filter(m,1.5))
    return np.stack([out[0],G,out[1]],-1)
def A(fr,ds):
    o=0
    for f,d in zip(fr,ds): q=full(lib.sort(f,2.05,1.8)[0]); o=o+np.stack([nshift(q[...,k],(-d[0],-d[1]),order=3,mode='nearest') for k in range(3)],-1)
    return o/len(fr)
def B(fr,ds,prior,s):
    H,W=fr[0].shape; num=np.zeros((3,H*W)); den=np.zeros((3,H*W))
    for f,d in zip(fr,ds):
        u=f.astype(float)-64; u=(u[0::2,0::2]+u[1::2,0::2]+u[0::2,1::2]+u[1::2,1::2])/4/600; h,w=u.shape; y,x=np.mgrid[:h,:w]; c=(y>>1&1)+(x>>1&1); u=u/wb[c]; py=2*y+.5-d[0]; px=2*x+.5-d[1]; iy=np.rint(py).astype(int); ix=np.rint(px).astype(int)
        for j in range(-3,4):
            for i in range(-3,4):
                Y=iy+j; X=ix+i; ok=(Y>=0)&(X>=0)&(Y<H)&(X<W); k=np.exp(-((Y-py)**2+(X-px)**2)/(2*s*s)); q=(Y*W+X)[ok]
                for col in range(3): m=(c==col)[ok]; num[col]+=np.bincount(q[m],(k*u)[ok][m],H*W); den[col]+=np.bincount(q[m],k[ok][m],H*W)
    e=.02; p=prior.reshape(-1,3).T; return ((num+e*p)/(den+e)).T.reshape(H,W,3)
def score(O,T,b=24): e=(np.clip(O,0,1)**.4545-np.clip(T,0,1)**.4545)[b:-b,b:-b]; y=e@[.25,.6,.15]; return -10*np.log10((e**2).mean()),-10*np.log10((y**2).mean()),-10*np.log10(((e-y[...,None])**2).mean())
if __name__=='__main__':
    R={}
    for i,(n,T0) in enumerate(crops(512)):
        T=np.stack([gaussian_filter(T0[...,k],1.1) for k in range(3)],-1); ds=[(0.,0.)]+[tuple(v) for v in rng.uniform(-9,9,(15,2))]; fr=[frame(T,d) for d in ds]; P=A(fr[:1],ds[:1]); I=[T,P]
        for name,O in [('A  1 frame',P),('A  3 frames',A(fr[:3],ds[:3])),('A  6 frames',A(fr[:6],ds[:6])),('A 16 frames',A(fr,ds)),('B  3 frames',B(fr[:3],ds[:3],P,1.0)),('B  6 frames',B(fr[:6],ds[:6],P,.8)),('B 16 frames',B(fr,ds,P,.6))]: R.setdefault(name,[]).append(score(O,T)); I.append(O)
    for k,v in R.items(): v=np.array(v); print('%-12s all %.1f  light %.1f  colour %.1f dB    '%(k,*v.mean(0)),' '.join('%.1f'%x for x in v[:,0]))
