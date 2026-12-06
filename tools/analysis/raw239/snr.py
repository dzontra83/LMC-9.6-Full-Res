import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from detail_lib import *
Rt=prep(int(sys.argv[1]) if len(sys.argv)>1 else 3)[1]; T=96
w=np.hanning(T)[:,None]*np.hanning(T)[None,:]
fy=np.fft.fftfreq(T)[:,None]; fx=np.fft.fftfreq(T)[None,:]; rr=np.hypot(fx,fy)
lap=np.abs(cv2.Laplacian(gaussian_filter(Rt,1.5),cv2.CV_32F))
hi=0.62; lo=0.33
bands=((0.17,0.25),(0.25,0.33),(0.33,0.42))
def pw(sel):
    out=[[] for _ in bands]
    for y in range(300,6144-300-T,T):
        for x in range(300,8192-300-T,T):
            t=Rt[y:y+T,x:x+T]; L=lap[y:y+T,x:x+T].mean()
            if not sel(L) or not (10<t.mean()<252): continue
            F=np.abs(np.fft.fft2((t-t.mean())*w))**2
            for bi,(a,b) in enumerate(bands): out[bi].append(F[(rr>=a)&(rr<b)].mean())
    return [np.median(o) for o in out]
D=pw(lambda L:L>hi); N=pw(lambda L:L<lo)
for (a,b),d,n in zip(bands,D,N): print(f'{a:.2f}-{b:.2f}: detailed-tile power {d:9.1f} | flat-tile (noise) power {n:9.1f} | ratio {d/n:.1f}')
