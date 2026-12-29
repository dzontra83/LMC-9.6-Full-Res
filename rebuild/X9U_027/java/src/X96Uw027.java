import android.hardware.camera2.CaptureResult;
import android.hardware.camera2.params.RggbChannelVector;
import android.os.SystemClock;
import java.util.Locale;
import java.util.Map;
import mod.Fix.Pref;
import mod.lens.LensValue;
import mod.update_data;

/**
 * X9U_027, OPPO Find X9 Ultra: in the dark a photo of the ultrawide gets the white balance of 1x.
 * The camera measures the light for every lens by itself. By day the ultrawide gets the same red and blue as 1x (red x 0.99 and 1.01, blue x 1.04 and 1.05), at night 7 to 10 % less red (four photos of three
 * nights): the night sky came out dark blue instead of the violet grey of 1x. What the two lenses really need was measured on places that are in both photos: ultrawide = 1x times 1.03 for red and blue at night
 * (red 1.02 to 1.06, blue 1.02 to 1.04), by day red 0.98, blue 1.03. So it is one light, and 1x measures it better.
 * So: the values of 1x are noted while its viewfinder runs (seen). A photo of the ultrawide within 3 minutes gets them (once that viewfinder has run for a second), if it is dark both times and the camera's own values are not further away than 18 % (else it is
 * other light); under 3 % nothing is changed. Without such a value of 1x, only where it is very dark and the light looks as in those nights: red x 1.12, the middle of what the four photos needed.
 * JWB and the colour matrix stay as they are. Only the photo: the viewfinder's colours are made by the camera. Off: x9u_uwsky027_off.txt
 */
public final class X96Uw027 {
    private X96Uw027() {}

    private static final String OFF = "x9u_uwsky027_off.txt";
    private static final long AGE = 180000, DARK = 1500000000L, NIGHT = 30000000000L;           // ms / viewfinder ns x ISO: over the first no daylight (as in X96Dark483, X96Tap500), over the second a night outside
    private static final double SAME = 1.03, FAR = Math.log(1.18), NEAR = Math.log(1.03), ALONE = 1.12;
    private static final long GAP = 2500, SETTLE = 1000;    // ms: a longer break is a new viewfinder / not noted that long
    private static volatile long last, start;
    private static volatile double[] one;                   // 1x: red, blue (green 1), light, when. The activity is made anew for another lens, the process stays

    /** acquire.apply("ISO", data of a viewfinder frame) */
    public static void seen(pro p) {
        try {
            if (p == null || !"3".equals(X96Phone.lens(p.b()))) return;
            long now = SystemClock.elapsedRealtime(); if (now - last > GAP || now < last) start = now; last = now;
            if (now - start < SETTLE || !plain(p)) return;                                      // the camera still looks for its white balance in the first second (what it says about that itself is not known)
            double[] g = gains(p); if (g != null) one = new double[] {g[0], g[1], acquire.vt468(), now};
        } catch (Throwable t) { one = null; }
    }

    /** X96Wb487.k: GCam makes the white balance of a photo from this frame. null: the camera's own */
    static X96Wb487 pick(pro p) {
        if (p == null || !"4".equals(X96Phone.lens(p.b())) || acquire.flag154(OFF) || update_data.sAwbGains != 0 || Pref.MenuValue(LensValue.SetLensKeyValue("pref_gcam_awb_key")) != 0 || !plain(p)) return null;
        double[] g = gains(p), o = one; long light = acquire.vt468(); if (g == null || light <= DARK) return null;
        double r, b; String how; long age = o == null ? -1 : SystemClock.elapsedRealtime() - (long) o[3];
        if (o != null && age >= 0 && age <= AGE && o[2] > DARK && near(o[0] * SAME / g[0], o[1] * SAME / g[1])) {
            r = o[0] * SAME / g[0]; b = o[1] * SAME / g[1]; how = "as 1x " + age / 1000 + " s ago";
            if (Math.abs(Math.log(r)) < NEAR && Math.abs(Math.log(b)) < NEAR) { say(g, "the same as 1x already"); return null; }
        } else {
            if (light < NIGHT || g[0] < 1.95 || g[0] > 2.2 || g[1] < 1.7 || g[1] > 1.95) { say(g, "the camera's own (" + (o == null ? "1x not seen" : "1x " + age / 1000 + " s ago, other light or too old") + ")"); return null; }
            r = ALONE; b = 1; how = "night, 1x not seen in this light";
        }
        RggbChannelVector v = (RggbChannelVector) p.a(CaptureResult.COLOR_CORRECTION_GAINS);
        say(g, String.format(Locale.US, "red x %.3f, blue x %.3f, %s (off: %s)", r, b, how, OFF));
        return new X96Wb487(p, new RggbChannelVector((float) (v.getRed() * r), v.getGreenEven(), v.getGreenOdd(), (float) (v.getBlue() * b)));
    }

    private static void say(double[] g, String s) { acquire.lg(String.format(Locale.US, "X9U_027 ultrawide: camera red %.3f blue %.3f: ", g[0], g[1]) + s); }
    private static boolean near(double r, double b) { double x = Math.log(r), y = Math.log(b); return Math.abs(x) <= FAR && Math.abs(y) <= FAR && Math.abs(x - y) <= FAR; }

    /** one camera, white balance automatic and not locked (as in X96Wb487.pick) */
    private static boolean plain(pro p) {
        Map several = p.i(); if (several != null && !several.isEmpty()) return false;
        Object m = p.a(CaptureResult.CONTROL_AWB_MODE); return (m == null || (Integer) m == 1) && !Boolean.TRUE.equals(p.a(CaptureResult.CONTROL_AWB_LOCK)) && p.a(CaptureResult.COLOR_CORRECTION_TRANSFORM) != null;
    }

    private static double[] gains(pro p) {
        RggbChannelVector g = (RggbChannelVector) p.a(CaptureResult.COLOR_CORRECTION_GAINS); if (g == null) return null; double n = (g.getGreenEven() + g.getGreenOdd()) / 2;
        return g.getRed() > 0 && g.getBlue() > 0 && g.getGreenEven() > 0 && g.getGreenOdd() > 0 ? new double[] {g.getRed() / n, g.getBlue() / n} : null;
    }
}
