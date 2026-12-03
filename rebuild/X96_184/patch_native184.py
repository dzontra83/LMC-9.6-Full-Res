from pathlib import Path
from dex import Dex
import zipfile, hashlib, zlib,struct,sys
base=Path(sys.argv[1]); out=Path(__file__).resolve().parent
assert hashlib.file_digest(base.open('rb'),'sha256').hexdigest()=='50cea2eca1e23af177ee89c3a3a548b834a8a65a292bbd90733d9068f8db4b17'
for name in ['classes.dex','classes2.dex']:
 b=bytearray(zipfile.ZipFile(base).read(name)); p=out/(name.replace('.dex','_183.dex'));p.write_bytes(b);d=Dex(str(p));
 def mi(n):return next(i for i in d.code if d.mname(i)==n)
 def method(n):return next(i for i in range(len(d.methods)) if d.mname(i)==n)
 def patch(i,pc,words):struct.pack_into('<%dH'%len(words),b,d.code[i]+16+pc*2,*words)
 if name=='classes.dex':
  i=mi('Limw;->onRescore(I[J[F)[F'); w=d.insns(i)[-1];print(d.dis(i).splitlines()[25:55]);assert w[62]&255==0x4b and w[85]&255==0x28
  # Missing cache entry: preserve native score for that exact frame. If native has sentinel it stays unknown.
  patch(i,62,[0x44|2<<8,10|7<<8,0x4b|2<<8,1|7<<8,0x29,90-66]+[0]*18)
 else:
  i=mi('Ltbt;->w(Lpro;Lcom/google/googlex/gcam/GyroSampleVector;Ljava/util/Map;Lpnx;)Lcom/google/googlex/gcam/FrameMetadata;');w=d.insns(i)[-1]
  assert w[1741]&255==0x71 and 'BuildNoisePairs' in d.mname(w[1742]); assert w[1757]&255==0x1a and d.strings[w[1758]]=='noise'
  pair=method('Landroid/util/Pair;->create(Ljava/lang/Object;Ljava/lang/Object;)Landroid/util/Pair;')
  patch(i,1741,[0x2071,pair,3|2<<4]);patch(i,1757,[0x07|11<<8|5<<12,0])
 b[12:32]=hashlib.sha1(b[32:]).digest();struct.pack_into('<I',b,8,zlib.adler32(b[12:])&0xffffffff)
 path=out/name.replace('.dex','_184.dex');path.write_bytes(b);new=Dex(str(path));assert set(new.code)==set(d.code);changed=[k for k in d.code if d.insns(k)!=new.insns(k)];assert changed==[i],changed
 print(name,'changed only',d.mname(i));print('\n'.join(l for l in new.dis(i).splitlines() if l.strip().split(':')[0].isdigit() and (62<=int(l.strip().split(':')[0])<=90 if name=='classes.dex' else 1741<=int(l.strip().split(':')[0])<=1764)))
