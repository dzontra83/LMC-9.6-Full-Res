import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from load import *
from scipy.ndimage import gaussian_filter, uniform_filter
def planes(r):
    a=r.astype(np.float32)-64.0
    # physical quad cells: R block rows 0-1 cols 0-1 of each 4x4
    P={}
    for nm,(oy,ox) in {'R':(0,0),'Gr':(0,2),'Gb':(2,0),'B':(2,2)}.items():
        for dy in (0,1):
            for dx in (0,1):
                P[f'{nm}{dy}{dx}']=a[16+oy+dy:6128:4, 32+ox+dx:8160:4]
    return P
def rowcol_stats(p, sig=3):
    res=p-gaussian_filter(p,sig)
    # mask out strong structure: local |res| energy
    e=uniform_filter(res**2,15); m=e<np.percentile(e,50)
    v=res.copy(); v[~m]=np.nan
    rows=np.nanmean(v,1); cols=np.nanmean(v,0); s=np.nanstd(v)
    nr=np.sum(m,1).mean(); nc=np.sum(m,0).mean()
    return s, np.nanstd(rows)/(s/np.sqrt(nr)), np.nanstd(cols)/(s/np.sqrt(nc))
for i in [int(a) for a in sys.argv[1:]]:
    P=planes(raw(i))
    out=[]
    for k in ('R00','Gr00','Gr11','Gb01','B00'):
        s,rr,cc=rowcol_stats(P[k]); out.append(f'{k}: sd={s:.2f} rowcorr x{rr:.1f} colcorr x{cc:.1f}')
    print(f'shot {i}:',' | '.join(out))
