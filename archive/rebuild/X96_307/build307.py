#!/usr/bin/env python3
"""X96_307 control: eliminate unsolicited RAW50 warmup, preserve 306 capture geometry."""
import sys,struct as s,hashlib,zipfile,copy,zlib
from pathlib import Path
D=Path(__file__).resolve().parent
BASE,OUT=map(Path,sys.argv[1:3]); assert hashlib.file_digest(BASE.open('rb'),'sha256').hexdigest()=='b4cf5af46427f290d2a663a8cfafadc2f15880dbbfde1ee7b8ca4a84230de64b'
with zipfile.ZipFile(BASE) as z:(D/'base.dex').write_bytes(z.read('classes5.dex'))
import dexinfo as d
assert hashlib.sha256(d.b).hexdigest()=='2bcc041ff4ad0d88260eef6e76348684f60fc1cd01b3c577af5c9817e97a08cc'
b=bytearray(d.b)
patches={}
def patch(mi,pos,old,new):
 assert len(old)==len(new)
 off=d.codes[mi]+16+pos*2
 assert s.unpack_from('<%dH'%len(old),b,off)==tuple(old),(hex(mi),pos)
 s.pack_into('<%dH'%len(new),b,off,*new);patches.setdefault(mi,[]).append((pos,len(old)))
def nop(mi,start,end):
 co=d.codes[mi];w=list(s.unpack_from('<%dH'%d.u4(co+12),d.b,co+16));bounds={i for i,x in d.ins(w)}|{len(w)};assert start in bounds and end in bounds
 patch(mi,start,w[start:end],[0]*(end-start))
# Remove automatic warmup at its only caller; also disable dispatch within warm282 as defense in depth.
patch(0x92,2392,[0x0071,0x0111,0],[0,0,0]);patch(0x111,3,[0x0071,0x0112,0],[0,0,0])
# Retire old gate switch. Keep gate() and gate0() untouched for existing 50/12 MP lifecycle.
# Idle dropped images close normally; don't run retired gate logic. Original drop-log and return unchanged.
patch(0xeb,44,[0x0412,0x031a, d.strings.index('x96_gate305_ui')],[0x0029,138-44,0])
# Must bypass gate branch after closing the image, too; v4 would otherwise be uninitialized.
patch(0xeb,141,[0x0438,0x0041],[0x0029,206-141])
# Existing fire150 gate-off token path disabled; no new session transitions.
patch(0xbb,217,[0x011a,d.strings.index('X96305Off')],[0x0029,276-217])
# Four original Experimental controls remain, remove fifth checkbox and its click mapping.
patch(0x2e,51,[0x0313,5],[0x0313,4]);nop(0x2e,109,122)
patch(0x2f,0,[0x0013,5],[0x0013,4]);nop(0x2f,24,29)
# Ignore persisted 305 preference even if user had enabled it; original marker prefs otherwise preserved.
patch(0xd4,6,[0x0039,0x0035],[0x0039,72-6])
# Same-length diagnostic string, preserving string-id sort order and all section offsets.
old='X96_305 exact 292 capture baseline; experimental one-shot gate toggle';msg='X96_305 exact 306 base; X96_307 NO WARMUP; 50MP gate stays enabled'
msg=msg.ljust(len(old));assert len(msg)==len(old);i=d.strings.index(old);assert d.strings[i-1]<msg<d.strings[i+1]
p=d.u4(d.u4(60)+i*4);n,q=d.leb(p);assert n==len(old) and b[q:q+n]==old.encode();b[q:q+n]=msg.encode()
b[12:32]=hashlib.sha1(b[32:]).digest();s.pack_into('<I',b,8,zlib.adler32(b[12:])&0xffffffff)
new=bytes(b);(D/'new.dex').write_bytes(new)
# Static validation: same length and all unmodified bytecode identical; branch destinations and registers valid.
import importlib.util,tempfile,shutil
with tempfile.TemporaryDirectory() as t:
 t=Path(t);shutil.copy(D/'dexinfo.py',t/'dexinfo.py');(t/'base.dex').write_bytes(new);sp=importlib.util.spec_from_file_location('newinfo',t/'dexinfo.py');nd=importlib.util.module_from_spec(sp);sp.loader.exec_module(nd)
 assert d.methods==nd.methods and d.types==nd.types and d.codes==nd.codes and d.u4(80)==nd.u4(80)
 changed=set()
 for mi,co in nd.codes.items():
  r,ni,no,nt,dbg,n=s.unpack_from('<HHHHII',nd.b,co);w=list(s.unpack_from('<%dH'%n,nd.b,co+16));oldw=list(s.unpack_from('<%dH'%n,d.b,co+16))
  if w!=oldw:changed.add(mi)
  items=list(nd.ins(w));starts={j for j,x in items}
  for j,x in items:
   op=x[0]&255
   if op==0x28:delta=s.unpack('b',bytes([x[0]>>8]))[0]
   elif op==0x29 or 0x32<=op<=0x3d:delta=s.unpack('<h',s.pack('<H',x[1]))[0]
   elif op==0x2a:delta=s.unpack('<i',s.pack('<HH',*x[1:]))[0]
   else:delta=None
   if delta is not None:assert j+delta in starts,(mi,j,delta)
   if 0x6e<=op<=0x72:
    count=x[0]>>12;regs=[x[2]>>(4*k)&15 for k in range(min(count,4))]+([x[0]>>8&15] if count==5 else []);assert count<=no and all(k<r for k in regs)
   if 0x74<=op<=0x78:assert x[0]>>8<=no and x[2]+(x[0]>>8)<=r
  # No caller of warm282/warmInner282 remains in helper, except unreachable old method content itself.
  assert not any(x[0]&255 in (0x71,0x77) and x[1] in (0x111,0x112) for j,x in items),(mi,'warmup caller')
 assert changed==set(patches),(changed,set(patches));assert nd.strings==sorted(nd.strings)
 assert nd.b[12:32]==hashlib.sha1(nd.b[32:]).digest() and nd.u4(8)==zlib.adler32(nd.b[12:])&0xffffffff
 print('PASS: exact 306 parent; only expected seven methods changed; no warmup dispatch; all geometry methods preserved; branches, invoke registers, string ordering, checksums')
# Original aligned ZIP writer.
exec('def header(z,i):'+(D/'build_x96_284.py').read_text().split('def header(z,i):',1)[1].split('with zipfile.ZipFile(BASE) as a:',1)[0])
with zipfile.ZipFile(BASE) as src,zipfile.ZipFile(OUT,'w',allowZip64=False,compresslevel=6) as dst:
 for entry in src.infolist():
  i=copy.copy(entry);i._compresslevel=6
  if i.filename=='classes5.dex':header(dst,i);dst.writestr(i,new)
  else:copyraw(dst,src,i,entry)
with zipfile.ZipFile(BASE) as src,zipfile.ZipFile(OUT) as dst,OUT.open('rb') as f:
 assert dst.testzip() is None and src.namelist()==dst.namelist()
 for i in dst.infolist():
  assert dst.read(i.filename)==(new if i.filename=='classes5.dex' else src.read(i.filename)),i.filename
  if i.compress_type==0:
   f.seek(i.header_offset+26);n,e=s.unpack('<HH',f.read(4));assert (i.header_offset+30+n+e)%(16384 if i.filename.startswith('lib/') else 4)==0,i.filename
 print('PASS: APK CRC, alignment, all',len(dst.infolist()),'entries, only classes5.dex changed')
print('APK SHA256',hashlib.file_digest(OUT.open('rb'),'sha256').hexdigest());print('DEX SHA256',hashlib.sha256(new).hexdigest())
