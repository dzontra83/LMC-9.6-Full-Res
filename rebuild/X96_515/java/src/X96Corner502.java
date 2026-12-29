import com.google.googlex.gcam.AeShotParams;
import com.google.googlex.gcam.GcamModuleJNI;
import com.google.googlex.gcam.ShotParams;
import android.os.SystemClock;
import java.util.Locale;
import java.util.Map;

/**
 * X96_502 and 503, two things GCam decides for the look of a photo.
 *
 * shot(): GCam's own vignette off. In little light it takes a part of the lens correction back, to hide the noise of the corners: brightness x 1 - (1 - s) * r^2.9, r = 0 in the middle, 1 in the corner, s = 1 at log scene
 * brightness 0 (about 170 lux) and over it, 0.66 at -4, 0.4 to 0.7 at -7 (run in GCam's own code: 0x54b483c, 0x5e4bf4c). His 35 mm photo of 24 Dec, 19:50 (-3.9) against RawR's: 0.10 / 0.17 / 0.28 / 0.36 / 0.65 stops
 * darker at r = .55 .65 .75 .85 .95 with our tone curve taken out; this formula says 0.09 / 0.15 / 0.23 / 0.34 / 0.49. In daylight it does nothing, so nothing changes there. All rear lenses, 50 MP and DCG.
 * With it again: x96_corner502_off.txt
 *
 * plan(): in daylight GCam plans shadows and middle tones 20 of 255 brighter, by its own long_ae_brightness_bias (at 0x5c of AeShotParams, no setter of its own: the one of
 * general_brightness_preference, 0x54, eight bytes on). The highlights keep their plan. In 11 of his 19 daylight photos both plans were the same (HDR ratio 1.0); under 1.2 GCam leaves its local tone mapping out, over 1.5 it is
 * there in full. As X9U_019. In 502 only with a file, on by default since 503 (he asked for it on 28 Dec). 50 MP; full in daylight, nothing from about 500 to 800 lux down. As before: x96_shade503_off.txt
 *
 * X96_514 and 515: outdoors at dusk, on the 35, 85 and 200 mm. His photos of 29 Dec, 15:57 to 16:28: trees and houses black under an evening sky. Three things made them dark: 503 gave nothing there; GCam's own target for the
 * ground is 93 to 105 of 255 (128 to 159 in his daylight photos); our EV offsets for rooms (-0.3, on the 85 mm up to -0.7) went by the light alone. 514 told dusk from a room by day by the colour of the light: right for three photos,
 * wrong for two sunsets (camera red / blue 1.19 and 1.21, rooms by day 1.05 to 1.30). 515 asks how far away the picture is in focus. In 127 photos and today's 17: rooms with daylight 0.22 dioptres and more (4.5 m and nearer), outside
 * 0.107 and less. Lamps in big rooms and streets at night are as far, their colour is 0.47 to 0.64 there.
 * Then: 30 instead of 20 (dusk is planned as bright as his daylight photos), the EV offset as by day (none; the 35 mm keeps its -0.3 in HDR+ Enhanced, which holds the colours of the sky: 35 there), and the ground keeps the brightness GCam
 * planned on the viewfinder (X96Tap500.frames): on the 85 mm sunset it had planned 2826 ms and took
 * 918 after a look at the photo's own frames, in which the sky was burnt.
 * Not on the 14 mm: its focus is far in rooms too. As before: x96_dusk514_off.txt
 */
public final class X96Corner502 {
    private X96Corner502() {}
    static final String OFF = "x96_corner502_off.txt", PLAIN = "x96_shade503_off.txt", DUSK = "x96_dusk514_off.txt";
    private static boolean told;

    private static String lens() { Object c = System.getProperties().get("X96CAM"); return c instanceof String && ((String) c).length() == 1 && "3459".contains((String) c) ? (String) c : ""; }

    /** acquire.apply(ShotParams): GCam prepares a photo */
    static void shot(Object o) {
        try {
            if (!(o instanceof ShotParams) || lens().isEmpty()) return; boolean keep = acquire.flag154(OFF);
            if (!keep) { ShotParams p = (ShotParams) o; GcamModuleJNI.ShotParams_extra_finish_vignetting_enabled_set(p.a, p, false); }
            if (!told || keep) { told = !keep; acquire.lg(keep ? "X96_502 GCam darkens the corners in little light, as before" : "X96_502 GCam's own vignette is off (off: " + OFF + ")"); }
        } catch (Throwable x) { acquire.lg("X96_502 corners as before: " + x); }
    }

