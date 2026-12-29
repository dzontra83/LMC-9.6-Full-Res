import android.os.SystemClock;

/**
 * X9U_019: fine lines out of the 50 MP pictures. Under one micro lens sit four pixels; towards the edges of the picture they do not get the same light, so every second row and column is up to 1.5 % brighter (14 mm:
 * rows at the top and bottom, columns left and right; 230 mm: columns, mostly left). Seen as a pattern in the sky. Measured in every picture and taken out, native/lines019.c, two halves at the same time.
 * A picture without them (23 and 70 mm nearly) stays as it is. The last step on GCam's finished picture. Off: x9u_lines019_off.txt
 */
public final class X96Lines019 implements Runnable {
    static final String OFF = "x9u_lines019_off.txt";
    private static int there;                           // libx96lines019.so: 0 not asked yet, 1 there, -1 not
    private final int k; private int n;
    private X96Lines019(int k) { this.k = k; }

    /** p: first pixel; steps to the next pixel, row and colour. -> 0: known */
    private static native int start(long p, int w, int h, int xs, int ys, int cs);
    private static native int step(int k, int half);

    public void run() { n = step(k, 1); }

    /** half 1 in a second thread, half 0 here; comes back when both are through, whatever happens */
    private static int both(int k) {
        X96Lines019 o = new X96Lines019(k); Thread t = null; try { Thread x = new Thread(o, "x96lines019"); x.start(); t = x; } catch (Throwable e) { /* no thread to be had */ }
        if (t == null) o.run(); int n = step(k, 0); boolean cut = false;
        while (t != null) try { t.join(); t = null; } catch (InterruptedException e) { cut = true; }
        if (cut) Thread.currentThread().interrupt(); return n + o.n;
    }

    /** acquire.rg, the last step */
    public static synchronized void go(long p, int w, int h, int xs, int ys, int cs, int colours) {
        try {
            if (colours != 3 || (long) w * h < 40000000L || acquire.flag154(OFF)) return;
            if (there == 0) { there = -1; System.loadLibrary("x96lines019"); there = 1; } if (there < 0) return;
            long a = SystemClock.elapsedRealtime(); int r = start(p, w, h, xs, ys, cs);
            if (r != 0) { acquire.lg("X9U_019 lines: this kind of picture is not known: " + w + "x" + h + " steps " + xs + " " + ys + " " + cs); return; }
            both(0); int top = step(1, 0); long b = SystemClock.elapsedRealtime(); int n = both(2); long c = SystemClock.elapsedRealtime();
            acquire.lg("X9U_019 fine lines taken out: up to " + top / 100f + " %, " + n / 1000 * 16 + "k pixels, " + (c - a) + " ms (reading " + (b - a) + ")");
        } catch (Throwable t) { acquire.lg("X9U_019 lines: " + t); }
    }
}
