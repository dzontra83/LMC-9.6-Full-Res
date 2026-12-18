#!/usr/bin/env python3
import sys,zipfile,hashlib,copy,struct as s,zlib
from pathlib import Path
D=Path(__file__).resolve().parent
BASE,OUT=map(Path,sys.argv[1:3]);assert hashlib.file_digest(BASE.open('rb'),'sha256').hexdigest()=='066512167adfae2c554e86ddc48025e14c8598698e13c7401518d5b9edb48fa4'
with zipfile.ZipFile(BASE) as z:(D/'base.dex').write_bytes(z.read('classes5.dex'))
import dexinfo as d
import dex291 as p
A=p.A
MARK='x96_gate305_ui'; PEND='X96305Pending'; OFF='X96305Off'
START='X96_305 exact 292 capture baseline; experimental one-shot gate toggle'
ARM='X96_305 warmup armed (main only)'; DROP='X96_305 verified 8192x6144 idle warmup closed; switching gate off'; OFFLOG='X96_305 preview key40 off readback='; ONLOG='X96_305 shutter key40 on readback='; BAD='X96_305 gate-off readback not zero; restoring gate'; ABORT='X96_305 gate-on readback not one; not submitting burst'; PRE='X96_305 key1 before gate write='; POST='X96_305 key1 after gate write='; B40='X96_305 key40 after gate write='
LABEL="RAW50 preview gate switch (305, first shot)"
EXTRA=[LABEL,MARK,PEND,OFF,START,ARM,DROP,OFFLOG,ONLOG,BAD,ABORT,PRE,POST,B40]
p.strings=sorted(set(d.strings+EXTRA));p.SI={v:i for i,v in enumerate(p.strings)};p.remap=[p.SI[x] for x in d.strings]
def say(a,r,msg):a.cs(r,msg);a.inv(0x71,0xcd,r)
def logobj(a,obj,sb,tmp,msg):
 a.e(0x22|sb<<8,0x79);a.inv(0x70,0x1d8,sb);a.cs(tmp,msg);a.inv(0x6e,0x1df,sb,tmp);a.inv(0x6e,0x1de,sb,obj);a.inv(0x6e,0x1e1,sb);a.mr(tmp,2);a.inv(0x71,0xcd,tmp)
def remove(a,m,key,tmp):a.cs(tmp,key);a.inv(0x72,0x222,m,tmp)
def put(a,m,key,val,tmp):a.cs(tmp,key);a.inv(0x72,0x221,m,tmp,val)
def eqstr(a,value,reg,tmp,done):a.cs(tmp,value);a.inv(0x6e,0x1c7,tmp,reg);a.mr(tmp);a.ifz(tmp,done)
start=A();say(start,2,START)
full=A();full.c(0,1);trace=A();trace.c(0,1)
# New camera open and output configuration discard old diagnostic session tokens.
reset=A();remove(reset,3,PEND,1);remove(reset,3,OFF,1)
resetout=A();remove(resetout,9,PEND,10);remove(resetout,9,OFF,10)
# Only arm the actual existing warmup submit path, under original acquire class monitor.
arm=A();arm.flag(0,MARK);arm.ifz(0,'done');eqstr(arm,'3',13,0,'done');put(arm,9,PEND,10,0);say(arm,0,ARM);arm.label('done')
# Idle image-drop path, with same reader and session, no active shot, main ID, exact dimensions.
# v4 records boolean across close, v1 Properties remains valid, v5 incoming reader.
verify=A();verify.c(4,0);verify.flag(3,MARK);verify.ifz(3,'done');verify.get(1,PEND,2,3);verify.ifz(2,'done');verify.get(1,'X96S',3,3);verify.if2(0x33,2,3,'done');verify.get(1,'X96R',2,3);verify.if2(0x33,2,5,'done');verify.get(1,'X96T',2,3);verify.ifz(2,'done',0x39);verify.get(1,'X96CB148',2,3);verify.ifz(2,'done',0x39);verify.get(1,'X96STOP282',2,3);verify.ifz(2,'done',0x39);verify.get(1,'X96CAM',2,3);eqstr(verify,'3',2,3,'done');verify.inv(0x71,0xde);verify.mr(3);verify.ifz(3,'done');verify.inv(0x6e,0x159,0);verify.mr(2);verify.c(3,8192);verify.if2(0x33,2,3,'done');verify.inv(0x6e,0x156,0);verify.mr(2);verify.c(3,6144);verify.if2(0x33,2,3,'done');verify.c(4,1);verify.label('done')
# Still inside existing acquire monitor (receive150 is only invoked from monitored callers).
# Gate remains on after first real shutter, including all paced retries. Reopen to repeat.
off=A();off.ifz(4,'done');off.cs(3,PEND);off.inv(0x72,0x222,1,3);off.mr(2,2);off.ifz(2,'done');say(off,3,DROP);off.inv(0x71,0xc0);off.mr(0,2);logobj(off,0,3,4,OFFLOG);off.c(3,0);off.inv(0x71,0x1be,3);off.mr(3,2);off.inv(0x6e,0x1c7,3,0);off.mr(3);off.ifz(3,'bad');put(off,1,OFF,2,3);off.go('done');off.label('bad');say(off,3,BAD);off.inv(0x71,0xbf);off.label('done')
# Before original fire150 uses the same live session and reader, restore key40 if token matches.
# v9=props v10=session v11=reader; v0/v1/v13 dead on this path. No capture settings changed.
on=A();on.get(9,OFF,0,1);on.ifz(0,'done');on.if2(0x33,0,10,'done');remove(on,9,OFF,1);on.inv(0x71,0xbf);on.mr(13,2);logobj(on,13,0,1,ONLOG);on.c(1,1);on.inv(0x71,0x1be,1);on.mr(1,2);on.inv(0x6e,0x1c7,1,13);on.mr(1);on.ifz(1,'bad');on.go('done');on.label('bad');say(on,1,ABORT);on.go(2280);on.label('done')
# Read-only key1 around actual gate mutations. Existing reflection method getInfo is already resolved.
# No key1/33 writes. Only enabled with marker to avoid extra vendor calls in control.
def read1(msg):
 a=A();a.flag(1,MARK);a.ifz(1,'done');a.c(4,1);a.e(0x4523,0xb6);a.c(7,1);a.inv(0x71,0x1be,7);a.mr(7,2);a.e(0x074d,0x0a05);a.inv(0x6e,0x1f8,8,6,5);a.mr(7,2);logobj(a,7,1,4,msg);a.label('done');return a
