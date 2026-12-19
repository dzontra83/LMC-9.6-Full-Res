#!/usr/bin/env python3
"""Reproduce X96_444 from the exact unsigned X96_443 parent."""
import argparse
import hashlib
import struct
import tempfile
import zlib
from pathlib import Path
from zipfile import ZipFile
from dex import Dex, FMT, LEN, s16, s32
from repack import repack

PARENT = 'e9a5dcb8e5e62fb3ae0775dd3a73fd24e66d58601658f240470f7f952ac47a24'
SPEC = {
 'classes5.dex': ('0d6985a4281e40622313d8941110c0cb5b442ce7944ad0091e6fe2e0744d930a',
 'x96_motion378_off.txt', [(0x5e94,501,0),(0x74e8,776,0),(0xab3c,58,2),(0xab3c,203,4),(0xaf70,58,2),(0xaf70,159,4),(0xfe08,1781,0)]),
 'classes7.dex': ('89f9406453110063a983b61bcd965013543d9f16b7c019351c36cf2842ff22cf',
 'x96_lens430_on.txt', [(0x1464,65,4),(0xcd0,0,0)])
}
OLD = b'X96_443 bounded fullres NIGHT snapshot'
NEW = b'X96_444 430 ON; 378 OFF; 443 retained'
NEW = NEW.ljust(len(OLD), b' ')

def sha(b): return hashlib.sha256(b).hexdigest()

def instructions(w):
    p=0
    while p<len(w):
        x=w[p]
        if x==0x100: n=4+2*w[p+1]
        elif x==0x200: n=2+4*w[p+1]
        elif x==0x300: n=4+(w[p+1]*(w[p+2]|w[p+3]<<16)+1)//2
        else: n=LEN[FMT[x&255]]
        yield p,x
        p+=n
    assert p==len(w)

def targets(w):
    out=set()
    for p,x in instructions(w):
        o=x&255
        if o==0x28: out.add(p+((x>>8)^128)-128)
        elif o==0x29 or 0x32<=o<=0x3d: out.add(p+s16(w[p+1]))
        elif o in (0x2a,0x2b,0x2c):
            q=p+s32(w[p+1]|w[p+2]<<16)
            out.add(q)
            if o in (0x2b,0x2c):
                assert w[q]==(0x100 if o==0x2b else 0x200)
                n=w[q+1]; t=q+(4 if o==0x2b else 2+2*n)
                out.update(p+s32(w[t+2*i]|w[t+2*i+1]<<16) for i in range(n))
    return out

def patch(name, blob, work):
    expected, marker, sites=SPEC[name]
    assert sha(blob)==expected
    p=work/name; p.write_bytes(blob)
    d=Dex(p); a=bytearray(blob)
    idx=d.strings.index(marker)
    found=[]
    for m in d.xrefs_string(idx):
        _,w=d.insns(m)
        for i,x in instructions(w):
            if x&255==0x1a and w[i+1]==idx:
                r=x>>8
                assert r<16 and w[i+2]==0x1071 and w[i+4]==r
                assert d.mname(w[i+3])=='Lacquire;->flag154(Ljava/lang/String;)Z'
                assert w[i+5]==(r<<8|0x0a)
                assert w[i+6] in (r<<8|0x38,r<<8|0x39)
                assert not targets(w).intersection(range(i+1,i+6))
                co=d.code[m]
                found.append((co,i,r))
                struct.pack_into('<6H',a,co+16+2*i,0x1012|(r<<8),0,0,0,0,0)
                print(name, d.mname(m), i, '=> true')
    assert sorted(found)==sorted(sites),(found,sites)
    if name=='classes5.dex':
        assert len(OLD)==len(NEW) and a.count(OLD)==1
        off=a.index(OLD); a[off:off+len(OLD)]=NEW
    a[12:32]=hashlib.sha1(a[32:]).digest()
    struct.pack_into('<I',a,8,zlib.adler32(a[12:])&0xffffffff)
    assert len(a)==len(blob)
    p.write_bytes(a); e=Dex(p)
    for key in ('types','protos','fields','methods','code','classes'):
        assert getattr(d,key)==getattr(e,key),key
    assert e.strings==[s.replace(OLD.decode(),NEW.decode()) if name=='classes5.dex' else s for s in d.strings]
    assert e.strings==sorted(set(e.strings))
    assert not e.xrefs_string(idx)
    for m, co in d.code.items():
        old=d.insns(m); new=e.insns(m)
        w=list(old[1])
        for c,i,r in sites:
            if co==c: w[i:i+6]=[0x1012|(r<<8),0,0,0,0,0]
        assert new==(old[0],tuple(w)),d.mname(m)
        e.dis(m)
    print(name,'verified',len(e.code),'methods; SHA256',sha(a))
    return bytes(a)

def main():
    assert __debug__
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('source',type=Path); ap.add_argument('target',type=Path)
    args=ap.parse_args()
    assert args.source.resolve()!=args.target.resolve() and not args.target.exists()
    with args.source.open('rb') as f: assert hashlib.file_digest(f,'sha256').hexdigest()==PARENT
    with tempfile.TemporaryDirectory(dir=args.target.resolve().parent) as folder:
        work=Path(folder)
        with ZipFile(args.source) as z:
            replacements={name:patch(name,z.read(name),work) for name in SPEC}
            for name in z.namelist():
                if name.endswith('.dex') and name not in SPEC:
                    b=z.read(name)
                    assert all(s[1].encode() not in b for s in SPEC.values()),name
        tmp=work/'unsigned.apk'
        repack(args.source,tmp,replacements)
        with tmp.open('rb') as f: print('APK SHA256',hashlib.file_digest(f,'sha256').hexdigest())
        tmp.rename(args.target)
if __name__=='__main__': main()
