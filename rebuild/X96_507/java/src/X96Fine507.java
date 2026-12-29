import android.os.SystemClock;
import java.nio.ByteBuffer;
import java.util.Map;
import mod.Fix.Pref;

/**
 * X96_507: two last steps on GCam's finished picture ("extraordinary details with this gcam with great highlights handling", 28 Dec). In native/fin507.c, in place, two halves at the same time.
 *  1. Detail, 50 MP photos of the 85 and the 14 mm: their edges take 3 to 4 pixels, those of the 35 mm less than 2. The detail is there, but washed out by the lens. How much, was measured for each lens and place in the
 *     picture, and is taken back out. Every photo is looked at first: what is no more than its own grain stays, a photo that is sharp already gets less. Which lens it was, the size of the picture tells: 8192 x 6144
 *     the 14 mm, 8160 x 6144 the 85 mm (8160 x 6128 the 35 mm), also when the lens has been changed since the press. Not in SR, that one is liked soft. Off: x96_detail507_off.txt
 *  2. Bright clouds, outdoors by day (X96Sky505, at the press), all lenses, 50 and 12 MP: the brighter they were, the yellower they came out. Now they keep the colour of the light and fade to white.
 *     Less of it the more golden the light itself is. Off: x96_cloud507_off.txt
 */
public final class X96Fine507 implements Runnable {
    static final String DETAIL = "x96_detail507_off.txt", CLOUDS = "x96_cloud507_off.txt";
    private static int there;                           // libx96fin507.so: 0 not asked yet, 1 there, -1 not
    private static volatile int day; private static volatile long when;       // at the last press: how much of the cloud step, 0 to 100; time
    private final int k; private int n;
    private X96Fine507(int k) { this.k = k; }

    /** p: first pixel; steps to the next pixel, row and colour; lens: 0 the 14, 1 the 85 mm, -1 no detail step; sky: 0 to 100. -> 0: known */
    private static native int start(long p, int w, int h, int xs, int ys, int cs, int lens, int sky, ByteBuffer room);
    private static native int step(int k, int half);
    private static native int said(int i);
    public void run() { n = step(k, 1); }

    /** the library, X96Map507 is in it too */
    static synchronized boolean lib() {
        if (there == 0) try { there = -1; System.loadLibrary("x96fin507"); there = 1; } catch (Throwable t) { acquire.lg("X96_507 finished picture as in 506: " + t); }
        return there > 0;
    }

    /** half 1 in a second thread, half 0 here; comes back when both are through, whatever happens */
    private static int both(int k) {
        X96Fine507 o = new X96Fine507(k); Thread t = null; try { Thread x = new Thread(o, "x96fine507"); x.start(); t = x; } catch (Throwable e) { /* no thread to be had */ }
        if (t == null) o.run(); int n = step(k, 0); boolean cut = false;
        while (t != null) try { t.join(); t = null; } catch (InterruptedException e) { cut = true; }
        if (cut) Thread.currentThread().interrupt(); return n + o.n;
    }

    /** acquire.apply("acquire"), right after X96Glow497.press(): the shutter was pressed */
    public static void press() {
        try { day = X96Sky505.outside(X96Glow497.lit()) ? (int) Math.round(100 * Math.max(0, Math.min(1, (X96Sky505.ratio() - .95) / .2))) : 0; when = SystemClock.elapsedRealtime(); } catch (Throwable t) { day = 0; }
    }

    /** acquire.rg, before X96Sky501 */
    public static synchronized void go(long p, int w, int h, int xs, int ys, int cs, int colours) {
        try {
            if (colours != 3) return; long a = SystemClock.elapsedRealtime(); Map m = System.getProperties();
            int lens = h != 6144 ? -1 : w == 8192 ? 0 : w == 8160 && !"9".equals(m.get("X96ID")) && !"9".equals(m.get("X96CAM")) ? 1 : -1; if (lens >= 0 && (acquire.flag154(DETAIL) || Pref.MenuValue("quick_save") == 1)) lens = -1;
            int sky = a - when < 120000 && day > 0 && !acquire.flag154(CLOUDS) ? day : 0; if (lens < 0 && sky == 0 || !lib()) return;
            ByteBuffer room = lens < 0 ? null : ByteBuffer.allocateDirect(said(3)); int r = start(p, w, h, xs, ys, cs, lens, sky, room);
            if (r != 0) { acquire.lg("X96_507 finished picture as in 506, this kind is not known (" + r + "): " + w + "x" + h + " steps " + xs + " " + ys + " " + cs); return; }
            int t = 0, n = 0; if (lens >= 0) { both(0); t = step(1, 0); if (t > 0) n = both(2); } if (sky > 0 && t <= 0) both(3);
            acquire.lg("X96_507 " + (lens < 0 ? "" : (lens == 0 ? "14" : "85") + " mm detail: strength " + t / 10 + " %, edges " + said(1) + ", grain " + said(0) + ", " + 100L * n / ((long) w * h) + " % of the picture; ")
                + (sky > 0 ? "clouds: " + said(2) + " pixels (" + sky + " %); " : "") + (SystemClock.elapsedRealtime() - a) + " ms");
            step(9, 0); if (room != null && room.capacity() == 0) return;                    // the room is there until here
        } catch (Throwable t) { acquire.lg("X96_507 finished picture: " + t); }
    }
}
