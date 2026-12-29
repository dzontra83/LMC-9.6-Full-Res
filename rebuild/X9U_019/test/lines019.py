import ctypes,subprocess,sys,os,time,glob,cv2,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); so='/tmp/lines019_x86.so'
subprocess.run(['clang','-O3','-march=native','-ffast-math','-fPIC','-shared','-Wall','-Werror','-Wno-unused-function','-o',so,H+'/../native/lines019.c'],check=True)
L=ctypes.CDLL(so); st=L.Java_X96Lines019_start; sp=L.Java_X96Lines019_step; st.argtypes=[ctypes.c_void_p]*2+[ctypes.c_int64]+[ctypes.c_int]*5; sp.argtypes=[ctypes.c_void_p]*2+[ctypes.c_int]*2
def run(a):
    a=np.ascontiguousarray(a).copy(); h,w,_=a.shape; assert st(None,None,a.ctypes.data,w,h,3,3*w,1)==0; t=time.time(); sp(None,None,0,0); sp(None,None,0,1); t1=time.time(); m=sp(None,None,1,0); n=sp(None,None,2,0)+sp(None,None,2,1); return a,m,n,t1-t,time.time()-t1
