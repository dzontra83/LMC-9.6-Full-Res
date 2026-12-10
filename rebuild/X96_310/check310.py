"""Check exact branch-local reset layout in final DEX, not full ART verification."""
import zipfile,struct as s,sys
from pathlib import Path
z=zipfile.ZipFile(sys.argv[1]); b=z.read('classes5.dex'); ctx={'data':b,'__name__':'scan'}
exec(Path(__file__).with_name('dexinfo.py').read_text().replace("Path(__file__).resolve().with_name('base.dex').read_bytes()",'data').split("if __name__=='__main__':")[0],ctx)
co=ctx['codes'][0x92]; w=list(s.unpack_from('<%dH'%ctx['u4'](co+12),b,co+16)); ops=dict(ctx['ins'](w)); strings=ctx['strings']; hits=[i for i,x in ops.items() if x[0]&255==0x1a and strings[x[1]]=='X96AE309State' and all(ops.get(i+5*k,[0])[0]&255==0x1a and strings[ops[i+5*k][1]]==name and ops.get(i+5*k+2,[0,0])[1]==0x222 for k,name in enumerate(('X96AE309State','X96AE309Sample','X96AE309Pending','X96AE309Bypass')))]; assert len(hits)==3,hits
for i in hits:
 r=3 if i<1000 else 5
 assert any(ops.get(j)==[0x0071,0x01e3,0] and ops.get(j+3)==[0x0c|r<<8] for j in range(i-20,i))
 for j in range(i,i+20,5): assert ops[j+2][2]&15==r
# Locate common continuation by two original instructions after onConfigured branch.
join=next(i for i,x in ops.items() if i>hits[-1] and x==[0x0a22,0x0079] and ops.get(i+2)==[0x1070,0x01d8,0x000a]);
assert join==hits[-1]+25
branches=[]
for i,x in ops.items():
 op=x[0]&255
 if op==0x29 or 0x32<=op<=0x3d:
  target=i+s.unpack('<h',s.pack('<H',x[1]))[0]
  if target==join:branches.append(i)
  for start in hits:
   assert not start<=target<start+20,(i,target,start)
assert len(branches)>=3,branches
print('PASS all 3 session/open resets use locally initialized map; no branch enters reset; shared join bypasses resets:', hits,join,branches)
