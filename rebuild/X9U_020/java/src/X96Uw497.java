import android.os.SystemClock;

/**
 * X96_497: the 14 mm picture. The lens draws red and blue further out than green, up to 4 px of a 50 MP photo in the corners: green and purple edges. How far is measured in every photo, then the coarse part of
 * red and blue moves back; the finest detail stays, GCam takes it from green for all three colours anyway. After that the lens correction of X96_445, with 4 x 4 pixels for each new one instead of 2 x 2.
 * All in native/uw497.h, on GCam's finished picture, in place, in two halves at the same time.
 * Off: x96_uwca497_off.txt, then the correction is that of X96_445 as in 496, also when our library can't be loaded or does not know the picture.
 */
public final class X96Uw497 implements Runnable {
    private static int there;                           // libx96fin497.so: 0 not asked yet, 1 there, -1 not
    private final int k; private int n;
    private X96Uw497(int k) { this.k = k; }

    /** p: first pixel; steps to the next pixel, row and colour. -> 0: known */
    private static native int start(long p, int w, int h, int xs, int ys, int cs);
    private static native int step(int k, int half);
    private static native int said(int i);

    /** the library, X96Glow497 is in it too */
    static synchronized boolean lib() {
        if (there == 0) try { there = -1; System.loadLibrary("x96fin497"); there = 1; } catch (Throwable t) { acquire.lg("X96_497 finishing steps as in 496: " + t); }
        return there > 0;
    }

    public void run() { n = step(k, 1); }

    /** half 1 in a second thread, half 0 here; comes back when both are through, whatever happens */
    private static int both(int k) {
        X96Uw497 o = new X96Uw497(k); Thread t = null; try { Thread x = new Thread(o, "x96uw497"); x.start(); t = x; } catch (Throwable e) { /* no thread to be had */ }
        if (t == null) o.run(); int n = step(k, 0); boolean cut = false;
        while (t != null) try { t.join(); t = null; } catch (InterruptedException e) { cut = true; }
        if (cut) Thread.currentThread().interrupt(); return n + o.n;
    }

    /** acquire.rg, 14 mm: -> rows corrected; -1: nothing done, X96_445 does it */
    public static synchronized int go(long p, int w, int h, int xs, int ys, int cs, int colours) {
        if (colours != 3 || acquire.flag154("x96_uwca497_off.txt") || !lib()) return -1;
        long a = SystemClock.elapsedRealtime(); int r; try { r = start(p, w, h, xs, ys, cs); } catch (Throwable t) { r = -9; }
        if (r != 0) { acquire.lg("X96_497 14 mm as in 496, this kind of picture is not known (" + r + "): " + w + "x" + h + " steps " + xs + " " + ys + " " + cs); return -1; }
        both(0); boolean move = step(1, 0) > 0; long b = SystemClock.elapsedRealtime(); if (move) both(2); long c = SystemClock.elapsedRealtime(); step(3, 0); int n = both(4); long d = SystemClock.elapsedRealtime();
        acquire.lg("X96_497 14 mm: " + (move ? "red was " + said(3) / 100f + " and blue " + said(4) / 100f + " px (50 MP) too far out at the short sides, measured in " : "nothing to measure the colours by, ") + said(0) + " places; lens correction " + n + " rows; "
                + (d - a) + " ms (measuring " + (b - a) + ", colours " + (c - b) + ", lens " + (d - c) + ")"); return n;
    }

    /** X9U_020, the 14 mm of another phone: only the colours, no lens correction (that one is made for the X300 Ultra's lens) */
    static synchronized void edges(long p, int w, int h, int xs, int ys, int cs) {
        if (!lib()) return; long a = SystemClock.elapsedRealtime(); int r = start(p, w, h, xs, ys, cs); if (r != 0) { acquire.lg("X9U_020 14 mm colour edges: this kind of picture is not known (" + r + ")"); return; }
        both(0); boolean move = step(1, 0) > 0; if (move) both(2);
        acquire.lg("X9U_020 14 mm colour edges: " + (move ? "red was " + said(3) / 100f + " and blue " + said(4) / 100f + " px too far out at the short sides, measured in " : "nothing to measure them by, ") + said(0) + " places, " + (SystemClock.elapsedRealtime() - a) + " ms");
    }
}
