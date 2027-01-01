"""reads the numbers that X96_523 writes to the log for photos with a lamp or the sun in them.
python3 lines523.py x96.txt [OUT.npz]      for each photo: GCam's settings of the finish, and the light from the brightest place outwards (right, down, left, up), in the small picture (a quarter of the photo wide)
RAW: x gain, 1 = 32766 (over 0.9 eight times as steep, as GCam presses it; opened up here). linear: GCam's small linear picture, 16383 = 1. before: tone mapped, before the haze step. GCam / ours: finished, 4095 = white"""
import re, struct, sys
import numpy as np
KNOWN = {0x0: 'black', 0x10: 'gain red', 0x14: 'gain green', 0x18: 'gain blue', 0x34c: 'zoom', 0x44c: 'log_scene_brightness', 0x4f4: 'HDR ratio', 0x530: 'Bento ratio'}


def photos(path):
    out = []; now = None
    for l in open(path, encoding='utf-8', errors='replace'):
        m = re.match(r'(\d+) X96_523 light, (settings|line (\d)(?: from (\d+) (\d+))?):(.*)', l)
        if not m: continue
        if m.group(2) == 'settings': now = dict(at=int(m.group(1)), set={int(a, 16): int(b, 16) for a, b in (q.split(':') for q in m.group(6).split())}, way={}, at_={}); out.append(now)
        elif now is not None: now['way'][int(m.group(3))] = table([int(q, 16) for q in m.group(6).split()]); now['at_'] = (m.group(4), m.group(5))
    return out
def table(v):
    a = np.array(v, np.uint32).reshape(-1, 8); s = np.empty((len(a), 16)); s[:, 0::2] = a & 0xffff; s[:, 1::2] = a >> 16; r = s[:, :3].copy(); r[r > 32767] = 0; r = np.where(r <= 29490, r, 29490 + 8 * (r - 29490)) / 32766
    return dict(d=s[:, 15].astype(int) - 1, raw=r, lin=s[:, 3:6] / 16383, before=s[:, 6:9] / 4095, gcam=s[:, 9:12] / 4095, ours=s[:, 12:15] / 4095)
def real(w): return struct.unpack('<f', struct.pack('<I', w & 0xffffffff))[0]


if __name__ == '__main__':
    p = photos(sys.argv[1])
    for q in p:
        print('photo at', q['at'], 'lines from place', *q['at_'], 'of the small picture;', ', '.join('%s %.4g' % (n, real(q['set'].get(o, 0))) for o, n in KNOWN.items()), 'white', q['set'].get(0x270, 0), 'matrix', [round(real(q['set'].get(0x390 + 4 * i, 0)), 3) for i in range(9)])
        for k, t in sorted(q['way'].items()):
            print('  ' + ('right', 'down', 'left', 'up')[k]); print('   dist     RAW x gain            linear               before haze          finished GCam        finished ours')
            for i in range(len(t['d'])):
                if t['d'][i] >= 0: print('   %4d  ' % t['d'][i] + '   '.join(' '.join('%5.2f' % v for v in t[n][i]) for n in ('raw', 'lin', 'before', 'gcam', 'ours')))
    if len(sys.argv) > 2: np.savez(sys.argv[2], *[np.array([(o, w) for o, w in sorted(q['set'].items())], np.uint32) for q in p])
