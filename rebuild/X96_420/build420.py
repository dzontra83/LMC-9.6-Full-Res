import struct
from dex import Dex,uleb
import struct as s,hashlib,zlib,sys,tempfile,copy
from zipfile import ZipFile
from pathlib import Path
def enc(x):
 return bytes([x]) if x<128 else bytes([128|(x&127)])+enc(x>>7)
def words(w):return s.pack('<%dH'%len(w),*w)
def patch(path,num):
 d=Dex(path);b=bytearray(d.b)
 U=lambda p:s.unpack_from('<I',b,p)[0]
 def put(p,x):s.pack_into('<I',b,p,x)
 ins={}
 def edit(i,k,w):
  p=d.code[i]+16+k*2;b[p:p+2*len(w)]=words(w)
 def prefix(i,w,catch=None):
  p=d.code[i];h,old=d.insns(i);n=len(w);assert n%2==0 and U(p+8)==0
  put(p+12,len(old)+n)
  ins[p+16]=words(w)
  if catch:
   assert h[3]==0
   s.pack_into('<HH',b,p+4,3,1)
   end=p+16+2*((len(old)+1)&~1)
   ins[end]=s.pack('<IHH',0,catch,1)+bytes([1,0,catch+1,0])
  elif h[3]:
   end=p+16+2*((len(old)+1)&~1)
   assert h[3]==1 and b[end+8:end+10]==bytes([1,0])
   put(end,U(end)+n)
   a,q=uleb(b,end+10);assert len(enc(a+n))==q-end-10
   b[end+10:q]=enc(a+n)
 if num==2:
  # Relay ISO commits and Auto reset using the existing reflective acquire bridge.
  # Both arguments reference the same boxed integer. Catch bridge failures locally.
  for name in ['f','l']:
   i,=d.find('Llnz;',name)
   w=[0x12] if name=='f' else [0x3055,10358,0x38,0,0x4001]
   w += [0x1071,7409,0,0x20c]+list(d.insns(13940)[1][6:18])+[0x3072,8724,0x220]
   n=len(w);w += [0x328,0x0d,0]
   if len(w)%2:w.append(0)
   if name=='l':w[3]=len(w)-2
   prefix(i,w,n)
 else:
  key=d.strings.index('x96_manualiso238_off.txt') # process map only, never read file
  # UI relay. Only matching Integer references select this new path.
  w=[0xed33,0,0xd020,112,0x38,0,0xd1f,112,
     0x106e,445,13,0x0a,0x71,485,0,0x10c,0x21a,key,
     0x3d,6,0x3072,548,0xd21,0x428,0x2072,549,0x21,0x12,0x11]
  if len(w)%2:w.append(0)
  w[1]=len(w);w[5]=len(w)-4
  prefix(148,w)
  # Positive shutter event is manual. Zero resets it.
  edit(148,788,[0]*4)
  # fire150: use explicit ISO first. Otherwise take metered ISO for short
  # shutters and retain existing long plan ISO fallback.
  def get(k,r):return [0x1a,k,0x2072,546,9,0x0c+(r<<8)]
  w=get(d.strings.index('X96MANUALNS'),8)+get(key,4)
  w += [0x438,8,0x4307,0x838,1282-1257,0x8207,0x29,1282-1260]
  assert len(w)==20
  w += [0x838,1312-1262,0x8207]+get(d.strings.index('X96MISO'),3)+[0x339,1282-1271,0x7307]
  edit(189,1242,w+[0]*(40-len(w)))
  # ISO-only must also bypass both auto planners.
  prefix(160,[0x71,485,0,0x0c,0x11a,key,0x2072,546,0x10,0x10c,0x138,4,0xe11,0])
 # Shift code and following sections. Both DEX images have no debug section.
 def shift(x):return x+sum(len(v) for p,v in ins.items() if p<=x)
 m=U(52);put(52,shift(m));put(32,shift(len(b)));put(104,shift(len(b))-U(108))
 for j in range(U(m)):
  p=m+4+j*12+8;put(p,shift(U(p)))
 for j in range(U(56)):
  p=U(60)+4*j;put(p,shift(U(p)))
 for j in range(U(96)):
  p=U(100)+32*j+24;t=U(p);put(p,shift(t))
  if not t:continue
  counts=[]
  for k in range(4):v,t=uleb(b,t);counts.append(v)
  for k in range(2*sum(counts[:2])):_,t=uleb(b,t)
  for k in range(sum(counts[2:])):
   _,t=uleb(b,t);_,t=uleb(b,t);v,q=uleb(b,t)
   e=enc(shift(v));assert len(e)==q-t;b[t:q]=e;t=q
 for p,v in sorted(ins.items(),reverse=True):b[p:p]=v
 b[12:32]=hashlib.sha1(b[32:]).digest();put(8,zlib.adler32(b[12:]))
 path.write_bytes(b);nd=Dex(path)
 assert nd.strings==d.strings and nd.methods==d.methods and nd.fields==d.fields
 assert nd.code=={k:shift(v) for k,v in d.code.items()}
 for i in d.code:
  if i not in ([13811,13805] if num==2 else [148,160,189]):assert d.insns(i)==nd.insns(i)
 return b
