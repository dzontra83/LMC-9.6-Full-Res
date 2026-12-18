"""Noise model GCam received vs. the real sensor gain (X96 noise calibration, step 1).

For every GCam JPEG: per-frame analog / digital gain and the noise model (S, O per CFA channel) that GCam merged with,
read with tools/gcam_shotlog. A physical sensor model says
    S  ~ k_shot * total_gain           (shot noise grows with gain)
    O  ~ k_read * total_gain^2 + k_adc (read noise before the gain, ADC noise after it)
so S / gain and O / gain^2 should be nearly constant per lens. Where they jump (Xenius multipliers such as 367 x0.75,
ISP digital gain above the analog cap, DCG) the model GCam sees is not the sensor's.

Optional: --measured noise_fit.npy (from iso_series_fit.py on X96RAW dumps, 10-bit DN, black 64) adds the measured
S / O, converted to GCam's normalised scale (S/(1023-64), O/(1023-64)^2) - verify that scale on the first data set.

Usage: python3 -I noise_vs_gain.py --lens main IMG_*.jpg [--lens tele IMG_*.jpg ...] [--measured DIR/noise_fit.npy]
       [--csv out.csv]
Analog caps measured on 2026-12-18 (Pro mode, 1/30 s): main IMX09E 91.02x (about ISO 9100), tele S5KHPE >= 128x.
"""
import sys, csv
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'gcam_shotlog'))
import gcam_shotlog as gs  # noqa: E402

ANALOG_CAP = {'main': 91.02, 'tele': 256.0, 'uw': None}


def shot_rows(path, lens):
    items = gs.walk(gs.makernote(path))
    out = []; last = None
    for j, r in enumerate(gs.frames(items)):
        if r['again'] is None or r['S'] is None: continue
        key = (r['et_ms'], r['again'], r['dgain'], r['S'], r['O'])
        if key == last: out[-1]['nframes'] += 1; continue   # identical frames: one row
        last = key
        a = r['again']; d = r['dgain'] or 1.0; g = a * d
        S = sum(r['S']) / 4; O = sum(r['O']) / 4
        cap = ANALOG_CAP.get(lens)
        out.append(dict(file=Path(path).name, lens=lens, frame=j, et_ms=r['et_ms'], again=a, dgain=d, iso=round(g * 100),
                        above_cap=bool(cap and a >= cap * 0.99), S=S, O=O, S_per_g=S / g, O_per_g2=O / g / g, nframes=1))
    return out


def main(argv):
    lens = 'main'; rows = []; measured = None; csv_out = None; i = 0
    while i < len(argv):
        a = argv[i]
        if a == '--lens': lens = argv[i + 1]; i += 2; continue
        if a == '--measured': measured = argv[i + 1]; i += 2; continue
        if a == '--csv': csv_out = argv[i + 1]; i += 2; continue
        if a.lower().endswith(('.jpg', '.jpeg')):
            try: rows += shot_rows(a, lens)
            except Exception as e: print('skip', a, e)
        i += 1
    if not rows: print(__doc__); return 2
    print('%-26s %-4s %2s %3s %7s %7s %6s %6s %10s %10s %10s %10s' % (
        'file', 'lens', 'fr', 'n', 'ET ms', 'again', 'dgain', 'ISO', 'S', 'O', 'S/g', 'O/g^2'))
    for r in rows:
        print('%-26s %-4s %2d %3d %7.2f %7.2f %6.3f %6d %10.3e %10.3e %10.3e %10.3e%s' % (
            r['file'][:26], r['lens'], r['frame'], r['nframes'], r['et_ms'] or 0, r['again'], r['dgain'], r['iso'], r['S'], r['O'],
            r['S_per_g'], r['O_per_g2'], '  >analog cap' if r['above_cap'] else ''))
    for ln in sorted({r['lens'] for r in rows}):
        v = sorted(r['S_per_g'] for r in rows if r['lens'] == ln and not r['above_cap'])
        if v: print('%s: S/gain median %.3e, spread x%.2f (min..max) - near 1 means GCam model follows the gain' % (
            ln, v[len(v) // 2], v[-1] / v[0] if v[0] else float('nan')))
    if measured:
        import numpy as np
        m = np.load(measured); FS = 1023 - 64
        print('\nmeasured (X96RAW dumps): ISO, S_norm, O_norm (mean of R Gr Gb B)')
        for row in m:
            S = np.mean(row[1::2]) / FS; O = np.mean(row[2::2]) / FS / FS
            print('  ISO %5d  S %.3e  O %.3e  S/g %.3e' % (row[0], S, O, S / (row[0] / 100)))
    if csv_out:
        with open(csv_out, 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
        print('wrote', csv_out)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
