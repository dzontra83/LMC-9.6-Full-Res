#!/usr/bin/env python3
"""X96 409 narrow scheduling experiment, exact 406 baseline (407 with staging OFF)."""
import re, hashlib, struct, sys, tempfile, zlib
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
        # Free one code unit by shortening goto/16 to goto, then shift the
        # following basic blocks by one code unit. No method size change.
        code=d.code[mi]
        header=struct.unpack_from('<4H2I',old,code)
        assert header==(16,2,4,1,0,3747), header
        start=code+16
        w=list(struct.unpack_from('<3747H',old,start))
        assert w[2654:2656]==[0x29,16]
        assert w[2673]==0x6412
        w[2654]=0x0f28
        w[2655:2672]=w[2656:2673]
        w[2672:2674]=[0x0413,9]
        w[2627]=29
        w[2652]=18
        w[2660]=83
        b=bytearray(old)
        struct.pack_into('<3747H',b,start,*w)
        b[12:32]=hashlib.sha1(b[32:]).digest()
        struct.pack_into('<I',b,8,zlib.adler32(b[12:])&0xffffffff)
        allowed={start+2*i+j for i in [2627,2652,*range(2654,2674)] for j in (0,1)}
        assert len(b)==len(old)
        assert all(i in allowed for i in range(32,len(b)) if b[i]!=old[i])
        def expected_listing(s):
            def remap(i): return i-1 if 2656<=i<=2673 else i
            lines=[]
            for line in s.splitlines(keepends=True):
                m=re.match(r'(\s*)(\d+): (.*?)(\n?)$',line)
                if not m:
                    lines.append(line); continue
                sp,num,op,end=m.groups(); i=int(num)
                op=re.sub(r'-> (\d+)',lambda x:'-> '+str(remap(int(x[1]))),op)
                if i==2654: op=op.replace('goto/16','goto')
                if i==2673: op='const/16 v4, 9'
                lines.append(f'{sp}{remap(i)}: {op}{end}')
            return ''.join(lines)
        q=Path(tmp)/'new.dex'; q.write_bytes(b); n=Dex(q)
        for k in ('strings','methods','fields','types','protos','code'):
            assert getattr(d,k)==getattr(n,k),k
        for m in d.code:
            expected=d.dis(m)
            if m==mi: expected=expected_listing(expected)
            assert n.dis(m)==expected,d.mname(m)
        # Test arithmetic for every supported total, not the camera runtime.
        for total in range(1,29):
            first=min(total,9); paced=total-first
            assert first+paced==total and first<=9 and paced>=0
        assert '2672: const/16 v4, 9' in n.dis(mi)
        assert '0: const/4 v0, 0' in n.dis(n.find('Lacquire;','mg160')[0])
        out.with_suffix('.methods.txt').write_text(n.dis(mi)+'\n')
        print('Changed method:',n.mname(mi),'initial group: 6 -> 9; total unchanged')
        print('classes5 SHA256',sha(b))
        repack(src,out,bytes(b))
        print('APK SHA256',sha(out.read_bytes()))
if __name__=='__main__':
    assert __debug__ and len(sys.argv)==3 and not Path(sys.argv[2]).exists()
    build(Path(sys.argv[1]),Path(sys.argv[2]))
