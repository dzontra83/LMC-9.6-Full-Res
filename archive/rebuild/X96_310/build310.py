#!/usr/bin/env python3
import struct as s,hashlib,zlib,zipfile,copy,sys
from pathlib import Path
D=Path(__file__).resolve().parent
BASE,OUT=map(Path,sys.argv[1:3]);assert hashlib.file_digest(BASE.open('rb'),'sha256').hexdigest()=='b1b94f9bb41f6fda3a8c552c03b0cff9f4fa9fac22ea6381f1503d6dc3fc76fc';z=zipfile.ZipFile(BASE);(D/'base.dex').write_bytes(z.read('classes5.dex'))
import dexinfo as d,reloc306 as p
A=p.A
# Reuse retired warmup method slots, not the capture/session code.
newnames=['acquire','X96AE309State','X96AE309Sample','X96AE309Pending','X96AE309Bypass','ae309View','ae309Session','ae309Deadline','postDelayed','performClick','isAttachedToWindow','isShown','isEnabled','X96_310 AE guard deferred shutter','X96_310 AE guard released stable','X96_310 AE guard released timeout','X96_310 AE guard cancelled','X96_310 AE guard reflection failure','X96_305 exact 308 base; X96_310 AE guard; NO WARMUP']
oldmsg=next(x for x in d.strings if x.startswith('X96_305 exact 307 base'))
p.strings=sorted(set(d.strings+newnames));p.SI={v:i for i,v in enumerate(p.strings)};p.remap=[p.SI[v] for v in d.strings];p.remap[d.strings.index(oldmsg)]=p.SI[newnames[-1]] # old string retained, only its use changed; sorted IDs remain intact
oldfields=[(c,t,d.strings[n]) for c,t,n in [s.unpack_from('<HHI',d.b,d.u4(84)+8*i) for i in range(d.u4(80))]]
cls=d.types.index('Lacquire;');obj=d.types.index('Ljava/lang/Object;');lng=d.types.index('J');nf=[(cls,obj,'ae309View'),(cls,obj,'ae309Session'),(cls,lng,'ae309Deadline')];p.FIELDS=sorted(oldfields+nf,key=lambda x:(x[0],p.SI[x[2]],x[1]));idx={x:i for i,x in enumerate(p.FIELDS)};p.FREMAP=[idx[x] for x in oldfields];p.NEW_BY_CLASS={cls:[(idx[x],1) for x in nf]}
FV,FS,FD=[idx[x] for x in nf];p.IN={};p.REPL={};p.REGS={};FULL={}
MAP=0x1e3;GET=0x21f;PUT=0x221;REM=0x222;LOG=0xcd;NOW=0x168;BOOL=0x1b1;LVAL=0x1bf;LBOX=0x1c2;IVAL=0x1bb;IBOX=0x1be;ARR=0xb6;CLARR=0xb5;CL=0x6d # actual class type below
CL=d.types.index('Ljava/lang/Class;');LONG=d.types.index('Ljava/lang/Long;');INT=d.types.index('Ljava/lang/Integer;');BOOLEAN=d.types.index('Ljava/lang/Boolean;');RUN=d.types.index('Ljava/lang/Runnable;');THROW=d.types.index('Ljava/lang/Throwable;')

