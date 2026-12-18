#!/usr/bin/env python3
"""X96_311: faster UW GR1 RAW row/column correction (bit-exact with 289).

Exact parent: X96_310 unsigned APK. Only lib/arm64-v8a/libx96cfa187.so changes, and inside it
only the appended 289 code region (Java_X96Cfa187_z -> dispatch289 at VA 0x25cf0). Every DEX,
asset and other library is byte-identical to 310.

Usage: python3 build311.py XENIUS_X96_310_UNSIGNED.apk XENIUS_X96_311_UNSIGNED.apk
Needs clang, ld.lld, llvm-objcopy, readelf.
"""
import sys, hashlib, struct as s, zipfile, copy, subprocess
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
sha = lambda b: hashlib.sha256(b).hexdigest()
PARENT_APK = '04a8cee92d811445a4810f5b3f116c97c9eea46d458ad0bf88fbaab1a09e0597'
PARENT_LIB = '21ba52f1a8c80f6d2c06f286d050ebacf5a1a8bb5c90f99abf00a1ddffdd64f6'
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == PARENT_APK, 'parent is not exact X96_310'

CUT, VA = 0x21cf0, 0x25cf0          # file offset / VA of the 289 region (section [18] .text)
OLD = 0x1a20                         # 6688 bytes of 289 code in 310
LIMIT = 0x28000 - VA                 # must end before the page shared with the RW segment
SYMTAB = 0x28ea0                     # .dynsym (moved by 290); entry 5 = Java_X96Cfa187_z
CFLAGS = ['--target=aarch64-linux-android29', '-O2', '-fno-unroll-loops', '-fPIC', '-ffreestanding',
          '-fno-builtin', '-fno-stack-protector', '-nostdlib']


def compile_code():
    o, elf, binf = D / 'local311.o', D / 'local311.elf', D / 'local311.bin'
    subprocess.run(['clang', *CFLAGS, '-c', str(D / 'local311.c'), '-o', str(o)], check=True)
    subprocess.run(['ld.lld', '-T', str(D / 'local311.ld'), '--no-undefined', '-e', 'dispatch289',
                    '-o', str(elf), str(o)], check=True)
    subprocess.run(['llvm-objcopy', '-O', 'binary', '--only-section=.text', str(elf), str(binf)], check=True)
    code = binf.read_bytes()
    assert 0 < len(code) <= LIMIT, (len(code), LIMIT)
    sym = subprocess.check_output(['readelf', '-sW', str(elf)], text=True)
    entry = [l.split() for l in sym.splitlines() if l.endswith(' dispatch289')][0]
    assert int(entry[1], 16) == VA, 'dispatch289 must be first in the region'
    assert 'There are no relocations' in subprocess.check_output(['readelf', '-r', str(elf)], text=True)
    und = [l for l in sym.splitlines() if ' UND ' in l and l.split()[-1] not in ('UND',)]
    assert not und, und
    return code, int(entry[2])


def patch_elf(b):
    assert sha(b) == PARENT_LIB, 'libx96cfa187.so is not the 310 library'
    code, fsize = compile_code()
    orig = b; b = bytearray(b)
    assert set(orig[CUT + OLD:CUT + 0x4000]) == {0}
    b[CUT:CUT + 0x4000] = code + b'\0' * (0x4000 - len(code))
    ph = s.unpack_from('<Q', b, 32)[0]; sh = s.unpack_from('<Q', b, 40)[0]
    seen = 0
    for i in range(s.unpack_from('<H', b, 56)[0]):
        o = ph + i * 56
        t, fl, off, v, p, fs, ms, al = s.unpack_from('<IIQQQQQQ', b, o)
        if t == 1 and fl == 5 and off == 0x8838:
            assert off + fs == CUT + OLD and v + ms == VA + OLD
            s.pack_into('<QQ', b, o + 32, fs - OLD + len(code), ms - OLD + len(code)); seen += 1
        if t == 1:
            assert off % al == v % al
    assert seen == 1
    o = sh + 18 * 64
    assert s.unpack_from('<QQQ', b, o + 16) == (VA, CUT, OLD)
    s.pack_into('<Q', b, o + 32, len(code))
    so = SYMTAB + 5 * 24
    assert s.unpack_from('<Q', b, so + 8)[0] == VA
    s.pack_into('<Q', b, so + 16, fsize)
    # Everything outside the region, the RX phdr sizes, section [18] size and symbol 5 size is unchanged.
    diff = [i for i in range(len(b)) if b[i] != orig[i] and not (CUT <= i < CUT + 0x4000)]
    allowed = set(range(ph + 2 * 56 + 32, ph + 2 * 56 + 48)) | set(range(sh + 18 * 64 + 32, sh + 18 * 64 + 40)) \
        | set(range(so + 16, so + 24))
    assert set(diff) <= allowed, [hex(x) for x in diff if x not in allowed]
    assert len(b) == len(orig)
    (D / 'patched_cfa311.so').write_bytes(b)
    print('ELF: code', len(code), 'bytes (289 region was', OLD, '; limit', LIMIT, '); symbol size', fsize)
    return bytes(b)


exec('def header(z,i):' + (D / 'build_x96_284.py').read_text().split('def header(z,i):', 1)[1]
     .split('with zipfile.ZipFile(BASE) as a:', 1)[0])
name = 'lib/arm64-v8a/libx96cfa187.so'
with zipfile.ZipFile(BASE) as a:
    new = patch_elf(a.read(name))
    with zipfile.ZipFile(OUT, 'w', allowZip64=False, compresslevel=6) as z:
        for entry in a.infolist():
            i = copy.copy(entry); i._compresslevel = 6
            if i.filename == name:
                header(z, i); z.writestr(i, new)
            else:
                copyraw(z, a, i, entry)
with zipfile.ZipFile(BASE) as a, zipfile.ZipFile(OUT) as z, OUT.open('rb') as f:
    assert z.testzip() is None and a.namelist() == z.namelist()
    for i in z.infolist():
        n = i.filename
        assert z.read(n) == (new if n == name else a.read(n)), n
        if i.compress_type == 0:
            f.seek(i.header_offset + 26); nn, e = s.unpack('<HH', f.read(4))
            assert (i.header_offset + 30 + nn + e) % (16384 if n.startswith('lib/') else 4) == 0, n
    print('ZIP CRC and all entry comparisons PASS:', len(z.namelist()), 'entries; only', name, 'changed')
print('lib SHA256', sha(new))
print('APK SHA256', hashlib.file_digest(OUT.open('rb'), 'sha256').hexdigest())
