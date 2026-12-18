#!/usr/bin/env python3
# Repackage owner-supplied X96_174 APK into X96_283: classes.dex (Lila.B hook + 184 onRescore fix + Lila.L gyro), classes4.dex
# (X96_217 OptionsButton mode list, patch_dex217.py), classes5.dex (helper 221)
# the stored, 16 KiB-aligned lib/arm64-v8a/libx96cfa187.so and (X96_251) lib/arm64-v8a/libtbin.so rebuilt from tbin/
# (X96_136 sources + the ER-on-GPU hook, GPL-3.0; X96_252: GPU by default; X96_253: per-shot passes on the worker threads, GPU warm-up). Helper: + patch253.py, patch254.py, patch255.py (main ZSL longer shutter in every 50 MP mode, night-NR timing log), patch256.py (bright-area NR log), patch257.py (50 MP warm-up after the camera opens), patch258.py (crash / freeze diagnostics), patch259.py (exit reason, memory, receive exception text), patch260.py (memory guard for 50 MP bursts), patch261.py (warm-up opt-in, crash report saver), patch262.py (all HDR+e / ZSL frames kept: wait for the previous shot instead, outside the burst lock; logcat of a run that ended by itself), patch263.py (no wait on GCam's shot thread: it stalled the previous shot; 260's cut back only below 3000 MB free), patch264.py (spare frames released once GCam has all; obsolete code and markers removed), patch265.py (probe161 without an empty try range: 264 failed verification at start), patch266.py (stock noise profile logged once per shot), patch267.py (ZSL noise profile follows the frame ISO, default on), patch268.py + tbin/tint268.h (green tint removal on the final RGB), patch269.py (268 tint opt-in; colour matrices logged), patch270.py (12 MP colour matrix for the 50 MP frames; ER black estimate off), patch271.py (black level 64 for 50 MP frames; black levels logged), patch272.py (50 MP burst sent again once when nothing arrives in 2 s), patch273.py (50 MP stand-in instead of a 12 MP frame), patch274.py (no 4 s wait per stand-in), patch275.py (colour corrections off by default + Experimental switches in the app), patch276.py (highlight colour rebuild, opt-in), patch277.py (Experimental list: auto WB + RAW dump only), patch278.py (highlight priority, opt-in), patch279.py (switches applied at once: camera restart on Done), patch280.py (highlight priority in HDR+e too), patch281.py (highlight priority hold + HDR+e -1.3 EV). Helper DEX: classes5_283.dex. Unsigned; owner signs.
# python3 sysz_run.py build_x96_239.py /path/to/174.apk output.apk   (after patch_dex205.py, patch_dex217.py and helper_gen.py)
import sys, zipfile, struct, hashlib, zlib, copy
from pathlib import Path
from dex import Dex,FMT,LEN
base,out=map(Path,sys.argv[1:3]); d=Path(__file__).resolve().parent
# X96_247+: the build refuses a helper DEX that fails the register / reference-class checks (223 rev 1 crashed at start)
import subprocess
for chk in ('tyck.py','refck.py','test_265.py'):   # X96_265: + try-range check
 r=subprocess.run([sys.executable,str(d/chk),str(d/'classes5_283.dex')],capture_output=True,text=True)
 print(r.stdout.strip().splitlines()[-1] if r.stdout.strip() else chk)
 assert r.returncode==0,(chk,r.stdout[-2000:])
new={'classes.dex':(d/'classes_205.dex').read_bytes(),'classes4.dex':(d/'classes4_217.dex').read_bytes(),'classes5.dex':(d/'classes5_283.dex').read_bytes(),
     'lib/arm64-v8a/libtbin.so':(d/'libtbin.so').read_bytes()}
TB=new['lib/arm64-v8a/libtbin.so']; assert TB[:4]==b'\x7fELF' and TB[18]==183,'libtbin.so: aarch64 ELF expected'
LIB='lib/arm64-v8a/libx96cfa187.so'; AFTER='lib/arm64-v8a/libx96shadow154.so'; libb=(d/'libx96cfa187.so').read_bytes()
ALIGN16K={AFTER,LIB}
assert hashlib.file_digest(base.open('rb'),'sha256').hexdigest()=='6ba7adaf5c31d96caffed5e488eb1e47cd16890994911483df254e9a65d5bf5e', 'Expected exact X96_174 APK'
for k,b in new.items():
 if not k.endswith('.dex'): continue
 assert hashlib.sha1(b[32:]).digest()==b[12:32],k
 assert struct.unpack_from('<I',b,8)[0]==zlib.adler32(b[12:])&0xffffffff,k
