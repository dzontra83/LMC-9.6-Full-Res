import numpy as np, sys, time, cv2
sys.path.insert(0,'/tmp/br'); import br
H=W=1280
q=[(np.fromfile(f'q{k}.raw',np.uint16).reshape(2560,2560).astype(np.float32)-64)[640:1920,640:1920] for k in range(10)]
e=[(np.fromfile(f'er{k}.raw',np.uint16).reshape(6144,8192)[:2560,:2560].astype(np.float32)-64)[640:1920,640:1920] for k in range(10)]
t=time.time()
logs=[]
new,b2,wN=br.run(q,e,ref=0,log=logs.append,sig_rb=0.3,sig_g=0.3,prior=0.3)
print('\n'.join(logs)); print('time %.0f s'%(time.time()-t))
np.save('r_new.npy',new.astype(np.float32)); np.save('r_b2.npy',b2.astype(np.float32))
