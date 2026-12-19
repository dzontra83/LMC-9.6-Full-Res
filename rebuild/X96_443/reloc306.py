"""Re-layout only simple helper DEX sections, preserving all type/method/field IDs.
Inject independent bright-area sampler and AE correction, preserving all old branches.
"""
import struct as s,hashlib,zlib,bisect,math
from pathlib import Path
import dexinfo as d
B=d.b
NEW=['x96_bright291_on.txt','Bright-area EV (daylight, up to -0.5 EV) (291)','X96BA291Share','X96BA291Held','X96BA291Low','X96BA291Start','X96BA291Time','X96BA291Log','X96_291 bright-area share x1e5=',' held x1e5=','X96_291 bright-area EV x1000=','X96_291 bright-area held x1e5=']
strings=sorted(set(d.strings+NEW));SI={v:i for i,v in enumerate(strings)}; remap=[SI[x] for x in d.strings]
INS=True
class A:
 def __init__(self):self.w=[];self.labels={};self.fix=[]
 def e(self,*x):self.w.extend(v&65535 for v in x)
 def label(self,n):assert n not in self.labels;self.labels[n]=len(self.w)
 def br(self,op,n):self.fix.append((len(self.w),n));self.e(op,0)
 def go(self,n):self.br(0x29,n)
 def c(self,r,v):
  if -8<=v<=7:self.e(0x12|r<<8|(v&15)<<12)
  elif -32768<=v<=32767:self.e(0x13|r<<8,v)
  else:self.e(0x14|r<<8,v,v>>16)
 def cf(self,r,v):self.c(r,s.unpack('<i',s.pack('<f',v))[0])
 def cs(self,r,v):self.e(0x1a|r<<8,SI[v])
 def inv(self,op,m,*regs):self.e(op|len(regs)<<12,m,sum(r<<(4*i) for i,r in enumerate(regs)))
 def mr(self,r,kind=0):self.e((0x0a+kind)|r<<8)
 def cast(self,r,t):self.e(0x1f|r<<8,t)
 def iof(self,r,obj,t):self.e(0x20|r<<8|obj<<12,t)
 def ifz(self,r,l,op=0x38):self.br(op|r<<8,l)
 def if2(self,op,x,y,l):self.br(op|x<<8|y<<12,l)
 def get(self,m,k,out,tmp):self.cs(tmp,k);self.inv(0x72,0x21f,m,tmp);self.mr(out,2)
 def puti(self,m,k,r,tmp,obj):self.cs(tmp,k);self.inv(0x71,0x1be,r);self.mr(obj,2);self.inv(0x72,0x221,m,tmp,obj)
 def putj(self,m,k,r,tmp,obj):self.cs(tmp,k);self.inv(0x71,0x1c2,r,r+1);self.mr(obj,2);self.inv(0x72,0x221,m,tmp,obj)
 def geti(self,m,k,r,tmp,default,label):self.get(m,k,r,tmp);self.ifz(r,label+'_missing');self.cast(r,0x70);self.inv(0x6e,0x1bb,r);self.mr(r);self.go(label+'_done');self.label(label+'_missing');self.c(r,default);self.label(label+'_done')
 def getj(self,m,k,r,tmp,missing):self.get(m,k,r,tmp);self.ifz(r,missing);self.cast(r,0x71);self.inv(0x6e,0x1bf,r);self.mr(r,1)
 def flag(self,r,k):self.cs(r,k);self.inv(0x71,0xbc,r);self.mr(r)
 def log_int(self,prefix,r,tmp,sb):self.e(0x22|sb<<8,0x79);self.inv(0x70,0x1d8,sb);self.cs(tmp,prefix);self.inv(0x6e,0x1df,sb,tmp);self.inv(0x6e,0x1dc,sb,r);self.inv(0x6e,0x1e1,sb);self.mr(tmp,2);self.inv(0x71,0xcd,tmp)
 def done(self,base,oldmap):
  w=self.w.copy()
  for i,n in self.fix:
   t=oldmap[n] if isinstance(n,int) else base+self.labels[n];delta=t-(base+i);assert -32768<=delta<=32767 and delta;w[i+1]=delta&65535
  return w
