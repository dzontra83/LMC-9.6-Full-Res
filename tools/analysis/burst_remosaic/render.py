import numpy as np, cv2
from PIL import Image
er=(np.fromfile('er0.raw',np.uint16).reshape(6144,8192)[:2560,:2560].astype(np.float32)-64)[640:1920,640:1920]
new=np.load('r_new.npy'); b2=np.load('r_b2.npy')
def rgb(b):
    b16=np.clip(b*40,0,65535).astype(np.uint16)          # scale for demosaic precision
    c=cv2.cvtColor(b16,cv2.COLOR_BayerRG2RGB_EA).astype(np.float32)/40   # OpenCV 'RG' = RGGB? check below
    return c
def show(c):
    c=c*np.array([2.41,1.0,1.62],np.float32); c=np.clip(c/560,0,1)**(1/2.2); return (c*255).astype(np.uint8)
out={}
for n,b in (('ER single',er),('ER + merge',b2),('Burst remosaic',new)):
    c=rgb(b); out[n]=c
# false colour: chroma high-pass std on neutral fabric; detail: luma high-pass std
from scipy.ndimage import gaussian_filter
for n,c in out.items():
    Y=c[...,0]*2.41*0.3+c[...,1]*0.59+c[...,2]*1.62*0.11
    cr=c[...,0]*2.41-c[...,1]; cb=c[...,2]*1.62-c[...,1]
    hp=lambda a:a-gaussian_filter(a,2)
    m=(slice(100,-100),slice(100,-100))
    print('%-15s luma detail %.2f  chroma noise/false colour %.2f %.2f'%(n,hp(Y)[m].std(),hp(cr)[m].std(),hp(cb)[m].std()))
# side-by-side crops at 3x
y0,x0,s=540,540,200
tiles=[np.kron(show(out[n])[y0:y0+s,x0:x0+s],np.ones((3,3,1),np.uint8)) for n in out]
Image.fromarray(np.concatenate(tiles,1)).save('cmp1.png')
y0,x0=150,250
tiles=[np.kron(show(out[n])[y0:y0+s,x0:x0+s],np.ones((3,3,1),np.uint8)) for n in out]
Image.fromarray(np.concatenate(tiles,1)).save('cmp2.png')
