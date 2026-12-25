# excess of the 2 px pattern along sensor y against sensor x, by place on the sensor (24 bands of rows, 16 of columns)
import cv2,sys,numpy as np
for f in sys.argv[1:]:
    b=cv2.imread(f); port=b.shape[0]>b.shape[1]
    g=(b@np.array([.114,.587,.299],np.float32)).astype(np.float32)
    if port: g=g.T; 
    S=64; w=np.outer(np.hanning(S),np.hanning(S)).astype(np.float32); H,W=g.shape; ny,nx=H//S,W//S
    p=g[:ny*S,:nx*S].reshape(ny,S,nx,S).transpose(0,2,1,3); m=p.mean((2,3)); F=np.abs(np.fft.rfft2((p-m[...,None,None])*w))**2      # ny nx 64 33
    F2=np.abs(np.fft.fft2((p-m[...,None,None])*w))**2
    a=np.concatenate([F2[...,28:37,1:5],F2[...,28:37,-4:]],-1).mean((2,3)); c=np.concatenate([F2[...,1:5,28:37],F2[...,-4:,28:37]],-2).mean((2,3))
    r=np.log((a+1e-6)/(c+1e-6)); ok=(m>25)&(m<225); r=np.where(ok,r,np.nan)
    print(f[-26:-13],'port' if port else 'land',g.shape); n=ny//24
    print('  by row    ',' '.join('%4.2f'%np.exp(np.nanmedian(r[i*ny//24:(i+1)*ny//24])) for i in range(24)))
    print('  by column ',' '.join('%4.2f'%np.exp(np.nanmedian(r[:,i*nx//24:(i+1)*nx//24])) for i in range(24)),flush=True)