dex=Dex(str(d/'classes5_283.dex')); nmethods=0
for mi,off in dex.code.items():
 regs,ins,outs,tries,_,n=struct.unpack_from('<HHHHII',dex.b,off); w=struct.unpack_from('<%dH'%n,dex.b,off+16); i=0; nmethods+=1
 while i<n:
  op=w[i]&255
  cnt=w[i]>>12 if op in range(0x6e,0x73) or op==0x24 else w[i]>>8 if op in range(0x74,0x79) or op==0x25 else 0
  assert cnt<=outs,(dex.mname(mi),i,cnt,outs)
  i+=LEN[FMT[op]]
print('DEX outs_size scan:',nmethods,'methods PASS')
def put(z,info,data):
 extra=info.extra; off=0; kept=bytearray()
 while off<len(extra):
  tag,n=struct.unpack_from("<HH",extra,off); end=off+4+n
  if tag!=0xd935: kept.extend(extra[off:end])
  off=end
 info.extra=bytes(kept)
 if info.compress_type==zipfile.ZIP_STORED:
  start=z.fp.tell()+30+len(info._encodeFilenameFlags()[0])+len(info.extra)
  alignment=16384 if info.filename in ALIGN16K else 4
  if start%alignment:
   pad=(-start-4)%alignment; info.extra+=struct.pack('<HH',0xd935,pad)+b'\0'*pad
 z.writestr(info,data)
def raw_copy(z,a,info,entry):
 # Preserve unchanged compressed payload, regenerate local header and alignment.
 assert entry.flag_bits==0 and info.flag_bits==0
 a.fp.seek(entry.header_offset+26); fn,ex=struct.unpack('<HH',a.fp.read(4)); a.fp.seek(entry.header_offset+30+fn+ex)
 extra=info.extra; off=0; kept=bytearray()
 while off<len(extra):
  tag,n=struct.unpack_from('<HH',extra,off); end=off+4+n
  if tag!=0xd935: kept.extend(extra[off:end])
  off=end
 info.extra=bytes(kept); info.header_offset=z.fp.tell()
 if info.compress_type==zipfile.ZIP_STORED:
  start=z.fp.tell()+30+len(info._encodeFilenameFlags()[0])+len(info.extra)
  alignment=16384 if info.filename in ALIGN16K else 4
  if start%alignment:
   pad=(-start-4)%alignment; info.extra+=struct.pack('<HH',0xd935,pad)+b'\0'*pad
 z.fp.write(info.FileHeader(False))
 remaining=entry.compress_size
 while remaining:
  chunk=a.fp.read(min(remaining,4*1024*1024)); assert chunk; z.fp.write(chunk); remaining-=len(chunk)
 z.filelist.append(info); z.NameToInfo[info.filename]=info; z.start_dir=z.fp.tell(); z._didModify=True
with zipfile.ZipFile(base) as a,zipfile.ZipFile(out,'w',allowZip64=False,compresslevel=6) as z:
 assert LIB not in a.namelist() and AFTER in a.namelist()
 for entry in a.infolist():
  info=copy.copy(entry); info._compresslevel=6
  if entry.filename in new: put(z,info,new[entry.filename])
  else: raw_copy(z,a,info,entry)
  if entry.filename==AFTER:
   li=copy.copy(entry); li.filename=LIB; li.orig_filename=LIB; li.compress_type=zipfile.ZIP_STORED; li.file_size=len(libb); li.extra=b''
   put(z,li,libb)
with zipfile.ZipFile(base) as a,zipfile.ZipFile(out) as z, out.open('rb') as raw:
 assert z.testzip() is None
 names=a.namelist(); i=names.index(AFTER); assert z.namelist()==names[:i+1]+[LIB]+names[i+1:]
 changed=[k for k in names if (a.getinfo(k).CRC,a.getinfo(k).file_size)!=(z.getinfo(k).CRC,z.getinfo(k).file_size)]
 assert sorted(changed)==sorted(new),changed
 for entry in z.infolist():
  exp=libb if entry.filename==LIB else new[entry.filename] if entry.filename in new else a.read(entry.filename)
  assert z.read(entry)==exp,entry.filename
  if entry.compress_type==zipfile.ZIP_STORED:
   raw.seek(entry.header_offset+26); fn,ex=struct.unpack('<HH',raw.read(4)); assert (entry.header_offset+30+fn+ex)%(16384 if entry.filename in ALIGN16K else 4)==0,entry.filename
 assert z.getinfo(LIB).compress_type==zipfile.ZIP_STORED
 print('APK entries verified:',len(z.namelist()),'changed:',changed,'added:',[LIB])
print('APK size:',out.stat().st_size,'sha256:',hashlib.file_digest(out.open('rb'),'sha256').hexdigest())