MARK=NEW[0]
# hp278: move its incoming argument from expanded register file; independent marker OR old gate.
h0=A();h0.e(0xf907);h0.flag(10,MARK);h0.ifz(10,8,0x39)
# At old lf call, calculate bright metric on the same sampled preview; keep positive-stride call unmodified.
h=A();h.ifz(10,'old');h.inv(0x71,0xde);h.mr(0);h.ifz(0,'checkold')
# Restrict to 12 MP VF-size frames; skip full-res burst buffers.
h.c(0,4096);h.if2(0x36,6,0,'checkold');h.c(0,3072);h.if2(0x36,7,0,'checkold')
h.e(0x507b);h.inv(0x71,7,4,0,6,7);h.mr(8);h.ifz(8,'checkold',0x3a)
h.puti(1,'X96BA291Share',8,2,3);h.log_int('X96_291 bright-area share x1e5=',8,2,0)
h.inv(0x71,0x168);h.mr(11,1);h.putj(1,'X96BA291Time',11,2,3)
h.c(0,20000);h.if2(0x35,8,0,'minok');h.c(8,20000);h.label('minok');h.c(0,50000);h.if2(0x37,8,0,'maxok');h.c(8,50000);h.label('maxok')
h.geti(1,'X96BA291Held',10,2,20000,'held');h.if2(0x36,8,10,'set');h.if2(0x32,8,10,'resetlow')
# Falling share: ignore <2%-point variations except when reaching zero term.
h.c(0,20000);h.if2(0x32,8,0,'fall');h.e(0x0091,0x080a);h.c(2,2000);h.if2(0x34,0,2,'resetlow')
h.label('fall');h.geti(1,'X96BA291Low',0,2,0,'low');h.e(0x00d8,0x0100);h.puti(1,'X96BA291Low',0,2,3);h.c(2,3);h.if2(0x34,0,2,'checkold')
h.getj(1,'X96BA291Start',13,2,'set');h.e(0x0d9c,0x0d0b);h.e(0x0216,3000);h.e(0x0031,0x020d);h.ifz(0,'checkold',0x3a)
h.label('set');h.puti(1,'X96BA291Held',8,2,3);h.putj(1,'X96BA291Start',11,2,3);h.log_int('X96_291 bright-area held x1e5=',8,2,0)
h.label('resetlow');h.c(0,0);h.puti(1,'X96BA291Low',0,2,3)
h.label('checkold');h.flag(0,'x96_hp278_on.txt');h.ifz(0,123)
h.label('old')
# AE result: all existing paths return at 760. Apply the independent term AFTER stock/current curve.
a=A();a.flag(0,MARK);a.ifz(0,'ret');a.inv(0x71,0xde);a.mr(0);a.ifz(0,'ret');a.iof(0,14,0x6f);a.ifz(0,'ret')
a.inv(0x71,0x1e3);a.mr(5,2);a.get(5,'X96ID',7,6);a.ifz(7,'ret')
for k in ['3','4','5','9']:
 a.cs(6,k);a.inv(0x6e,0x1c7,6,7);a.mr(8);a.ifz(8,'rear',0x39)
a.go('ret');a.label('rear');a.get(5,'X96MANUALNS',7,6);a.ifz(7,'ret',0x39)
a.getj(5,'X96VET',0,6,'ret');a.get(5,'X96VISO',7,6);a.ifz(7,'ret');a.cast(7,0x70);a.inv(0x6e,0x1bb,7);a.mr(8);a.ifz(8,'ret',0x3d);a.e(0x8281);a.e(0x009d,0x0200)
a.e(0x0216,0);a.e(0x0831,0x0200);a.ifz(8,'ret',0x3d);a.e(0x0217,0x9400,0x7735);a.e(0x0831,0x0200);a.ifz(8,'ret',0x3c)
# sample freshness 5s (8-frame cadence), no stale state after camera open.
a.getj(5,'X96BA291Time',0,6,'ret');a.inv(0x71,0x168);a.mr(2,1);a.e(0x029c,0x0002);a.e(0x0016,5000);a.e(0x0831,0x0002);a.ifz(8,'ret',0x3c)
a.geti(5,'X96BA291Held',9,6,20000,'aheld');a.c(8,20000);a.if2(0x37,9,8,'ret');a.e(0x0991,0x0809);a.e(0x9982);a.cf(8,-1.0/60000);a.e(0x09a8,0x0809)
a.cast(14,0x6f);a.inv(0x6e,0x1b9,14);a.mr(8);a.e(0x08a6,0x0908);a.inv(0x71,0x1ba,8);a.mr(14,2)
# Deduplicate applied-EV log; record in milliEV.
a.cf(8,1000.0);a.e(0x08a8,0x0908);a.inv(0x71,0x1c4,8);a.mr(8);a.geti(5,'X96BA291Log',9,6,1,'alog');a.if2(0x32,8,9,'ret');a.puti(5,'X96BA291Log',8,6,7);a.log_int('X96_291 bright-area EV x1000=',8,6,7)
a.label('ret')
# Clear only new state on rear camera open; original properties unchanged.
reset=A()
for k in NEW[2:8]:reset.cs(1,k);reset.inv(0x72,0x222,3,1)
# UI and marker whitelist, independent checkbox.
u=A();u.c(6,3);u.cs(7,NEW[1]);u.e(0x074d,0x0604);u.flag(7,MARK);u.e(0x074e,0x0605)
v=A();v.c(2,3);v.cs(3,MARK);v.e(0x034d,0x0201)
m=A();m.cs(1,MARK);m.inv(0x6e,0x1d2,1,5);m.mr(0);m.ifz(0,43,0x39)
# On any Experimental change clear new state as well (restart follows).
clear=A()
for k in NEW[2:8]:clear.cs(5,k);clear.inv(0x72,0x222,0,5)
IN={0xc9:{0:h0,81:h},0x92:{382:reset,760:a},0xd4:{41:m},0x2e:{96:u},0x2f:{19:v,69:clear}}
REPL={0x2e:{51:[0x0313,4]},0x2f:{0:[0x0013,4]}}
REGS={0xc9:16}
OUTS={}
# DEX relocation. This helper has no debug, annotation, switch or array payload sections.
def uleb(n):
 z=bytearray()
 while n>=128:z.append((n&127)|128);n>>=7
 z.append(n);return bytes(z)
