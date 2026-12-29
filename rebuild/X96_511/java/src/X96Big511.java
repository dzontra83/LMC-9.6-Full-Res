import android.os.SystemClock;
import java.nio.ByteBuffer;

/**
 * X96_511: one last step on GCam's finished picture of 200 MP ("I feel the textures are too smooth, especially on main", 29 Dec). In native/big511.c, in place, two halves at the same time.
 * What takes the textures is vivo's camera: it puts the colours of the sensor's 4 x 4 cells in order itself and smooths while it does (its frames of the 35 mm have a quarter of the grain that light alone gives), before GCam sees anything. Bricks and sheet metal
 * keep 0.43 of the contrast they have in a 50 MP photo, at 4 to 6 pixels a period. This step gives back what is still there but too weak: edges of 3 to 4 pixels and weak textures get up to twice their contrast. What is no more than the photo's own grain
 * stays, and what the camera wiped out completely stays gone: for that the frames would have to come unprocessed, X96Raw511 looks for a way. Off: x96_200detail511_off.txt
 */
public final class X96Big511 implements Runnable {
    static final String OFF = "x96_200detail511_off.txt";
    private static int there;                           // libx96big511.so: 0 not asked yet, 1 there, -1 not
    private final int k; private int n;
    private X96Big511(int k) { this.k = k; }

    /** p: first pixel; steps to the next pixel, row and colour; lens: 0 the 35, 1 the 85 mm. -> 0: known */
    private static native int start(long p, int w, int h, int xs, int ys, int cs, int lens, ByteBuffer room);
    private static native int step(int k, int half);
    private static native int said(int i);
    public void run() { n = step(k, 1); }

    private static boolean lib() {
        if (there == 0) try { there = -1; System.loadLibrary("x96big511"); there = 1; } catch (Throwable t) { X96Big508.say("detail: " + t); }
        return there > 0;
    }
    /** half 1 in a second thread, half 0 here; comes back when both are through, whatever happens */
    private static int both(int k) {
        X96Big511 o = new X96Big511(k); Thread t = null; try { Thread x = new Thread(o, "x96big511"); x.start(); t = x; } catch (Throwable e) { /* no thread to be had */ }
        if (t == null) o.run(); int n = step(k, 0); boolean cut = false;
        while (t != null) try { t.join(); t = null; } catch (InterruptedException e) { cut = true; }
        if (cut) Thread.currentThread().interrupt(); return n + o.n;
    }
    /** X96Big508.rgb, after the shadow curve. What was done, for the log */
    static synchronized String go(long p, int w, int h, int xs, int ys, int cs, int colours) {
        try {
            int lens = w != X96Big508.W ? -1 : h == X96Big508.H35 ? 0 : h == X96Big508.H85 ? 1 : -1; if (lens < 0 || colours != 3) return "detail: none, " + w + "x" + h + " is not known";
            if (acquire.flag154(OFF)) return "detail: switched off"; if (!lib()) return "detail: none, no library"; long a = SystemClock.elapsedRealtime();
            ByteBuffer room = ByteBuffer.allocateDirect(said(3)); int r = start(p, w, h, xs, ys, cs, lens, room); if (r != 0) return "detail: none (" + r + "), steps " + xs + " " + ys + " " + cs;
            both(0); int t = step(1, 0), n = t > 0 ? both(2) : 0; String s = "detail: strength " + t / 10 + " %, edges " + said(1) + ", grain " + said(0) + ", " + 100L * n / ((long) w * h) + " % of the picture, " + (SystemClock.elapsedRealtime() - a) + " ms; off: " + OFF;
            step(9, 0); return room.capacity() > 0 ? s : "";                                // the room is there until here
        } catch (Throwable t) { return "detail: " + t; }
    }
}