def props(a,r):a.inv(0x71,MAP);a.mr(r,2)
def put(a,m,k,v,t):a.cs(t,k);a.inv(0x72,PUT,m,t,v)
def remove(a,m,k,t):a.cs(t,k);a.inv(0x72,REM,m,t)
def get(a,m,k,v,t):a.get(m,k,v,t)
def log(a,msg,t=0):a.cs(t,msg);a.inv(0x71,LOG,t)
def ret(a,r=0,kind=0):a.e((0x0f+kind)|r<<8)
def long(a,r,v):a.e(0x16|r<<8,v)
def cmp(a,r,x,y):a.e(0x31|r<<8,x|y<<8)
def addj(a,r,x,y):a.e(0x9b|r<<8,x|y<<8)
def subj(a,r,x,y):a.e(0x9c|r<<8,x|y<<8)
def mulj(a,r,x,y):a.e(0x9d|r<<8,x|y<<8)
def array(a,r,n,t):a.c(r,n);a.e(0x23|r<<8|r<<12,t)
def arrput(a,v,ar,i,tmp):a.c(tmp,i);a.e(0x4d|v<<8,ar|tmp<<8)
def arrget(a,v,ar,i,tmp):a.c(tmp,i);a.e(0x46|v<<8,ar|tmp<<8)
def field(a,op,r,o,f):a.e(op|r<<8|o<<12,f)
def method(a,view,name,classes,methodr,t):a.inv(0x6e,0x1c8,view);a.mr(methodr,2);a.cs(t,name);a.inv(0x6e,0x1b6,methodr,t,classes);a.mr(methodr,2)
def zeroarg(a,view,name,out,classes,args,tmp):array(a,classes,0,CLARR);method(a,view,name,classes,out,tmp);array(a,args,0,ARR);a.inv(0x6e,0x1f8,out,view,args);a.mr(out,2)
def post(a,view,this,ok,classes,args,tmp,wide,box):
 array(a,classes,2,CLARR);a.e(0x1c|tmp<<8,RUN);arrput(a,tmp,classes,0,box);a.e(0x62|tmp<<8,p.FREMAP[0x83]);arrput(a,tmp,classes,1,box)
 method(a,view,'postDelayed',classes,ok,tmp);array(a,args,2,ARR);arrput(a,this,args,0,tmp);long(a,wide,100);a.inv(0x71,LBOX,wide,wide+1);a.mr(box,2);arrput(a,box,args,1,tmp);a.inv(0x6e,0x1f8,ok,view,args);a.mr(ok,2);a.cast(ok,BOOLEAN);a.inv(0x6e,0x1b0,ok);a.mr(ok)
# guard eligibility + session snapshot. only main, 50 MP, automatic ZSL.
def eligible(a,m,session,tmp,other,fail):
 a.inv(0x71,0xde);a.mr(tmp);a.ifz(tmp,fail);a.inv(0x71,0xc4);a.mr(tmp);a.ifz(tmp,fail,0x39);get(a,m,'X96CAM',other,tmp);a.cs(tmp,'3');a.inv(0x6e,0x1c7,tmp,other);a.mr(tmp);a.ifz(tmp,fail);get(a,m,'X96ID',other,tmp);a.cs(tmp,'3');a.inv(0x6e,0x1c7,tmp,other);a.mr(tmp);a.ifz(tmp,fail);get(a,m,'X96MANUALNS',other,tmp);a.ifz(other,fail,0x39);get(a,m,'X96MAE',other,tmp);a.ifz(other,'aeauto'+str(len(a.w)));lab='aeauto'+str(len(a.w)-2) # fix label explicitly below
 # branch target name derived from actual instruction offset before branch
 target=a.fix[-1][1];a.cast(other,INT);a.inv(0x6e,IVAL,other);a.mr(tmp);a.ifz(tmp,fail);a.label(target);get(a,m,'X96S',session,tmp);a.ifz(session,fail)
