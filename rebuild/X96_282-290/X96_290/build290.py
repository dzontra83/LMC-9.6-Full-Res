#!/usr/bin/env python3
"""X96_290 scoped loader reference hotfix, exact X96_289. New ELF RX segment, not a replacement native build."""
import sys,hashlib,struct as s,zipfile,copy,subprocess,zlib
from pathlib import Path
D=Path(__file__).resolve().parent;BASE,OUT=map(Path,sys.argv[1:3]);sha=lambda b:hashlib.sha256(b).hexdigest()
assert hashlib.file_digest(BASE.open('rb'),'sha256').hexdigest()=='fbc91ab788a8b59029d4f59480900ecfcee5ce121ec1ced21f376868ab1312d7'
P=lambda fmt,*x:s.pack('<'+fmt,*x)
U=lambda fmt,b,o:s.unpack_from('<'+fmt,b,o)
def put(b,off,fmt,*x):s.pack_into('<'+fmt,b,off,*x)
def align(n,k):return (n+k-1)&-k
def elfhash(name):
 h=0
 for c in name:
  h=(h<<4)+c;g=h&0xf0000000
  if g:h^=g>>24
  h&=~g
 return h

def patch_elf(orig):
 assert sha(orig)=='34e9d576fb7b0ba186c6b654ab858da1a65ffd298bb7b4b453ac1a7b1e240d8a'
 subprocess.run(['clang','--target=aarch64-linux-android29','-O2','-fPIC','-ffreestanding','-fno-builtin','-fno-stack-protector','-mno-outline-atomics','-fno-unwind-tables','-fno-asynchronous-unwind-tables','-c',str(D/'guard290.c'),'-o',str(D/'guard290.o')],check=True)
 subprocess.run(['clang','--target=aarch64-linux-android29','-c',str(D/'tramp290.S'),'-o',str(D/'tramp290.o')],check=True)
 subprocess.run(['ld.lld','-T',str(D/'guard290.ld'),'--no-undefined','-e','guard_s','-o',str(D/'guard290.elf'),str(D/'guard290.o'),str(D/'tramp290.o')],check=True)
 subprocess.run(['llvm-objcopy','-O','binary','--only-section=.text',str(D/'guard290.elf'),str(D/'guard290.bin')],check=True)
 assert 'There are no relocations' in subprocess.check_output(['readelf','-rW',str(D/'guard290.elf')],text=True)
 syms={l.split()[-1]:int(l.split()[1],16) for l in subprocess.check_output(['readelf','-sW',str(D/'guard290.elf')],text=True).splitlines() if len(l.split())==8 and l.split()[0][:-1].isdigit()}
 code=(D/'guard290.bin').read_bytes();va=0x268000;off=0x28000;assert len(code)<0x4000
 b=bytearray(orig);shoff=U('Q',b,40)[0];phnum=U('H',b,56)[0];nsec=U('H',b,60)[0];assert (phnum,nsec)==(8,19)
 sections=[list(U('IIQQQQIIQQ',b,shoff+i*64)) for i in range(nsec)]
 assert sections[1][3:6]==[0x200,0x200,0x1f8] and sections[4][3:6]==[0x530,0x530,0x164] and sections[5][3:6]==[0x698,0x698,0x558]
 # Preserve all original symbols and indices. Add three normal undefined Android libdl imports.
 sym=bytearray(orig[0x200:0x3f8]);strs=bytearray(orig[0x530:0x694]);rela=bytearray(orig[0x698:0xbf0]);origrel=bytes(rela)
 names=[b'']
 for j in range(1,len(sym)//24):
  start=U('I',sym,j*24)[0];names.append(bytes(strs[start:strs.index(0,start)]))
 assert len(names)==21
 dep=len(strs);strs+=b'libdl.so\0'
 for name,got in [('dl_iterate_phdr',0x2a078),('dlopen',0x2a080),('dlclose',0x2a088)]:
  ix=len(names);sn=len(strs);nb=name.encode();strs+=nb+b'\0';names.append(nb);sym+=P('IBBHQQ',sn,0x12,0,0,0,0);rela+=P('QQq',got,(ix<<32)|1025,0)
 # Rebuild SYSV hash to cover the entire symbol table, and remove DT_GNU_HASH rather than keep an incompatible chain count.
 nb=23;bk=[0]*nb;ch=[0]*len(names)
 for j in range(1,len(names)):
  k=elfhash(names[j])%nb
  if bk[k]==0:bk[k]=j
  else:
   q=bk[k]
   while ch[q]:q=ch[q]
   ch[q]=j
 ht=P('II',nb,len(names))+P(f'{nb}I',*bk)+P(f'{len(ch)}I',*ch)
 blob=bytearray(code)
 def append(data,a=8):
  at=align(len(blob),a);blob.extend(b'\0'*(at-len(blob)));blob.extend(data);return va+at,off+at,len(data)
 sy=append(sym);st=append(strs,1);re=append(rela);ha=append(ht,4)
 for idx,tup in [(1,sy),(3,ha),(4,st),(5,re)]:sections[idx][3:6]=tup
 # Existing .gnu.hash no longer used by the runtime. Remove alloc flag to avoid misleading dynamic metadata.
 sections[2][2]=0;sections[2][3]=0
 # New 16K-aligned executable PT_LOAD placed AFTER the existing BSS. Reserve 256 bytes for guard state in the original RW LOAD.
 # The PHDR extension consumes the old dynsym prefix, which has already been relocated.
 put(b,56,'H',9);put(b,64+32,'QQ',9*56,9*56)
 assert U('IIQQQQQQ',b,64+4*56)==(1,6,0x260a0,0x2e0a0,0x2e0a0,0x10,0x239c40,0x4000)
 put(b,64+4*56+40,'Q',0x239d40);sections[15][5]+=0x100
 assert 0x2e0a0+0x239d40<=va
 put(b,64+8*56,'IIQQQQQQ',1,5,off,va,va,len(blob),len(blob),0x4000)
 # Dynamic metadata remains in the original RELRO segment. No new writable/executable mapping.
 tags=[U('qQ',b,i) for i in range(0x25f58,0x26078,16)];d=dict(tags)
 assert d[7]==0x698 and d[8]==len(origrel) and d[0x6ffffff9]==57
 replacements={7:re[0],8:re[2],6:sy[0],5:st[0],10:st[2],4:ha[0]}
 dt=[(1,dep)]+[(k,replacements.get(k,v)) for k,v in tags if k not in (0,0x6ffffef5)]+[(0,0)]
 assert len(dt)*16<=0x120;b[0x25f58:0x26078]=b''.join(P('qQ',*v) for v in dt).ljust(0x120,b'\0')
 # Original GOT reserved entries are zero and unused (atomic PLT was removed in 284).
 assert b[0x26078:0x26090]==b'\0'*24
 # Only these entry points are modified. Trampolines execute each exact displaced instruction.
 patch={0x13be0:(0x92800c60,'base290'),0x1b488:(0x53010448,'guard_s'),0x1b56c:(0xa9be7bfd,'guard_w'),0x1b47c:(0x2a0303e1,'guard_t'),0x22fc8:(0xd10683ff,'guard_er'),0x1b614:(0xfc160fee,'guard_nr')}
 for addr,(old,nm) in patch.items():
  p=addr-0x4000;assert U('I',b,p)[0]==old,(hex(addr),hex(U('I',b,p)[0]));delta=syms[nm]-addr;assert delta%4==0 and -(1<<27)<=delta<1<<27;put(b,p,'I',0x14000000|((delta//4)&0x3ffffff));print('entry',hex(addr),'->',nm,hex(syms[nm]))
 # Copy original section metadata to a new file-end table and add the new code section.
 sections.append([sections[18][0],1,6,va,off,len(code),0,0,4,0]);assert len(b)<=off
 b.extend(b'\0'*(off-len(b)));b.extend(blob);newsh=align(len(b),8);b.extend(b'\0'*(newsh-len(b)));b.extend(b''.join(P('IIQQQQIIQQ',*r) for r in sections));put(b,40,'Q',newsh);put(b,60,'H',len(sections))
 # Row/column correction code and all remaining original executable bytes unchanged.
 changed={x-0x4000+j for x in patch for j in range(4)}
 assert all(a==c or 0x8838+i in changed for i,(a,c) in enumerate(zip(orig[0x8838:0x23710],b[0x8838:0x23710])))
 assert b[0x21cf0:0x23710]==orig[0x21cf0:0x23710];assert bytes(rela[:len(origrel)])==origrel
 (D/'patched_cfa.so').write_bytes(b)
 print('ELF: loader imports, scoped guard; original RAW correction code byte-identical, original 57 relative relocations preserved')
 return bytes(b)

def patch_dex(orig):
 b=bytearray(orig);co=0x93d8;assert U('HHHHII',b,co)==(6,1,2,1,0,126)
 w=list(U('126H',b,co+16));matches=[i for i in range(36,90) if w[i:i+5]==[0x1112,0x2071,0x27,0x21,0x030a]];assert len(matches)==1,matches
 i=matches[0];w[i]=0x3112 # const/4 v1, 3: on | shot-only permission. Same register/type/length/control flow.
 put(b,co+16,'126H',*w);b[12:32]=hashlib.sha1(b[32:]).digest();put(b,8,'I',zlib.adler32(b[12:])&0xffffffff)
 assert sum(a!=c for a,c in zip(orig[32:],b[32:]))==1
 print('DEX: one code byte changed (sh219 shot flag), no new registers or branches')
 return bytes(b)
exec('def header(z,i):'+(D/'build_x96_284.py').read_text().split('def header(z,i):',1)[1].split('with zipfile.ZipFile(BASE) as a:',1)[0])
name='lib/arm64-v8a/libx96cfa187.so'
with zipfile.ZipFile(BASE) as a:
 new={name:patch_elf(a.read(name)),'classes5.dex':patch_dex(a.read('classes5.dex'))}
 with zipfile.ZipFile(OUT,'w',allowZip64=False,compresslevel=6) as z:
  for entry in a.infolist():
   i=copy.copy(entry);i._compresslevel=6
   if i.filename in new:header(z,i);z.writestr(i,new[i.filename])
   else:copyraw(z,a,i,entry)
with zipfile.ZipFile(BASE) as a,zipfile.ZipFile(OUT) as z,OUT.open('rb') as f:
 assert z.testzip() is None and a.namelist()==z.namelist();changed=[]
 for i in z.infolist():
  n=i.filename;actual=z.read(n);old=a.read(n);assert actual==new.get(n,old),n
  if actual!=old:changed.append(n)
  if i.compress_type==0:
   f.seek(i.header_offset+26);nn,e=s.unpack('<HH',f.read(4));assert (i.header_offset+30+nn+e)%(16384 if n.startswith('lib/') else 4)==0,n
 assert set(changed)==set(new)
 print('APK CRC, alignment, byte comparison PASS:',len(z.namelist()),'entries; changed:',changed)
print('APK SHA256',hashlib.file_digest(OUT.open('rb'),'sha256').hexdigest())
