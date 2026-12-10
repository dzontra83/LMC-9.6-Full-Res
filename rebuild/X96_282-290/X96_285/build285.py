#!/usr/bin/env python3
"""Reproducible exact-X96_284 patch. Requires clang, ld.lld, llvm-objcopy."""
import sys,hashlib,struct as s,zlib,zipfile,copy,subprocess
from pathlib import Path
D=Path(__file__).resolve().parent
BASE,OUT=map(Path,sys.argv[1:3])
sha=lambda b:hashlib.sha256(b).hexdigest()
assert hashlib.file_digest(BASE.open('rb'),'sha256').hexdigest()=='fc17f01e8a23a6c2402e14632eb0c2ebfa10247a54b8f1ce0d953558f049dbc3'
def dex(b):
 assert sha(b)=='e607b8e3d9bd71affe943b70612f078d3133f4b041cb8486e3b04ef295f5e855'
 b=bytearray(b);co=0x6cf0
 assert s.unpack_from('<HHHHII',b,co)==(18,2,5,1,0,136)
 w=list(s.unpack_from('<136H',b,co+16));old=w[:]
 assert w[23:29]==[0x000a,0x0038,5,0x3112,0x1033,0x006a]
 # Preserve mode in previously unused v8; existing gate permits only ER (0) and GR1 (3).
 w[23]=0x080a;w[24]=0x0838;w[27]=0x1833
 # v14 stride sign is an internal dispatch flag, set only after all original bounds checks.
 # For ER positive stride; for GR1 negative. Dispatcher chooses new code only at UW dimensions.
 # All native return values are logged (including 0 or negative) for device diagnostics.
 tail=[0x0838,3,0xee7b]+old[103:111]+[0x1071,0x01d7,0x0002,0x020c,0x011a,0x03ed,0x206e,0x01d0,0x0021,0x000c,0x1071,0x00cd,0x0000]
 assert len(tail)<=30;w[103:133]=tail+[0]*(30-len(tail))
 assert len(w)==136 and w[133:]==old[133:] and w[29:103]==old[29:103]
 s.pack_into('<136H',b,co+16,*w)
 # Keep DEX string size and ordering: only version digits change; verify no adjacent ordering violation.
 a=b'X96_283 RAW_COLUMN phases mask=';n=b'X96_283 RAW_COLUMN v285 result=';assert b.count(a)==1
 si=0x03ed;sid=s.unpack_from('<I',b,60)[0];count=s.unpack_from('<I',b,56)[0]
 def string(i):
  p=s.unpack_from('<I',b,sid+4*i)[0]
  while b[p]&128:p+=1
  p+=1;return bytes(b[p:b.index(0,p)])
 assert string(si)==a and string(si-1)<n<string(si+1),(string(si-1),string(si+1))
 b=b.replace(a,n);b[12:32]=hashlib.sha1(b[32:]).digest();s.pack_into('<I',b,8,zlib.adler32(b[12:])&0xffffffff)
 assert hashlib.sha1(b[32:]).digest()==b[12:32]
 print('DEX in-place gate + native call + diagnostic log PASS, same code size and try range')
 return bytes(b)
def elf(b):
 assert sha(b)=='6b45374b97e119e589207cc6724e9b1cb75e979e650e95e8e49c5b20d4be1093'
 subprocess.run(['clang','--target=aarch64-linux-android29','-O3','-fPIC','-ffreestanding','-fno-builtin','-fno-stack-protector','-nostdlib','-c',str(D/'local285.c'),'-o',str(D/'local285.o')],check=True)
 subprocess.run(['ld.lld','-T',str(D/'local285.ld'),'--no-undefined','-e','dispatch285','-o',str(D/'local285.elf'),str(D/'local285.o')],check=True)
 subprocess.run(['llvm-objcopy','-O','binary','--only-section=.text',str(D/'local285.elf'),str(D/'local285.bin')],check=True)
 code=(D/'local285.bin').read_bytes();assert 0<len(code)<=0x28000-0x25cf0
 b=bytearray(b);cut=0x21cf0;pad=0x4000;va=0x25cf0;ph=s.unpack_from('<Q',b,32)[0];sh=s.unpack_from('<Q',b,40)[0];ents,n,si=s.unpack_from('<HHH',b,58);assert ents==64 and n==18 and sh+n*64==len(b)
 # Extend original executable segment into the unused virtual gap. Shift later file offsets by one page,
 # preserving all original VAs and offset/vaddr congruence. End of executable code stays before next mapped page.
 orig=bytes(b);b[cut:cut]=code+b'\0'*(pad-len(code));s.pack_into('<Q',b,40,sh+pad);s.pack_into('<H',b,60,n+1)
 phn=s.unpack_from('<H',b,56)[0]
 for i in range(phn):
  o=ph+i*56;t,fl,off,v,p,fs,ms,al=s.unpack_from('<IIQQQQQQ',b,o)
  if t==1 and fl==5:
   assert off+fs==cut and v+ms==va;s.pack_into('<QQ',b,o+32,fs+len(code),ms+len(code))
  elif off>=cut:s.pack_into('<Q',b,o+8,off+pad)
  if t==1:assert s.unpack_from('<Q',b,o+8)[0]%al==v%al
 # Adjust section offsets; append a dedicated executable section header using the existing .text name.
 nsh=sh+pad
 for i in range(n):
  o=nsh+i*64;off=s.unpack_from('<Q',b,o+24)[0]
  if off>=cut:s.pack_into('<Q',b,o+24,off+pad)
 textname=s.unpack_from('<I',b,nsh+8*64)[0]
 b.extend(s.pack('<IIQQQQIIQQ',textname,1,6,va,cut,len(code),0,0,4,0))
 # JNI symbol is looked up by name as before. Original z code remains byte-identical for other modes.
 so=0x200+5*24;name,info,other,idx,oldva,sz=s.unpack_from('<IBBHQQ',b,so);assert (idx,oldva,sz)==(8,0x118f0,2388)
 s.pack_into('<IBBHQQ',b,so,name,info,other,n,va,56)
 assert b[0x8838:cut]==orig[0x8838:cut] and b[cut+pad:sh+pad]==orig[cut:sh]
 print('ELF executable extension',len(code),'bytes; original text, relocations, dynamic tables preserved')
 (D/'patched_cfa.so').write_bytes(b)
 return bytes(b)
# reuse raw compressed ZIP copying and original 16K alignment routines from X96_284.
exec((D/'build_x96_284.py').read_text().split('def header(z,i):',1)[1].split('with zipfile.ZipFile(BASE) as a:',1)[0].join(['def header(z,i):','']))
with zipfile.ZipFile(BASE) as a:
 new={'classes5.dex':dex(a.read('classes5.dex')),'lib/arm64-v8a/libx96cfa187.so':elf(a.read('lib/arm64-v8a/libx96cfa187.so'))}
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
 print('ZIP CRC and byte comparison PASS:',len(z.namelist()),'entries; changed',changed)
print('APK SHA256',hashlib.file_digest(OUT.open('rb'),'sha256').hexdigest())
