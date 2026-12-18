#!/usr/bin/env python3
"""X96 408 narrow scheduling experiment, exact 406 baseline (407 with staging OFF)."""
import hashlib, struct, sys, tempfile, zlib
from pathlib import Path
from zipfile import ZipFile
from dex import Dex
from build404 import repack

PARENT_APK='09b13a19e2612291d33f42023d307b1137313458c2c20c3239e666d12b833d66'
PARENT_DEX='aa10f9c0241aeb7d372c190bd55d523d463f99e97d3a9d9771cdf9a6a4e6fb46'
def sha(b): return hashlib.sha256(b).hexdigest()
def build(src,out):
    assert sha(src.read_bytes())==PARENT_APK
    with ZipFile(src) as z: old=z.read('classes5.dex')
    assert sha(old)==PARENT_DEX
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)/'old.dex'; p.write_bytes(old); d=Dex(p)
        mi,=d.find('Lacquire;','fire150')
        assert mi==188
        before=d.dis(mi)
        assert '2673: const/4 v4, 6' in before
        assert '2674: if-ge v5, v4, -> 2677' in before
        assert '2677: sub-int v1, v5, v4' in before
        assert '2613: const/4 v4, 6' in before
        assert '2647: add-int v5, v1, v4' in before
        # Keep the earlier six used to derive total and in the legacy path.
        # Only reduce the active X96_358 scheduler initial group after total is known.
        start=d.code[mi]+16+2*2673
        assert struct.unpack_from('<H',old,start)==(0x6412,)
        b=bytearray(old); struct.pack_into('<H',b,start,0x3412)
        b[12:32]=hashlib.sha1(b[32:]).digest()
        struct.pack_into('<I',b,8,zlib.adler32(b[12:])&0xffffffff)
        assert len(b)==len(old) and b[32:start]==old[32:start] and b[start+2:]==old[start+2:]
        q=Path(tmp)/'new.dex'; q.write_bytes(b); n=Dex(q)
        for k in ('strings','methods','fields','types','protos','code'):
            assert getattr(d,k)==getattr(n,k),k
        for m in d.code:
            expected=d.dis(m)
            if m==mi: expected=expected.replace('2673: const/4 v4, 6','2673: const/4 v4, 3')
            assert n.dis(m)==expected,d.mname(m)
        # Test arithmetic for every supported total, not the camera runtime.
        for total in range(1,29):
            first=min(total,3); paced=total-first
            assert first+paced==total and first<=3 and paced>=0
        assert '2673: const/4 v4, 3' in n.dis(mi)
        assert '0: const/4 v0, 0' in n.dis(n.find('Lacquire;','mg160')[0])
        out.with_suffix('.methods.txt').write_text(n.dis(mi)+'\n')
        print('Changed method:',n.mname(mi),'initial group: 6 -> 3; total unchanged')
        print('classes5 SHA256',sha(b))
        repack(src,out,bytes(b))
        print('APK SHA256',sha(out.read_bytes()))
if __name__=='__main__':
    assert __debug__ and len(sys.argv)==3 and not Path(sys.argv[2]).exists()
    build(Path(sys.argv[1]),Path(sys.argv[2]))
