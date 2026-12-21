import copy
import struct
from zipfile import ZipFile

def repack(src, out, replacements):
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
            if info.filename in replacements:
                dst.writestr(info, replacements[info.filename], compresslevel=6)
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
            assert dst.read(name) == (replacements[name] if name in replacements else z.read(name)), name
            if not info.compress_type:
                assert data_offset(stream, info) % (16384 if name.startswith('lib/') else 4) == 0, name
        print(f'APK CRC, alignment and entry equality passed ({len(dst.namelist())} entries).')

