import android.os.SystemClock;
import java.util.Map;

/**
 * X96_497: warm lamp light keeps its tone on the way to white. Near white red is at the top first, green goes on rising: gold turned lemon yellow round lamps and in the middle of a lit wall. Now green goes back to
 * where it stands between blue and red right beside such a place (native/glow497.h). The finished picture, after the noise reduction, all lenses, 50 MP and 12 MP.
 * Only when the viewfinder was not in daylight when the shutter was pressed: daylight photos stay as they are, to the last digit. Off: x96_glow497_off.txt
 */
public final class X96Glow497 {
    private X96Glow497() {}

    static final long LAMPS = 800000000L;       // viewfinder ns x ISO: over it lamps close up and lit rooms (his wall lamp 2.8e9), under it daylight (his photos: 0.5e9 at most)
    private static volatile long light, when;           // at the last press

    /** p: first pixel; steps to the next pixel, row and colour. -> pixels changed; -1: this kind of picture is not known */
    private static native int warm(long p, int w, int h, int xs, int ys, int cs);

    /** the driver reports the ISO of DCG eight times too high, not on the 200 mm */
    private static long look() {
        long v = acquire.vt468(); Map m = System.getProperties(); Object i = m.get("X96ID"); if (acquire.on() || i == null || !i.equals(m.get("X96DCG339"))) return v;
        return "9".equals(i) || "9".equals(m.get("X96CAM")) ? v : v / 8;
    }

    /** acquire.apply("acquire"): the shutter was pressed */
    public static void press() { try { light = look(); when = SystemClock.elapsedRealtime(); } catch (Throwable t) { when = 0; } }

    /** the light for the photo that is finished now, ns x ISO (X96Sky501 asks too) */
    static long lit() { long a = SystemClock.elapsedRealtime(); return when != 0 && a - when < 120000 ? light : look(); }

    /** acquire.rg */
    public static synchronized void go(long p, int w, int h, int xs, int ys, int cs, int colours) {
        try {
            if (colours != 3 || acquire.flag154("x96_glow497_off.txt")) return;
            long a = SystemClock.elapsedRealtime(), l = lit(); if (l <= LAMPS) { acquire.lg("X96_497 warm light: daylight, nothing changed (" + l + " ns x ISO)"); return; }
            if (!X96Uw497.lib()) return; int n = warm(p, w, h, xs, ys, cs);
            acquire.lg(n < 0 ? "X96_497 warm light as in 496, this kind of picture is not known: " + w + "x" + h + " steps " + xs + " " + ys + " " + cs : "X96_497 warm light keeps its tone: " + n + " pixels, " + (SystemClock.elapsedRealtime() - a) + " ms (" + l + " ns x ISO)");
        } catch (Throwable t) { acquire.lg("X96_497 warm light: " + t); }
    }
}
