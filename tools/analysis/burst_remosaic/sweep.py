import numpy as np, sys
sys.path.insert(0,'/tmp/br'); import br
H=W=1024
q=[np.fromfile(f's{k}.raw',np.uint16).reshape(H,W).astype(np.float32)-64 for k in range(10)]
e=[np.fromfile(f'se{k}.raw',np.uint16).reshape(6144,8192)[:H,:W].astype(np.float32)-64 for k in range(10)]
T=np.load('syn_truth.npy'); bc=br.bayer_col(H,W); truth=np.take_along_axis(T,bc[...,None].astype(np.int64),2)[...,0]
zp=(slice(16,240),slice(16,240)); tx=(slice(300,1000),slice(300,1000))
def e_(a,r): d=(a-truth)[r]; return np.sqrt((d**2).mean())
print('B1 ER       zone %.2f text %.2f'%(e_(e[0],zp),e_(e[0],tx)))
for srb,sg in [(0.3,0.3),(0.25,0.22),(0.3,0.25)]:
    for pr in [0.3,1.0]:
        new,b2,wN=br.run(q,e,ref=0,log=lambda s:None,sig_rb=srb,sig_g=sg,prior=pr)
        print('sig %.2f/%.2f prior %.2f  B2 zone %.2f text %.2f | NEW zone %.2f text %.2f'%(srb,sg,pr,e_(b2,zp),e_(b2,tx),e_(new,zp),e_(new,tx)))
