import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from load import *
import cv2
from PIL import Image
def raw_green(i):   # 2048x1536 green, black-sub, from quad (coords: raw/4)
    a=raw(i).astype(np.float32)-64
    b=a.reshape(3072,2,4096,2).mean(axis=(1,3))
    return (b[0::2,1::2]+b[1::2,0::2])/2
def jpg_luma(i, full=False):
    j=np.asarray(Image.open(D.replace('z1','z2')+JPG[i]).convert('L'),dtype=np.float32)
    return j
def to8(x,p=99.5):
    x=np.clip(x/np.percentile(x,p),0,1)**(1/2.2); return (x*255).astype(np.uint8)
def register(i):
    g=to8(raw_green(i)); J=jpg_luma(i)
    best=None
    for k in (0,1,3):
        jr=np.rot90(J,k)  # candidate: jpeg rotated by k*90 CCW gives raw orientation
        if jr.shape!=(6144,8192): continue
        js=cv2.resize(jr,(2048,1536),interpolation=cv2.INTER_AREA).astype(np.uint8)
        sift=cv2.SIFT_create(4000); k1,d1=sift.detectAndCompute(g,None); k2,d2=sift.detectAndCompute(js,None)
        m=cv2.BFMatcher().knnMatch(d1,d2,k=2); good=[a for a,b in m if a.distance<0.7*b.distance]
        if len(good)<20: continue
        src=np.float32([k1[a.queryIdx].pt for a in good]); dst=np.float32([k2[a.trainIdx].pt for a in good])
        A,inl=cv2.estimateAffinePartial2D(src,dst,ransacReprojThreshold=1.5)
        n=int(inl.sum())
        if best is None or n>best[1]: best=(k,n,A)
    return best
if __name__=='__main__':
    for i in (1,2,3,4):
        k,n,A=register(i); s=np.hypot(A[0,0],A[1,0]); print(i,'rot',k,'inliers',n,'scale %.5f angle %.4f deg tx %.2f ty %.2f'%(s,np.degrees(np.arctan2(A[1,0],A[0,0])),A[0,2],A[1,2]))
