import android.os.SystemClock;

/**
 * X96_501: even colour in dark skies and walls. A night sky has three or four whole steps of colour from one end to the other; soft clouds of colour noise and the rounding of both JPEGs (GCam's, then the LUT's)
 * made patches of it, brown, grey, violet, green, each with an edge. Now the colour of dark calm places is taken together with what is round them, and a noise of one step keeps the parts of a step alive in the JPEGs.
 * Brightness and detail stay. The last step on GCam's finished picture, all lenses, 50 MP and 12 MP, native/sky501.c, two halves at the same time.
 * Not in daylight (the rule of X96Glow497): those photos stay as they are, to the last digit. Off: x96_sky501_off.txt
 */
public final class X96Sky501 implements Runnable {
    private static int there;                           // libx96sky501.so: 0 not asked yet, 1 there, -1 not
    private final int k; private int n;
    private X96Sky501(int k) { this.k = k; }

    /** p: first pixel; steps to the next pixel, row and colour. -> 0: known */
    private static native int start(long p, int w, int h, int xs, int ys, int cs);
    private static native int step(int k, int half);

    public void run() { n = step(k, 1); }

    /** half 1 in a second thread, half 0 here; comes back when both are through, whatever happens */
    private static int both(int k) {
        X96Sky501 o = new X96Sky501(k); Thread t = null; try { Thread x = new Thread(o, "x96sky501"); x.start(); t = x; } catch (Throwable e) { /* no thread to be had */ }
        if (t == null) o.run(); int n = step(k, 0); boolean cut = false;
        while (t != null) try { t.join(); t = null; } catch (InterruptedException e) { cut = true; }
        if (cut) Thread.currentThread().interrupt(); return n + o.n;
    }

    /** acquire.rg, the last step */
    public static synchronized void go(long p, int w, int h, int xs, int ys, int cs, int colours) {
        try {
            if (colours != 3 || acquire.flag154("x96_sky501_off.txt")) return;
            long l = X96Glow497.lit(); if (l <= X96Glow497.LAMPS) { acquire.lg("X96_501 even colour in the dark: daylight, nothing changed"); return; }
            if (there == 0) { there = -1; System.loadLibrary("x96sky501"); there = 1; } if (there < 0) return;
            long a = SystemClock.elapsedRealtime(); int r = start(p, w, h, xs, ys, cs);
            if (r != 0) { acquire.lg("X96_501 colours as in 500, this kind of picture is not known: " + w + "x" + h + " steps " + xs + " " + ys + " " + cs); return; }
            both(0); long b = SystemClock.elapsedRealtime(); int n = step(1, 0); long c = SystemClock.elapsedRealtime(); int m = n > 0 ? both(2) : 0; long d = SystemClock.elapsedRealtime();
            acquire.lg("X96_501 even colour in the dark: " + n + " places, " + m + " pixels, " + (d - a) + " ms (reading " + (b - a) + ", evening " + (c - b) + ", writing " + (d - c) + ")");
        } catch (Throwable t) { acquire.lg("X96_501 even colour in the dark: " + t); }
    }
}