# Sample previous TET and AE state; snapshots published atomically. sample [session, elapsedRealtime, TET, streak].
a=A();props(a,0);get(a,0,'X96S',1,2);a.ifz(1,'end');get(a,0,'X96CAM',3,2);a.cs(2,'3');a.inv(0x6e,0x1c7,2,3);a.mr(2);a.ifz(2,'end');get(a,0,'X96VET',3,2);a.ifz(3,'end');a.cast(3,LONG);a.inv(0x6e,LVAL,3);a.mr(4,1);get(a,0,'X96VISO',3,2);a.ifz(3,'end');a.cast(3,INT);a.inv(0x6e,IVAL,3);a.mr(3);a.e(0x81|6<<8|3<<12);mulj(a,4,4,6);long(a,6,0);cmp(a,2,4,6);a.ifz(2,'end',0x3d);a.inv(0x71,NOW);a.mr(6,1);a.c(8,0);get(a,0,'X96AE309State',3,2);a.ifz(3,'publish');a.cast(3,INT);a.inv(0x6e,IVAL,3);a.mr(3);a.c(2,2);a.if2(0x32,3,2,'stableae');a.c(2,3);a.if2(0x33,3,2,'publish');a.label('stableae');a.c(8,1);get(a,0,'X96AE309Sample',9,2);a.ifz(9,'publish');a.cast(9,ARR);arrget(a,3,9,0,2);a.if2(0x33,1,3,'publish');arrget(a,3,9,1,2);a.cast(3,LONG);a.inv(0x6e,LVAL,3);a.mr(10,1);subj(a,10,6,10);long(a,12,650);cmp(a,2,10,12);a.ifz(2,'publish',0x3c);arrget(a,3,9,2,2);a.cast(3,LONG);a.inv(0x6e,LVAL,3);a.mr(10,1)
# compare 0.85*old <= new <= 1.15*old, using doubles? TET fits long x100. integer long arithmetic.
long(a,12,100);mulj(a,12,4,12);long(a,14,85);mulj(a,14,10,14);cmp(a,2,12,14);a.ifz(2,'publish',0x3a);long(a,14,115);mulj(a,14,10,14);cmp(a,2,12,14);a.ifz(2,'publish',0x3c);arrget(a,3,9,3,2);a.cast(3,INT);a.inv(0x6e,IVAL,3);a.mr(3);a.c(2,2);a.if2(0x35,3,2,'twostable');a.e(0xd8|8<<8,0x0103);a.go('publish');a.label('twostable');a.c(8,2)
a.label('publish');array(a,9,4,ARR);arrput(a,1,9,0,2);a.inv(0x71,LBOX,6,7);a.mr(3,2);arrput(a,3,9,1,2);a.inv(0x71,LBOX,4,5);a.mr(3,2);arrput(a,3,9,2,2);a.inv(0x71,IBOX,8);a.mr(3,2);arrput(a,3,9,3,2);put(a,0,'X96AE309Sample',9,2);a.label('end');a.e(0xe);FULL[0x111]=(a,16,0,3,None)
# readiness method, reuses unused warmstamp282(String). Require fresh sample, 2 successive converged stable samples.
a=A();props(a,0);get(a,0,'X96S',1,2);get(a,0,'X96AE309Sample',3,2);a.ifz(3,'no');a.cast(3,ARR);arrget(a,4,3,0,2);a.if2(0x33,1,4,'no');arrget(a,4,3,1,2);a.cast(4,LONG);a.inv(0x6e,LVAL,4);a.mr(4,1);a.inv(0x71,NOW);a.mr(6,1);subj(a,6,6,4);long(a,4,550);cmp(a,2,6,4);a.ifz(2,'no',0x3c);long(a,4,0);cmp(a,2,6,4);a.ifz(2,'no',0x3a);arrget(a,4,3,3,2);a.cast(4,INT);a.inv(0x6e,IVAL,4);a.mr(4);a.c(2,2);a.if2(0x34,4,2,'no');a.c(0,1);ret(a);a.label('no');a.c(0,0);ret(a);FULL[0x113]=(a,9,1,2,None)
# store sample in original preview exposure result path (v7 is AE state; preserve original log builder).
a=A();a.ifz(7,'nostate');put(a,5,'X96AE309State',7,6);a.go('sample');a.label('nostate');remove(a,5,'X96AE309State',6);a.label('sample');a.inv(0x71,0x111);p.IN[0x92]={2377:a}
# X96_310: reset only in branch-local blocks with initialized map. CU3438 is a shared join, not a session-specific path.
for pos,m,t in [(382,3,1),(3417,5,6),(3433,5,6)]:
 a=A()
 for k in ('X96AE309State','X96AE309Sample','X96AE309Pending','X96AE309Bypass'):remove(a,m,k,t)
 p.IN[0x92][pos]=a
