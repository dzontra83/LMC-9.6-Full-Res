#!/usr/bin/env python3
"""X96_306: physical allocation unchanged, active geometry per camera, no 215/216 fill.
Build against exact 305 helper + 292 container (305 only changed helper)."""
import sys,struct as s,hashlib,zipfile,copy,zlib
from pathlib import Path
import dexinfo as d
import reloc306 as p
A=p.A
D=Path(__file__).resolve().parent
assert hashlib.sha256(d.b).hexdigest()=='b4a5695a668df671b55cb30ec6d3836a95b161f1e0447878f38b1cf489c323ca'
BASE,OUT=map(Path,sys.argv[1:3]); assert hashlib.file_digest(BASE.open('rb'),'sha256').hexdigest()=='066512167adfae2c554e86ddc48025e14c8598698e13c7401518d5b9edb48fa4'
# Extend class-local fields; snapshot dimensions at construction, never derive them at getter time.
NEW={ 'LX96F;':['geomW306','geomH306','geomStride306'], 'LX96R;':['geomW306','geomH306','geomStride306'], 'LX96U;':['geomW306','geomH306'], 'LX96P;':['geomStride306'], 'LX96Q;':['geomStride306'] }
LOG='X96_306 active geometry: main 8160x6128; tele/TC 8160x6144; UW 8192x6144; edge fill disabled'
LLOG='X96_306 RAW50 active metadata width='; HLOG=' height='; FRAMELOG='X96_306 RAW16 active wrapper; HAL stride retained'
p.strings=sorted(set(d.strings+[LOG,LLOG,HLOG,FRAMELOG]+[n for ns in NEW.values() for n in ns]));p.SI={v:i for i,v in enumerate(p.strings)};p.remap=[p.SI[x] for x in d.strings]
oldfields=[]
for i in range(d.u4(80)):
 c,t,n=s.unpack_from('<HHI',d.b,d.u4(84)+8*i);oldfields.append((c,t,d.strings[n]))
newfields=[(d.types.index(c),d.types.index('I'),n) for c,ns in NEW.items() for n in ns]
p.FIELDS=sorted(oldfields+newfields,key=lambda x:(x[0],p.SI[x[2]],x[1]));assert len(p.FIELDS)==len(set(p.FIELDS));idx={x:i for i,x in enumerate(p.FIELDS)};p.FREMAP=[idx[x] for x in oldfields];p.NEW_BY_CLASS={}
for x in newfields:p.NEW_BY_CLASS.setdefault(x[0],[]).append((idx[x],1))
def field(c,n):return idx[(d.types.index(c),d.types.index('I'),n)]
def getfield(a,v,obj,f):a.e(0x52|v<<8|obj<<12,f)
def putfield(a,v,obj,f):a.e(0x59|v<<8|obj<<12,f)
def getobj(a,v,obj,f):a.e(0x54|v<<8|obj<<12,p.FREMAP[f])
def putobj(a,v,obj,f):a.e(0x5b|v<<8|obj<<12,p.FREMAP[f])
def props(a,mp,idr,tmp,key):a.inv(0x71,0x1e3);a.mr(mp,2);a.cs(tmp,key);a.inv(0x72,0x21f,mp,tmp);a.mr(idr,2)
def geom(a,w,h,idr,tmp):
 # The same ID table is emitted at every boundary; 9 handled explicitly even where session aliases 9 to 5.
 a.c(w,8192);a.c(h,6144)
 for cam in ('3','5','9'):
  a.cs(tmp,cam);a.inv(0x6e,0x1c7,tmp,idr);a.mr(tmp);a.ifz(tmp,'next'+cam)
  a.c(w,8160)
  if cam=='3':a.c(h,6128)
  a.go('geoend');a.label('next'+cam)
 a.label('geoend')
def geometry(w,h,mp,idr,tmp,key='X96ID'):
 a=A();props(a,mp,idr,tmp,key);geom(a,w,h,idr,tmp);return a
