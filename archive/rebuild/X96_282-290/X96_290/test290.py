import ctypes as C,os,mmap,threading
from pathlib import Path
D=Path(__file__).resolve().parent; lib=C.CDLL(str(D/'guard290_host.so'))
lib.test_acquire.restype=C.c_int;lib.base290.restype=C.c_ulong;lib.test_build.restype=C.c_ulong;lib.test_tab.restype=C.c_ulong
lib.guard_t.argtypes=[C.c_void_p,C.c_void_p,C.c_int,C.c_int];lib.guard_s.argtypes=[C.c_void_p,C.c_void_p,C.c_int];lib.guard_w.argtypes=[C.c_void_p,C.c_void_p,C.c_int]
dl=C.CDLL(None);dl.dlopen.argtypes=[C.c_char_p,C.c_int];dl.dlopen.restype=C.c_void_p;dl.dlclose.argtypes=[C.c_void_p];dl.dlclose.restype=C.c_int;dl.dlsym.argtypes=[C.c_void_p,C.c_char_p];dl.dlsym.restype=C.c_void_p;dl.mprotect.argtypes=[C.c_void_p,C.c_size_t,C.c_int];dl.mprotect.restype=C.c_int
path=str(D/'libgcastartup.so').encode()
assert lib.test_acquire()==-2
# A file mapping masquerading as libgcastartup is not a loaded shared object.
with open(path,'rb') as f:
 with mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ):assert lib.test_acquire()==-2
print('PASS absent + false file mapping ignored')
h=dl.dlopen(path,2);assert h
assert lib.test_acquire()==0;addr=lib.base290();assert addr and lib.test_build()
# Guard's reference must keep the library alive even after the initial owner unloads.
assert dl.dlclose(h)==0;assert C.string_at(addr,4)==b'\x7fELF'
assert lib.test_acquire()==-290
lib.test_release();assert lib.base290()==0;assert lib.test_acquire()==-2
print('PASS temporary reference prevents unload; reentrant guard skips; releases on exit')
h=dl.dlopen(path,2);assert h
assert lib.guard_s(None,None,1)==1 and lib.test_cached()==1
assert lib.guard_t(None,None,1,1100)==0 and lib.test_tab()==0
assert lib.guard_t(None,None,3,1000)==0 and lib.test_tab()==0
assert lib.guard_t(None,None,3,1100)==1 and lib.test_tab()==1
assert lib.guard_t(None,None,1,1100)==1
print('PASS defer sharpness discovery to real shot; no scan needed for unity; cached path works')
p=dl.dlsym(h,b'test_page');assert p and p%4096==0
assert dl.mprotect(p,4096,0)==0
try: assert lib.test_acquire()==-293
finally: assert dl.mprotect(p,4096,3)==0
assert lib.test_acquire()==0;lib.test_release()
print('PASS unreadable page rejected and recovery after protection restored')
assert dl.dlclose(h)==0
h=dl.dlopen(path,2);assert h
assert lib.test_acquire()==0;assert lib.test_cached()==0 and lib.test_tab()==0;lib.test_release()
print('PASS reload invalidates cached installation and table state')
# Concurrent calls never touch stale mappings. A real loader ref spans inspection/use.
errs=[];stop=False
import time

def churn():
 for _ in range(80):
  hh=dl.dlopen(path,2)
  if not hh:errs.append('open');continue
  time.sleep(.0001);dl.dlclose(hh)

def lookup():
 for _ in range(80):
  r=lib.test_acquire()
  if r==0:
   if C.string_at(lib.base290(),4)!=b'\x7fELF':errs.append('magic')
   lib.test_release()
  elif r not in (-2,-290,-291,-292,-293):errs.append(r)
assert dl.dlclose(h)==0
threads=[threading.Thread(target=churn),threading.Thread(target=lookup),threading.Thread(target=lookup)]
for t in threads:t.start()
for t in threads:t.join()
assert not errs,errs
print('PASS 80 load/unload cycles + 160 concurrent lookup attempts')
