import numpy as np, sys
from scipy.ndimage import uniform_filter
w,h=8160,6128; tag=sys.argv[1]
L={n:np.fromfile('/tmp/%s_%s.u16'%(tag,n),np.uint16).reshape(h,w).astype(np.float32)-64 for n in 'ABCD'}
def maze(x):
    gr=x[0::2,1::2]; gb=x[1::2,0::2]; g=(gr+gb)/2; m=gr-gb; hp=m-uniform_filter(m,9)
    gx=np.abs(np.diff(g,axis=1,append=g[:,-1:]))+np.abs(np.diff(g,axis=0,append=g[-1:,:]))
    gs=uniform_filter(gx,5); flat=gs<np.percentile(gs,40); edge=gs>np.percentile(gs,90)
    return np.sqrt((hp[flat]**2).mean()), np.sqrt((hp[edge]**2).mean())
def zipper(x):
    # 4-px period energy along rows/cols in the green plane (quad-block grid residue)
    g=(x[0::2,1::2]+x[1::2,0::2])/2
    fx=np.abs(np.fft.rfft(g-g.mean(1,keepdims=True),axis=1))**2; fy=np.abs(np.fft.rfft(g-g.mean(0,keepdims=True),axis=0))**2
    nx=g.shape[1]; ny=g.shape[0]
    # period 2 cells (=4 px) -> bin n/2
    px=fx[:,nx//2].mean()/fx[:,nx//2-40:nx//2-10].mean(); py=fy[ny//2,:].mean()/fy[ny//2-40:ny//2-10,:].mean()
    return px,py
for n,lab in zip('ABCD',('ours','ours+disparity','ours+disp+thin','ours+thin')):
    m=maze(L[n]); z=zipper(L[n])
    d=np.abs(L[n]-L['A'])
    print('%-16s maze flat %.3f edge %.3f | 4px-peak x %.2f y %.2f | vs ours mean|d| %.2f p99.9 %.0f'%(lab,m[0],m[1],z[0],z[1],d.mean(),np.percentile(d,99.9)))