# New code for wrapper methods (only no-try methods).
FULL={};p.IN={};p.REPL={};p.REGS={}
def full(mi,a,r,ni,no):FULL[mi]=(a,r,ni,no)
def inject(mi,at,a):p.IN.setdefault(mi,{})[at]=a
def nop(mi,at,n):p.REPL.setdefault(mi,{})[at]=[0]*n
# Constructors: preserve underlying references and close ownership. F default pool stride, R compact stride, U fallback view.
for c,mi,under,bf in [('LX96F;',0x30,6,5),('LX96R;',0x63,16,15),('LX96U;',0x70,19,18)]:
 a=A();this,orig,buf=5,6,7;a.inv(0x70,0x1c6,this);putobj(a,orig,this,under);putobj(a,buf,this,bf)
 props(a,0,1,2,'X96ID');geom(a,3,4,1,2);putfield(a,3,this,field(c,'geomW306'));putfield(a,4,this,field(c,'geomH306'))
 if c=='LX96F;':a.c(0,16384);putfield(a,0,this,field(c,'geomStride306'))
 elif c=='LX96R;':
  # RAW10 is packed tightly by N.k: width * 5 / 4. No fake 10240 stride for 8160.
  a.e(0x00da,0x0503) # mul-int/lit8 v0,v3,5
  a.e(0x00e2,0x0200) # ushr-int/lit8 v0,v0,2
  putfield(a,0,this,field(c,'geomStride306'))
 else:
  # Native stand-in centers the upscaled frame in aligned storage. Move the view to active origin.
  # offsets: main (16,8), tele (16,0), UW (0,0), all CFA phase aligned.
  a.c(0,8192);a.e(0x0091,0x0300);a.e(0x00e1,0x0100);a.e(0x00da,0x0200) # (8192-w)/2*2 bytes
  a.c(1,6144);a.e(0x0191,0x0401);a.e(0x01e1,0x0101);a.e(0x01e0,0x0e01);a.e(0x00b0|1<<12) # y * 16384 + x
  a.ifz(0,'noslice');a.inv(0x6e,0x201,buf);a.mr(1,2);a.inv(0x6e,0x1fb,1);a.inv(0x6e,0x1fe,1,0);a.inv(0x6e,0x207,1);a.mr(1,2);putobj(a,1,this,bf);a.label('noslice')
 a.e(0x000e);full(mi,a,8,3,2)
# Geometry getter/rect implementations.
for c,bm,cm,em in [('LX96F;',0x32,0x33,0x36),('LX96R;',0x65,0x66,0x69),('LX96U;',0x72,0x73,0x76)]:
 for mi,n in [(bm,'geomH306'),(cm,'geomW306')]:
  a=A();getfield(a,0,1,field(c,n));a.e(0x000f);full(mi,a,2,1,0)
 a=A();a.e(0x0022,0x29);a.c(1,0);a.c(2,0);getfield(a,3,5,field(c,'geomW306'));getfield(a,4,5,field(c,'geomH306'));a.e(0x5470,0x137,0x3210,0x0011);full(em,a,6,1,5)
# Planes' default constructor stride preserved; override from frame in g().
for c,mi,oldbf,rs in [('LX96P;',0x5b,13,16384),('LX96Q;',0x5f,14,10240)]:
 a=A();a.inv(0x70,0x1c6,1);putobj(a,2,1,oldbf);a.c(0,rs);putfield(a,0,1,field(c,'geomStride306'));a.e(0xe);full(mi,a,3,2,1)
 a=A();getfield(a,0,1,field(c,'geomStride306'));a.e(0xf);full(mi+3,a,2,1,0)
for c,mi,buf,plane,init in [('LX96F;',0x38,5,'LX96P;',0x5b),('LX96R;',0x6b,15,'LX96Q;',0x5f),('LX96U;',0x78,18,'LX96P;',0x5b)]:
 a=A();getobj(a,1,7,buf)
 if c!='LX96U;':getfield(a,2,7,field(c,'geomStride306'))
 else:a.c(2,16384)
 getfield(a,3,7,field(c,'geomW306'));getfield(a,4,7,field(c,'geomH306'))
 # The slice's capacity covers exactly the addressed bytes, including the actual inter-row stride.
 # Keep the original ByteBuffer in the frame for N.r ownership; never release a sliced address.
 if c=='LX96R;':a.e(0x0592,0x0402) # mul-int v5,v2,v4 (packed RAW10)
 else:
  a.e(0x04d8,0xff04);a.e(0x0592,0x0402);a.e(0x03da,0x0203);a.e(0x0590,0x0305)
 a.inv(0x6e,0x1fa,1);a.mr(6);a.if2(0x37,5,6,'valid')
 # Should never happen for the validated HAL allocation. Preserve the existing buffer on recovery.
 a.go('plane');a.label('valid');a.inv(0x6e,0x201,1);a.mr(1,2);a.inv(0x6e,0x1fb,1);a.inv(0x6e,0x1fd,1,5);a.inv(0x6e,0x207,1);a.mr(1,2)
 a.label('plane');a.e(0x0022,d.types.index(plane));a.inv(0x70,init,0,1);putfield(a,2,0,field(plane,'geomStride306'))
 a.inv(0x71,0x215,0);a.mr(0,2);a.e(0x0011);full(mi,a,8,1,2)
