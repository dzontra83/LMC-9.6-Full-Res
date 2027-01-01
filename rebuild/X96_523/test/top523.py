"""X96_523, the tone curve: what LMC writes into GCam's library, what GCam draws with, and the new top. The same rule as in the class X96Top523 (verify523.py compares the two).
python3 top523.py [P0 .. P16]      prints a curve before and after; without numbers the one in the owner's settings (configs/LMC_9.6_FullRes_DCG_P2_v2_JOqZ.xml, the same for all lenses)"""
import struct, sys
import numpy as np
AT = 0x1966ea8                                                                         # 17 doubles in libgcastartup.so; GCam takes 16 of them and has the last one (1.0) as a number in its code (0x5a9f790)
GCAM = [0, .01, .056, .136, .225, .316, .402, .487, .566, .642, .711, .776, .8327, .885, .9276, .9678, 1.0]
NIGHT = [0, .009, .049, .1165, .196, .282, .371, .459, .544, .624, .699, .767, .8285, .8825, .928, .968, 1.0]          # the next 17
OWNER = [.01, .022, .047, .1048, .1737, .2581, .3477, .4307, .5055, .5744, .635, .69, .74, .785, .825, .86, .89]


def drawn(p):
    """the 17 points GCam draws with, its spline goes through them"""
    return 1.25 * np.array(list(p[:16]) + [1.]) - .25 * np.array(NIGHT)
def top(p):
    c = drawn(p); d = np.diff(c)
    if not d[15] > 1.6 * d[14]: return list(p)
    for k in range(14, 7, -1):
        n = 16 - k; s = c[k] - c[k - 1]; b = (1 - c[k] - n * s) / (n * (n + 1) * (2 * n + 1) // 6); last = s + b * n * n
        if s > 0 and .3 * s <= last <= 2.2 * s: break
    else: return list(p)
    for j in range(1, n): c[k + j] = c[k + j - 1] + s + b * j * j
    q = list(p); q[k + 1:16] = [(c[i] + .25 * NIGHT[i]) / 1.25 for i in range(k + 1, 16)]; q[16] = 1.0; return q
def words(p):
    """for WORDS of finish/finish.c: the curve as LMC writes it"""
    b = struct.pack('<17d', *p); return ','.join('%x=%x' % (AT + i, struct.unpack('<I', b[i:i + 4])[0]) for i in range(0, 136, 4))


if __name__ == '__main__':
    p = [float(x) for x in sys.argv[1:18]] or OWNER
    for n, q in (('as in the settings', p), ('with the new top', top(p))): c = drawn(q); print('%-20s' % n, ' '.join('%.4f' % x for x in q[:16]), '\n   GCam draws, of 255 ', ' '.join('%.0f' % (255 * x) for x in c), '\n   steps              ', ' '.join('%.4f' % x for x in np.diff(c)))
