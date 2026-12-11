#!/usr/bin/env python3
"""Consistency plan, step 1: measure GR1 / GR3 / ER (and SR) output side by side. Changes nothing.

Reads the owner's JPEGs plus Download/x96.txt, pairs every JPEG with its capture in the log, and measures
brightness, clipping, shadows, white balance and corner colour. Shots of the same scene are compared against
a reference mode (GR1 by default) with the tolerances from docs/CONSISTENCY_PLAN.md.

Usage:
  python3 measure.py --log x96.txt SCENE_DIR [SCENE_DIR ...] [--out report.md] [--csv shots.csv]
  python3 measure.py --log x96.txt IMG_*.jpg            (all loose files = one scene "default")

Each SCENE_DIR holds the JPEGs of one tripod scene (any modes, lenses, ZSL/HDR+e). The directory name is the
scene name, e.g. day_roof/, indoor_lamp/, night_street/. Options:
  --roi x,y,w,h     grey/white reference patch in normalised image coordinates (0..1), applied to every shot;
                    or put a file roi.txt with "x,y,w,h" into a scene directory.
  --ref MODE        reference mode (default GR1).
  --flat            every scene is a flat, evenly lit target (wall, grey card): report the corner colour cast.
                    Or put an empty file flat.txt into that scene's directory. On normal scenes corners differ
                    because of content, so the corner column is left blank.
  --tz HOURS        local-time offset of the JPEG file names from UTC; default: detected from the log.
Needs Python 3.10+, numpy, Pillow.
"""
import argparse, csv, math, re, sys
from collections import Counter, defaultdict
from datetime import datetime, timezone, timedelta
from pathlib import Path

import numpy as np
from PIL import Image

TOL_EV = 1 / 6          # brightness
TOL_EXPO = 0.10         # ET and ISO, relative
TOL_DE = 3.0            # white balance: a*b* distance of the centre patch (or ROI), brightness-matched
TOL_CORNER = 3.0        # corner vs centre a*b* distance (only on a flat target: flat.txt in the scene dir)

# ----------------------------------------------------------------------------------------------- log

NUM = r'(-?[0-9.]+)'


