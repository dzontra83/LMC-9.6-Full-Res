import android.hardware.camera2.CaptureResult;
import android.hardware.camera2.params.RggbChannelVector;
import android.os.SystemClock;
import java.util.Locale;

/**
 * X96_505: which kind of place is this, outdoors by day or a room / lamps / night? Told by two things the viewfinder's data hold: how much light there is and what colour it has.
 * Checked on 146 photos of 23 to 28 Dec, looked at one by one where it is close: outside by day the camera takes red / blue = 1.26 to 1.66 (sun behind branches, afternoon: 1.16 to 1.45), under lamps 0.47 to 0.84; all daylight
 * photos outside have less than 1.12e9 ns x ISO (as the 35 mm would see it), rooms with lamps more than 1.7e9. In between is neither.
 *
 * Outdoors X96Dark483 may take darker frames for a burnt sky (the sun behind branches), by another rule than for lamps. Everywhere else everything stays as it was.
 * Off: x96_sky505_off.txt
 *
 * X96_515: how far away the picture is in focus, for outdoors at dusk (far, X96Corner502). The colour alone does not do: a sunset is as warm as a room by day.
 */
public final class X96Sky505 {
    private X96Sky505() {}

    static final String OFF = "x96_sky505_off.txt";
    private static final double BRIGHT = 1.2e9, DAYLIGHT = .95; private static final long FRESH = 3000;
    private static volatile double[] colour;            // red / blue of the viewfinder's white balance, when (ms)
    private static volatile double[] focus;             // where the lens was last in focus (dioptres, 1 / m), when, which lens

    /** acquire.apply("ISO", data of a viewfinder frame), about five times a second */
    public static void seen(pro p) {
        try {
            if (p == null) return; Object m = p.a(CaptureResult.CONTROL_AWB_MODE); RggbChannelVector g = (RggbChannelVector) p.a(CaptureResult.COLOR_CORRECTION_GAINS);
            colour = g == null || m != null && (Integer) m != 1 || !(g.getRed() > 0 && g.getBlue() > 0) ? null : new double[] {g.getRed() / g.getBlue(), SystemClock.elapsedRealtime()};
        } catch (Throwable t) { colour = null; }
        try {
            Object d = p == null ? null : p.a(CaptureResult.LENS_FOCUS_DISTANCE), a = p == null ? null : p.a(CaptureResult.CONTROL_AF_STATE), c = System.getProperties().get("X96CAM");         // 2 and 4: in focus, by itself or locked. While it searches or found nothing the last one counts
            if (d instanceof Float && a instanceof Integer && ((Integer) a == 2 || (Integer) a == 4) && c instanceof String && ((String) c).length() == 1 && (Float) d >= 0) focus = new double[] {(Float) d, SystemClock.elapsedRealtime(), Integer.parseInt((String) c)};
        } catch (Throwable t) { focus = null; }
    }

    /** the lens lets in so much less light than the 35 mm (f/1.85; f/2.0, 2.67), as in X96Corner502 */
    private static double lens() { Object c = System.getProperties().get("X96CAM"); return "3".equals(c) ? 1 : "4".equals(c) ? 1.6 : "5".equals(c) || "9".equals(c) ? 2.4 : 0; }

    /** outdoors by day. light: ns x ISO of the viewfinder, 0: not known */
    static boolean outside(long light) {
        double[] c = colour; double k = lens(), age = c == null ? -1 : SystemClock.elapsedRealtime() - c[1];
        return light > 0 && k > 0 && age >= 0 && age <= FRESH && light <= BRIGHT * k && c[0] >= DAYLIGHT;
    }

    /** red / blue of the viewfinder's white balance, 0: not known (X96Fine507 asks) */
    static double ratio() { double[] c = colour; return c == null ? 0 : c[0]; }
    /** the same, 0 also when it is older than 3 s (X96Corner502 asks) */
    static double fresh() { double[] c = colour; double age = c == null ? -1 : SystemClock.elapsedRealtime() - c[1]; return age >= 0 && age <= FRESH ? c[0] : 0; }

    /** dioptres (1 / m) at which this lens was in focus within the last 5 s; -1: not known */
    static double focus(String lens) { double[] f = focus; double age = f == null || lens.isEmpty() || f[2] != Integer.parseInt(lens) ? -1 : SystemClock.elapsedRealtime() - f[1]; return age >= 0 && age <= 5000 ? f[0] : -1; }

    /** as far as the light has the colour of daylight: 0 lamps, 1 daylight */
    static double daylight(double red, double blue) { return Math.max(0, Math.min(1, (red / blue - .85) / .25)); }

    /** for the log */
    static String tell(long light) { double[] c = colour; double k = lens(); return String.format(Locale.US, "%.2e ns x ISO, red / blue %.2f", k > 0 ? light / k : light, c == null ? 0 : c[0]); }
}
