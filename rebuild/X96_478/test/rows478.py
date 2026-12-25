"""What a photo looks like when the merge gets the last of its three texel rows wrong (rows478.c: 17 made-up grey frames with noise, green only). python3 rows478.py 0.4 0.6 1.0 (kernel widths); needs gcc, numpy
Phone, 474 / 477: even rows noisier (+0.03 to +0.07), spread between places 0.05 to 0.12 more than by chance, 2 px pattern 1.4 to 2.0 times as strong along y, but other noise of the finished photo lies on top of it"""
import numpy as np,os,subprocess,sys,tempfile
H=os.path.dirname(os.path.abspath(__file__)); T=tempfile.mkdtemp(); subprocess.run(['gcc','-O3','-march=native','-ffast-math','-fopenmp','-o',T+'/rows',H+'/rows478.c','-lm'],check=True); os.chdir(T)
nm=['as meant','3rd texel row missing','3rd row: values of the 2nd','3rd row: place of the 2nd, own parity','3rd row: place of the 2nd, own parity (again)','3rd row: place and parity of the 2nd','3rd row = 2nd row again','3rd row: place of the 1st']
S=64; w=np.outer(np.hanning(S),np.hanning(S)); b=[1,4,8,12,16,20,24,28,31]
print('%-38s | noise by row, even/odd: mean, spread between places | power 2 px along y / along x | amplitude against as meant, period 32 .. 2 along y'%'')
for K in sys.argv[1:]:
    A=[0]*8; R=[[] for _ in range(8)]
    for seed in ('1','2','3','4'):
        subprocess.run(['./rows',K,seed,'0','rows.bin'],check=True); a=np.fromfile('rows.bin','<f4').reshape(8,560,560)[:,8:552,8:552]
        for m in range(8):
            z=a[m]; D=(np.diff(z,axis=1,n=2)**2).mean(1); R[m].append(np.log(D[0::2].mean()/D[1::2].mean()))
            for y in range(0,544-S,48):
                for x in range(0,544-S,48): p=z[y:y+S,x:x+S]; A[m]=A[m]+np.abs(np.fft.fft2((p-p.mean())*w))**2
    print('K',K)
    for m in range(8):
        q=A[m]; y2=np.concatenate([q[28:37,1:5],q[28:37,-4:]],1).mean(); x2=np.concatenate([q[1:5,28:37],q[-4:,28:37]],0).mean()
        print('%-38s | %+.3f %.3f | %.2f |'%(nm[m],np.mean(R[m]),np.std(R[m]),y2/x2),' '.join('%.2f'%np.sqrt(q[b[i]:b[i+1]+1,1:].mean()/A[0][b[i]:b[i+1]+1,1:].mean()) for i in range(8)),flush=True)
