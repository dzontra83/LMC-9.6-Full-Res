import numpy as np, sys
sys.path.insert(0,'/tmp/br'); import br
H=W=1024
q=[np.fromfile(f's{k}.raw',np.uint16).reshape(H,W).astype(np.float32)-64 for k in range(10)]
e=[np.fromfile(f'se{k}.raw',np.uint16).reshape(6144,8192)[:H,:W].astype(np.float32)-64 for k in range(10)]
T=np.load('syn_truth.npy'); bc=br.bayer_col(H,W)
truth=np.take_along_axis(T,bc[...,None].astype(np.int64),2)[...,0]
new,b2,wN=br.run(q,e,ref=0,log=lambda s:None)
sh=np.load('syn_shifts.npy')
m=(slice(16,-16),slice(16,-16))
def err(a,name):
    d=(a-truth)[m]
    out=[name,'rms %.2f'%np.sqrt((d**2).mean())]
    for c,n in ((0,'R'),(1,'G'),(2,'B')): out.append('%s %.2f'%(n,np.sqrt((d[bc[m]==c]**2).mean())))
    print(' '.join(out))
err(e[0],'B1 ER(ref)      '); err(b2,'B2 ER+merge     '); err(new,'NEW burst remos ')
# noise-free reference error floor: truth itself vs... also coverage
print('coverage weight NEW: p5 %.2f median %.2f'%(np.percentile(wN,5),np.median(wN)))
np.save('syn_new.npy',new); np.save('syn_b2.npy',b2)
