#!/usr/bin/env python3
"""Read GCam's own shot report from a JPEG (no log needed).

GCam writes an encrypted HDR+ maker note into every JPEG (XMP `GCamera:HdrPlusMakernote`,
in the extended XMP). It holds the text GCam logs for the shot (AE, burst plan, frames
merged, warnings such as "Image may look 34% darker than intended") and the metadata of
every merged frame. This script decodes it.

Usage:
    python3 hdrp_summary.py IMG_x.jpg [IMG_y.jpg ...]           # summary + frame table
    python3 hdrp_summary.py --text IMG_x.jpg                     # full GCam summary text
    python3 hdrp_summary.py --dump IMG_x.jpg                     # raw protobuf fields

Format (own implementation; the format is documented in ExifTool's Google module):
- base64 data = b'HDRP' + version byte (3 here), then the payload;
- payload XOR a 64-bit little-endian key stream: state = 0x2515606b4a7791cd;
  per word: x ^= x >> 12; x ^= x << 25; x ^= x >> 27; state = x * 0x2545f4914f6cdd1d (mod 2^64);
  word ^= state;
- result = gzip -> protobuf. Field meanings below were matched against the summary text
  (LMC 9.6 / J0qZ lib, Dec 2026); unknown fields are left out.
"""
import base64
import re
import struct
import sys
import zlib

M64 = (1 << 64) - 1


def _segments(data):
    i = 2
    while i + 4 <= len(data) and data[i] == 0xFF and data[i + 1] != 0xDA:
        n = int.from_bytes(data[i + 2:i + 4], 'big')
        yield data[i + 1], data[i + 4:i + 2 + n]
        i += 2 + n


