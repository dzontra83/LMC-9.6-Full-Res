#!/usr/bin/env python3
"""Decode GCam's HdrPlusMakernote (extended XMP, GCamera:HdrPlusMakernote) from a JPEG and print the
summary text (merge frame count, merge method, base frame, SNR, warnings). Key: GCamera:HdrPlusMakernote (9.x) or GCamera:hdrp_makernote (8.3).
Format: base64 -> 'HDRP' + version byte -> 64-bit LE words XORed with an xorshift64* stream
(state 0x2515606b4a7791cd; state = xorshift(state); t = state * 0x2545F4914F6CDD1D; state = t) -> gzip -> protobuf.
Usage: hdrp_decode.py IMG.jpg [--full]"""
import sys, re, struct, base64, zlib
M = (1 << 64) - 1; C = 0x2545F4914F6CDD1D
def ext_xmp(d):
    p, ext = 2, b''
    while p < len(d) - 4 and d[p] == 0xFF:
        m = d[p + 1]; L = struct.unpack('>H', d[p + 2:p + 4])[0]; seg = d[p + 4:p + 2 + L]
        if m == 0xE1 and seg.startswith(b'http://ns.adobe.com/xmp/extension/'): ext += seg[35 + 32 + 8:]
        if m == 0xDA: break
        p += 2 + L
    return ext
def decode(path):
    d = open(path, 'rb').read(); m = re.search(rb'(?:HdrPlusMakernote|hdrp_makernote)="([^"]+)"', ext_xmp(d))
    if not m: return None
    raw = base64.b64decode(m.group(1)); data = raw[5:]; pad = data + b'\0' * ((-len(data)) % 8)
    key = 0x2515606b4a7791cd; out = bytearray()
    for i in range(0, len(pad), 8):
        key ^= key >> 12; key ^= (key << 25) & M; key ^= key >> 27; t = (key * C) & M; key = t
        out += (int.from_bytes(pad[i:i + 8], 'little') ^ t).to_bytes(8, 'little')
    return zlib.decompressobj(31).decompress(bytes(out[:len(data)]))
if __name__ == '__main__':
    pb = decode(sys.argv[1])
    if pb is None: sys.exit('no HdrPlusMakernote')
    i = pb.find(b'Gcam version'); s = pb[max(0, i - 60):].decode('utf8', 'replace')
    keys = r'Gcam version|ZSL shot|exposure compensation|Payload burst|Base frame|Merge|Merged|Merging|SNR|SABRE|Discard|gap|too much gain|ERROR|max_hdr_ratio'
    for l in s.split('\n'):
        if '--full' in sys.argv or re.search(keys, l): print(l[:220])
