import com.google.googlex.gcam.AeShotParams;
import com.google.googlex.gcam.GcamModuleJNI;
import com.google.googlex.gcam.ShotParams;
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
 */
public final class X96Corner502 {
    private X96Corner502() {}
    static final String OFF = "x96_corner502_off.txt", PLAIN = "x96_shade503_off.txt";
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

    /** acquire.apply(AeShotParams, EV slider): GCam plans the exposure */
    static void plan(Object o) {
        try {
            if (!(o instanceof AeShotParams) || !acquire.on() || acquire.flag154(PLAIN)) return; String c = lens(); Map m = System.getProperties(); if (c.isEmpty() || m.get("X96MANUALNS") != null) return;
            float v = bright(c, acquire.vt468()); if (v <= 0) return;
            AeShotParams a = (AeShotParams) o; GcamModuleJNI.AeShotParams_general_brightness_preference_set(a.a + 8, a, v);
            acquire.lg(String.format(Locale.US, "X96_503 daylight: shadows and middle tones planned %.1f of 255 brighter (off: %s)", v, PLAIN));
        } catch (Throwable x) { acquire.lg("X96_502 brightness as before: " + x); }
    }
    /** l: ns x ISO of the viewfinder, 0: not known. The lenses let in different amounts of light (f/1.85, 2.0, 2.67) */
    static float bright(String lens, long l) { float k = "3".equals(lens) ? 1 : "4".equals(lens) ? 1.6f : 2.4f; return l <= 0 ? 0 : 20 * Math.max(0, Math.min(1, 2 - (float) (l / (4e8 * k)))); }
}
