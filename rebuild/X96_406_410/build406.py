#!/usr/bin/env python3
"""X96_406: exact 404 base; fixed-size DEX edits only. No new methods/registers/try blocks."""
import hashlib, struct, sys, tempfile, zlib
from pathlib import Path
from zipfile import ZipFile
from dex import Dex
from build404 import repack

PARENT_APK = '67f8f15adcefa854947171c62dc025bc931351573ada70fda81a7397eae00e4e'
PARENT_DEX = '7b658bbe1b7acc17089defb522524585aea6a97f79bd0a8ed433abd9a1ad71b9'
def sha(b): return hashlib.sha256(b).hexdigest()
def up(s): return struct.unpack('<%dH'%(len(s)//2),s)

def build(src, out):
    assert sha(src.read_bytes()) == PARENT_APK
    with ZipFile(src) as z: old=z.read('classes5.dex')
    assert sha(old)==PARENT_DEX
    with tempfile.TemporaryDirectory() as folder:
        p=Path(folder)/'old.dex'; p.write_bytes(old); d=Dex(p)
        b=bytearray(old); changed=set(); byte_ranges=[]
        def edit(mi,a,end,expected,new):
            co=d.code[mi]; start=co+16+2*a; stop=co+16+2*end
            assert end<=d.u32(co+12)
            assert up(old[start:stop])==tuple(int(x,16) for x in expected.split()),(mi,a)
            assert len(new)<=end-a
            b[start:stop]=struct.pack('<%dH'%(end-a),*(list(new)+[0]*(end-a-len(new))))
            changed.add(mi); byte_ranges.append((start,stop))
        # Main-camera temperature injection always enabled, with original sensor/tag/validity guards intact.
        edit(144,1,7,'011a 0846 1071 00bd 0001 010a',[0x1112])
        # Main-camera ID3 only: model marker as true (disable GCam-first).
        edit(189,26,32,'011a 07ea 1071 00bd 0001 010a',[0x1112])
        # GR1 OFF overrides permanently false; preserve all subsequently applied camera/ISO gates.
        edit(147,3828,3834,'061a 07f8 1071 00bd 0006 070a',[0x0712])
        edit(247,68,74,'001a 07fb 1071 00bd 0000 000a',[0x0012])
        edit(249,30,36,'001a 07fb 1071 00bd 0000 000a',[0x0012])
        # Stage 356 is OFF, exactly as unchecked in 404.
        edit(219,0,6,'001a 0834 1071 00bd 0000 000a',[0x0012])
        # Smart AF field was reset to 0 at +1273. Remove the only enable path, no old preference read.
        edit(147,1277,1347,'011a 0158 206e 01c8 00e1 010a 0138 0040 0071 00df 0000 010a 0138 003a 011a 0832 1071 00bd 0001 010a 0139 0032 011a 0830 1071 00bd 0001 010a 0139 002a 011a 07e4 1071 00bd 0001 010a 0139 0022 011a 0837 1071 00bd 0001 010a 0139 001a 011a 07cb 1071 00bd 0001 010a 0139 0012 011a 0831 1071 0237 0001 010a 1512 5133 0009 4559 004e 011a 0564 1071 00ce 0001',[])
        # Four displayed options and same four callback keys. Keep their existing order and behavior.
        edit(46,126,128,'0313 0007',[0x0313,4])
        edit(46,184,223,'4612 071a 0194 074d 0604 071a 07fb 1071 00bd 0007 080a 084e 0605 5612 071a 0193 074d 0604 071a 07f8 1071 00bd 0007 080a 084e 0605 6612 071a 015d 074d 0604 071a 0834 1071 00bd 0007 080a 084e 0605',[])
        edit(47,0,2,'0013 0007',[0x0013,4])
        edit(47,24,39,'4212 031a 07fb 034d 0201 5212 031a 07f8 034d 0201 6212 031a 0834 034d 0201',[])
        # Remove neutral button and route any already-existing nonzero dialog mode directly to Done logic.
        edit(46,327,332,'061a 02a4 306e 011f 0962',[])
        # Nonzero dialog mode falls through directly to Done handler at +79.
        edit(46,4,79,'2112 1033 0012 0b3a 0057 1112 1b36 0054 011a 0831 1071 01d8 000b 020c 2071 0239 0021 0029 003e d112 1b33 0037 0a1f 001d 106e 0129 000a 010c 0222 0019 0314 01c2 7f15 3070 011c 0312 031a 0283 206e 0122 0032 2312 3423 00b4 0612 071a 0288 074d 0604 1612 071a 0289 074d 0604 031a 0831 1071 0237 0003 030a 1512 5332 0003 0312 2512 9559 0004 406e 0121 9342 106e 0123 0002 0029 0102',[]) # remove former Smart AF callback entirely
        # Logs: exact-length ASCII substitutions, no string indices or offsets change.
        renames=[('X96_390 ID3 GCam-first disabled by marker','X96_390 ID3 GCam-first disabled by design'),
                 ('X96_404 opt-in thermal metadata diagnostic','X96_406 thermal default; ID3 GCamfirst OFF')]
        for a,c in renames:
            a,c=a.encode(),c.encode()
            assert len(a)==len(c) and old.count(a)==1
            loc=old.index(a); b[loc:loc+len(a)]=c; byte_ranges.append((loc,loc+len(a)))
        b[12:32]=hashlib.sha1(b[32:]).digest()
        struct.pack_into('<I',b,8,zlib.adler32(b[12:])&0xffffffff)
        byte_ranges.append((8,32))
        assert len(b)==len(old)
        for i,(v,w) in enumerate(zip(old,b)):
            if v!=w: assert any(a<=i<c for a,c in byte_ranges),i
        q=Path(folder)/'new.dex';q.write_bytes(b); n=Dex(q)
        assert d.methods==n.methods and d.fields==n.fields and d.types==n.types and d.protos==n.protos and d.code==n.code
        assert n.strings==sorted(n.strings)
        for mi in d.code:
            if mi not in changed:
                before=d.dis(mi)
                for a,c in renames: before=before.replace(a,c)
                assert before==n.dis(mi),d.mname(mi)
            else: assert d.dis(mi)!=n.dis(mi)
        print('Changed methods:', [d.mname(i) for i in sorted(changed)])
        out.with_suffix('.methods.txt').write_text('\n\n'.join(n.dis(i) for i in sorted(changed)))
        print('classes5 SHA256',sha(b))
        repack(src,out,bytes(b))
        print('APK SHA256',sha(out.read_bytes()))
if __name__=='__main__':
    assert len(sys.argv)==3 and not Path(sys.argv[2]).exists()
    build(Path(sys.argv[1]),Path(sys.argv[2]))
