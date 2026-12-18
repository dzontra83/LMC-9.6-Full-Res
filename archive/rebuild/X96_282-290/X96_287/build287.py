#!/usr/bin/env python3
"""X96_287 exact-base DEX patch: scoped UW GR1 noise metadata. No native changes."""
import sys,hashlib,zlib,struct as s,zipfile,copy
from pathlib import Path
BASE,OUT=map(Path,sys.argv[1:3]); D=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
assert hashlib.file_digest(BASE.open('rb'),'sha256').hexdigest()=='567a5238b249649976f607c830fe3957070ee15901d8c7c64691262e7d56cbd8'
def dex(b):
 b=bytearray(b);co=0xfa94
 assert s.unpack_from('<HHHHII',b,co)==(15,3,6,1,0,3789)
 w=list(s.unpack_from('<3789H',b,co+16));old=w[:]
 # Exact build matched by APK digest above. Keep code item length, register count, try/catch, and every outside instruction.
 start,end=2069,2657
 a=[]; labels={}; fix=[]
 def L(k):assert k not in labels;labels[k]=start+len(a)
 def emit(*x):a.extend(x)
 def branch(op,t):fix.append((len(a),t));emit(op,0)
 def go(t):branch(0x29,t)
 def cw(v):emit(0x18,*s.unpack('<4H',s.pack('<d',v)))
 def cs(r,i):emit(0x1a|(r<<8),i)
 def log():emit(0x1071,0xcd,0)
 # Gate: 50MP + rear session checks are already done before entry. Mode 3 + current physical camera 4 only.
 emit(0x0c12) # const/4 v12,0
 cs(6,0x294);emit(0x2072,0x21f,0x65,0x070c)
 cs(6,0x10c);emit(0x206e,0x1c7,0x76,0x070a);branch(0x0738,'route')
 cs(6,0x55b);emit(0x1071,0x235,0x6,0x070a,0x3612);branch(0x6733,'route') # if-ne v7,v6
 emit(0x1c12) # const/4 v12,1
 L('route');emit(*old[2069:2073]);branch(0x0738,2075);branch(0x0c39,2532);go(2377)
 # All existing branches in this region are 16-bit signed, and relative branches in unchanged method remain unchanged.
 # Known branch positions determined from exact base disassembly.
 branches={2081,2091,2101,2105,2113,2117,2174,2182,2194,2238,2242,2250,2254,2311,2319,2331,2375,2383,2393,2403,2407,2415,2419,2466,2474,2486,2530,2534,2542,2546,2593,2601,2613}
 # Remove repeated copies of identical stock profile log tail, preserving the three no-log returns and shared tail.
 skips={2192:2238,2329:2375,2484:2530}
 overrides={2264:0.65,2287:0.60,2556:0.75,2574:0.75}
 logsites={2324:1,2606:2}
 # Original instruction boundaries for the noise region (all opcodes used here are covered).
 lengths={0x12:1,0x0a:1,0x0b:1,0x0c:1,0x07:1,0x11:1,0x21:1,0xcd:1,0x20:2,0x23:2,0x13:2,0x1a:2,0x1f:2,0x22:2,0x46:2,0x54:2,0x4d:2,0xd8:2,0x29:2,0x34:2,0x35:2,0x38:2,0x39:2,0x6e:3,0x70:3,0x71:3,0x72:3,0x18:5}
 i=2075
 while i<end:
  L(i)
  if i in skips:
   go(2611);i=skips[i];continue
  if i in logsites:
   # Keep original log for other lenses/modes. For UW print accurate custom coefficients instead.
   branch(0x0c38,('oldlog',i));emit(0x0c12|(logsites[i]<<12));go('uwlog');L(('oldlog',i))
  if i in overrides:
   emit(*old[i:i+5]);branch(0x0c38,('skipcoeff',i));cw(overrides[i]);L(('skipcoeff',i));i+=5;continue
  if i in (2238,2375,2530):i+=2;continue # unreachable goto after return
  if i in branches:
   t=i+s.unpack('<h',s.pack('<H',old[i+1]))[0]
   # old no-log returns in deleted tails map directly to common return.
   if t in (2237,2374,2529):t=2656
   branch(old[i],t);i+=2;continue
  
  if old[i]&255 not in lengths:raise ValueError((i,hex(old[i])))
  n=lengths[old[i]&255];emit(*old[i:i+n]);i+=n
 # The original return at 2656 prevents fall-through to this new code.
 L('uwlog')
 # Log "GR1 noise <S> O x<O>" using existing DEX strings and StringBuilder, no changes to string pool.
 emit(0x0022,0x79,0x1070,0x1d8,0)
 for st in (0x13a,2,0x526,2):cs(6,st);emit(0x206e,0x1df,0x60)
 emit(0x1612);branch(0x6c33,'hdrlog') # if-ne v12,v6
 emit(0x0618,*s.unpack('<4H',s.pack('<d',.65)))
 emit(0x0818,*s.unpack('<4H',s.pack('<d',.60)));go('uwlogend')
 L('hdrlog');emit(0x0618,*s.unpack('<4H',s.pack('<d',.75)));emit(0x6804) # move-wide v8,v6
 L('uwlogend');emit(0x306e,0x1da,0x760)
 cs(6,0x3c);emit(0x206e,0x1df,0x60)
 emit(0x306e,0x1da,0x980,0x106e,0x1e1,0,0x000c);log();go(2611)
 labels[2657]=2657
 for pos,t in fix:
  dst=labels[t];delta=dst-(start+pos);assert -32768<=delta<=32767 and delta!=0;a[pos+1]=delta&65535
 assert len(a)<=end-start,(len(a),end-start)
 w[start:end]=a+[0]*(end-start-len(a));s.pack_into('<3789H',b,co+16,*w)
 b[12:32]=hashlib.sha1(b[32:]).digest();s.pack_into('<I',b,8,zlib.adler32(b[12:])&0xffffffff)
 print('noise region',len(a),'of',end-start,'words; only apply noise path modified')
 print('labels',labels)
 (D/'patched.dex').write_bytes(b)
 return bytes(b)
# Reuse X96_284 compressed copy & 16K alignment routines, no other changes.
exec((D/'build_x96_284.py').read_text().split('def header(z,i):',1)[1].split('with zipfile.ZipFile(BASE) as a:',1)[0].join(['def header(z,i):','']))
with zipfile.ZipFile(BASE) as a:
 new={'classes5.dex':dex(a.read('classes5.dex'))}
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
 print('ZIP CRC & byte comparison PASS:',len(z.namelist()),'entries; only classes5.dex changed')
print('APK SHA256',hashlib.file_digest(OUT.open('rb'),'sha256').hexdigest())
