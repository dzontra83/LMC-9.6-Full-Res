"""The phone model of X96_471 (../X96_471/cam471.py) plus what GCam's HDR+ library asks of the frames it gets. 471 went wrong exactly there and the model did not know it.
Read in the library itself (libgcastartup.so of LMC 9.6, not in this repo); addresses of the checks:
  a still is known by CONTROL_MODE = auto and CONTROL_AE_MODE = off                                                             FrameIsPsl 0x330db28
  normal mode: a frame that comes after the ring buffer's and is no still ends the photo                                         Shot::AddPayloadFrame 0x32d3f10
  HDR+ Enhanced: only a still can be the base frame; without one the photo is given up after the last frame                      ChooseBaseFrameNonZsl 0x3307770, 0x32d7fdc
  HDR+ Enhanced: more light (time x gain) than asked for, 2 % and up: the frame is dropped                                       CheckRequestConsistency 0x32d5774
The last rule is only judged where our burst follows GCam's plan (the random plans here often do not fit the viewfinder; in his logs all 14 photos followed it) and with the first frame there
(when that one gets lost a brighter one stands in its place, in 470 as well). GCam's conversion (tbt.w) needs the 3A values of NEEDED, a missing one is an exception there."""
import sys
from pathlib import Path
P471 = Path(__file__).resolve().parent.parent / 'X96_471'; sys.path.insert(0, str(P471)); sys.dont_write_bytecode = True
_s = (P471 / 'cam471.py').read_text().replace("Path(__file__)", "Path(%r)" % str(P471 / 'cam471.py'))
for a, b in (("got, late, none = [], 0, 0\n", "got, late, none = [], 0, 0; still = []; s.refusal = []\n"),
             ("got.append((p2, x.f['g'].f['ts'], prw, smalivm.b2f(g.a[0]) / 8))", "got.append((p2, x.f['g'].f['ts'], prw, smalivm.b2f(g.a[0]) / 8)); still.append(i)"),
             ("end = s.t - t0; s.advance(quiet)", "end = s.t - t0; s.library(he, plan, got, still, nl); s.advance(quiet)"),
             ("if k.startswith('LX96Hold') and '<clinit>' in k", "if k.startswith(('LX96Hold', 'LX96Pro471')) and '<clinit>' in k")):
    assert _s.count(a) == 1, a; _s = _s.replace(a, b)
exec(compile(_s, 'cam471.py', 'exec'), globals())
_phone = phone
ASKED = dict(CONTROL_MODE=('Integer', 1), CONTROL_AE_MODE=('Integer', 0), CONTROL_AE_LOCK=('Boolean', 0), CONTROL_AE_EXPOSURE_COMPENSATION=('Integer', -2), CONTROL_AE_PRECAPTURE_TRIGGER=('Integer', 0),
             CONTROL_AWB_MODE=('Integer', 0), CONTROL_AWB_LOCK=('Boolean', 0), CONTROL_AF_MODE=('Integer', 4), CONTROL_AF_TRIGGER=('Integer', 0))          # GCam's stills: ldp.d and the platform's template
VIEW = dict(ASKED, CONTROL_AE_MODE=('Integer', 1), CONTROL_AWB_MODE=('Integer', 1), CONTROL_AE_EXPOSURE_COMPENSATION=('Integer', 0), CONTROL_AE_STATE=('Integer', 2), CONTROL_AWB_STATE=('Integer', 2))
NEEDED = ('CONTROL_MODE', 'CONTROL_AE_MODE', 'CONTROL_AE_LOCK', 'CONTROL_AE_EXPOSURE_COMPENSATION', 'CONTROL_AWB_MODE', 'CONTROL_AWB_LOCK', 'CONTROL_AF_MODE', 'CONTROL_AF_STATE', 'CONTROL_AF_TRIGGER')


def phone(d, gcam):
    P = _phone(d, gcam)

    class L(P):
        deaf = False                                       # True: a library that never takes a 50 MP frame as a still (for the safety net)
        def request(s, kind, frames, /, **k):
            return super().request(kind, frames, **(dict({a: Box(*b) for a, b in ASKED.items()}, **k) if kind == 'G' else k))
        def kind(s, q): s.q_ = q; return super().kind(q)
        def tcr(s, *a): o = super().tcr(*a); o.f['q'] = s.q_; return o
        def android(s, c, name, params, ret, v, sig):
            if c in ('android/hardware/camera2/CaptureResult', 'android/hardware/camera2/TotalCaptureResult') and name == 'get':
                k, o = v[1].f['msg'], v[0].f
                if k in VIEW:                              # the camera repeats the request; the viewfinder runs with "exposure on"
                    x = o['q'].f['keys'].get(k) if o.get('q') and o['kind'] in 'GS' else None
                    return x if x is not None else Box(*(VIEW if o['kind'] == 'P' else ASKED)[k]) if k in ASKED or o['kind'] == 'P' else None
            return super().android(c, name, params, ret, v, sig)
        def library(s, he, plan, got, still, nl):
            """what the library says to the frames of this photo; frames it does not take come back at once"""
            f = []; X = lambda m, k: getattr(s.rd(m, k), 'v', None); own = [x for x in s.lines[nl:] if 'wait for 50 MP frames' in x]
            for i, (m, ts, prw, g) in enumerate(got):
                none = [k for k in NEEDED if s.rd(m, k) is None]
                if none: f.append('frame %d has no %s' % (i, ' ' + ' '.join(none)))
                psl = (X(m, 'CONTROL_MODE'), X(m, 'CONTROL_AE_MODE')) == (1, 0); k = still[i]
                if k < 0 and psl: f.append('frame %d of the ring buffer looks like a still' % i)
                if k >= 0 and not psl: f.append('frame %d is no still for GCam (exposure mode %s): photo thrown away' % (i, X(m, 'CONTROL_AE_MODE')))
                if he and k >= 0 and 1 not in s.dropS and [x for x in s.lines[nl:] if 'X96_149 BRACKET' in x or 'X96_151 SINGLE_GROUP' in x] and X(m, 'SENSOR_EXPOSURE_TIME') * X(m, 'SENSOR_SENSITIVITY') * g > plan[k][0] * plan[k][1] * 1.02: f.append('frame %d has more light than GCam asked for' % i)
            if s.deaf and own: f.append('photo thrown away')
            s.refusal = f
            if [x for x in f if 'thrown away' in x] and 'LX96Hold;->gone(J)V' in s.m:
                s.advance(60)
                for m, ts, prw, g in got: s.call('LX96Hold;->gone(J)V', ts)
    return L
