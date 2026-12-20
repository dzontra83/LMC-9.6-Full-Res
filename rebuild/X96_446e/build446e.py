#!/usr/bin/env python3
"""X96_446e (test) = 446c + GCam Tuning max_overall_gain 102 -> 512 in lib/arm64-v8a/libgcastartup.so.
The tuning constructor (0x54B68A0) loads the pair (16.6, 102.0) from .rodata 0x6AB7D0 into Tuning +0x1F8 / +0x1FC
(max_post_capture_gain non-ZSL / max_overall_gain); caiman overrides the gains to 26.5 but keeps 102. Patch the float
at 0x6AB7D4 (only load of that pair). 446d patched 0x54BBDD4, a different, unused default (report still 102).
LMC rebuilds files/libgcastartup.so from the APK copy on every start, so the patch has to live in the APK.
Digital (post-capture) gain limit only; analog requests are still capped by X96 (DCG main 3200, tele / UW 6400).
Usage: python3 build446e.py XENIUS_X96_446c_UNSIGNED.apk XENIUS_X96_446e_UNSIGNED.apk"""
import hashlib, sys
from pathlib import Path
from zipfile import ZipFile
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'X96_445'))
from repack import repack
LIB = 'lib/arm64-v8a/libgcastartup.so'; OFF = 0x6AB7D4
src, out = Path(sys.argv[1]), Path(sys.argv[2]); assert not out.exists()
with ZipFile(src) as z: lib = bytearray(z.read(LIB))
assert lib[OFF:OFF + 4] == bytes.fromhex('0000cc42'), lib[OFF:OFF + 4].hex()
lib[OFF:OFF + 4] = bytes.fromhex('00000044')
repack(src, out, {LIB: bytes(lib)})
print(LIB, 'SHA-256', hashlib.sha256(lib).hexdigest()); print('APK SHA-256', hashlib.sha256(out.read_bytes()).hexdigest())
