"""The table of X96Day527.place: every time zone of the tz database (public domain) with the place it stands for, in whole degrees. python3 zones527.py [ZONEINFO_DIR]  -> the string; imported: table(dir)"""
import re, sys
from pathlib import Path


def table(d='/usr/share/zoneinfo'):
    d = Path(d); z = {}
    def deg(s): n = len(s) - 1; k = 2 if n in (4, 6) else 3; v = int(s[1:1 + k]) + int(s[1 + k:3 + k]) / 60 + (int(s[3 + k:]) / 3600 if n > k + 2 else 0); return round(-v if s[0] == '-' else v)
    for l in (d / 'zone.tab').read_text().split('\n'):
        if l and l[0] != '#': c, p, n = l.split('\t')[:3]; a, b = re.match(r'([+-]\d+)([+-]\d+)', p).groups(); z[n] = (deg(a), deg(b))
    links = [l.split()[1:3] for l in (d / 'tzdata.zi').read_text().split('\n') if l.startswith('L ')]                          # old names: target, name
    for _ in range(3):
        for t, n in links:
            if n not in z and t in z and '/' in n and not n.startswith('Etc/'): z[n] = z[t]
    return z
def text(z): return ';' + ''.join('%s %d %d;' % (n, *z[n]) for n in sorted(z))


if __name__ == '__main__': t = text(table(*sys.argv[1:2])); print(t)
