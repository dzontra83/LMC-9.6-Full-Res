import numpy as np, sys
from PIL import Image
from scipy.ndimage import shift as nshift
noise=float(sys.argv[1]); rng=np.random.default_rng(3)
im=Image.open('/tmp/z1/IMG_20261130_065901On_ER.jpg')
c=im.crop((2000,3000,2000+2048,3000+2048)).resize((1024,1024),Image.LANCZOS)
lin=(np.asarray(c).astype(np.float32)/255.)**2.2
T=np.stack([lin[...,0]/2.41, lin[...,1], lin[...,2]/1.62],-1)*700
# add a colour zone plate + thin coloured lines in the top-left 256 block
y,x=np.mgrid[0:256,0:256]; r2=((y-128)**2+(x-128)**2); zp=0.5+0.5*np.cos(np.pi*r2/(2*256))
T[:256,:256,0]=200+300*zp; T[:256,:256,1]=150+250*(1-zp); T[:256,:256,2]=100+200*zp
np.save('syn_truth.npy',T)
H=W=1024; y,x=np.mgrid[0:H,0:W]; qc=np.where(((y>>1)&1)==0,np.where(((x>>1)&1)==0,0,1),np.where(((x>>1)&1)==1,2,1))
shifts=[(0,0)]+[tuple(rng.normal(0,1.2,2)) for _ in range(9)]; np.save('syn_shifts.npy',np.array(shifts))
for k,(dy,dx) in enumerate(shifts):
    S=np.stack([nshift(T[...,c],(dy,dx),order=3,mode='reflect') for c in range(3)],-1)
    m=np.take_along_axis(S,qc[...,None],2)[...,0]
    m=m+noise*rng.normal(0,1,m.shape)*np.sqrt(np.maximum(m,0)*0.3+3)
    np.clip(np.rint(m+64),0,1023).astype(np.uint16).tofile(f's{k}.raw')
