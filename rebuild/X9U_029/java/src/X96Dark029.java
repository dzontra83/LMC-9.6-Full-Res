import android.os.SystemClock;
import java.nio.ByteBuffer;

/**
 * X9U_029: the darkest places of a night photo without round spots of grain and colour specks. DB on 027 (28 Dec, 21:40, no LUT): "Strange patches", "it is not regular noise". There is almost no light there (a few of 255
 * steps); the grain is stronger than the picture and everything below black is cut off, so grain is left only where a place is by chance a little above black. native/dark029.c puts the smoothed colour of the surroundings there.
 * The last step of the finished 50 MP picture, after X96Grid020. Only at night (viewfinder over 1.5 ms x ISO 1000), only under 12 of 255 and only where grain is; lights and edges stay. Two halves at the same time.
 * Off: x9u_dark029_off.txt
 */
public final class X96Dark029 implements Runnable {
    static final String OFF = "x9u_dark029_off.txt";
    private static final long LIT = 1500000000L;        // as X96Dark483
    private static int there;                           // libx96dark029.so: 0 not asked yet, 1 there, -1 not
    private final int k; private int n;
    private X96Dark029(int k) { this.k = k; }

    /** p: first pixel; steps to the next pixel, row and colour; room: 8 planes of 1024 x (h / 8) x 4 bytes. -> 0: known */
    private static native int start(long p, int w, int h, int xs, int ys, int cs, ByteBuffer room);
    private static native int step(int k, int half);
    public void run() { n = step(k, 1); }

    /** half 1 in a second thread, half 0 here; comes back when both are through, whatever happens */
    private static int both(int k) {
        X96Dark029 o = new X96Dark029(k); Thread t = null; try { Thread x = new Thread(o, "x96dark029"); x.start(); t = x; } catch (Throwable e) { /* no thread to be had */ }
        if (t == null) o.run(); int n = step(k, 0); boolean cut = false;
        while (t != null) try { t.join(); t = null; } catch (InterruptedException e) { cut = true; }
        if (cut) Thread.currentThread().interrupt(); return n + o.n;
    }

    /** acquire.rg, the last step */
    public static synchronized void go(long p, int w, int h, int xs, int ys, int cs, int colours) {
        try {
            if (colours != 3 || (long) w * h < 40000000L || acquire.vt468() <= LIT || acquire.flag154(OFF)) return;
            if (there == 0) { there = -1; System.loadLibrary("x96dark029"); there = 1; } if (there < 0) return;
            long a = SystemClock.elapsedRealtime(); ByteBuffer room = ByteBuffer.allocateDirect(1024 * (h / 8) * 4 * 8); int r = start(p, w, h, xs, ys, cs, room);
            if (r != 0) { acquire.lg("X9U_029 dark places: this kind of picture is not known (" + r + "): " + w + "x" + h + " steps " + xs + " " + ys + " " + cs); return; }
            int all = (w / 8) * (h / 8), dark = both(0), n = 0; if (dark > all / 200) { for (int i = 1; i <= 4; i++) both(i); if (both(5) > 0) { both(6); n = both(7); } }
            step(9, 0); if (room.capacity() == 0) return;                                 // the room is there until here
            acquire.lg("X9U_029 dark places: " + 100L * dark / all + " % of the picture is nearly black, " + 100L * n / ((long) w * h) + " % smoothed, " + (SystemClock.elapsedRealtime() - a) + " ms (off: " + OFF + ")");
        } catch (Throwable t) { acquire.lg("X9U_029 dark places: " + t); }
    }
}
