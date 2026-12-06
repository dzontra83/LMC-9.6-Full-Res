import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from load import *
from PIL import Image
def bin_bayer(r):  # quad -> 4096x3072 RGGB Bayer (sum of 2x2 same-colour cell), black-subtracted, float
    a=r.astype(np.float32)-64.0
    return a.reshape(3072,2,4096,2).mean(axis=(1,3))
def rgb_half(b, wb):  # 2048x1536 RGB from Bayer RGGB
    R=b[0::2,0::2]*wb[0]; G=(b[0::2,1::2]+b[1::2,0::2])/2; B=b[1::2,1::2]*wb[1]
    return np.stack([R,G,B],-1)
def tone(x, p=99.5):
    s=np.percentile(x,p); y=np.clip(x/s,0,1); return (255*y**(1/2.2)).astype(np.uint8)
if __name__=='__main__':
    for i in (1,2,3,4):
        b=bin_bayer(raw(i)); im=rgb_half(b,META[i]['wb'])
        Image.fromarray(tone(im)).resize((1024,768)).save(f'raw{i}.png')
        j=Image.open(D.replace('z1','z2')+JPG[i]); j.thumbnail((1024,1024)); j.save(f'jpg{i}.png')
