#!/usr/bin/env python3
"""Rebuild X96_151 APK with generated X96_152 classes5.
No original signing key is bundled. Preserves unchanged entries' contents and 4-byte stored alignment.
Usage: python build_x96_150.py X96_151.apk output.apk
"""
import sys, zipfile, struct, hashlib, zlib, copy
from pathlib import Path
from dex import Dex,FMT,LEN
base,out=map(Path,sys.argv[1:3]); d=Path(__file__).resolve().parent
new={k:(d/v).read_bytes() for k,v in [('classes5.dex','classes5_152.dex')]}
for k,b in new.items():
 assert hashlib.sha1(b[32:]).digest()==b[12:32],k
 assert struct.unpack_from('<I',b,8)[0]==zlib.adler32(b[12:])&0xffffffff,k
# Check invoke argument words against each method's code_item outs_size.
dex=Dex(str(d/'classes5_152.dex')); nmethods=0
for mi,off in dex.code.items():
 regs,ins,outs,tries,_,n=struct.unpack_from('<HHHHII',dex.b,off); w=struct.unpack_from('<%dH'%n,dex.b,off+16); i=0; nmethods+=1
 while i<n:
  op=w[i]&255
  cnt=w[i]>>12 if op in range(0x6e,0x73) or op==0x24 else w[i]>>8 if op in range(0x74,0x79) or op==0x25 else 0
  assert cnt<=outs,(dex.mname(mi),i,cnt,outs)
  i+=LEN[FMT[op]]
print('DEX outs_size scan:',nmethods,'methods PASS')
with zipfile.ZipFile(base) as a,zipfile.ZipFile(out,'w',allowZip64=False,compresslevel=6) as z:
 assert 'lib/arm64-v8a/libx96lift.so' not in a.namelist()
 for entry in a.infolist():
  info=copy.copy(entry); info._compresslevel=6
  if info.compress_type==zipfile.ZIP_STORED:
   # Valid extra field for 4-byte alignment of uncompressed APK entries.
   start=z.fp.tell()+30+len(info._encodeFilenameFlags()[0])+len(info.extra)
   if start%4:
    pad=(-start-4)%4; info.extra+=struct.pack('<HH',0xd935,pad)+b'\0'*pad
  z.writestr(info,new.get(entry.filename) if entry.filename in new else a.read(entry))
with zipfile.ZipFile(base) as a,zipfile.ZipFile(out) as z, out.open('rb') as raw:
 assert z.testzip() is None
 assert z.namelist()==a.namelist()
 changed=[k for k in a.namelist() if (a.getinfo(k).CRC,a.getinfo(k).file_size)!=(z.getinfo(k).CRC,z.getinfo(k).file_size)]
 assert sorted(changed)==sorted(new),changed
 for entry in z.infolist():
  assert z.read(entry)==(new[entry.filename] if entry.filename in new else a.read(entry.filename)),entry.filename
  if entry.compress_type==zipfile.ZIP_STORED:
   raw.seek(entry.header_offset+26); fn,ex=struct.unpack('<HH',raw.read(4)); assert (entry.header_offset+30+fn+ex)%4==0,entry.filename
 print('APK entries verified:',len(z.namelist()),'changed:',changed)
print('APK size:',out.stat().st_size,'sha256:',hashlib.file_digest(out.open('rb'),'sha256').hexdigest())
