import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from detail_lib import *
i=int(sys.argv[1])
Jr,Rt,_,_=prep(i)
R=Rt  # pseudo-luma full res
T=96; P=12
lap=np.abs(cv2.Laplacian(gaussian_filter(Rt,1.5),cv2.CV_32F)); thr=np.percentile(lap,70)
bands=((0.04,0.10),(0.10,0.17),(0.17,0.25),(0.25,0.33),(0.33,0.42))
acc=[[] for _ in bands]; amp=[[] for _ in bands]; n=0
rng=np.random.default_rng(1)
cand=[(y,x) for y in range(300,6144-300-T,T) for x in range(300,8192-300-T,T) if lap[y:y+T,x:x+T].mean()>thr and 25<Jr[y:y+T,x:x+T].mean()<230]
rng.shuffle(cand)
w=np.hanning(T)[:,None]*np.hanning(T)[None,:]
fy=np.fft.fftfreq(T)[:,None]; fx=np.fft.fftfreq(T)[None,:]; rr=np.hypot(fx,fy)
for (y,x) in cand[:600]:
    b=Rt[y:y+T,x:x+T]; dy=dx=0.0
    for it in range(2):
        a=ndshift(Jr[y-P:y+T+P,x-P:x+T+P],(dy,dx),order=3)[P:-P,P:-P]
        (ddx,ddy),resp=cv2.phaseCorrelate(np.float64(b*w),np.float64(a*w))
        dx-=ddx; dy-=ddy
        if abs(dx)>P-2 or abs(dy)>P-2: break
    if abs(dx)>P-2 or abs(dy)>P-2 or resp<0.3: continue
    a=ndshift(Jr[y-P:y+T+P,x-P:x+T+P],(dy,dx),order=3)[P:-P,P:-P]
    FA=np.fft.fft2((a-a.mean())*w); FB=np.fft.fft2((b-b.mean())*w)
    if np.abs((FA*np.conj(FB))[(rr>0.04)&(rr<0.1)].sum())/np.sqrt((np.abs(FA[(rr>0.04)&(rr<0.1)])**2).sum()*(np.abs(FB[(rr>0.04)&(rr<0.1)])**2).sum())<0.9: continue
    n+=1
    for bi,(lo,hi) in enumerate(bands):
        m=(rr>=lo)&(rr<hi); sab=(FA[m]*np.conj(FB[m])).sum()
        acc[bi].append(np.abs(sab)/np.sqrt((np.abs(FA[m])**2).sum()*(np.abs(FB[m])**2).sum()))
        amp[bi].append(np.sqrt((np.abs(FA[m])**2).sum()/(np.abs(FB[m])**2).sum()))
print(f'shot {i}: {n} well-registered tiles (coherence>0.9 at 0.04-0.10)')
for bi,(lo,hi) in enumerate(bands):
    print(f'  {lo:.2f}-{hi:.2f} cyc/px  coherence JPEG vs single RAW frame: median {np.median(acc[bi]):.2f} (p75 {np.percentile(acc[bi],75):.2f}) | JPEG/RAW amplitude {np.median(amp[bi]):.2f}')
