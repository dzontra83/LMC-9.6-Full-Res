#!/usr/bin/env python3
"""X300U-only native linkage hotfix, exact X96_283 base. No DEX or tuning edits."""
import sys, struct as s, hashlib, zipfile, copy, subprocess
from pathlib import Path
D=Path(__file__).resolve().parent
BASE,OUT=map(Path,sys.argv[1:3])
# Seven ARMv8.1 LSE routines in atomics284.S, compiled for ARM64 Android.
NAMES=['__aarch64_cas8_acq_rel','__aarch64_ldadd4_acq_rel','__aarch64_cas4_acq_rel','__aarch64_swp1_acq','__aarch64_swp4_acq_rel','__aarch64_swp4_acq','__aarch64_ldadd8_acq_rel']
EXPECTED={'libtbin.so':'2e6e62307b3fe37605de3bce0885961d6f195e024f5f470d15619c664090979b','libx96cfa187.so':'90df1031311ee45d7d4781e5c05950f96c2270c5892685dedd12bb5445f2d050'}
def sha(b):return hashlib.sha256(b).hexdigest()
def sections(b):
 assert b[:6]==b'\x7fELF\x02\x01' and s.unpack_from('<H',b,18)[0]==183
 shoff=s.unpack_from('<Q',b,40)[0]; entsz,n,si=s.unpack_from('<HHH',b,58);assert entsz==64
 rows=[s.unpack_from('<IIQQQQIIQQ',b,shoff+i*64) for i in range(n)]
 tab=rows[si];names=b[tab[4]:tab[4]+tab[5]]
 return {names[x[0]:names.index(b'\0',x[0])].decode():(i,shoff+i*64,x) for i,x in enumerate(rows) if x[0]}
