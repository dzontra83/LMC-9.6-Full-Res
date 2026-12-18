#!/usr/bin/env python3
"""X96_386. Build from X96_385, or rebuild the camera helper alone for host tests."""
import argparse
import copy
import hashlib
from pathlib import Path
import shutil
import struct
import sys
import tempfile
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
PARENT = ROOT.parent / 'X96_382'
PARENT_APK = "479526316bca16bbf8858b21609af6eec1befb23a9dc3253804392c2301c42e0"
PARENT_DEX = "193d8320155039ba2139f3ec854606372b54098f6e3e9a1271c8200c1d4bb1bd"
DEX = 'classes5.dex'


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def require(actual, expected, what):
    if actual != expected:
        raise ValueError(f'{what} mismatch. Expected {expected}, got {actual}')


def make_dex(blob, work):
    require(hashlib.sha256(blob).hexdigest(), PARENT_DEX, 'X96_385 classes5 SHA-256')
    # The upstream dexinfo reader expects base.dex next to its module. Isolate it.
    (work / 'base.dex').write_bytes(blob)
    for name in ('dexinfo.py', 'reloc306.py'):
        shutil.copyfile(PARENT / name, work / name)
    sys.path[:0] = [str(work), str(ROOT), str(ROOT.parent / "X96_383"), str(ROOT.parent.parent / 'tools/dex')]
    from af386 import assemble
    from dex import Dex
    data, changed, marker = assemble()
    dst = work / DEX
    dst.write_bytes(data)
    old, new = Dex(work / 'base.dex'), Dex(dst)
    require(new.types, old.types, 'type table')
    require(new.methods, old.methods, 'method table')
    require(new.protos, old.protos, 'prototypes')
    require(set(new.code), set(old.code), 'method definitions')
    assert new.fields == sorted(set(new.fields), key=lambda v: (v[0], v[2], v[1]))
    assert set(old.fields).issubset(new.fields)
    assert new.strings == sorted(set(new.strings))
    listing = []
    for mi in old.code:
        before, after = old.dis(mi), new.dis(mi)
        if mi not in changed:
            require(after, before.replace(*marker), old.mname(mi))
        else:
            assert before != after
            listing.append(after)
    print('Checked every method after field/string relocation.')
    print('Changed:', ', '.join(old.mname(i).split('(')[0] for i in sorted(changed)))
    print('classes5 SHA-256', digest(dst))
    return dst, '\n\n'.join(listing) + '\n'


def repack(src, out, data):
    # Preserve original compressed bytes, filenames and metadata. Rebuild alignment extras.
    def align(z, info):
        extra, keep, pos = info.extra, bytearray(), 0
        while pos < len(extra):
            tag, length = struct.unpack_from('<HH', extra, pos)
            end = pos + 4 + length
            assert end <= len(extra)
            if tag != 0xd935:
                keep.extend(extra[pos:end])
            pos = end
        info.extra = bytes(keep)
        if info.compress_type == 0:
            size = 16384 if info.filename.startswith('lib/') else 4
            offset = z.fp.tell() + 30 + len(info._encodeFilenameFlags()[0]) + len(keep)
            if offset % size:
                pad = (-offset - 4) % size
                info.extra += struct.pack('<HH', 0xd935, pad) + bytes(pad)

    def data_offset(handle, i):
        handle.seek(i.header_offset + 26)
        n, e = struct.unpack('<HH', handle.read(4))
        return i.header_offset + 30 + n + e

    with ZipFile(src) as z, ZipFile(out, 'w', allowZip64=False, compresslevel=6) as dst:
        assert len(set(z.namelist())) == len(z.namelist())
        for entry in z.infolist():
            info = copy.copy(entry)
            assert not info.flag_bits
            align(dst, info)
            if info.filename in data:
                dst.writestr(info, data[info.filename], compresslevel=6)
                continue
            z.fp.seek(data_offset(z.fp, info))
            info.header_offset = dst.fp.tell()
            dst.fp.write(info.FileHeader(False))
            left = entry.compress_size
            while left:
                part = z.fp.read(min(left, 4 << 20))
                if not part:
                    raise EOFError(info.filename)
                dst.fp.write(part)
                left -= len(part)
            dst.filelist.append(info)
            dst.NameToInfo[info.filename] = info
            dst.start_dir = dst.fp.tell()
            dst._didModify = True
    with ZipFile(src) as z, ZipFile(out) as dst, out.open('rb') as stream:
        assert dst.namelist() == z.namelist()
        assert dst.testzip() is None
        for info in dst.infolist():
            name = info.filename
            assert dst.read(name) == (data[name] if name in data else z.read(name)), name
            if not info.compress_type:
                assert data_offset(stream, info) % (16384 if name.startswith('lib/') else 4) == 0, name
        print(f'APK CRC, alignment and entry equality passed ({len(dst.namelist())} entries).')


def main():
    if not __debug__:
        raise SystemExit('Run without -O to keep verification enabled.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('target', type=Path)
    parser.add_argument('--dex-only', action='store_true', help='Input/output are classes5.dex only')
    parser.add_argument('--listing', type=Path, help='Write the changed method disassembly for review')
    args = parser.parse_args()
    src, dst = args.source.resolve(), args.target.resolve()
    if src == dst or dst.exists() or (args.listing and (args.listing.exists() or args.listing.resolve() == dst)):
        parser.error('Choose a new output path for each generated file.')
    dst.parent.mkdir(parents=True, exist_ok=True)
    if args.dex_only:
        blob = src.read_bytes()
    else:
        require(digest(src), PARENT_APK, 'unsigned X96_385 APK SHA-256')
        with ZipFile(src) as z:
            blob = z.read(DEX)
    with tempfile.TemporaryDirectory(dir=dst.parent) as folder:
        work = Path(folder)
        dex, listing = make_dex(blob, work)
        if not args.dex_only:
            from open386 import patch
            with ZipFile(src) as z:
                second,more = patch(z.read("classes2.dex"),work)
            listing += more
        if args.listing:
            args.listing.write_text(listing)
        if args.dex_only:
            dex.rename(dst)
        else:
            apk = work / 'unsigned.apk'
            repack(src, apk, {DEX:dex.read_bytes(), "classes2.dex":second})
            print('APK SHA-256', digest(apk))
            apk.rename(dst)


if __name__ == '__main__':
    main()
