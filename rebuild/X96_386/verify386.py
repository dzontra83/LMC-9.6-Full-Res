#!/usr/bin/env python3
"""Validate unsigned X96_386 against the owner's unsigned X96_385 APK."""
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
from build386 import PARENT_APK, PARENT_DEX, DEX, digest, require

TOOLS = ROOT.parents[1] / 'tools/dex'
APK386 = "5652e4aece485f80d05435ea1ebfc4fa1c27377a26b4552879b7c6116a78fba0"
DEX386 = "a7c980731699ee636c8849ff8a3f842ccc098b0a24a3fe793a63f96e958a639a"


def verify(parent, build, tmp):
    require(digest(parent), PARENT_APK, 'X96_385 APK')
    require(digest(build), APK386, 'distributed unsigned X96_386 APK')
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
                require(digest(new), DEX386, 'patched DEX')
            elif name=='classes2.dex':
                second=tmp/name
                second.write_bytes(app.read(entry))
                require(digest(second),'cfa2d0a4545fc9e959610a4d635a37c658b178b559dab68040463c1d58b8e348','opener DEX')
            else:
                with base.open(name) as a, app.open(entry) as b:
                    require(hashlib.file_digest(b, 'sha256').digest(),
                            hashlib.file_digest(a, 'sha256').digest(), name)
                if name.startswith('classes') and name.endswith('.dex') and Path(name).name == name:
                    path = tmp / name
                    path.write_bytes(app.read(name))
                    others.append(path)
        print(f'APK verified. Only classes2.dex and {DEX} changed in {len(app.infolist())} entries.', flush=True)
    for name in ('tyck', 'outsck', 'dexlayck', 'refck'):
        refs = [second,*others] if name == 'refck' else []
        subprocess.run([sys.executable, '-I', TOOLS / (name + '.py'), new, *refs], check=True)
    def check(name,*args):
        subprocess.run([sys.executable,'-I',TOOLS/(name+'.py'),second,*args],check=True)
    check('dexlayck')
    check('outsck')
    opened=['Lpee;->b(', 'Lrbh;->z(']
    check('tyck',*opened)
    for sel in opened:
        check('refck',new,*others,'--only',sel)
    subprocess.run([sys.executable, '-I', ROOT / 'test386.py', new, old, second], check=True)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('parent', type=Path)
    cli.add_argument('build', type=Path)
    args = cli.parse_args()
    with tempfile.TemporaryDirectory() as folder:
        verify(args.parent, args.build, Path(folder))
