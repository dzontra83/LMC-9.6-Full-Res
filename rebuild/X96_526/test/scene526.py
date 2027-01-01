"""X96_526: reads what 524 and later write to the log about GCam's scenes ("X96_524 scene, room: .. numbers <88 bytes>"), and finds the one a photo was taken with.
python3 scene526.py X96.TXT [PHOTO.jpg.shotlog.txt ..]       (the reports: tools/gcam_shotlog/gcam_shotlog.py)
The report says for highlights ("short AE") and room ("long AE") how alike the best example was ("conf 12.5/40") and the brightness ("T-value"): the line of the log with the same likeness is the photo's. Making examples: X96_524/test/scene524.py."""
import re, sys
from pathlib import Path
import numpy as np
REC = np.dtype([('T', '<f4'), ('sb', '<f4'), ('b', '<f4'), ('clip', '<f4'), ('tag', '<i4'), ('P', '<f4'), ('c6', '<f4'), ('c7', '<f4'), ('h', '<i2', 28)])


def lines(f):
    """-> time, room or highlights, what the line says, the scene"""
    for l in open(f, errors='replace'):
        m = re.search(r'^(\d+) .*?X96_5\d\d scene, (room|highlights): (?:[\d.]+ ms, )?(light .*?); numbers ([0-9a-f]{176})', l)
        if m: yield int(m[1]), m[2], m[3], np.frombuffer(bytes.fromhex(m[4]), REC)[0]
def report(t):
    """-> [(highlights or room, likeness, brightness)], in the order of the report; what the driver says (-1) left out"""
    return [({'short': 'highlights', 'long': 'room'}[a], float(b), float(c)) for a, b, c in re.findall(r'(short|long) AE:\s+conf\s+(-?[\d.]+)/40.*?T-value: (-?[\d.]+)', t) if float(b) >= 0]
def shot(L, t):
    """the lines of L (one press: from its line `look 1` on) that the photo with report t was taken with"""
    alike = lambda s: float(re.search(r'alike ([\d.]+)', s)[1]); return {k: next((x for x in L if x[1] == k and max(alike(x[2]), float((re.search(r'your photos ([\d.]+)', x[2]) or [0, 0])[1])) in (b, round(b - .1, 1), round(b + .1, 1))), None) for k, b, _ in report(t)[:2]}


if __name__ == '__main__':
    L = list(lines(sys.argv[1])); press = []
    for x in L:
        if not press or x[0] - press[-1][-1][0] > 300: press.append([])
        press[-1].append(x)
    for t, k, s, r in L: print(t, '%-10s' % k, s[:150])
    for f, p in zip(sys.argv[2:], press): g = shot(p, open(f, errors='replace').read()); print(Path(f).name[:24], {k: v and v[2][:90] for k, v in g.items()})
