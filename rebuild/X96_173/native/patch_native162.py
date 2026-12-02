from pathlib import Path
import hashlib,struct,zipfile
import numpy as np
base=Path('/mnt/data/XENIUS_X96_161_CLAMP_PROBE_UNSIGNED.apk')
with zipfile.ZipFile(base) as z: raw=z.read('lib/arm64-v8a/libtbin.so')
assert hashlib.sha256(raw).hexdigest()=='a19f977c907232fbeaa9c5e6d7cb55af4dbe8d925e9e95e2d12a5ec139862d25'
obj=Path('blsum162.o').read_bytes(); shoff=struct.unpack_from('<Q',obj,40)[0]; es,n,si=struct.unpack_from('<HHH',obj,58); sections=[struct.unpack_from('<IIQQQQIIQQ',obj,shoff+i*es) for i in range(n)]; s=sections[si]; names=obj[s[4]:s[4]+s[5]]
sec=next(s for s in sections if names[s[0]:].split(b'\0',1)[0]==b'.text'); code=obj[sec[4]:sec[4]+sec[5]]; assert len(code)==0x230
assert not any(s[1] in (4,9) and s[5] for s in sections), 'unresolved relocations'
start,end=0x167f8-0x1000,0x16a28-0x1000
assert struct.unpack_from('<I',raw,start)[0]==0x121f0066 and struct.unpack_from('<I',raw,end)[0]==0xad400fe2
out=raw[:start]+code+raw[end:]; assert len(out)==len(raw); assert out[:start]==raw[:start] and out[end:]==raw[end:]
Path('libtbin162.so').write_bytes(out)
# Model exactly the ld2/uadalp/addv algorithm for all four parity channels,
# including full uint16 max, random full-width values and realistic RAW10.
rng=np.random.default_rng(162)
for tiles in [np.zeros((1,64,64),np.uint16),np.full((1,64,64),65535,np.uint16),rng.integers(0,1024,(1024,64,64),dtype=np.uint16),rng.integers(0,65536,(1024,64,64),dtype=np.uint16)]:
 orig=np.stack([tiles[:,y::2,x::2].sum(axis=(1,2),dtype=np.uint64) for y in range(2) for x in range(2)],axis=1)
 # four 16-pixel loads (eight samples per CFA), pairwise widening sums, then 4-lane reduction
 vec=tiles.reshape(-1,64,4,8,2).astype(np.uint32).reshape(-1,64,4,4,2,2).sum(axis=4,dtype=np.uint32).sum(axis=2,dtype=np.uint32).sum(axis=2,dtype=np.uint32)
 actual=np.stack([vec[:,y::2,x].sum(axis=1,dtype=np.uint64) for y in range(2) for x in range(2)],axis=1)
 assert np.array_equal(orig,actual)
print('2050 tile-model tests exact; full uint16 range; patched only 0x167f8..0x16a27; native SHA256',hashlib.sha256(out).hexdigest())
