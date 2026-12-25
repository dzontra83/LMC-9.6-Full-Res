#!/usr/bin/env python3
"""java/src/X96Text478.java: the kernel texts the phone tests, exactly as they stand (483) or stood (474, 477) in libx96cfa187.so"""
import importlib.util, sys
from pathlib import Path
H = Path(__file__).resolve().parent; R = H.parent.parent; SIZE = 5410


def fitted(build):
    d = R / build / 'glsl'; sys.path.insert(0, str(d))
    for m in ('mini', 'fit'): sys.modules.pop(m, None)
    s = importlib.util.spec_from_file_location('fit', d / 'fit.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); sys.path.pop(0); t = m.text(SIZE).decode('ascii'); assert len(t) == SIZE; return t


def java(t):
    b = t.rstrip('\n'); o = ''
    for l in b.split('\n'): o += '\n        + "' + l.replace('\\', '\\\\').replace('"', '\\"') + '\\n"'
    return o[len('\n        + '):] + ' + "%s"' % ('\\n' * (len(t) - len(b) - 1))


if __name__ == '__main__':
    o = '''/** X96_483: written by java/gen.py. NEW: the text in libx96cfa187.so (glsl/merge483.glsl). OLD: the texts of 474 and 477, which this phone's driver gets wrong; only the test draws them. */
final class X96Text478 {
    private X96Text478() {}

    static final String NEW = %s;

    static final String[][] OLD = {{"474", %s},
        {"477", %s}};
}
''' % (java(fitted('X96_483')), java(fitted('X96_474')), java(fitted('X96_477')))
    (H / 'src/X96Text478.java').write_text(o); print('X96Text478.java', len(o))