# Shutter bridge injected before original apply, catch handled in classes3. this=12, key=13, view=14.
a=A();a.cs(0,'acquire');a.inv(0x6e,0x1c7,0,13);a.mr(0);a.ifz(0,'original');props(a,0);get(a,0,'X96AE309Bypass',1,2);a.if2(0x33,1,14,'notbypass');remove(a,0,'X96AE309Bypass',2);a.go('pass');a.label('notbypass');eligible(a,0,1,2,3,'pass');get(a,0,'X96AE309Pending',3,2);a.ifz(3,'notpending');a.go('consume');a.label('notpending');a.c(2,0);a.inv(0x71,0x113,2);a.mr(2);a.ifz(2,'pass',0x39)
field(a,0x5b,14,12,FV);field(a,0x5b,1,12,FS);a.inv(0x71,NOW);a.mr(4,1);long(a,6,2500);addj(a,4,4,6);field(a,0x5a,4,12,FD);post(a,14,12,3,5,6,7,8,10);a.ifz(3,'pass');put(a,0,'X96AE309Pending',12,2);log(a,'X96_310 AE guard deferred shutter',2);a.label('consume');a.c(0,1);a.go('boolean');a.label('pass');a.c(0,0);a.label('boolean');a.inv(0x71,BOOL,0);a.mr(0,2);ret(a,0,2);a.label('original');p.IN[0x92][0]=a
# Runnable polling code: dispatch using a field on the fresh bridge instance. Catch reflection failures, cancel stale click.
a=A();field(a,0x54,1,15,FV);a.ifz(1,'original');a.label('try');props(a,0);get(a,0,'X96AE309Pending',2,3);a.if2(0x33,2,15,'finish');eligible(a,0,4,2,3,'cancel');field(a,0x54,2,15,FS);a.if2(0x33,2,4,'cancel');
for n in ('isAttachedToWindow','isShown','isEnabled'):
 zeroarg(a,1,n,3,5,6,7);a.cast(3,BOOLEAN);a.inv(0x6e,0x1b0,3);a.mr(3);a.ifz(3,'cancel')
a.c(2,0);a.inv(0x71,0x113,2);a.mr(2);a.ifz(2,'stable',0x39);field(a,0x53,4,15,FD);a.inv(0x71,NOW);a.mr(6,1);cmp(a,2,6,4);a.ifz(2,'timeout',0x3b);post(a,1,15,3,5,6,7,8,10);a.ifz(3,'cancel');a.go('finish');a.label('stable');log(a,'X96_310 AE guard released stable',2);a.go('release');a.label('timeout');log(a,'X96_310 AE guard released timeout',2);a.label('release');remove(a,0,'X96AE309Pending',2);put(a,0,'X96AE309Bypass',1,2);zeroarg(a,1,'performClick',3,5,6,7);remove(a,0,'X96AE309Bypass',2);a.go('finish');a.label('cancel');remove(a,0,'X96AE309Pending',2);log(a,'X96_310 AE guard cancelled',2);a.label('finish');a.e(0xe);a.label('tryend');a.label('catch');a.e(0x020d);props(a,0);remove(a,0,'X96AE309Pending',2);remove(a,0,'X96AE309Bypass',2);log(a,'X96_310 AE guard reflection failure',2);a.e(0xe);a.label('original');p.IN[0xf4]={0:a}
# existing relayout code knows all offsets; add catch around inserted Runnable block; 308 helper has no payloads/debug.
orig=p.relcode
def rel(mi,co):
 if mi in FULL:
  a,r,ni,no,_=FULL[mi];w=a.done(0,{});return bytearray(s.pack('<HHHHII',r,ni,no,0,0,len(w))+s.pack('<%dH'%len(w),*w))
 out=orig(mi,co)
 if mi==0xf4:
  a=p.IN[mi][0];n=s.unpack_from('<I',out,12)[0];s.pack_into('<H',out,6,1)
  if n%2:out+=b'\0\0'
  start=a.labels['try'];end=a.labels['tryend'];out+=s.pack('<IHH',start,end-start,1)+p.uleb(1)+p.sleb(0)+p.uleb(a.labels['catch'])
 return out
