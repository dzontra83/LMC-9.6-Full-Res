#!/usr/bin/env python3
"""Validate unsigned X96_393 against the owner's unsigned X96_392 APK."""
from pathlib import Path
import argparse
import hashlib
import struct
import subprocess
import sys
import tempfile
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from build393 import PARENT_APK, PARENT_DEX, DEX, digest, require

TOOLS = ROOT.parents[1] / 'tools/dex'
APK393 = "77bd2362b37cd628fe11aa772b181c7b3eaeb1a23fa89aa18bdafce32960bc6b"
DEX393 = "b29256a3507ed3c30a98f577ef318f1f18cb17a07b81e6e2f10d54ce30f9daf0"


def verify(parent, build, tmp):
    require(digest(parent), PARENT_APK, 'X96_392 APK')
    require(digest(build), APK393, 'distributed unsigned X96_393 APK')
    old, new = tmp / 'parent.dex', tmp / DEX
    others = []
    with ZipFile(parent) as base, ZipFile(build) as app, build.open('rb') as raw:
        require(app.namelist(), base.namelist(), 'APK entry list')
        require(app.testzip(), None, 'CRC failure')
        for entry in app.infolist():
            name = entry.filename
            require(entry.compress_type, base.getinfo(name).compress_type, name)
            if not entry.compress_type:
                raw.seek(entry.header_offset + 26)
                n, e = struct.unpack('<HH', raw.read(4))
                boundary = 16384 if name.startswith('lib/') else 4
                require((entry.header_offset + 30 + n + e) % boundary, 0, name + ' alignment')
            if name == DEX:
                old.write_bytes(base.read(name))
                new.write_bytes(app.read(name))
                require(digest(old), PARENT_DEX, 'parent DEX')
                require(digest(new), DEX393, 'patched DEX')
            else:
                with base.open(name) as a, app.open(entry) as b:
                    require(hashlib.file_digest(b, 'sha256').digest(),
                            hashlib.file_digest(a, 'sha256').digest(), name)
                if name.startswith('classes') and name.endswith('.dex') and Path(name).name == name:
                    path = tmp / name
                    path.write_bytes(app.read(name))
                    others.append(path)
        print(f'APK verified. Only {DEX} changed in {len(app.infolist())} entries.', flush=True)
    for name in ('tyck', 'outsck', 'dexlayck', 'refck'):
        refs = others if name == 'refck' else []
        subprocess.run([sys.executable, '-I', TOOLS / (name + '.py'), new, *refs], check=True)
    subprocess.run([sys.executable, '-I', ROOT / 'test393.py', new, old, tmp / 'classes6.dex'], check=True)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('parent', type=Path)
    cli.add_argument('build', type=Path)
    args = cli.parse_args()
    with tempfile.TemporaryDirectory() as folder:
        verify(args.parent, args.build, Path(folder))
