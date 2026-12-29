#!/usr/bin/env python3
"""X96_502 in GCam's own library (unicorn): the two values land where GCam reads them, what its vignette does and in which light, what the bias of 20 does to its brightness target.   python3 gcam502.py libgcastartup.so"""
import math,struct,sys
from unicorn import *
from unicorn.arm64_const import *
from pathlib import Path
b=Path(sys.argv[1]).read_bytes()
u=Uc(UC_ARCH_ARM64,UC_MODE_ARM); u.ctl_set_cpu_model(UC_CPU_ARM64_MAX); u.mem_map(0,0xa000000); ph=struct.unpack_from('<Q',b,32)[0]; dyn={}
for i in range(struct.unpack_from('<H',b,56)[0]):
    t,f,o,v,p,fs,ms,al=struct.unpack_from('<IIQQQQQQ',b,ph+56*i)
    if t==1: u.mem_write(v,b[o:o+fs])
    if t==2: dyn=dict(struct.unpack_from('<QQ',b,o+16*k) for k in range(fs//16))
if 7 in dyn:
    for k in range(dyn.get(8,0)//24):
        r,i,a=struct.unpack('<QQq',u.mem_read(dyn[7]+24*k,24))
        if i==1027: u.mem_write(r,struct.pack('<q',a))
u.mem_map(0x20000000,0x400000); u.mem_map(0x30000000,0x8000000); u.mem_map(0x60000000,0x1000); u.reg_write(UC_ARM64_REG_CPACR_EL1,3<<20)
heap=[0x31000000]
u.mem_map(0x61000000,0x10000); imp={}
def cstr(a): return bytes(b[a:b.index(b'\0',a)]).decode('latin1')
sym,st=dyn[6],dyn[5]
def name(i): nm,=struct.unpack_from('<I',b,sym+24*i); return cstr(st+nm)
idx={}
for tab,n in ((dyn.get(23),dyn.get(2,0)//24),(dyn.get(7),dyn.get(8,0)//24)):
    for k in range(n):
        r,i,a=struct.unpack('<QQq',u.mem_read(tab+24*k,24)); t=i&0xffffffff
        if t in (1026,1025,257) and i>>32:
            nm=name(i>>32); v,=struct.unpack_from('<Q',b,sym+24*(i>>32)+8)
            if v: u.mem_write(r,struct.pack('<Q',v+a)); continue
            if nm not in idx: idx[nm]=0x61000000+16*len(idx); imp[idx[nm]]=nm
            u.mem_write(r,struct.pack('<Q',idx[nm]))
tls={}
def ext(uc,addr,size,d):
    n=imp.get(addr); X=lambda i:uc.reg_read(UC_ARM64_REG_X0+i); R=lambda v:uc.reg_write(UC_ARM64_REG_X0,v&(2**64-1))
    if n in('malloc',): p=heap[0]; heap[0]+=(X(0)+31)&~15; R(p)
    elif n in('calloc',): p=heap[0]; heap[0]+=(X(0)*X(1)+31)&~15; R(p)
    elif n=='posix_memalign': p=(heap[0]+X(1)-1)&~(X(1)-1); heap[0]=p+((X(2)+31)&~15); uc.mem_write(X(0),struct.pack('<Q',p)); R(0)
    elif n in('free',): pass
    elif n in('memcpy','memmove','__memcpy_chk','__memmove_chk'): X(2) and uc.mem_write(X(0),bytes(uc.mem_read(X(1),X(2))))
    elif n in('memset','__memset_chk'): X(2) and uc.mem_write(X(0),bytes([X(1)&255])*X(2))
    elif n in('strlen','__strlen_chk'): q=X(0); k=0
    elif n=='memcmp': A,B=bytes(uc.mem_read(X(0),X(2))) if X(2) else b'',bytes(uc.mem_read(X(1),X(2))) if X(2) else b''; R((A>B)-(A<B))
    elif n=='bcmp': A,B=bytes(uc.mem_read(X(0),X(2))) if X(2) else b'',bytes(uc.mem_read(X(1),X(2))) if X(2) else b''; R(A!=B)
    elif n and n.startswith('pthread'): R(0)
    elif n in('powf','logf','expf','log2f','exp2f'): q=lambda r: struct.unpack('<f',struct.pack('<I',uc.reg_read(r)&0xffffffff))[0]; x,y=q(UC_ARM64_REG_S0),q(UC_ARM64_REG_S1); z={'powf':lambda:x**y if x>0 else 0.,'logf':lambda:math.log(x),'expf':lambda:math.exp(x),'log2f':lambda:math.log2(x),'exp2f':lambda:2.**x}[n](); uc.reg_write(UC_ARM64_REG_S0,struct.unpack('<I',struct.pack('<f',z))[0])
    else: print('   import',n,'called from',hex(uc.reg_read(UC_ARM64_REG_X30))); R(0)
    if n in('strlen','__strlen_chk'):
        while uc.mem_read(q+k,1)[0]: k+=1
        R(k)
    uc.reg_write(UC_ARM64_REG_PC,uc.reg_read(UC_ARM64_REG_X30))
u.hook_add(UC_HOOK_CODE,ext,begin=0x61000000,end=0x6100ffff)
def call(a,*x,f=(),maxn=3000000):
    for i in range(8): u.reg_write(UC_ARM64_REG_X0+i,x[i] if i<len(x) else 0)
    for i,v in enumerate(f): u.reg_write(UC_ARM64_REG_S0+i,struct.unpack('<I',struct.pack('<f',v))[0])
    u.reg_write(UC_ARM64_REG_SP,0x20300000); u.reg_write(UC_ARM64_REG_X30,0x60000000); u.reg_write(UC_ARM64_REG_TPIDR_EL0,0x20000000); u.emu_start(a,0x60000000,count=maxn); return struct.unpack('<f',struct.pack('<I',u.reg_read(UC_ARM64_REG_S0)&0xffffffff))[0]
# operator new / delete, so no allocator is needed
def hook(uc,addr,size,d):
    if addr==0x5faed04: n=uc.reg_read(UC_ARM64_REG_X0); uc.reg_write(UC_ARM64_REG_X0,heap[0]); heap[0]+=(n+31)&~15; uc.reg_write(UC_ARM64_REG_PC,uc.reg_read(UC_ARM64_REG_X30))
    elif addr==0x5faeddc: uc.reg_write(UC_ARM64_REG_PC,uc.reg_read(UC_ARM64_REG_X30))
for a in (0x5faed04,0x5faeddc): u.hook_add(UC_HOOK_CODE,hook,begin=a,end=a)
def mem(a,n): return struct.unpack('<%df'%n,bytes(u.mem_read(a,4*n)))

bad=0
def ok(w,g,m=''):
    global bad; bad+=not g; print('%s %s%s'%('ok   ' if g else 'WRONG',w,m and ': '+str(m)),flush=True)
J='Java_com_google_googlex_gcam_GcamModuleJNI_'; S={}
n=(dyn[5]-sym)//24 if dyn[5]>sym else 0
for k in range(1,400000):
    nm,inf,oth,shn,val,sz=struct.unpack_from('<IBBHQQ',b,sym+24*k)
    if 24*k>=st-sym>0 or nm>0x3000000: break
    if val:
        t=cstr(st+nm)
        if t.startswith(J): S[t[len(J):]]=val
F=0x30000000
u.mem_write(F,b'\xff'*0x400); call(S['ShotParams_1extra_1finish_1vignetting_1enabled_1set'],0,0,F,0,0); d=[i for i in range(0x400) if u.mem_read(F+i,1)[0]!=0xff]; ok('vignette switch: one byte of ShotParams, 0x1e6, becomes 0',d==[0x1e6] and u.mem_read(F+0x1e6,1)[0]==0)
u.mem_write(F,b'\xff'*0x100); call(S['AeShotParams_1general_1brightness_1preference_1set'],0,0,F+8,0,f=(20.,)); d=[i for i in range(0x100) if u.mem_read(F+i,1)[0]!=0xff]; ok('bias: 20.0 at 0x5c of AeShotParams, nothing else',d==[0x5c,0x5d,0x5e,0x5f] and mem(F+0x5c,1)==(20.,))
for lit in (0,1): u.mem_write(F,b'\0'*0x100); u.mem_write(F+0x5c,struct.pack('<f',20.)); O=F+0x1000; u.mem_write(O,b'\0'*0x80); u.mem_write(F+0x2000,b'\0'*0x800)
u.reg_write(UC_ARM64_REG_X8,O)
def raw(a,z,**r):
    for k,v in r.items(): u.reg_write(globals()['UC_ARM64_REG_'+k],v if k[0]=='X' else struct.unpack('<I',struct.pack('<f',v))[0])
    u.reg_write(UC_ARM64_REG_SP,0x20300000); u.emu_start(a,z,count=2000000)
sr=lambda k: struct.unpack('<f',struct.pack('<I',u.reg_read(globals()['UC_ARM64_REG_'+k])&0xffffffff))[0]
raw(0x4e0f864,0x4e0f8bc,X0=F+0x2000,X1=F,X8=O,X30=0x60000000); ok('GCam copies it into its exposure run (0x30, printed as long_ae_brightness_bias)',mem(O+0x30,1)==(20.,))
T={}
for t in (90,115,130,150): raw(0x4e14034,0x4e14088,S10=20.,S13=float(t)); T[t]=sr('S10')
ok('target of the long exposure with 20',all(12<v-k<25 for k,v in T.items()),' '.join('%d -> %.1f'%q for q in T.items()))
D=struct.unpack_from('<2f',b,0x6a8500)
def s(l,x=3.): u.mem_write(F,b'\0'*0x400); u.mem_write(F+0x110,struct.pack('<2f',*D)); return call(0x54b483c,F,f=(l,x)),sr('S1')
v={l:s(l) for l in (5,2,0.01,0,-1,-2,-3,-3.9,-5,-7)}; ok('strength by light: 1 (nothing) from log scene brightness 0 up',all(v[l][0]==1 for l in (5,2,.01,0)) and all(v[l][0]<1 for l in v if l<0),' '.join('%g: %.2f'%(l,q[0]) for l,q in v.items()))
W,H=64,48; O=F+0x4000
def shape(q,p):
    u.mem_write(O,b'\0'*0x100); u.reg_write(UC_ARM64_REG_X8,O); r=call(0x5e4bf4c,W|H<<32,f=(q,p)); g=struct.unpack('<Q',u.mem_read(O+0x18,8))[0]; return [[mem(g+4*(x*struct.unpack('<Q',u.mem_read(O+0x30,8))[0]+y*struct.unpack('<Q',u.mem_read(O+0x48,8))[0]),1)[0] for x in (32,40,48,56,63)] for y in (24,47)]
q,p=v[-3.9]; g=shape(q,p); want=[[1-(1-q)*math.hypot((x+.5-W/2)/math.hypot(W/2,H/2),(y+.5-H/2)/math.hypot(W/2,H/2))**p for x in (32,40,48,56,63)] for y in (24,47)]
ok('its shape: 1 - (1 - s) r^2.9',max(abs(a-c) for i,j in zip(g,want) for a,c in zip(i,j))<2e-4,'corner at -3.9: %.2f stops'%math.log2(g[1][4]))
print('ALL OK' if not bad else 'WRONG: %d'%bad); sys.exit(bad!=0)
