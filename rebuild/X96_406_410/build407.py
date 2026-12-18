#!/usr/bin/env python3
"""Exact X96_406 parent. Restore only the existing 356 marker gate, no UI changes."""
import hashlib, struct, sys, tempfile, zlib
from pathlib import Path
from zipfile import ZipFile
from dex import Dex
from build404 import repack

PARENT_APK='09b13a19e2612291d33f42023d307b1137313458c2c20c3239e666d12b833d66'
PARENT_DEX='aa10f9c0241aeb7d372c190bd55d523d463f99e97d3a9d9771cdf9a6a4e6fb46'
def sha(b):return hashlib.sha256(b).hexdigest()
def build(src,out):
    assert sha(src.read_bytes())==PARENT_APK
    with ZipFile(src) as z: old=z.read('classes5.dex')
    assert sha(old)==PARENT_DEX
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)/'old.dex';p.write_bytes(old);d=Dex(p)
        mi,=d.find('Lacquire;','mg160')
        flag,=d.find('Lacquire;','flag154')
        marker=d.strings.index('x96_stage356_on.txt')
        assert (mi,flag,marker)==(219,189,0x834)
        start=d.code[mi]+16
        assert struct.unpack_from('<6H',old,start)==(0x0012,0,0,0,0,0)
        # Original six code units from 404. All following instructions, branch targets,
        # registers, try/catch and debug info are preserved.
        b=bytearray(old)
        struct.pack_into('<6H',b,start,0x001a,marker,0x1071,flag,0x0000,0x000a)
        b[12:32]=hashlib.sha1(b[32:]).digest()
        struct.pack_into('<I',b,8,zlib.adler32(b[12:])&0xffffffff)
        assert len(b)==len(old) and b[32:start]==old[32:start] and b[start+12:]==old[start+12:]
        q=Path(tmp)/'new.dex';q.write_bytes(b);n=Dex(q)
        assert d.methods==n.methods and d.fields==n.fields and d.types==n.types and d.protos==n.protos and d.code==n.code and d.strings==n.strings
        for m in d.code:
            if m!=mi:assert d.dis(m)==n.dis(m),d.mname(m)
        assert 'const-string v0, \'x96_stage356_on.txt\'' in n.dis(mi)
        assert 'invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z' in n.dis(mi)
        assert 'if-eqz v0, -> 178' in n.dis(mi)
        # Verify 406's marker resolver checks existence and refuses fallback to
        # the removed UI preference. No marker -> original 406 path.
        md=n.dis(n.find('Lacquire;','marker153')[0])
        assert "const-string v1, 'x96_stage356_on.txt'" in md and '137: goto/16 -> 152' in md
        out.with_suffix('.methods.txt').write_text(n.dis(mi)+'\n')
        print('Changed method:',n.mname(mi))
        print('classes5 SHA256',sha(b))
        repack(src,out,bytes(b))
        print('APK SHA256',sha(out.read_bytes()))
if __name__=='__main__':
    assert __debug__ and len(sys.argv)==3 and not Path(sys.argv[2]).exists()
    build(Path(sys.argv[1]),Path(sys.argv[2]))
