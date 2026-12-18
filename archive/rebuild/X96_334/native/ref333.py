import numpy as np
def cw(R,G,B):
    mx=np.maximum(np.maximum(R,G),B); mn=np.minimum(np.minimum(R,G),B); c=mx-mn; d=np.abs(R-B)
    lav=(G<=R)&(G<=B)&(d<=32); lo=np.where(lav,64,24); hi=np.where(lav,96,48)
    return np.where(c<=lo,256,np.where(c>=hi,0,(hi-c)*256//(hi-lo)))
def ref(a):
    a=a.astype(np.int64); R,G,B=a[...,0],a[...,1],a[...,2]
    mx=np.maximum(np.maximum(R,G),B); Y=(77*R+150*G+29*B+128)>>8; W=cw(R,G,B)
    s=(slice(0,None,2),slice(0,None,2)); n=R[s].size
    hist=np.bincount(Y[s][W[s]>=128],minlength=256)
    P=0
    for top in range(245,169,-1):
        band=int(hist[top-9:top+1].sum()); above=int(hist[top+3:min(top+15,256)].sum()); below=int(hist[top-19:top-9].sum())
        hi4=int(hist[top-3:top+1].sum()); lo8=int(hist[top-11:top-3].sum())
        if band*1000>=n and above*8<=band and hist[top]*200>=band and (band*10>=below*25 or hi4*2*10>=lo8*15): P=top; break
    if not P: return a.astype(np.uint8),0,0,'none'
    lo=P-56; m=(Y>lo)&(W>0)
    t=np.minimum((Y-lo)*256//56,256); wt=((((t*t*(768-2*t))>>16))*W)>>8; L=((255-mx)*wt*wt)>>16
    out=a.copy()
    for c,X in enumerate((R,G,B)):
        X2=np.minimum(X+(((mx-X)*wt)>>8)+L,255); out[...,c]=np.where(m,X2,X)
    ch=(out!=a).any(2).sum()
    return out.astype(np.uint8),int(ch),P,'ok'