def parse_log(paths):
    """Split x96.txt into shots at 'X96_150 BEGIN'. Returns a sorted list of dicts."""
    lines = []
    for p in paths:
        for raw in Path(p).read_text(errors='replace').splitlines():
            m = re.match(r'(\d{13}) (.*)', raw)
            if m:
                lines.append((int(m.group(1)), m.group(2)))
    lines.sort(key=lambda x: x[0])
    # de-duplicate (cumulative logs sent twice)
    seen, uniq = set(), []
    for x in lines:
        if x not in seen:
            seen.add(x); uniq.append(x)
    lines = uniq

    shots, cur, camera, last_ev, last_guard = [], None, None, None, None
    for t, s in lines:
        m = re.match(r'X96_090 open camera (\d+)', s)
        if m:
            camera = int(m.group(1))
        m = re.search(r'X96_230/231 ZSL EV offset .* shot EV=' + NUM, s)
        if m:
            last_ev = (t, float(m.group(1)))
        if s.startswith('X96_310 AE guard deferred'):
            last_guard = [t, None]
        elif s.startswith('X96_310 AE guard released') or s.startswith('X96_310 AE guard timeout'):
            if last_guard:
                last_guard[1] = (t, s.split('AE guard ', 1)[1])
        if s.startswith('X96_150 BEGIN'):
            cur = dict(t=t, camera=camera, fm=[], gains=[], awb=None, ccm=None)
            if last_ev and t - last_ev[0] < 5000:
                cur['ev230'] = last_ev[1]
            if last_guard and last_guard[1] and t - last_guard[1][0] < 1000:
                cur['guard_ms'] = last_guard[1][0] - last_guard[0]
                cur['guard'] = last_guard[1][1].split()[0]
            shots.append(cur)
            continue
        if cur is None:
            continue
        if (m := re.search(r'POLICY_REQUEST enhanced=(\w+)', s)):
            cur['enhanced'] = m.group(1) == 'true'
        elif (m := re.search(r'X96_186 ZSL_PLAN ET=(\d+) ISO=(\d+)', s)):
            cur['plan_et'], cur['plan_iso'] = int(m.group(1)) / 1e6, int(m.group(2))
        elif 'X96_312 HDR+e plan kept' in s:
            cur['fallback'] = 'none (312 kept GCam plan)'
        elif (m := re.search(r'X96_157 BRACKET fallback reason=(\w+)', s)):
            cur['fallback'] = m.group(1)
        elif (m := re.search(r'X96_186 ZSL_PLAN not used reason=(\w+)', s)):
            cur['plan_note'] = m.group(1)
        elif (m := re.search(r'X96_189 BENTO_ULTRA plan ET=(\d+) ISO=(\d+)', s)):
            cur['bento'] = f"{int(m.group(1)) / 1e6:.1f}ms/ISO{m.group(2)}"
        elif (m := re.search(r'SENSOR_RESULT requestedET=(\d+) requestedISO=(\d+) deliveredET=(\d+) deliveredISO=(\d+)', s)):
            cur.setdefault('req_et', int(m.group(1)) / 1e6); cur.setdefault('req_iso', int(m.group(2)))
        elif (m := re.search(r'X96_163 EXIF_PHYSICAL .*ETns=(\d+) ISO=(\d+)', s)):
            cur['et'], cur['iso'] = int(m.group(1)) / 1e6, int(m.group(2))
        elif (m := re.search(r'X96_148 FM_MATCH ratio=' + NUM, s)):
            cur['fm'].append(round(float(m.group(1)), 3))
        elif (m := re.search(r'X96_157 EXIF_INPUT .*sensorISO=(\d+) sensorET=(\d+).*computedGains=\[' + NUM, s)):
            cur['gains'].append((int(m.group(2)), float(m.group(3))))
        elif (m := re.search(r'X96_161 GAIN_OUTPUT .*rawET=(\d+).*gains=\[' + NUM, s)):
            cur['gains'].append((int(m.group(1)), float(m.group(2))))
        elif cur['awb'] is None and (m := re.search(r'COLOR_CORRECTION_GAINS=RggbChannelVector\{R:' + NUM + r', G_even:' + NUM + r', G_odd:' + NUM + r', B:' + NUM, s)):
            cur['awb'] = (float(m.group(1)), float(m.group(4)))
        elif (m := re.search(r'final RGB: .* (\d+)x(\d+) ch=3', s)):
            cur['rgb'] = f"{m.group(1)}x{m.group(2)}"
        elif (m := re.search(r'X96_162 JPEG_EXIF .*refCamera=(\d+)', s)):
            cur['camera'] = int(m.group(1)); cur['t_jpeg'] = t
        elif (m := re.search(r'X96_219 (GR1|GR3|SR\d?|ER) shot', s)):
            cur['mode_log'] = m.group(1)
        elif 'X96_150 FIRE' in s:
            cur['fired'] = True
    for c in shots:
        if c.get('et') is None and c.get('req_et') is not None:
            c['et'], c['iso'] = c['req_et'], c['req_iso']
        if c['gains']:
            # digital gain applied to the main (non-Bento) frames: most common value
            c['dgain'] = Counter(g for _, g in c['gains']).most_common(1)[0][0]
        if c['fm']:
            c['fm_ratio'] = Counter(c['fm']).most_common(1)[0][0]
    return shots


# ------------------------------------------------------------------------------------------- images

NAME = re.compile(r'IMG_(\d{8})_(\d{9})(?:_[^-]*-([A-Za-z0-9]+))?')


