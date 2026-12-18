#!/usr/bin/env python3
"""X96 410: allow AE searching when measured exposure product is stable (main only)."""
import hashlib,struct,sys,tempfile,zlib
from pathlib import Path
from zipfile import ZipFile
from dex import Dex
from build404 import repack

PARENT_APK='144ae765f0830321e0b0147e14aedbdabd3a5f26ad962ff1c9bd9297279144bd'
PARENT_DEX='7e4e5cc89f56c90d7f0c077ead9190cd8040c1ab563152a091c0fbcf3accd268'
def sha(x): return hashlib.sha256(x).hexdigest()
def build(src,out):
    assert sha(src.read_bytes())==PARENT_APK
    with ZipFile(src) as z: old=z.read('classes5.dex')
    assert sha(old)==PARENT_DEX
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)/'old.dex';p.write_bytes(old);d=Dex(p)
        m,=d.find('Lacquire;','warm282')
        assert m==274
        a=d.code[m]+16
        b=bytearray(old)
        # State 1 searching, 2 converged, 3 locked; exclude all the others.
        edits={82:(0x2212,0x1212),83:(0x2332,0x2334),84:(5,84),
               86:(0x2333,0x2336),135:(85,92),143:(115,108)}
        for i,(oldword,newword) in edits.items():
            assert struct.unpack_from('<H',old,a+2*i)==(oldword,)
            struct.pack_into('<H',b,a+2*i,newword)
        b[12:32]=hashlib.sha1(b[32:]).digest()
        struct.pack_into('<I',b,8,zlib.adler32(b[12:])&0xffffffff)
        allowed={a+2*i+j for i in edits for j in (0,1)}
        assert len(b)==len(old) and all(i in allowed for i in range(32,len(b)) if b[i]!=old[i])
        p=Path(tmp)/'new.dex';p.write_bytes(b);n=Dex(p)
        for k in ('strings','methods','fields','types','protos','code'):
            assert getattr(d,k)==getattr(n,k)
        changes={'82: const/4 v2, 2':'82: const/4 v2, 1',
                 '83: if-eq v3, v2, -> 88':'83: if-lt v3, v2, -> 167',
                 '86: if-ne v3, v2, -> 167':'86: if-gt v3, v2, -> 167',
                 '134: const-wide/16 v14, 85':'134: const-wide/16 v14, 92',
                 '142: const-wide/16 v14, 115':'142: const-wide/16 v14, 108'}
        for i in d.code:
            expected=d.dis(i)
            if i==m:
                for x,y in changes.items():
                    assert x in expected
                    expected=expected.replace(x,y)
            assert n.dis(i)==expected,d.mname(i)
        assert '24: if-eqz v2, -> 199' in n.dis(m) # main-camera gate intact
        # State and ratio model checks (not runtime tests).
        for state in range(8):
            assert (1<=state<=3)==(state in (1,2,3))
        for ratio in [0,91,92,100,108,109,200]:
            assert (92<=ratio<=108)==(abs(ratio-100)<=8)
        print('Only warm282 changed:',n.mname(m))
        out.with_suffix('.methods.txt').write_text(n.dis(m)+'\n')
        print('DEX SHA256',sha(b))
        repack(src,out,bytes(b))
        print('APK SHA256',sha(out.read_bytes()))
if __name__=='__main__':
    assert __debug__ and len(sys.argv)==3 and not Path(sys.argv[2]).exists()
    build(Path(sys.argv[1]),Path(sys.argv[2]))