# At 50 original builds the 2-element setValue args; at 77 it rebuilds one-element key40 args.
# For post readback v0 is still unused; before return preserve v0 object while logging it.
log40=A();log40.flag(1,MARK);log40.ifz(1,'done');logobj(log40,0,1,4,B40);log40.label('done')
# Fifth Experimental checkbox, same existing preference storage and restart flow.
ui=A();ui.c(6,4);ui.cs(7,LABEL);ui.e(0x074d,0x0604);ui.flag(7,MARK);ui.e(0x074e,0x0605)
click=A();click.c(2,4);click.cs(3,MARK);click.e(0x034d,0x0201)
# Preference-only: bypass Download file detection for this key, use existing MenuValue path.
# All older marker/preference flags retain their original behavior.
menu=A();menu.cs(1,MARK);menu.inv(0x6e,0x1d2,1,5);menu.mr(0);menu.ifz(0,51,0x39)
p.IN={0x2e:{109:ui},0x2f:{24:click},0xd4:{0:menu},0xf4:{15:start},0xcd:{4:full},0x8c:{49:trace},0x92:{382:reset,3806:resetout},0x112:{534:arm},0xeb:{44:verify,47:off},0xbb:{217:on},0xbf:{50:read1(PRE),77:read1(POST),92:log40},0xc0:{50:read1(PRE),77:read1(POST),92:log40}}
p.REPL={0x2e:{51:[0x0313,5]},0x2f:{0:[0x0013,5]}};p.REGS={}
# receive150 now invokes Map.put(3 args); increase only that method's outs size, not registers.
orig=p.relcode
def rel(mi,co):
 data=orig(mi,co)
 if mi==0xeb:s.pack_into('<H',data,4,3)
 return data
p.relcode=rel
newdex=p.build();(D/'new.dex').write_bytes(newdex)
assert newdex[12:32]==hashlib.sha1(newdex[32:]).digest() and s.unpack_from('<I',newdex,8)[0]==zlib.adler32(newdex[12:])&0xffffffff
exec((D/'build_x96_284.py').read_text().split('def header(z,i):',1)[1].split('with zipfile.ZipFile(BASE) as a:',1)[0].join(['def header(z,i):','']))
with zipfile.ZipFile(BASE) as src,zipfile.ZipFile(OUT,'w',allowZip64=False,compresslevel=6) as dst:
 for entry in src.infolist():
  i=copy.copy(entry);i._compresslevel=6
  if i.filename=='classes5.dex':header(dst,i);dst.writestr(i,newdex)
  else:copyraw(dst,src,i,entry)
with zipfile.ZipFile(BASE) as src,zipfile.ZipFile(OUT) as dst,OUT.open('rb') as f:
 assert dst.testzip() is None and src.namelist()==dst.namelist()
 for i in dst.infolist():
  assert dst.read(i.filename)==(newdex if i.filename=='classes5.dex' else src.read(i.filename)),i.filename
  if i.compress_type==0:
   f.seek(i.header_offset+26);n,e=s.unpack('<HH',f.read(4));assert (i.header_offset+30+n+e)%(16384 if i.filename.startswith('lib/') else 4)==0,i.filename
 print('CRC, byte comparison, alignment PASS',len(dst.infolist()),'entries; only classes5.dex changed')
print('SHA256',hashlib.file_digest(OUT.open('rb'),'sha256').hexdigest())
