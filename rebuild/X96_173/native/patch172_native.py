from pathlib import Path
import zipfile,struct,hashlib,numpy as np
base='/mnt/data/XENIUS_X96_171_ER_PEDESTAL_NEON_UNSIGNED.apk'
with zipfile.ZipFile(base) as z: b=bytearray(z.read('lib/arm64-v8a/libtbin.so'))
assert b==Path('../171/libtbin171.so').read_bytes()
obj=Path('min172.o').read_bytes(); shoff=struct.unpack_from('<Q',obj,40)[0]; es,n,si=struct.unpack_from('<HHH',obj,58); sec=[struct.unpack_from('<IIQQQQIIQQ',obj,shoff+i*es) for i in range(n)]; s=sec[si]; names=obj[s[4]:s[4]+s[5]]; s=next(s for s in sec if names[s[0]:].split(b'\0',1)[0]==b'.text'); code=obj[s[4]:s[4]+s[5]]
assert len(code)==0x148 and not any(s[1] in (4,9) and s[5] for s in sec)
start=0x169e0-0x1000; entry=0x16b00-0x1000
assert b[start:start+68]==struct.pack('<I',0xd503201f)*17
assert struct.unpack_from('<10I',b,entry)==(0x2a1f03f1,0x52800020,0xbc607963,0xbc71d964,0x1e242060,0x1a805231,0x91000400,0xeb00019f,0x54ffff41,0x17ffffe9)
b[start:start+68]=code[:68]; b[entry:entry+40]=code[0x120:];Path('libtbin172.so').write_bytes(b)
# Tile sums have integral 1/1024 DN precision, nonnegative finite values.
# Validate earliest tie, arbitrary tail sizes, sentinel-marked entries, and repeated removal.
rng=np.random.default_rng(172); sentinel=np.float32(1e30); tested=0
for n in (2,3,4,5,7,8,9,127,128,129,12065,12192,12288):
 for i in range(16):
  arr=rng.integers(0,262140*1024,n).astype(np.float32)/np.float32(1024)
  if i%4==0:arr[:]=64
  if i%4==1:arr[::3]=0
  if i%4==2:arr[::2]=sentinel
  if i%4==3:arr[:n//2]=sentinel
  orig=arr.copy();alt=arr.copy()
  for _ in range(min(n,max(8,n//100))):
   a=int(np.argmin(orig));q=n//4*4
   m=min(float(alt[:q].reshape(-1,4).min(axis=0).min()) if q else float(sentinel),float(alt[q:].min()) if q<n else float(sentinel)); c=int(np.flatnonzero(alt==m)[0]);assert a==c
   orig[a]=alt[c]=sentinel;tested+=1
print('Exact first-minimum selections:',tested,'native sha256:',hashlib.sha256(b).hexdigest())
