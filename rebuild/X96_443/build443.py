#!/usr/bin/env python3
"""Reproducible X96_443 build, only classes5.dex differs from exact 442."""
import hashlib, shutil, subprocess, sys, tempfile, zipfile, struct, zlib
from pathlib import Path
ROOT=Path(__file__).resolve().parent
APK='48d57898324366c5d0ca8739a71b470eabb4bb1d977a6c97245085a26725b59a'
C5='fc80d874bbc0ce6ee12ba98f02d9c92e342cb3bd9a9536c6c573e08d3deaaa2e'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 assert __debug__
 src,dst=map(Path,sys.argv[1:]);assert not dst.exists()
 assert sha(src.read_bytes())==APK
 with zipfile.ZipFile(src) as z:old=z.read('classes5.dex')
 assert sha(old)==C5
 with tempfile.TemporaryDirectory() as d:
  w=Path(d);(w/'base.dex').write_bytes(old)
  for name in ('temp443.py','af383.py','reloc306.py','dexinfo.py','dex.py'):shutil.copyfile(ROOT/name,w/name)
  code="""from pathlib import Path
from temp443 import assemble
from dex import Dex
import hashlib,struct,zlib
blob,changed,marker=assemble()
assert hashlib.sha1(blob[32:]).digest()==blob[12:32]
assert zlib.adler32(blob[12:])&0xffffffff==struct.unpack_from('<I',blob,8)[0]
Path('new.dex').write_bytes(blob)
a,b=Dex(Path('base.dex')),Dex(Path('new.dex'))
assert a.types==b.types and a.methods==b.methods and a.protos==b.protos and a.fields==b.fields
assert set(a.code)==set(b.code) and b.strings==sorted(set(b.strings))
for i in a.code:
 if i not in changed: assert a.dis(i).replace(*marker)==b.dis(i),i
 else: assert a.dis(i)!=b.dis(i)
print('All',len(a.code),'methods checked; only fire150/crg212 and build marker changed.')
"""
  subprocess.run([sys.executable,'-c',code],cwd=w,check=True)
  new=(w/'new.dex').read_bytes()
  import build404
  build404.DEX='classes5.dex'
  build404.repack(src,dst,new)
  print('classes5 SHA-256',sha(new))
  print('APK SHA-256',sha(dst.read_bytes()))
if __name__=='__main__':main()
