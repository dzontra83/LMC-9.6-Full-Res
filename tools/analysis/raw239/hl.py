import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from load import *
from reg import register
from PIL import Image
import cv2
for i in (1,2,3,4):
    r=raw(i); clip=(r>=1015)
    cl_cells=clip.reshape(1536,4,2048,4).any(axis=(1,3))
    J=np.asarray(Image.open(D.replace('z1','z2')+JPG[i]))
    k,n,A=register(i); Jr=np.rot90(J,k)
    jb=(Jr.max(-1)>=250); jb4=jb.reshape(1536,4,2048,4).mean(axis=(1,3))>0.5
    # jpeg blown where raw not clipped (in quarter-res cells, after small shift ignored)
    both=(jb4&cl_cells).sum(); jonly=(jb4&~cl_cells).sum()
    print(f'shot {i}: RAW clipped photosites {100*clip.mean():.3f}% ({cl_cells.sum()} 4x4 cells) | JPEG >=250 px {100*jb.mean():.3f}% ({jb4.sum()} cells; {jonly} of them not clipped in this RAW frame)')