# GCam metadata: set pixel array, max RAW and active rect to real dimensions.
a=A();geom(a,2,3,7,1);inject(0x92,2055,a);nop(0x92,2051,2);nop(0x92,2053,2)
# Add exact dimensions to metadata log before registers reused by JNI.
a=A();a.e(0x0022,0x79);a.inv(0x70,0x1d8,0);a.cs(1,LLOG);a.inv(0x6e,0x1df,0,1);a.inv(0x6e,0x1dc,0,2);a.cs(1,HLOG);a.inv(0x6e,0x1df,0,1);a.inv(0x6e,0x1dc,0,3);a.inv(0x6e,0x1e1,0);a.mr(0,2);a.inv(0x71,0xcd,0);inject(0x92,2088,a)
nop(0x92,2102,2);nop(0x92,2104,3)
# SR/GR and ER output processing: real dimensions, including compact RAW10 packing.
for pos in [32,97,178,207,640,662]:
 nop(0xda,pos,2);nop(0xda,pos+2,2);inject(0xda,pos,geometry(9,10,0,1,2))
for pos in [36,182,644]:nop(0xda,pos,3)
# The frame fields carry the exact dimensions used for the just-completed operation.
for pos,c in [(114,'LX96R;'),(224,'LX96R;'),(684,'LX96R;'),(692,'LX96F;')]:
 a=A();putfield(a,9,3,field(c,'geomW306'));putfield(a,10,3,field(c,'geomH306'))
 if c=='LX96R;':a.e(0x02da,0x0509);a.e(0x02e2,0x0202);putfield(a,2,3,field(c,'geomStride306'))
 inject(0xda,pos,a)

# Plain RAW16 GR1/SR1 and ER recovery: wrap active view without converting actual stride.
# Keep original HW path on UW (full active buffer), and non-Lpng recovery untouched.
a=A();props(a,0,1,2,'X96ID');geom(a,9,10,1,2);a.c(2,8192);a.if2(0x32,9,2,'old');a.iof(2,15,d.types.index('Lpng;'));a.ifz(2,'old');a.c(2,16384);a.if2(0x34,7,2,'old');a.e(0x0322,d.types.index('LX96F;'));a.cast(15,d.types.index('Lpng;'));a.inv(0x70,0x30,3,15,6);putfield(a,7,3,field('LX96F;','geomStride306'));putfield(a,9,3,field('LX96F;','geomW306'));putfield(a,10,3,field('LX96F;','geomH306'));a.cs(2,FRAMELOG);a.inv(0x71,0xcd,2);a.e(0x0311);a.label('old');inject(0xda,693,a)
# Main-only hot-pixel pass uses valid geometry; retain aligned stride guard.
p.REPL[0xc7]={48:[0x0513,6128],62:[0x0c13,8160],64:[0x0d13,6128]}
# Keep edge215 method unreachable from mg, additionally make its body inert (safe for future callers).
# Preserve code layout/handlers rather than changing old method's signature.
a=A();a.go(87);inject(0xb2,0,a)
# Preserve 305 start diagnostic and add separate 306 log.
# Use static metadata log as authoritative, so no startup change.
orig=p.relcode
def rel(mi,co):
 if mi in FULL:
  a,r,ni,no=FULL[mi];w=a.done(0,{});return bytearray(s.pack('<HHHHII',r,ni,no,0,0,len(w))+s.pack('<%dH'%len(w),*w))
 return orig(mi,co)
p.relcode=rel
new=p.build();(D/'new.dex').write_bytes(new)
assert new[12:32]==hashlib.sha1(new[32:]).digest() and s.unpack_from('<I',new,8)[0]==zlib.adler32(new[12:])&0xffffffff
# Same aligned ZIP writer as 305, exact 292 + verified 305-based helper only.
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
 print('APK CRC, byte equality, alignment PASS',len(dst.infolist()))
print('APK SHA256',hashlib.file_digest(OUT.open('rb'),'sha256').hexdigest())