def sleb(n):
 z=bytearray()
 while True:
  b=n&127;n>>=7;end=(n==0 and not b&64) or (n==-1 and b&64);z.append(b if end else b|128)
  if end:return bytes(z)
def rleb(p,signed=False):
 n=0;sh=0
 while True:
  q=B[p];p+=1;n|=(q&127)<<sh;sh+=7
  if q<128:return (n-(1<<sh) if signed and q&64 else n),p

def relcode(mi,co):
 r,ni,no,nt,dbg,n=s.unpack_from('<HHHHII',B,co);assert dbg==0
 w=list(s.unpack_from('<%dH'%n,B,co+16));items=list(d.ins(w));adds=IN.get(mi,{});rep=REPL.get(mi,{})
 assert all(k in {p for p,x in items} for k in adds|rep)
 oldmap={};instrmap={};p=0
 for i,x in items:
  oldmap[i]=p;p+=len(adds[i].w) if i in adds else 0;instrmap[i]=p;p+=len(rep.get(i,x))
 oldmap[n]=p;out=[]
 for i,x0 in items:
  if i in adds:out+=adds[i].done(len(out),oldmap)
  x=list(rep.get(i,x0));op=x[0]&255;here=len(out);assert here==instrmap[i]
  if 0x52<=op<=0x6d:x[1]=FREMAP[x[1]]
  if op==0x1a:x[1]=remap[x[1]]
  elif op==0x1b:
   st=x[1]|x[2]<<16;st=remap[st];x[1]=st&65535;x[2]=st>>16
  elif op==0x28:
   delta=s.unpack('b',bytes([x[0]>>8]))[0];delta=oldmap[i+delta]-here;assert -128<=delta<=127 and delta;x[0]=(x[0]&255)|((delta&255)<<8)
  elif op==0x29 or 0x32<=op<=0x3d:
   delta=s.unpack('<h',s.pack('<H',x[1]))[0];delta=oldmap[i+delta]-here;assert -32768<=delta<=32767 and delta;x[1]=delta&65535
  elif op==0x2a:
   delta=s.unpack('<i',s.pack('<HH',*x[1:]))[0];delta=oldmap[i+delta]-here;x[1]=delta&65535;x[2]=(delta>>16)&65535
  assert op not in (0x26,0x2b,0x2c) and x[0] not in (0x100,0x200,0x300)
  if INS and (0x6e<=op<=0x78) and x[1]>=145:x[1]+=1
  out+=x
 res=bytearray(s.pack('<HHHHII',REGS.get(mi,r),ni,OUTS.get(mi,no),nt,0,len(out))+s.pack('<%dH'%len(out),*out))
 if not nt:return res
 if len(out)&1:res+=b'\0\0'
 tp=co+16+n*2+(2 if n&1 else 0);hp=tp+nt*8;nh,pos=rleb(hp);handlers=bytearray(uleb(nh));offs={}
 for _ in range(nh):
  offs[pos-hp]=len(handlers);cnt,pos=rleb(pos,True);handlers+=sleb(cnt)
  for j in range(abs(cnt)):
   ty,pos=rleb(pos);addr,pos=rleb(pos);handlers+=uleb(ty)+uleb(oldmap[addr])
  if cnt<=0:addr,pos=rleb(pos);handlers+=uleb(oldmap[addr])
 for j in range(nt):
  start,count,off=s.unpack_from('<IHH',B,tp+j*8);newstart=oldmap[start];newcount=oldmap[start+count]-newstart;assert 0<newcount<=65535;res+=s.pack('<IHH',newstart,newcount,offs[off])
 res+=handlers;return res

