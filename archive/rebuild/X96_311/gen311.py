import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[2]))
H,W=6144,8192
y,x=np.mgrid[0:H,0:W]
scene=200+500*(0.5+0.5*np.sin(x/900.0)*np.cos(y/700.0))
scene[1000:1400,2000:3000]+=300  # bright block w/ clipping
scene[4000:4100,:]=70           # dark band
sig=scene.copy()
# quad stripes: alternate column within each quad pair, slowly varying gain
g=0.02*np.sin(y/1500.0+x/2000.0)
sig*= 1+np.where((x&1)==1,g,-g)
gr=0.015*np.cos(x/1800.0)
sig*= 1+np.where((y&1)==1,gr,-gr)
sig+=rng.normal(0,np.sqrt(np.maximum(sig-64,1))*0.6)
a=np.clip(np.rint(sig),64,1023).astype('<u2')
buf=np.zeros((H,W),'<u2'); buf[:]=a   # rs=16384 bytes == W*2
buf.tofile(sys.argv[1])