def maker_note(path):
    """Return the decoded protobuf bytes, or None."""
    data = open(path, 'rb').read()
    ext = {}
    for marker, seg in _segments(data):
        if marker == 0xE1 and seg.startswith(b'http://ns.adobe.com/xmp/extension/\x00'):
            guid = seg[35:67]
            full = int.from_bytes(seg[67:71], 'big')
            off = int.from_bytes(seg[71:75], 'big')
            ext.setdefault(guid, bytearray(full))[off:off + len(seg) - 75] = seg[75:]
    for blob in ext.values():
        m = re.search(rb'GCamera:HdrPlusMakernote="([^"]+)"', bytes(blob))
        if not m:
            continue
        raw = base64.b64decode(m.group(1))
        if raw[:4] != b'HDRP':
            continue
        body = raw[5:]
        pad = (-len(body)) % 8
        words = list(struct.unpack('<%dQ' % ((len(body) + pad) // 8), body + b'\0' * pad))
        x = 0x2515606b4a7791cd
        for k in range(len(words)):
            x ^= x >> 12
            x = (x ^ (x << 25)) & M64
            x ^= x >> 27
            x = (x * 0x2545f4914f6cdd1d) & M64
            words[k] ^= x
        dec = struct.pack('<%dQ' % len(words), *words)[:len(body)]
        return zlib.decompressobj(16 + zlib.MAX_WBITS).decompress(dec)
    return None


def fields(buf):
    """One protobuf level: list of (field, wiretype, value)."""
    out, i, n = [], 0, len(buf)

    def varint(i):
        v = s = 0
        while True:
            c = buf[i]
            i += 1
            v |= (c & 0x7F) << s
            s += 7
            if c < 0x80:
                return v, i
    while i < n:
        key, i = varint(i)
        f, wt = key >> 3, key & 7
        if wt == 0:
            v, i = varint(i)
        elif wt == 1:
            v, i = buf[i:i + 8], i + 8
        elif wt == 5:
            v, i = buf[i:i + 4], i + 4
        elif wt == 2:
            ln, i = varint(i)
            v, i = buf[i:i + ln], i + ln
        else:
            raise ValueError('wire type %d' % wt)
        out.append((f, wt, v))
    return out


def _get(fl, f, kind):
    for ff, wt, v in fl:
        if ff != f:
            continue
        if kind == 'f' and wt == 5:
            return struct.unpack('<f', v)[0]
        if kind == 'i' and wt == 0:
            return v - (1 << 64) if v >= 1 << 63 else v
        if kind == 'b' and wt == 2:
            return v
        if kind == 'm' and wt == 2:
            return fields(v)
    return None


def _floats(b):
    return list(struct.unpack('<%df' % (len(b) // 4), b)) if b else []


def summary_text(pb):
    runs = re.findall(rb'[\x20-\x7e\t\n\r]{200,}', pb)
    text = [r for r in runs if b'Gcam version' in r]
    return (text[0] if text else max(runs, key=len)).decode('ascii', 'replace')


def frames(pb):
    top = fields(pb)
    sub = [v for f, wt, v in top if f == 14 and wt == 2]
    if not sub:
        return []
    out = []
    for f, wt, v in fields(sub[0]):
        if f != 1 or wt != 2:
            continue
        fl = fields(v)
        wb = _get(_get(fl, 10, 'm') or [], 2, 'b')
        ccm = _get(_get(fl, 10, 'm') or [], 3, 'b')
        noise = _get(fl, 36, 'm') or []
        out.append({
            'et_ms': _get(fl, 1, 'f'),
            'again': _get(fl, 2, 'f'),
            'dgain': _get(fl, 3, 'f'),
            'post_raw_gain': _get(fl, 4, 'f'),
            'frame_ms': _get(fl, 8, 'f'),
            'payload': _get(fl, 17, 'i'),
            'cls': _get(fl, 38, 'i'),
            'black': _floats(_get(fl, 18, 'b')),
            'wb': _floats(wb),
            'ccm_diag': [round(c, 3) for c in _floats(ccm)[0::4]] if ccm else [],
            'noise_O': _floats(_get(noise, 1, 'b'))[:1],
            'noise_S': _floats(_get(noise, 2, 'b'))[:1],
        })
    return out


KEY_LINES = re.compile(
    r'ZSL shot|Merge method|Merge frame count|Bento|ultrashort|  short |  long  |TETs \(ms\)|'
    r'Actual exposure times|Base frame index|underexposure \(post|Further global digital gain|'
    r'Black levels at FinishRaw|LTM using|haze_points|ShadowLevelMatching: interpolant|'
    r'clamped to|darker than intended|lighter|overexposed|log_scene_brightness|FinishRaw took|'
    r'exposure compensation enabled|predicted_image_brightness|DehazeAndDha: curve')


def shot_ev(pb):
    """The shot's exposure compensation as GCam used it (AeShotParams, field /13/1/5), including any offset added in
    AeShotParams.g (X96_230/231 ZSL offsets). EXIF ExposureBiasValue is this value rounded to the 1/6 EV AE step
    (GCam puts it on the viewfinder request): true for all 90 X300U photos checked on 15 Dec."""
    m13 = _get(fields(pb), 13, 'm')
    m1 = _get(m13, 1, 'm') if m13 else None
    return _get(m1, 5, 'f') if m1 else None


def report(path, full_text=False):
    pb = maker_note(path)
    print('=' * 8, path)
    if pb is None:
        print('  no GCam HDR+ maker note')
        return
    text = summary_text(pb)
    if full_text:
        print(text)
        return
    seen = set()
    for line in text.splitlines():
        if KEY_LINES.search(line) and line not in seen:
            seen.add(line)
            print('  ' + line.strip()[:160])
    ev = shot_ev(pb)
    if ev is not None:
        print('  shot EV used by GCam (/13/1/5): %+.4f' % ev)
    fr = frames(pb)
    if fr:
        print('  frames: %d (payload = taken after the shutter)' % len(fr))
        print('   #  kind     ET ms   frame ms  again  dgain  postRAW  black       WB R/B        noise S     class')
        last = None
        for k, d in enumerate(fr):
            row = ('%-7s %7.2f %9.2f %6.2f %6.2f %7.2f  %-10s %5.2f/%-5.2f  %-10.3g  %s' % (
                'payload' if d['payload'] else 'zsl', d['et_ms'] or 0, d['frame_ms'] or 0,
                d['again'] or 0, d['dgain'] or 0, d['post_raw_gain'] or 0,
                '/'.join('%g' % b for b in d['black'][:1]) or '-',
                d['wb'][0] if d['wb'] else 0, d['wb'][3] if len(d['wb']) > 3 else 0,
                d['noise_S'][0] if d['noise_S'] else float('nan'), d['cls']))
            if row != last:
                print('  %2d  %s' % (k, row))
            last = row


def dump(path):
    pb = maker_note(path)

    def walk(buf, path, depth):
        for f, wt, v in fields(buf):
            p = '%s/%d' % (path, f)
            if wt == 2 and depth < 6:
                try:
                    walk(v, p, depth + 1)
                    continue
                except Exception:
                    pass
            if wt == 2 and all(32 <= c < 127 or c in (9, 10, 13) for c in v):
                print(p, repr(v[:80].decode()))
            elif wt == 5:
                print(p, struct.unpack('<f', v)[0])
            elif wt == 1:
                print(p, struct.unpack('<d', v)[0])
            elif wt == 0:
                print(p, v)
            else:
                print(p, '<%d bytes>' % len(v))
    walk(pb, '', 0)


if __name__ == '__main__':
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    mode = None
    if args[0] in ('--text', '--dump'):
        mode, args = args[0], args[1:]
    for a in args:
        if mode == '--dump':
            dump(a)
        else:
            report(a, full_text=(mode == '--text'))
