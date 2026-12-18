#!/usr/bin/env python3
import hashlib,zlib,struct as s,zipfile,copy,sys,subprocess
from pathlib import Path
BASE,OUT=map(Path,sys.argv[1:3]);D=Path(__file__).resolve().parent
assert hashlib.file_digest(BASE.open('rb'),'sha256').hexdigest()=='3d888ae996094ff01b1e7764e6657fcce394aa4cdd89a677c6ac45105ed3b560'
def sha(b):return hashlib.sha256(b).hexdigest()
# Build native code as a self-contained, PIC, relocation-free function pair.
subprocess.run(['clang','--target=aarch64-linux-android','-Os','-fPIC','-ffreestanding','-fno-stack-protector','-mno-outline-atomics','-fvisibility=hidden','-c',str(D/'bright291.c'),'-o',str(D/'bright291.o')],check=True)
subprocess.run(['ld.lld','-shared','-Bsymbolic','--no-undefined',str(D/'bright291.o'),'-o',str(D/'bright291.so')],check=True)
def sections(b):
 assert b[:6]==b'\x7fELF\x02\x01';off=s.unpack_from('<Q',b,40)[0];sz,n,i=s.unpack_from('<HHH',b,58);assert sz==64
 rows=[s.unpack_from('<IIQQQQIIQQ',b,off+64*j) for j in range(n)];t=rows[i];names=b[t[4]:t[4]+t[5]]
 return {names[x[0]:names.index(b'\0',x[0])].decode():x for x in rows if x[0]}
def symbol(b,name):
 sec=sections(b);sy=sec['.dynsym'];st=sec['.dynstr']
 for p in range(sy[4],sy[4]+sy[5],24):
  nm,info,other,idx,va,size=s.unpack_from('<IBBHQQ',b,p);q=st[4]+nm
  if b[q:b.index(0,q)].decode()==name:return va,size,idx
 raise ValueError(name)
newlib=(D/'bright291.so').read_bytes();sec=sections(newlib);assert not any(t[1] in (4,9) and t[5] for n,t in sec.items())
tx=sec['.text'];code=newlib[tx[4]:tx[4]+tx[5]];sym='Java_TemporalBinning_00024N_lf';entry,_,_=symbol(newlib,sym);delta=4+entry-tx[3];assert 0<delta<4096 and delta%4==0
with zipfile.ZipFile(BASE) as z:
 (D/'base.dex').write_bytes(z.read('classes5.dex'));lib=z.read('lib/arm64-v8a/libtbin.so')
import dex291
newdex=dex291.build()
va,size,idx=symbol(lib,sym);tx=sections(lib)['.text'];off=va-tx[3]+tx[4];assert va==0x298e0 and size==780 and len(code)+4<=size and lib[off:off+4]==bytes.fromhex('fd7bbba9')
newnative=bytearray(lib);newnative[off:off+size]=s.pack('<I',0x14000000|delta//4)+code+b'\x1f\x20\x03\xd5'*((size-4-len(code))//4);assert len(newnative)==len(lib) and lib[:off]==newnative[:off] and lib[off+size:]==newnative[off+size:]
(D/'libtbin291.so').write_bytes(newnative);(D/'new.dex').write_bytes(newdex)
# Reuse only the archive alignment and raw-copy helpers from the prior build.
exec((D/'build_x96_284.py').read_text().split('def header(z,i):',1)[1].split('with zipfile.ZipFile(BASE) as a:',1)[0].join(['def header(z,i):','']))
new={'classes5.dex':newdex,'lib/arm64-v8a/libtbin.so':newnative}
with zipfile.ZipFile(BASE) as a:
 with zipfile.ZipFile(OUT,'w',allowZip64=False,compresslevel=6) as z:
  for entry in a.infolist():
   i=copy.copy(entry);i._compresslevel=6
   if i.filename in new:header(z,i);z.writestr(i,new[i.filename])
   else:copyraw(z,a,i,entry)
with zipfile.ZipFile(BASE) as a,zipfile.ZipFile(OUT) as z,OUT.open('rb') as f:
 assert z.testzip() is None and a.namelist()==z.namelist()
 for i in z.infolist():
  name=i.filename
  if name in new:assert z.read(name)==new[name]
  else:assert a.read(name)==z.read(name),name
  if i.compress_type==0:
   f.seek(i.header_offset+26);n,e=s.unpack('<HH',f.read(4));assert (i.header_offset+30+n+e)%(16384 if name.startswith('lib/') else 4)==0,name
 print('ZIP CRC & byte comparison PASS:',len(z.namelist()),'entries; only',list(new),'changed')
print('APK SHA256',hashlib.file_digest(OUT.open('rb'),'sha256').hexdigest())