    /** outdoors at dusk, 0 to 1, as of GCam's newest plan: so far our EV offsets are left out and its plan for the ground holds */
    static volatile float late;
    private static float said = -1; private static long when;

    /** acquire.apply(AeShotParams, EV slider): GCam plans the exposure */
    static void plan(Object o) {
        late = 0;
        try {
            if (!(o instanceof AeShotParams) || !acquire.on() || acquire.flag154(PLAIN)) return; String c = lens(); Map m = System.getProperties(); if (c.isEmpty() || m.get("X96MANUALNS") != null) return;
            long l = acquire.vt468(); double k = X96Sky505.fresh(), f = X96Sky505.focus(c); float day = bright(c, l), sure = acquire.flag154(DUSK) ? 0 : dusk(c, l, k, f), r = deep(c, l), v = Math.max(day, sure * (20 + (byDay(c) < 0 ? 15 : 10) * r)); late = sure * r;
            if (v > 0) { AeShotParams a = (AeShotParams) o; GcamModuleJNI.AeShotParams_general_brightness_preference_set(a.a + 8, a, v); }
            float t = late > 0 ? 100 + v : v; long now = SystemClock.elapsedRealtime(); if (Math.abs(t - said) < 2 && now - when < 2000 && now >= when) return; if (v == 0 && r == 0) return; said = t; when = now;
            acquire.lg(late > 0 || v > day ? String.format(Locale.US, "X96_515 outdoors at dusk (%.2e ns x ISO, red / blue %.2f, focus %s): ground planned %.1f of 255 brighter, EV offset as by day to %.0f %% (off: %s)", (double) l, k, far(f), v, late * 100, DUSK)
                : v > 0 ? String.format(Locale.US, "X96_503 daylight: shadows and middle tones planned %.1f of 255 brighter (off: %s)", v, PLAIN) : String.format(Locale.US, "X96_515 a room, lamps or night (%.2e ns x ISO, red / blue %.2f, focus %s): as before", (double) l, k, far(f)));
        } catch (Throwable x) { acquire.lg("X96_502 brightness as before: " + x); }
    }
    private static String far(double f) { return f < 0 ? "not known" : f < .02 ? "over 50 m" : String.format(Locale.US, "%.1f m", 1 / f); }

    /** acquire.apply(AeShotParams, EV slider), a little later: v is our EV offset, darker in rooms and under lamps. Outdoors at dusk as by day */
    static float ev(float v) { float q = late, d = q > 0 ? byDay(lens()) : 0; return q > 0 && v < d ? v + (d - v) * q : v; }
    /** our EV offset in daylight (X96_381: the 35 mm in HDR+ Enhanced) */
    private static float byDay(String lens) { return "3".equals(lens) && acquire.he() && !acquire.flag154("x96_mainev381_off.txt") ? -.3f : 0; }

    private static double seen(String lens, long l) { return l / ("3".equals(lens) ? 1 : "4".equals(lens) ? 1.6 : 2.4); }       // as the 35 mm sees it
    private static double part(double x) { return Math.max(0, Math.min(1, x)); }
    /** from the end of daylight (8e8) to dusk (1.5e9 ns x ISO), 0 to 1 */
    static float deep(String lens, long l) { return (float) part((seen(lens, l) - 8e8) / 7e8); }
    /**
     * how sure it is that this is outside, 0 to 1; without a look at how dark it is, in full up to 1e11, nothing from 4e11 on (the viewfinder ends at about 3e11). c: red / blue of the viewfinder's white balance, 0: not known; f: dioptres in focus, below 0: not known.
     * In focus at 8 m and more (nothing at 5.5 m) in a light that is no lamp's (0.90 and more, nothing at 0.75). Or, for something near outside, a light as cool as no room had: under 3e9 1.36 (nothing at 1.30), from 6e9 on 1.31 (1.25)
     */
    static float dusk(String lens, long l, double c, double f) {
        if (l <= 0 || c <= 0 || "4".equals(lens)) return 0; double x = seen(lens, l), low = 1.3 - .05 * part(x / 3e9 - 1);
        return (float) (part((4e11 - x) / 3e11) * Math.max(part((c - low) / .06), f < 0 ? 0 : part((.18 - f) / .055) * part((c - .75) / .15)));
    }
    /** l: ns x ISO of the viewfinder, 0: not known. The lenses let in different amounts of light (f/1.85, 2.0, 2.67) */
    static float bright(String lens, long l) { float k = "3".equals(lens) ? 1 : "4".equals(lens) ? 1.6f : 2.4f; return l <= 0 ? 0 : 20 * Math.max(0, Math.min(1, 2 - (float) (l / (4e8 * k)))); }
}
