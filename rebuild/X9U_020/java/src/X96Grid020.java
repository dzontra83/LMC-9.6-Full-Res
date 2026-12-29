import android.os.SystemClock;

/**
 * X9U_020: the finished 50 MP picture of the OPPO Find X9 Ultra, after X96Lines019, the last steps. DB on 019 (28 Dec): "10x, GR1 details much worse than MSL. That quad like artifact pattern is there"; the owner: the
 * ultrawide still has a pattern.
 *  - 14 mm: red and blue back to where green is (X96Uw497's measuring, made for the X300 Ultra's 14 mm; it finds this lens' own numbers: 3.8 and 1.9 pixels in the corners of DB's photo). Off: x9u_edges020_off.txt
 *  - the grid of the four-pixel cells, place by place, where a picture has it (14 and 230 mm; 23 and 70 mm have none). Off: x9u_grid020_off.txt
 *  - 230 mm: more contrast in what is 3 to 15 pixels wide, our picture had half of MSL's there. Less of it in the dark. Off: x9u_sharp020_off.txt
 * native/grid020.c, two halves at the same time.
 */
public final class X96Grid020 implements Runnable {
    static final String GRID = "x9u_grid020_off.txt", SHARP = "x9u_sharp020_off.txt", EDGES = "x9u_edges020_off.txt";
    private static int there;                           // libx96grid020.so: 0 not asked yet, 1 there, -1 not
    private final int k, power; private int n;
    private X96Grid020(int k, int power) { this.k = k; this.power = power; }

    /** p: first pixel; steps to the next pixel, row and colour. -> 0: known */
    private static native int start(long p, int w, int h, int xs, int ys, int cs);
    private static native int step(int k, int half);
    private static native int sharpen(int power, int half);

    private int half(int i) { return k < 0 ? sharpen(power, i) : step(k, i); }
    public void run() { n = half(1); }

    /** half 1 in a second thread, half 0 here; comes back when both are through, whatever happens */
    private static int both(int k, int power) {
        X96Grid020 o = new X96Grid020(k, power); Thread t = null; try { Thread x = new Thread(o, "x96grid020"); x.start(); t = x; } catch (Throwable e) { /* no thread to be had */ }
        if (t == null) o.run(); int n = o.half(0); boolean cut = false;
        while (t != null) try { t.join(); t = null; } catch (InterruptedException e) { cut = true; }
        if (cut) Thread.currentThread().interrupt(); return n + o.n;
    }

    /** acquire.rg, the last step */
    public static synchronized void go(long p, int w, int h, int xs, int ys, int cs, int colours) {
        try {
            if (colours != 3 || (long) w * h < 40000000L) return; long[] from = X96Phone.photo();                          // which lens and how much light, as far as it is certain
            if (w == 8192 && !acquire.flag154(EDGES)) X96Uw497.edges(p, w, h, xs, ys, cs);                                 // only the 14 mm has 8192 x 6144
            boolean grid = !acquire.flag154(GRID), sharp = w != 8192 && !acquire.flag154(SHARP); if (!grid && !(sharp && from[0] == 5)) return;
            if (there == 0) { there = -1; System.loadLibrary("x96grid020"); there = 1; } if (there < 0) return;
            long a = SystemClock.elapsedRealtime(); int r = start(p, w, h, xs, ys, cs);
            if (r != 0) { acquire.lg("X9U_020 grid: this kind of picture is not known: " + w + "x" + h + " steps " + xs + " " + ys + " " + cs); return; }
            int found = 0, n = 0, m = 0; if (grid) { both(0, 0); found = step(1, 0); n = both(2, 0); }
            long b = SystemClock.elapsedRealtime(); int power = !sharp ? 0 : from[0] == 5 || from[0] == 0 && found >= 300 ? power(from[1]) : 0;      // lens not certain: only the 10x has the grid at this size
            if (power > 0) { sharpen(power, -1); m = both(-1, power); }
            acquire.lg("X9U_020 grid in " + found / 10 + " % of the picture taken out, " + n / 1024 + " MP, " + (b - a) + " ms" + (m > 0 ? "; 230 mm sharper by " + power + ", " + (SystemClock.elapsedRealtime() - b) + " ms" : ""));
        } catch (Throwable t) { acquire.lg("X9U_020 grid: " + t); }
    }

    /** l: ns x ISO of the viewfinder at the press. 120 in daylight, 50 where the frames have noise */
    static int power(long l) { double x = l <= 0 ? 0 : (Math.log(l) - Math.log(2e9)) / Math.log(10); return (int) Math.round(120 - 70 * Math.max(0, Math.min(1, x))); }
}
