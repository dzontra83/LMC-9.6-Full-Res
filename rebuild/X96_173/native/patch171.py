from pathlib import Path
import hashlib,struct,zipfile,random
base=Path('/mnt/data/XENIUS_X96_170_REAR_MILK_CONFIG_UNSIGNED.apk')
with zipfile.ZipFile(base) as z: raw=z.read('lib/arm64-v8a/libtbin.so')
assert hashlib.sha256(raw).hexdigest()=='93294d6bfe1ae6edc4a82a7c50c222eec30d86a3c88e94fc34a39312490d4dd6'
obj=Path('pedestal171.o').read_bytes(); shoff=struct.unpack_from('<Q',obj,40)[0]; es,n,si=struct.unpack_from('<HHH',obj,58); sections=[struct.unpack_from('<IIQQQQIIQQ',obj,shoff+i*es) for i in range(n)]; s=sections[si]; names=obj[s[4]:s[4]+s[5]]
s=next(s for s in sections if names[s[0]:].split(b'\0',1)[0]==b'.text'); code=obj[s[4]:s[4]+s[5]]
assert not any(s[1] in (4,9) and s[5] for s in sections)
start=0x1687c-0x1000; entry=0x17058-0x1000; assert start+len(code)<=0x16a28-0x1000
assert raw[start:start+len(code)]==struct.pack('<I',0xd503201f)*(len(code)//4)
assert struct.unpack_from('<I',raw,entry)[0]==0x14000005
branch=0x14000000|(((0x1687c-0x17058)//4)&0x3ffffff)
b=bytearray(raw); b[start:start+len(code)]=code; struct.pack_into('<I',b,entry,branch)
assert len(b)==len(raw)
assert b[:start]==raw[:start] and b[start+len(code):entry]==raw[start+len(code):entry] and b[entry+4:]==raw[entry+4:]
Path('libtbin171.so').write_bytes(b)
M=0xffffffff; A=1664525; B=1013904223
av=[0x19660d,0x17385ca9,0xaf490a95,0x0979e791];bv=[0x3c6ef35f,0x47502932,0xd1ccf6e9,0xaaf95334]
def scalar(row,ip,r):
 out=[]
 for i,v in enumerate(row):
  if ip[i%2] and v<1023:
   r=(r*A+B)&M; v=max(0,v-((ip[i%2]+(r>>16))>>16))
  out.append(v)
 return out,r
def simd(row,ip,r):
 out=[]
 for j in range(0,len(row),4):
  v=row[j:j+4]
  if all(ip) and max(v)<1023:
   rr=[(r*a+b)&M for a,b in zip(av,bv)];r=rr[-1]
   out.extend(max(0,x-((ip[i%2]+(rr[i]>>16))>>16)) for i,x in enumerate(v))
  else:
   v,r=scalar(v,ip,r);out.extend(v)
 return out,r
rng=random.Random(171); tested=0; rs=rv=0x9e3779b9
for i in range(2048):
 ip=[rng.choice([0,1,32768,65536,196608,rng.randint(0,196608)]) for _ in range(2)] if i%4==0 else [rng.randint(1,196608) for _ in range(2)]
 n=8192 if i<32 else 256
 row=[rng.randrange(1023 if i%3==0 else 65536 if i%3==1 else 1030) for _ in range(n)]
 a,rs=scalar(row,ip,rs); b2,rv=simd(row,ip,rv);assert a==b2 and rs==rv,(i,ip);tested+=n
for r in [0,1,M,0x9e3779b9]:
 for ip in [(0,0),(0,196608),(196608,0),(1,1),(196608,196608),(32768,65535)]:
  for row in [[0,1,2,3],[1022,1023,65535,64],[1023]*4,[65535]*4,[64]*8192]:
   assert scalar(row,ip,r)==simd(row,ip,r);tested+=len(row)
print('Integer model exact:',tested,'pixels, including seed equality; native sha',hashlib.sha256(b).hexdigest())
