# Noise of 50 MP quad RAW16 dumps: same-colour, same-position second difference p(x) - 2 p(x+4) + p(x+8) (var 6 s^2,
# linear gradients cancel, per-position gains equal), robust (MAD) per brightness bin, per colour (RGGB blocks).
import numpy as np, sys, re, glob, os
d=sys.argv[1]; log=open(os.path.join(d,'x96.txt'),errors='replace').read()
meta={}
for m in re.finditer(r'RAW_DUMP saved Download/(X96RAW_\S+)\s.*\n(\d+) X96_214 RAW_DUMP meta X96ZET=(\d+) X96ZISO=(\d+)',log):
    meta[m.group(1)]=(int(m.group(3)),int(m.group(4)))
B=64; res=[]
for f in sorted(glob.glob(os.path.join(d,'X96RAW_*.raw16'))):
    n=os.path.basename(f); et,iso=meta.get(n,(0,0))
    a=np.fromfile(f,'<u2').reshape(6144,8192)[16:6112,16:8144].astype(np.float32)
    dd=a[:,:-8]-2*a[:,4:-4]+a[:,8:]; mu=(a[:,:-8]+a[:,4:-4]+a[:,8:])/3-B
    ok=(a[:,:-8].clip(0)<1000)&(a[:,4:-4]<1000)&(a[:,8:]<1000)
    yy,xx=np.mgrid[0:dd.shape[0],0:dd.shape[1]]
    ch=(((yy+16)>>1)&1)*2+(((xx+16)>>1)&1)          # 0 R 1 Gr 2 Gb 3 B
    sub=(slice(None,None,3),slice(None,None,3))
    dd,mu,ok,ch=dd[sub],mu[sub],ok[sub],ch[sub]
    rows=[]
    for c in range(4):
        m=ok&(ch==c); x=mu[m]; v=dd[m]
        edges=np.unique(np.quantile(x,np.linspace(0,1,25)))
        pts=[]
        for lo,hi in zip(edges[:-1],edges[1:]):
            s=(x>=lo)&(x<hi)
            if s.sum()<2000: continue
            vv=v[s]; mad=np.median(np.abs(vv-np.median(vv)))*1.4826
            pts.append((x[s].mean(),mad**2/6))
        P=np.array(pts)
        A=np.c_[P[:,0],np.ones(len(P))]; S,O=np.linalg.lstsq(A,P[:,1],rcond=None)[0]
        rows.append((S,O,P[:,0].min(),P[:,0].max()))
    res.append((iso,et,n,rows))
    print('ISO %4d ET %6.2f ms  '%(iso,et/1e6)+'  '.join('%s S=%.3f O=%.2f [%.0f-%.0f]'%(k,*r) for k,r in zip(('R','Gr','Gb','B'),rows)))
np.save(os.path.join(d,'noise_fit.npy'),np.array([(r[0],*[v for row in r[3] for v in row[:2]]) for r in res]))