obj=D/'atomics284.o';subprocess.run(['clang','--target=aarch64-linux-android','-c',str(D/'atomics284.S'),'-o',str(obj)],check=True)
b=obj.read_bytes();tx=sections(b)['.text'][2];code=b[tx[4]:tx[4]+tx[5]];assert len(code)==112
slots=dict(zip(NAMES,[code[i:i+16] for i in range(0,len(code),16)]))
def fix(b,name):
 assert sha(b)==EXPECTED[name],(name,sha(b));orig=b;b=bytearray(b);sec=sections(b)
 pi,_,plt=sec['.plt'];_,rh,rel=sec['.rela.plt'];_,_,sym=sec['.dynsym'];_,_,st=sec['.dynstr'];_,_,dyn=sec['.dynamic']
 syms=[]
 for i in range(sym[5]//24):
  off=sym[4]+i*24;nm,info,other,idx,val,size=s.unpack_from('<IBBHQQ',b,off);p=st[4]+nm
  syms.append((bytes(b[p:b.index(0,p)]).decode(),off,idx,val,size))
 expected=set(x[0] for x in syms[1:] if x[2]==0);assert expected and expected<=set(slots)
 assert plt[5]==32+16*(rel[5]//24)
 # Every PLT relocation must correspond to one known atomic routine. No external data references.
 fixed=set()
 for j in range(rel[5]//24):
  off=rel[4]+24*j;got,info,add=s.unpack_from('<QQq',b,off);idx=info>>32;assert info&0xffffffff==1026 and add==0
  nm,so,si,sv,ss=syms[idx];assert nm in slots and si==0 and sv==0
  po=plt[4]+32+16*j;va=plt[3]+32+16*j
  # Validate existing PLT ldr x17, [x16, #imm] is the correct GOT slot.
  ins=s.unpack_from('<I',b,po+4)[0];assert ins&0xffc003ff==0xf9400211 and ((ins>>10)&0xfff)*8==got%4096
  b[po:po+16]=slots[nm];fixed.add(nm)
  # Define symbol as hidden function in the same executable slot (no runtime resolution needed).
  old_name=s.unpack_from('<I',b,so)[0];s.pack_into('<IBBHQQ',b,so,old_name,0x12,2,pi,va,16)
  b[off:off+24]=b'\0'*24
 assert fixed==expected,(fixed,expected)
 # Drop the now-unused PLT relocation tags; leave all ordinary RELATIVE relocations intact.
 ds=[s.unpack_from('<qQ',b,i) for i in range(dyn[4],dyn[4]+dyn[5],16)];assert {2,3,20,23}<={x[0] for x in ds}
 assert dict(ds)[2]==rel[5] and dict(ds)[23]==rel[3]
 keep=[x for x in ds if x[0] not in (0,2,3,20,23)];new=b''.join(s.pack('<qQ',*x) for x in keep);b[dyn[4]:dyn[4]+dyn[5]]=new+b'\0'*(dyn[5]-len(new))
 s.pack_into('<Q',b,rh+32,0) # section sh_size (no PLT relocations)
 if '.rela.dyn' in sec:
  rd=sec['.rela.dyn'][2];assert b[rd[4]:rd[4]+rd[5]]==orig[rd[4]:rd[4]+rd[5]]
 assert len(b)==len(orig)
 (D/('fixed_'+name)).write_bytes(b)
 print(name,'resolved',len(fixed),'atomic symbols;',sha(b));return bytes(b)
def header(z,i):
 ex=i.extra;off=0;kept=bytearray()
 while off<len(ex):
  tag,n=s.unpack_from('<HH',ex,off);end=off+4+n;assert end<=len(ex)
  if tag!=0xd935:kept+=ex[off:end]
  off=end
 i.extra=bytes(kept)
 if i.compress_type==0:
  start=z.fp.tell()+30+len(i._encodeFilenameFlags()[0])+len(i.extra);align=16384 if i.filename.startswith('lib/') else 4
  if start%align:
   pad=(-start-4)%align;i.extra+=s.pack('<HH',0xd935,pad)+b'\0'*pad

def copyraw(z,a,i,entry):
 assert entry.flag_bits==0 and i.flag_bits==0
 a.fp.seek(entry.header_offset+26);n,e=s.unpack('<HH',a.fp.read(4));a.fp.seek(entry.header_offset+30+n+e)
 header(z,i);i.header_offset=z.fp.tell();z.fp.write(i.FileHeader(False));remaining=entry.compress_size
 while remaining:
  chunk=a.fp.read(min(remaining,4*1024*1024));assert chunk;z.fp.write(chunk);remaining-=len(chunk)
 z.filelist.append(i);z.NameToInfo[i.filename]=i;z.start_dir=z.fp.tell();z._didModify=True
with zipfile.ZipFile(BASE) as a:
 new={'lib/arm64-v8a/'+n:fix(a.read('lib/arm64-v8a/'+n),n) for n in EXPECTED}
 with zipfile.ZipFile(OUT,'w',allowZip64=False,compresslevel=6) as z:
  for entry in a.infolist():
   i=copy.copy(entry);i._compresslevel=6
   if i.filename in new:header(z,i);z.writestr(i,new[i.filename])
   else:copyraw(z,a,i,entry)
with zipfile.ZipFile(BASE) as a,zipfile.ZipFile(OUT) as z,OUT.open('rb') as f:
 assert z.testzip() is None and a.namelist()==z.namelist()
 changed=[]
 for i in z.infolist():
  name=i.filename;old=a.getinfo(name)
  if (i.CRC,i.file_size)!=(old.CRC,old.file_size):changed.append(name)
  if name in new:assert z.read(name)==new[name]
  else:assert a.read(name)==z.read(name),name
  if i.compress_type==0:
   f.seek(i.header_offset+26);n,e=s.unpack('<HH',f.read(4));assert (i.header_offset+30+n+e)%(16384 if name.startswith('lib/') else 4)==0,name
 assert set(changed)==set(new),changed
 print('ZIP CRC/byte comparison PASS, entries',len(z.namelist()),'only changed',changed)
print('APK SHA256',hashlib.file_digest(OUT.open('rb'),'sha256').hexdigest())