p.relcode=rel
# original relocation hardcodes 198 type_lists; verify exact base count.
mo=d.u4(52);maps=[s.unpack_from('<HHII',d.b,mo+4+i*12) for i in range(d.u4(mo))];assert next(x[2] for x in maps if x[0]==0x1001)==198
helper=bytes(p.build());(D/'classes5.dex').write_bytes(helper)
# classes3 click bridge: insert at old CU11, keep original p() and original super+listener path, reflection fail-open.
b=z.read('classes3.dex');ctx={'data':b,'__name__':'scan'};exec((D/'dexinfo.py').read_text().replace("Path(__file__).resolve().with_name('base.dex').read_bytes()",'data').split("if __name__=='__main__':")[0],ctx);u4=ctx['u4'];co=ctx['codes'][0x1c27];assert ctx['methods'][0x1c27][1]=='performClick';r,ni,no,nt,dbg,n=s.unpack_from('<HHHHII',b,co);assert (r,ni,no,nt,dbg,n)==(4,1,2,0,0,41);w=list(s.unpack_from('<41H',b,co+16));
# 3 = this, v0 classname/key, v1 helper, v2 boolean. If consumed return true. Exception returns to stock path.
bridge=[0x001a,ctx['strings'].index('acquire'),0x1071,0x4951,0,0x010c,0x106e,0x4969,1,0x010c,0x011f,0xc76,0x3072,0x4d03,0x0301,0x020c,0x021f,0xb80,0x106e,0x493b,2,0x020a,0x0238,0,0x1012,0x000f];bridge[23]=len(bridge)-22
# catch at end after original return; handler goto stock suffix.
neww=w[:11]+bridge+w[11:];handler=len(neww);neww += [0x000d,0x0029,(11+len(bridge)-(handler+1))&65535]
item=bytearray(s.pack('<HHHHII',4,1,3,1,0,len(neww))+s.pack('<%dH'%len(neww),*neww));item+=b'\0'*((-len(item))%4);item+=s.pack('<IHH',11,len(bridge),1)+p.uleb(1)+p.sleb(0)+p.uleb(handler);item+=b'\0'*((-len(item))%4)
oldend=co+((16+82+3)//4)*4;assert oldend in set(ctx['codes'].values()) or b[oldend:oldend+2]!=b''
mapo=u4(52);maps=[s.unpack_from('<HHII',b,mapo+4+i*12) for i in range(u4(mapo))];cdo=next(x[3] for x in maps if x[0]==0x2000);delta=len(item)-(oldend-co);out=bytearray(b[:co])+item+b[oldend:cdo];assert len(out)==cdo+delta
# class_data contiguous (no debug), rebuild all code offsets and class data references.
classoff=u4(100);num=u4(96);classdata=[]
for j in range(num):
 o=classoff+j*32;cd=u4(o+24)
 if cd:classdata.append((cd,o))
for cd,o in sorted(classdata):
 s.pack_into('<I',out,o+24,len(out));p0=cd;counts=[]
 for _ in range(4):v,p0=ctx['leb'](p0);counts.append(v)
 out+=b''.join(p.uleb(v) for v in counts)
 for _ in range(counts[0]+counts[1]):
  for __ in range(2):v,p0=ctx['leb'](p0);out+=p.uleb(v)
 for _ in range(counts[2]+counts[3]):
  for __ in range(2):v,p0=ctx['leb'](p0);out+=p.uleb(v)
  v,p0=ctx['leb'](p0);out+=p.uleb(v+delta if v>co else v)
out+=b'\0'*((-len(out))%4);newmap=len(out);out+=s.pack('<I',len(maps))+b''.join(s.pack('<HHII',t,unused,count,newmap if t==0x1000 else off+delta if t==0x2000 else off) for t,unused,count,off in maps);s.pack_into('<I',out,32,len(out));s.pack_into('<I',out,52,newmap);s.pack_into('<I',out,104,len(out)-u4(108));out[12:32]=hashlib.sha1(out[32:]).digest();s.pack_into('<I',out,8,zlib.adler32(out[12:])&0xffffffff);click=bytes(out);(D/'classes3.dex').write_bytes(click)
# Validate relocated classes3: all other method bytecode equal and same methods, all code item offsets aligned.
nctx={'data':click,'__name__':'scan'};exec((D/'dexinfo.py').read_text().replace("Path(__file__).resolve().with_name('base.dex').read_bytes()",'data').split("if __name__=='__main__':")[0],nctx);assert nctx['methods']==ctx['methods'];assert set(nctx['codes'])==set(ctx['codes']);
for i,o in ctx['codes'].items():
 q=nctx['codes'][i];assert q%4==0
 if i!=0x1c27:assert b[o:o+16+2*u4(o+12)]==click[q:q+16+2*nctx['u4'](q+12)],hex(i)
print('PASS classes3 relocation: only ShutterButton.performClick changed')
# Validate helper method table, branch targets, checksums and register ranges.
hctx={'data':helper,'__name__':'scan'};exec((D/'dexinfo.py').read_text().replace("Path(__file__).resolve().with_name('base.dex').read_bytes()",'data').split("if __name__=='__main__':")[0],hctx);assert hctx['methods']==d.methods;assert hctx['types']==d.types;assert hctx['strings']==sorted(hctx['strings']);
for i,o in hctx['codes'].items():
 r,ni,no,nt,dbg,n=s.unpack_from('<HHHHII',helper,o);ww=list(s.unpack_from('<%dH'%n,helper,o+16));items=list(hctx['ins'](ww));starts={j for j,x in items}
 for j,x in items:
  op=x[0]&255
  if op==0x28:off=s.unpack('b',bytes([x[0]>>8]))[0]
  elif op==0x29 or 0x32<=op<=0x3d:off=s.unpack('<h',s.pack('<H',x[1]))[0]
  elif op==0x2a:off=s.unpack('<i',s.pack('<HH',*x[1:]))[0]
  else:off=None
  if off is not None:assert j+off in starts,(hex(i),j,off)
  if 0x6e<=op<=0x72:
   cnt=x[0]>>12;regs=[x[2]>>(4*k)&15 for k in range(min(cnt,4))]+([x[0]>>8&15] if cnt==5 else []);assert cnt<=no and all(k<r for k in regs),(hex(i),j,cnt,r,no,regs)
print('PASS helper relocation: branch destinations, invoke registers, method IDs')
exec('def header(z,i):'+(D/'build_x96_284.py').read_text().split('def header(z,i):',1)[1].split('with zipfile.ZipFile(BASE) as a:',1)[0]);repl={'classes3.dex':click,'classes5.dex':helper}
with zipfile.ZipFile(BASE) as src,zipfile.ZipFile(OUT,'w',allowZip64=False,compresslevel=6) as dst:
 for entry in src.infolist():
  i=copy.copy(entry);i._compresslevel=6
  if i.filename in repl:header(dst,i);dst.writestr(i,repl[i.filename])
  else:copyraw(dst,src,i,entry)
with zipfile.ZipFile(BASE) as src,zipfile.ZipFile(OUT) as dst,OUT.open('rb') as f:
 assert dst.testzip() is None and src.namelist()==dst.namelist()
 for i in dst.infolist():
  assert dst.read(i.filename)==repl.get(i.filename,src.read(i.filename)),i.filename
  if i.compress_type==0:
   f.seek(i.header_offset+26);n,e=s.unpack('<HH',f.read(4));assert (i.header_offset+30+n+e)%(16384 if i.filename.startswith('lib/') else 4)==0,i.filename
print('PASS APK CRC, alignment, unchanged resources/native libs');print('APK SHA256',hashlib.file_digest(OUT.open('rb'),'sha256').hexdigest())
