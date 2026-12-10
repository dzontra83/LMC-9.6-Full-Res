#!/usr/bin/env python3
import sys,hashlib,struct as s,zipfile,copy,subprocess,re
from pathlib import Path
D=Path(__file__).resolve().parent; BASE,OUT=map(Path,sys.argv[1:3]);sha=lambda b:hashlib.sha256(b).hexdigest()
assert hashlib.file_digest(BASE.open('rb'),'sha256').hexdigest()=='321cfb895120f588057b46fa72d393efebb99ea75f076f935bcc5a28b8d4ff22'
def elf(b):
 assert sha(b)=='3f34560002e7fd894f4e4be03d7eb7f9f8483ba2511fbe1f04e4c938d4a938d1'
 subprocess.run(['clang','--target=aarch64-linux-android29','-O2','-fno-unroll-loops','-fPIC','-ffreestanding','-fno-builtin','-fno-stack-protector','-nostdlib','-c',str(D/'local289.c'),'-o',str(D/'local289.o')],check=True)
 subprocess.run(['ld.lld','-T',str(D/'local289.ld'),'--no-undefined','-e','dispatch289','-o',str(D/'local289.elf'),str(D/'local289.o')],check=True)
 subprocess.run(['llvm-objcopy','-O','binary','--only-section=.text',str(D/'local289.elf'),str(D/'local289.bin')],check=True)
 code=(D/'local289.bin').read_bytes();assert 0<len(code)<=0x28000-0x25cf0
 sym=subprocess.check_output(['readelf','-sW',str(D/'local289.elf')],text=True);entry=[l.split() for l in sym.splitlines() if l.endswith(' dispatch289')][0];assert int(entry[1],16)==0x25cf0;size=int(entry[2]);assert 'There are no relocations' in subprocess.check_output(['readelf','-r',str(D/'local289.elf')],text=True)
 orig=b;b=bytearray(b);cut=0x21cf0;va=0x25cf0;ph=s.unpack_from('<Q',b,32)[0];sh=s.unpack_from('<Q',b,40)[0];b[cut:cut+0x4000]=code+b'\0'*(0x4000-len(code))
 for i in range(s.unpack_from('<H',b,56)[0]):
  o=ph+i*56;t,fl,off,v,p,fs,ms,al=s.unpack_from('<IIQQQQQQ',b,o)
  if t==1 and fl==5:
   assert off+fs==cut+8752 and v+ms==va+8752;s.pack_into('<QQ',b,o+32,fs-8752+len(code),ms-8752+len(code))
  if t==1:assert off%al==v%al
 o=sh+18*64;assert s.unpack_from('<QQQ',b,o+16)==(va,cut,8752);s.pack_into('<Q',b,o+32,len(code))
 so=0x200+5*24;assert s.unpack_from('<Q',b,so+8)[0]==va;s.pack_into('<Q',b,so+16,size)
 assert b[0x8838:cut]==orig[0x8838:cut] and b[cut+0x4000:sh]==orig[cut+0x4000:sh] and len(b)==len(orig)
 (D/'patched_cfa.so').write_bytes(b);print('ELF code',len(code),'bytes; original code, other segments and relocations preserved')
 return bytes(b)
exec('def header(z,i):'+(D/'build_x96_284.py').read_text().split('def header(z,i):',1)[1].split('with zipfile.ZipFile(BASE) as a:',1)[0])
name='lib/arm64-v8a/libx96cfa187.so'
with zipfile.ZipFile(BASE) as a:
 new=elf(a.read(name))
 with zipfile.ZipFile(OUT,'w',allowZip64=False,compresslevel=6) as z:
  for entry in a.infolist():
   i=copy.copy(entry);i._compresslevel=6
   if i.filename==name:header(z,i);z.writestr(i,new)
   else:copyraw(z,a,i,entry)
with zipfile.ZipFile(BASE) as a,zipfile.ZipFile(OUT) as z,OUT.open('rb') as f:
 assert z.testzip() is None and a.namelist()==z.namelist()
 for i in z.infolist():
  n=i.filename;assert z.read(n)==(new if n==name else a.read(n)),n
  if i.compress_type==0:
   f.seek(i.header_offset+26);nn,e=s.unpack('<HH',f.read(4));assert (i.header_offset+30+nn+e)%(16384 if n.startswith('lib/') else 4)==0,n
 print('ZIP CRC and all entry comparisons PASS:',len(z.namelist()),'entries; only',name,'changed')
print('APK SHA256',hashlib.file_digest(OUT.open('rb'),'sha256').hexdigest())