def build():
 h=list(s.unpack_from('<20I',B,32));_,_,_,_,_,oldmapoff,ns,so,nt,to,np,po,nf,fo,nm,mo,nc,co,ds,do=h
 shift=8*int(INS)+(len(strings)-ns)*4+(len(FIELDS)-nf)*8
 out=bytearray(B[:112]);out+=b'\0'*(4*len(strings));newto=len(out)
 for i in range(nt):out+=s.pack('<I',remap[d.u4(to+4*i)])
 newpo=len(out)
 for i in range(np):a,b,c=s.unpack_from('<III',B,po+12*i);out+=s.pack('<III',remap[a],b,c+shift if c else 0)
 newfo=len(out)
 for a,b,c in FIELDS:out+=s.pack('<HHI',a,b,SI[c])
 newmo=len(out)
 assert not INS or (d.methods[144][0]=='LX96V;' and d.methods[145][0]=='Lacquire;')
 for i in range(nm):
  a,b,c=s.unpack_from('<HHI',B,mo+8*i)
  if INS and i==145:out+=s.pack('<HHI',d.u2(mo+8*144),d.u2(mo+8*144+2),SI['ztemp411'])
  out+=s.pack('<HHI',a,b,remap[c])
 nm+=int(INS)
 newco=len(out);out+=b'\0'*(32*nc);assert len(out)==do+shift
 # Preserve type_lists with old relative offset.
 old_code=min(d.codes.values());out+=B[do:old_code];newdo=do+shift;newcode=len(out)
 offsets={}
 for mi,off in sorted(d.codes.items(),key=lambda x:x[1]):
  out+=b'\0'*((-len(out))%4);offsets[mi]=len(out);out+=relcode(mi,off)
 # string data raw byte copy (preserve MUTF8), insert new ASCII strings in sorted order.
 oldstr={}
 for i,name in enumerate(d.strings):
  p=d.u4(so+4*i);_,q=rleb(p);oldstr[name]=B[p:B.index(0,q)+1]
 if INS:out+=b'\0'*((-len(out))%4);offsets[145_000]=len(out);out+=HELPER
 newstr=len(out)
 for i,name in enumerate(strings):
  s.pack_into('<I',out,112+4*i,len(out));out+=oldstr.get(name,uleb(len(name))+name.encode()+b'\0')
 newcd=len(out)
 for j in range(nc):
  vals=list(s.unpack_from('<8I',B,co+32*j));p=vals[6];assert vals[5]==0 and vals[7]==0
  vals[3]=vals[3]+shift if vals[3] else 0
  if vals[4]!=0xffffffff:vals[4]=remap[vals[4]]
  if p:
   vals[6]=len(out);sizes=[]
   for _ in range(4):n,p=rleb(p);sizes.append(n)
   fgroups=[]
   for n in sizes[:2]:
    group=[];fi=0
    for _ in range(n):
     a,p=rleb(p);b,p=rleb(p);fi+=a;group.append((FREMAP[fi],b))
    fgroups.append(group)
   fgroups[1]+=NEW_BY_CLASS.get(vals[0],[])
   sizes[1]=len(fgroups[1]);isv=INS and d.types[vals[0]]=='LX96V;'
   original_sizes=sizes.copy();sizes[2]+=int(isv);out+=b''.join(uleb(n) for n in sizes)
   for group in fgroups:
    prev=0
    for fi,flags in sorted(group):out+=uleb(fi-prev)+uleb(flags);prev=fi
   for groupno,n in enumerate(original_sizes[2:]):
    mi=0;group=[]
    for _ in range(n):
     delta,p=rleb(p);mi+=delta;flags,p=rleb(p);off,p=rleb(p);group.append((mi+(INS and mi>=145),flags,offsets[mi] if off else 0))
    if isv and groupno==0:group.append((145,9,offsets[145_000]))
    prev=0
    for idx,flags,off in sorted(group):out+=uleb(idx-prev)+uleb(flags)+uleb(off);prev=idx
  s.pack_into('<8I',out,newco+32*j,*vals)
 out+=b'\0'*((-len(out))%4);newmap=len(out)
 maps=[(0,1,0),(1,len(strings),112),(2,nt,newto),(3,np,newpo),(4,len(FIELDS),newfo),(5,nm,newmo),(6,nc,newco),(0x1001,198,newdo),(0x2001,len(offsets),newcode),(0x2002,len(strings),newstr),(0x2000,nc,newcd),(0x1000,1,newmap)]
 out+=s.pack('<I',len(maps))+b''.join(s.pack('<HHII',typ,0,n,off) for typ,n,off in maps)
 s.pack_into('<20I',out,32,len(out),112,0x12345678,0,0,newmap,len(strings),112,nt,newto,np,newpo,len(FIELDS),newfo,nm,newmo,nc,newco,len(out)-newdo,newdo)
 out[12:32]=hashlib.sha1(out[32:]).digest();s.pack_into('<I',out,8,zlib.adler32(out[12:])&0xffffffff)
 return out
if __name__=='__main__':Path('new.dex').write_bytes(build())