def repack(src, out, data):
    # Preserve original compressed bytes, filenames and metadata. Rebuild alignment extras.
    def align(z, info):
        extra, keep, pos = info.extra, bytearray(), 0
        while pos < len(extra):
            tag, length = struct.unpack_from('<HH', extra, pos)
            end = pos + 4 + length
            assert end <= len(extra)
            if tag != 0xd935:
                keep.extend(extra[pos:end])
            pos = end
        info.extra = bytes(keep)
        if info.compress_type == 0:
            size = 16384 if info.filename.startswith('lib/') else 4
            offset = z.fp.tell() + 30 + len(info._encodeFilenameFlags()[0]) + len(keep)
            if offset % size:
                pad = (-offset - 4) % size
                info.extra += struct.pack('<HH', 0xd935, pad) + bytes(pad)

    def data_offset(handle, i):
        handle.seek(i.header_offset + 26)
        n, e = struct.unpack('<HH', handle.read(4))
        return i.header_offset + 30 + n + e

    with ZipFile(src) as z, ZipFile(out, 'w', allowZip64=False, compresslevel=6) as dst:
        assert len(set(z.namelist())) == len(z.namelist())
        for entry in z.infolist():
            info = copy.copy(entry)
            assert not info.flag_bits
            align(dst, info)
            if info.filename in data:
                dst.writestr(info, data[info.filename], compresslevel=6)
                continue
            z.fp.seek(data_offset(z.fp, info))
            info.header_offset = dst.fp.tell()
            dst.fp.write(info.FileHeader(False))
            left = entry.compress_size
            while left:
                part = z.fp.read(min(left, 4 << 20))
                if not part:
                    raise EOFError(info.filename)
                dst.fp.write(part)
                left -= len(part)
            dst.filelist.append(info)
            dst.NameToInfo[info.filename] = info
            dst.start_dir = dst.fp.tell()
            dst._didModify = True
    with ZipFile(src) as z, ZipFile(out) as dst, out.open('rb') as stream:
        assert dst.namelist() == z.namelist()
        assert dst.testzip() is None
        for info in dst.infolist():
            name = info.filename
            assert dst.read(name) == (data[name] if name in data else z.read(name)), name
            if not info.compress_type:
                assert data_offset(stream, info) % (16384 if name.startswith('lib/') else 4) == 0, name
        print(f'APK CRC, alignment and entry equality passed ({len(dst.namelist())} entries).')
src=Path(sys.argv[1]);assert hashlib.sha256(src.read_bytes()).hexdigest()=='387fa284f753862071b3ac93810fc8f866d6abf1f2e1669a589364d7877f982a'
data={}
with ZipFile(src) as z:
 for n in (2,5):
  name='classes%d.dex'%n;p=Path('420_'+name);p.write_bytes(z.read(name));data[name]=patch(p,n)
repack(src,Path('XENIUS_X96_420_UNSIGNED.apk'),data)
