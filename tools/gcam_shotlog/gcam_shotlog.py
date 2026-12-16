#!/usr/bin/env python3
"""Read GCam's own processing report out of a GCam JPEG.

GCam (HDR+) embeds an obfuscated, gzipped protobuf in the JPEG's extended XMP (`GCamera:HdrPlusMakernote`). It holds
the shot plan, per-frame metadata (exposure, gains, black levels, noise model) and a long text log of the whole
pipeline: library version, tuning, merge, black levels / noise model at FinishRaw, WB, tone mapping, ...

Usage:  python3 -I gcam_shotlog.py IMG_x.jpg [IMG_y.jpg ...] [--frames] [--out DIR]
Writes  <name>.shotlog.txt (all long text fields) and prints the most useful lines.
--frames also prints per-frame values: exposure ms, analog / digital gain, black level, noise model S / O.

Written for this project (X96_375 / X96_377 work, Dec 2026). Only reads files; nothing to install.
"""
import base64, re, struct, sys, zlib
from pathlib import Path

M64 = (1 << 64) - 1
KEY0 = 0x2515606b4a7791cd
MUL = 0x2545f4914f6cdd1d
KEYS = ['Gcam version', 'Tuning configuration', 'Merge method', 'Merge frame count', 'Base frame index',
        'Black levels at FinishRaw', 'Noise model at FinishRaw', 'Channel gains at FinishRaw', 'Base frame SNR',
        'Merged frame SNR', 'Base frame signal level', 'overall gain', 'log_scene_brightness', 'Bento applied',
        'LTM using', 'DehazeAndDha: curve']


def jpeg_segments(data):
    i, out = 2, []
    while i < len(data) - 4 and data[i] == 0xFF and data[i + 1] != 0xDA:
        n = int.from_bytes(data[i + 2:i + 4], 'big')
        out.append((data[i + 1], data[i + 4:i + 2 + n])); i += 2 + n
    return out


def extended_xmp(data):
    parts = {}
    for marker, seg in jpeg_segments(data):
        if marker == 0xE1 and seg.startswith(b'http://ns.adobe.com/xmp/extension/\x00'):
            guid, full, off = seg[35:67], int.from_bytes(seg[67:71], 'big'), int.from_bytes(seg[71:75], 'big')
            parts.setdefault(guid, bytearray(full))[off:off + len(seg) - 75] = seg[75:]
    return [bytes(b).decode('utf-8', 'replace') for b in parts.values()]


def deobfuscate(buf):
    b = buf + b'\0' * ((-len(buf)) % 8); key = KEY0
    w = list(struct.unpack('<%dQ' % (len(b) // 8), b))
    for i in range(len(w)):            # xorshift64*, the multiplied output is also the next state
        key ^= key >> 12; key = (key ^ (key << 25)) & M64; key ^= key >> 27
        key = (key * MUL) & M64; w[i] ^= key
    return struct.pack('<%dQ' % len(w), *w)[:len(buf)]


def makernote(path):
    for t in extended_xmp(Path(path).read_bytes()):
        m = re.search(r'GCamera:HdrPlusMakernote="([^"]+)"', t)
        if not m: continue
        raw = base64.b64decode(m.group(1))
        for off in (5, 8):
            dec = deobfuscate(raw[off:])
            for wbits in (16 + zlib.MAX_WBITS, zlib.MAX_WBITS, -zlib.MAX_WBITS):
                try: return zlib.decompressobj(wbits).decompress(dec)
                except zlib.error: pass
    raise ValueError('no readable HdrPlusMakernote (not a GCam HDR+ JPEG?)')


def walk(data, path='', depth=0, out=None):
    """Generic protobuf walker -> list of (path, kind, value)."""
    out = [] if out is None else out; i, n = 0, len(data)
    def varint():
        nonlocal i
        v = s = 0
        while True:
            if i >= n: raise ValueError('eof')
            c = data[i]; i += 1; v |= (c & 127) << s; s += 7
            if c < 128: return v
    while i < n:
        k = varint(); f, wt = k >> 3, k & 7
        if f == 0: raise ValueError('field 0')
        p = '%s/%d' % (path, f)
        if wt == 0: out.append((p, 'v', varint()))
        elif wt == 1: out.append((p, 'd', struct.unpack('<d', data[i:i + 8])[0])); i += 8
        elif wt == 5: out.append((p, 'f', struct.unpack('<f', data[i:i + 4])[0], data[i:i + 4])); i += 4
        elif wt == 2:
            L = varint(); v = data[i:i + L]; i += L
            if i > n: raise ValueError('len')
            sub, ok = [], False
            if L and depth < 12:
                try: walk(v, p, depth + 1, sub); ok = True
                except (ValueError, IndexError, struct.error): ok = False
            text = L > 0 and all(32 <= c < 127 or c in (9, 10, 13) for c in v)
            if text and (not ok or L < 3): out.append((p, 's', v.decode()))
            elif ok: out.append((p, 'm', L)); out.extend(sub)
            else: out.append((p, 'b', v))
        else: raise ValueError('wire type %d' % wt)
    return out


def frames(items):
    """Per-frame records live under /14/1 (one message per frame)."""
    recs, cur = [], None
    for it in items:
        p = it[0]
        if p == '/14/1' and it[1] == 'm': cur = {}; recs.append(cur); continue
        if cur is None or not p.startswith('/14/1/'): continue
        cur.setdefault(p[6:], it)
    rows = []
    for r in recs:
        g = lambda k: r[k][2] if k in r and r[k][1] in ('f', 'd', 'v') else None
        def f4(k):
            if k in r and r[k][1] == 'b' and len(r[k][2]) == 16: return struct.unpack('<4f', r[k][2])
            return None
        rows.append(dict(et_ms=g('1'), again=g('2'), dgain=g('3'), black=f4('18'), O=f4('36/1'), S=f4('36/2')))
    return rows


def main(argv):
    out_dir = None; show_frames = '--frames' in argv
    if '--out' in argv: out_dir = Path(argv[argv.index('--out') + 1])
    files = [a for a in argv if a.lower().endswith(('.jpg', '.jpeg'))]
    if not files: print(__doc__); return 2
    for f in files:
        items = walk(makernote(f))
        text = '\n'.join(it[2] for it in items if it[1] == 's' and len(it[2]) > 500)
        dst = (out_dir or Path(f).parent) / (Path(f).name + '.shotlog.txt'); dst.write_text(text)
        print('==', Path(f).name, '->', dst)
        seen = set()
        for line in text.splitlines():
            s = line.strip()
            for k in KEYS:
                if s.startswith(k) or (k in ('overall gain', 'log_scene_brightness') and k in s):
                    if (k, s) not in seen: seen.add((k, s)); print('  ', s[:170])
        if show_frames:
            for j, r in enumerate(frames(items)):
                fmt = lambda v, f='%.3g': '-' if v is None else ' '.join(f % x for x in v)
                print('   frame %2d ET %s ms  again %s dgain %s  black %s  S %s  O %s' % (
                    j, r['et_ms'] and '%.2f' % r['et_ms'], r['again'] and '%.2f' % r['again'],
                    r['dgain'] and '%.3f' % r['dgain'], fmt(r['black'], '%.2f'), fmt(r['S']), fmt(r['O'])))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
