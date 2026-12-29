import ctypes,subprocess,os,time,sys
import numpy as np
H=os.path.dirname(os.path.abspath(__file__)); so='/tmp/grid020_x86.so'
subprocess.run(['clang','-O3','-march=native','-ffast-math','-fPIC','-shared','-Wall','-Wno-unused-function','-o',so,H+'/../native/grid020.c'],check=True)
L=ctypes.CDLL(so); st=L.Java_X96Grid020_start; sp=L.Java_X96Grid020_step; ra=L.Java_X96Grid020_ratio; st.argtypes=[ctypes.c_void_p]*2+[ctypes.c_int64]+[ctypes.c_int]*5; sp.argtypes=[ctypes.c_void_p]*2+[ctypes.c_int]*2; ra.argtypes=[ctypes.c_void_p]*2+[ctypes.c_int]*3
sh=L.Java_X96Grid020_sharpen; sh.argtypes=[ctypes.c_void_p]*2+[ctypes.c_int]*2
def sharpen(a,power=120):
    a=np.ascontiguousarray(a).copy(); h,w,_=a.shape; assert st(None,None,a.ctypes.data,w,h,3,3*w,1)==0; t=time.time(); sh(None,None,power,-1); sh(None,None,power,1); sh(None,None,power,0); return a,time.time()-t
def run(a,apply=True):
    a=np.ascontiguousarray(a).copy(); h,w,_=a.shape; assert st(None,None,a.ctypes.data,w,h,3,3*w,1)==0; t=time.time(); sp(None,None,0,0); sp(None,None,0,1); m=sp(None,None,1,0); t1=time.time(); n=sp(None,None,2,1)+sp(None,None,2,0) if apply else 0
    r=np.array([[[ra(None,None,k,y,x) for x in range(w//256)] for y in range(h//256)] for k in range(4)])/100; return a,m,n,r,t1-t,time.time()-t1
