#!/usr/bin/env python3
"""Structural checks on generated helper DEX (not an Android ART verifier)."""
import pathlib,struct as s,hashlib,zlib,shutil,sys,importlib.util,tempfile
D=pathlib.Path(__file__).resolve().parent
import dexinfo as old
with tempfile.TemporaryDirectory() as tmp:
 p=pathlib.Path(tmp);shutil.copy(D/'dexinfo.py',p/'dexinfo.py');shutil.copy(D/'new.dex',p/'base.dex');spec=importlib.util.spec_from_file_location('newinfo',p/'dexinfo.py');new=importlib.util.module_from_spec(spec);spec.loader.exec_module(new)
 assert old.methods==new.methods and old.types==new.types
 assert new.b[12:32]==hashlib.sha1(new.b[32:]).digest() and new.u4(8)==zlib.adler32(new.b[12:])&0xffffffff
 def code(d,mi):
  co=d.codes[mi];return list(d.ins(list(s.unpack_from('<%dH'%d.u4(co+12),d.b,co+16))))
 def normalize(d,mi):
  out=[]
  for pos,x in code(d,mi):
   if x[0]&255==0x1a:out.append((pos,x[0],d.strings[x[1]]))
   else:out.append((pos,*x))
  return out
 changed={mi for mi in old.codes if normalize(old,mi)!=normalize(new,mi)}
 assert changed=={0xf4,0x92,0x112,0xcd,0x8c,0xeb,0xbb,0xbf,0xc0,0x2e,0x2f,0xd4},changed
 # Every branch points to a valid instruction boundary, every try range nonempty.
 for mi,co in new.codes.items():
  ins=code(new,mi);starts={j for j,x in ins};n=new.u4(co+12)
  for j,x in ins:
   op=x[0]&255
   if op==0x28:delta=s.unpack('b',bytes([x[0]>>8]))[0]
   elif op==0x29 or 0x32<=op<=0x3d:delta=s.unpack('<h',s.pack('<H',x[1]))[0]
   elif op==0x2a:delta=s.unpack('<i',s.pack('<HH',*x[1:]))[0]
   else:continue
   assert j+delta in starts,(mi,j,delta)
  nt=new.u2(co+6);tp=co+16+n*2+2*(n%2)
  for i in range(nt):
   start,count,off=s.unpack_from('<IHH',new.b,tp+8*i);assert start in starts and count>0 and start+count in starts|{n}
 # Verify invoke register bounds and outs_size, original vendor writes retained.
 for mi,co in new.codes.items():
  r,ni,no,nt,dbg,n=s.unpack_from('<HHHHII',new.b,co)
  for j,x in code(new,mi):
   op=x[0]&255
   if 0x6e<=op<=0x72:
    count=x[0]>>12;regs=[(x[2]>>(4*i))&15 for i in range(min(count,4))]+([x[0]>>8&15] if count==5 else [])
    assert count<=no and all(q<r for q in regs),(mi,j,count,no,regs,r)
   elif 0x74<=op<=0x78:
    count=x[0]>>8;assert count<=no and x[2]+count<=r,(mi,j,count,no,r)

 print("PASS: 12 expected methods; DEX checksums, branch destinations, try ranges, invoke register bounds")