def file_time(p):
    m = NAME.search(p.name)
    if not m:
        return None, None
    dt = datetime.strptime(m.group(1) + m.group(2)[:6], '%Y%m%d%H%M%S') + timedelta(milliseconds=int(m.group(2)[6:]))
    return dt, (m.group(3) or '12MP')


def srgb_to_lin(a):
    return np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)


M_XYZ = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
WHITE = M_XYZ.sum(1)


def lab(lin_rgb):
    xyz = M_XYZ @ np.asarray(lin_rgb, float) / WHITE
    f = np.where(xyz > 216 / 24389, np.cbrt(xyz), (24389 / 27 * xyz + 16) / 116)
    return np.array([116 * f[1] - 16, 500 * (f[0] - f[1]), 200 * (f[1] - f[2])])


def patch(lin, x, y, w, h):
    H, W, _ = lin.shape
    return lin[int(y * H):max(int(y * H) + 1, int((y + h) * H)), int(x * W):max(int(x * W) + 1, int((x + w) * W))]


def measure(path, roi=None):
    im = Image.open(path)
    exif = im.getexif(); sub = exif.get_ifd(0x8769)
    W, H = im.size
    im.draft('RGB', (W // 4, H // 4))          # fast JPEG decode at 1/4 scale
    rgb8 = np.asarray(im.convert('RGB'))
    a = rgb8.astype(np.float32) / 255
    lin = srgb_to_lin(a)
    Y = lin @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    luma8 = rgb8 @ np.array([0.2126, 0.7152, 0.0722])
    Hs, Ws = Y.shape
    centre = Y[Hs // 4:3 * Hs // 4, Ws // 4:3 * Ws // 4]
    r = dict(
        size=f'{W}x{H}', exif_iso=sub.get(0x8827), exif_et=float(sub.get(0x829a) or 0) * 1000,
        exif_ev=round(float(sub.get(0x9204) or 0), 2),
        ev_all=math.log2(max(float(Y.mean()), 1e-6)), ev_centre=math.log2(max(float(centre.mean()), 1e-6)),
        p1=float(np.percentile(luma8, 1)), p50=float(np.percentile(luma8, 50)), p99=float(np.percentile(luma8, 99)),
        clip=float((rgb8.max(2) >= 250).mean() * 100), shadow=float((luma8 < 16).mean() * 100),
    )
    m = lin.reshape(-1, 3).mean(0)
    r['gw_rg'], r['gw_bg'] = float(m[0] / m[1]), float(m[2] / m[1])
    ref_patch = roi or (0.4, 0.4, 0.2, 0.2)
    c = patch(lin, *ref_patch).reshape(-1, 3).mean(0)
    r['lab'] = lab(c)
    r['patch_lin'] = c
    s = 0.08
    corners = [patch(lin, x, y, s, s).reshape(-1, 3).mean(0) for x, y in ((0, 0), (1 - s, 0), (0, 1 - s), (1 - s, 1 - s))]
    # corner colour relative to the centre, brightness-independent: compare a*b* after scaling to centre L
    cl = lab(patch(lin, 0.4, 0.4, 0.2, 0.2).reshape(-1, 3).mean(0))
    d = []
    for cc in corners:
        k = patch(lin, 0.4, 0.4, 0.2, 0.2).reshape(-1, 3).mean(0)[1] / max(cc[1], 1e-6)
        lc = lab(cc * k)
        d.append(math.hypot(lc[1] - cl[1], lc[2] - cl[2]))
    r['corner_de'] = max(d)
    r['corner_rgb'] = [tuple(int(v) for v in (np.clip(cc, 0, 1) ** (1 / 2.2) * 255)) for cc in corners]
    return r


# ------------------------------------------------------------------------------------------- report

def lens_name(c):
    return {3: 'main', 4: 'UW', 5: 'tele', 9: 'TC'}.get(c, f'id{c}' if c is not None else '?')


def fmt(v, f='{:.2f}'):
    return '' if v is None else (f.format(v) if isinstance(v, (int, float)) else str(v))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('inputs', nargs='+')
    ap.add_argument('--log', action='append', default=[])
    ap.add_argument('--roi')
    ap.add_argument('--ref', default='GR1')
    ap.add_argument('--flat', action='store_true')
    ap.add_argument('--tz', type=float)
    ap.add_argument('--out')
    ap.add_argument('--csv')
    a = ap.parse_args()

    files, flat_scenes = [], set()
    for inp in a.inputs:
        p = Path(inp)
        if p.is_dir():
            roi = a.roi
            if a.flat or (p / 'flat.txt').exists():
                flat_scenes.add(p.name)
            if (p / 'roi.txt').exists():
                roi = (p / 'roi.txt').read_text().strip()
            for f in sorted(p.iterdir()):
                if f.suffix.lower() in ('.jpg', '.jpeg'):
                    files.append((p.name, f, roi))
        elif p.suffix.lower() in ('.jpg', '.jpeg'):
            files.append(('default', p, a.roi))
            if a.flat:
                flat_scenes.add('default')
    if not files:
        sys.exit('no JPEGs found')

    shots = parse_log(a.log) if a.log else []
    begins = np.array([s['t'] for s in shots], dtype=np.int64)

    # time zone of file names: pick the whole/half-hour offset that pairs most files with a BEGIN within 2 s
    times = [(file_time(f)[0]) for _, f, _ in files]
    tz = a.tz
    if tz is None and len(begins):
        best = (-1, 0)
        for off in np.arange(-14, 14.5, 0.5):
            n = 0
            for dt in times:
                if dt is None:
                    continue
                ms = (dt - timedelta(hours=float(off))).replace(tzinfo=timezone.utc).timestamp() * 1000
                n += bool(np.min(np.abs(begins - ms)) < 3000)
            best = max(best, (n, -abs(off), off))
        tz = best[2] if best[0] > 0 else 0.0
    tz = tz or 0.0

    rows, used = [], set()
    for (scene, f, roi), dt in zip(files, times):
        _, mode = file_time(f)
        row = dict(scene=scene, file=f.name, mode=mode or '?')
        if dt is not None and len(begins):
            ms = (dt - timedelta(hours=tz)).replace(tzinfo=timezone.utc).timestamp() * 1000
            i = int(np.argmin(np.abs(begins - ms)))
            if abs(begins[i] - ms) < 3000 and i not in used:   # file time can lead BEGIN by ~2 s (HDR+e)
                used.add(i)
                row.update({k: v for k, v in shots[i].items() if k not in ('fm', 'gains')})
        roi_t = tuple(float(x) for x in roi.split(',')) if roi else None
        row.update(measure(f, roi_t))
        row['lens'] = lens_name(row.get('camera'))
        row['capture'] = 'HDR+e' if row.get('enhanced') else ('ZSL' if 'enhanced' in row else '?')
        rows.append(row)

    out = []
    w = out.append
    w(f'# Consistency measurement\n\n{len(rows)} JPEGs, {sum("t" in r for r in rows)} paired with the log '
      f'(file-name time = UTC{tz:+g} h). Reference mode: {a.ref}. Tolerances: brightness ±{TOL_EV:.2f} EV, '
      f'ET/ISO ±{TOL_EXPO:.0%}, centre/ROI colour ΔE < {TOL_DE:g}, corner cast < {TOL_CORNER:g}.\n')
    w('Brightness = log2 of mean linear luminance (whole frame; centre half in brackets). ΔEV and ΔE are against '
      'the reference mode of the same scene, lens and capture type; ΔE is the a*b* (colour) difference of the centre '
      'patch or ROI after matching brightness. Corner = worst corner colour vs centre, flat targets only. '
      'ET/ISO are the physical values of the merged frames (Bento frame listed separately). '
      '`!` marks a value outside tolerance.\n')
    groups = defaultdict(list)
    for r in rows:
        groups[(r['scene'], r['lens'], r['capture'])].append(r)
    for (scene, lens, cap), g in sorted(groups.items()):
        ref = next((r for r in g if r['mode'] == a.ref), g[0])
        w(f'\n## {scene} · {lens} · {cap}  (ref: {ref["mode"]} {ref["file"][13:22]})\n')
        w('| mode | time | ET ms | ISO | dgain | EV230 | FM | bright EV | ΔEV | p50 | clip % | shadow % | ΔE | corner | notes |')
        w('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
        for r in sorted(g, key=lambda r: (r is not ref, r['mode'], r['file'])):
            dev = r['ev_all'] - ref['ev_all']
            k = ref['patch_lin'][1] / max(r['patch_lin'][1], 1e-6)
            lr = lab(r['patch_lin'] * k)
            de = math.hypot(lr[1] - ref['lab'][1], lr[2] - ref['lab'][2])
            flat = scene in flat_scenes
            et, iso = r.get('et'), r.get('iso')
            et_bad = et and ref.get('et') and abs(et / ref['et'] - 1) > TOL_EXPO
            iso_bad = iso and ref.get('iso') and abs(iso / ref['iso'] - 1) > TOL_EXPO
            notes = []
            if r.get('bento'): notes.append('bento ' + r['bento'])
            if r.get('plan_note'): notes.append('plan:' + r['plan_note'])
            if r.get('fallback'): notes.append('HDR+e fallback:' + r['fallback'])
            if r.get('guard'): notes.append(f"guard {r['guard']} {r['guard_ms']}ms")
            if 't' not in r: notes.append('no log match')
            if r.get('awb'): notes.append(f"awb R{r['awb'][0]:.2f} B{r['awb'][1]:.2f}")
            w('| {} | {} | {}{} | {}{} | {} | {} | {} | {:.2f} ({:.2f}) | {}{:+.2f} | {:.0f} | {:.2f} | {:.1f} | {}{:.1f} | {}{:.1f} | {} |'.format(
                r['mode'], r['file'][13:19], fmt(et, '{:.1f}'), '!' if et_bad else '', fmt(iso, '{}'),
                '!' if iso_bad else '', fmt(r.get('dgain'), '{:.2f}'), fmt(r.get('ev230'), '{:+.2f}'),
                fmt(r.get('fm_ratio'), '{:.2f}'), r['ev_all'], r['ev_centre'],
                '!' if abs(dev) > TOL_EV and r is not ref else '', dev, r['p50'], r['clip'], r['shadow'],
                '!' if de > TOL_DE and r is not ref else '', de, '!' if flat and r['corner_de'] > TOL_CORNER else '',
                r['corner_de'] if flat else float('nan'), '; '.join(notes)).replace('nan', '–'))
    report = '\n'.join(out) + '\n'
    print(report)
    if a.out:
        Path(a.out).write_text(report)
    if a.csv:
        keys = ['scene', 'file', 'mode', 'lens', 'capture', 'size', 'rgb', 'camera', 'enhanced', 'plan_et', 'plan_iso',
                'plan_note', 'fallback', 'et', 'iso', 'exif_et', 'exif_iso', 'exif_ev', 'dgain', 'ev230', 'fm_ratio', 'bento',
                'guard', 'guard_ms', 'awb', 'ev_all', 'ev_centre', 'p1', 'p50', 'p99', 'clip', 'shadow', 'gw_rg',
                'gw_bg', 'lab', 'corner_de', 'corner_rgb']
        with open(a.csv, 'w', newline='') as fh:
            wr = csv.writer(fh); wr.writerow(keys)
            for r in rows:
                wr.writerow([(' '.join(f'{x:.2f}' for x in r[k]) if k == 'lab' else r.get(k, '')) for k in keys])


if __name__ == '__main__':
    main()
