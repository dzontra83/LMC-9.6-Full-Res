import numpy as np, ctypes as C, sys, time
import os; D=os.path.dirname(os.path.abspath(__file__)); er=C.CDLL(D+'/er_ref.so'); rw=C.CDLL(D+'/rawrlib.so')
for f in (rw.rw_noise, rw.rw_disp, rw.rw_conv): f.restype=C.c_double
P=lambda a:a.ctypes.data_as(C.c_void_p)
path=sys.argv[1]; tag=sys.argv[2]
W,H=8192,6144; w,h=8160,6128
src=np.fromfile(path,np.uint16).reshape(H,W)
def ours(s):
    s=np.ascontiguousarray(s); corr=np.zeros((h,w),np.uint16); out=np.zeros((h,w),np.uint16); qt=np.zeros(3*4*24*32,np.float32)
    rc=er.er_ref(P(s),C.c_int(w),C.c_int(h),P(corr),None,P(out),P(qt),C.c_int(0)); return rc,corr,out
t=time.time(); rc,corr,A=ours(src); print('ours rc',rc,'%.1fs'%(time.time()-t))
sl=C.c_float(); fl=C.c_float(); dv=C.c_float(); ac=C.c_int()
ms=rw.rw_noise(P(corr),w,h,C.c_float(64),C.c_float(1023),C.byref(sl),C.byref(fl),C.byref(dv),C.byref(ac))
print('residual gain field after our QSC: active %d dev %.2f%%  (fit %.0f ms)  noise %.3f*l+%.2f'%(ac.value,100*dv.value,ms,sl.value,fl.value))
dq=corr.copy(); ms=rw.rw_disp(P(dq),w,h,C.c_float(64),sl,fl,2); print('disparity %.0f ms (2 threads)'%ms)
dd=dq.astype(int)-corr; print('disparity changed %.1f%% of samples, mean|d| %.2f'%(100*(dd!=0).mean(),np.abs(dd).mean()))
src2=src.copy(); src2[:h,:w]=dq
rc2,_,B=ours(src2)
Cc=np.zeros((h,w),np.uint16); ms=rw.rw_conv(P(dq),P(B),P(Cc),w,h,C.c_float(64),2); print('thin stage %.0f ms (2 threads)'%ms)
Cd=np.zeros((h,w),np.uint16); rw.rw_conv(P(corr),P(A),P(Cd),w,h,C.c_float(64),2)
for n,x in (('A',A),('B',B),('C',Cc),('D',Cd)): x.tofile('/tmp/%s_%s.u16'%(tag,n))   # A ours, B + disparity, C + disparity + thin, D + thin
