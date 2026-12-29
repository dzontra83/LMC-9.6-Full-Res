import java.nio.*; import java.util.*;
/** more light: the frames are brought back exactly, full places are worked out from the other colours, the black edge is gone, the viewfinder tells how much room there is */
public class Light513 {
    static final int W = 16320, H = 12256, RS = 2 * W; static int bad; static Random r = new Random(7); static float[] g = new float[1 << 20]; static int k;
    static void check(boolean ok, String s) { bad += ok ? 0 : 1; System.out.println((ok ? "ok    " : "WRONG ") + s); }
    static float noise() { return g[(k = k * 1103515245 + 12345) >>> 12]; }
    public static void main(String[] a) throws Exception {
        for (int i = 0; i < g.length; i++) g[i] = (float) r.nextGaussian(); level(); room(); System.out.println(bad == 0 ? "ALL OK" : bad + " WRONG"); System.exit(bad);
    }
    /** the scene in parts of what a pixel holds, at the light GCam planned: folds of black cloth below, a bright place, 4 black columns */
    static double scene(int x, int y, int c) { double wb = c == 0 ? 2.376 : c == 2 ? 1.555 : 1, l = (1.6 + 1.3 * Math.sin(x / 90.0 + y / 160.0) + 6 * y / (double) H * x / W) / 959; double q = Math.hypot(x - 9000, y - 2000); if (q < 900) l += peak * Math.exp(-q * q / 9e4); return l / wb; }
    static void frame(ByteBuffer b, double light, double noise) {
        short[] row = new short[W];
        for (int y = 0; y < H; y++) { for (int x = 0; x < W; x++) { int c = (y & 1) == 0 ? (x & 1) == 0 ? 0 : 1 : (x & 1) == 0 ? 1 : 2; row[x] = x >= W - 4 ? 64 : (short) Math.max(0, Math.min(1023, Math.round(64 + 959 * light * scene(x, y, c) + noise * noise()))); } b.position(y * RS); b.asShortBuffer().put(row); }
        b.position(0);
    }
    static void level() throws Exception {
        ByteBuffer b = ByteBuffer.allocateDirect(RS * H).order(ByteOrder.LITTLE_ENDIAN), o = ByteBuffer.allocateDirect(RS * H).order(ByteOrder.LITTLE_ENDIAN);
        for (double light : new double[] {2, 1.25, 1.6, 3.8}) {
            peak = light > 2 ? 1.9 / light : .95;                                                                 // room() never lets anything brighter come so far
            frame(b, light, .35); o.position(0); b.position(0); o.put(b); o.position(0); b.position(0); int rim = X96Big508.rim(b, RS, H); check(rim == 4, "black columns at the right edge: " + rim);
            long t = System.nanoTime(); long[] f = X96Big508.level(b, RS, H, light, rim, 2.376, 1.555, X96Big508.full(b, RS, H)); t = (System.nanoTime() - t) / 1000000; int h1 = hash(b); b.position(0); o.position(0); b.put(o); b.position(0); X96Big508.level(b, RS, H, light, rim, 2.376, 1.555, X96Big508.full(b, RS, H)); check(hash(b) == h1, "the same again, whatever thread does it");
            double worst = 0, one = 0, sum = 0; int n = 0, off = 0; double[] s = new double[4], v = new double[4];
            for (int y = 4096; y + 32 <= H; y += 32) for (int x = 0; x + 32 <= W - 32; x += 1024 + 32) {            // blocks of 32 x 32 in the dark part: is the mean of every colour what it was?
                Arrays.fill(s, 0); Arrays.fill(v, 0);
                for (int i = 0; i < 32; i++) for (int j = 0; j < 32; j++) { int c = (i & 1) * 2 + (j & 1), p = (y + i) * RS + (x + j) * 2; double u = (o.getShort(p) - 64) / light, w = b.getShort(p) - 64; s[c] += u; v[c] += w; if (Math.abs(w - u) > 1.5001) off++; }
                for (int c = 0; c < 4; c++) { double d = (v[c] - s[c]) / 256; worst = Math.max(worst, Math.abs(d)); sum += d; one += d * d; n++; }
            }
            check(off == 0 && worst < .12 && Math.sqrt(one / n) < .025 && Math.abs(sum / n) < .001, String.format(Locale.US, "%.2f x the light brought back in %d ms: 32 x 32 blocks differ by %.4f of a step (rms), %.3f at most, on average %.5f; no pixel by more than 1.5", light, t, Math.sqrt(one / n), worst, sum / n));
            boolean e = true; for (int y = 0; y < H; y += 7) for (int x = W - 4; x < W; x++) e &= b.getShort(y * RS + x * 2) == b.getShort(y * RS + (x - 4) * 2); check(e && X96Big508.rim(b, RS, H) == 0, "no black columns any more");
            int cells = 0; for (int y = 0; y < H; y += 2) for (int x = 0; x < W; x += 2) if (Math.max(o.getShort(y * RS + x * 2 + 2), o.getShort((y + 1) * RS + x * 2)) >= 1010) cells++;
            double far = 0, tint = 0; int blocks = 0; for (int y = 1100; y < 2900; y += 16) for (int x = 8100; x < 9900; x += 16) {       // the bright place, 16 x 16: as in a frame with the planned light?
                double[] m = new double[3], w = new double[3]; for (int i = 0; i < 16; i++) for (int j = 0; j < 16; j++) { int c = (i & 1) + (j & 1); m[c] += (b.getShort((y + i) * RS + (x + j) * 2) - 64) / 959.0; w[c] += Math.min(1, scene(x + j, y + i, c)); }
                if (w[1] / 128 < .05) continue; blocks++; for (int c = 0; c < 3; c++) far = Math.max(far, Math.abs(m[c] / w[c] - 1)); tint = Math.max(tint, Math.max(Math.abs(m[0] * 2.376 * 2 / m[1] - 1), Math.abs(m[2] * 1.555 * 2 / m[1] - 1)));
            }
            check(cells == f[0] && far < .02 && tint < .02, String.format(Locale.US, "a white place up to %.2f of a full pixel at the planned light: green full in %d cells (told %d, brightest value %d); afterwards within %.1f %% of the truth in all %d blocks, colour within %.1f %%", peak, cells, f[0], f[1], far * 100, blocks, tint * 100));
        }
    }
    static double peak = .95; static int hash(ByteBuffer b) { int h = 0; for (int i = 0; i < b.capacity() - 8; i += 8) { long l = b.getLong(i); h = h * 31 + (int) (l ^ l >>> 32); } return h; }

    /** a viewfinder frame, neutral, blue sky, warm or red lamps: is the brightest thousandth found where it is? */
    static void room() {
        int w = 4080, h = 3064, st = w; double red = 2.376, blue = 1.555; ByteBuffer b = ByteBuffer.allocateDirect(2 * st * h).order(ByteOrder.nativeOrder()); ShortBuffer s = b.asShortBuffer(); short[] row = new short[w];
        String[] name = {"grey day", "white clouds", "white clouds, brighter", "blue sky", "blue sky, brighter", "the sun behind branches", "red lamps", "white clouds, 14 bits", "dark"}; double[] peak = {.5, 1.2, 2.0, .8, 1.6, 30, 1.5, 1.2, .1}; double[][] tint = {{1, 1, 1}, {1, 1, 1}, {1, 1, 1}, {.75, 1, 1.3}, {.75, 1, 1.3}, {1, 1, 1}, {3, 1, .5}, {1, 1, 1}, {1, 1, 1}};
        for (int n = 0; n < name.length; n++) {
            int full = n == 7 ? 16383 : 1023; double black = full / 16, u = full - black; double[] all = new double[w / 2 * (h / 2)]; int m = 0; float[] l = new float[w / 2];
            for (int y = 0; y < h; y += 2) {
                for (int x = 0; x < w / 2; x++) { double d = Math.hypot(x - 900, y / 2 - 400) / 90, q = d < 1 ? peak[n] * (1 - .35 * d) : peak[n] * .35 * Math.exp(-(d - 1) / 4); l[x] = (float) q; all[m++] = q * Math.max(Math.max(tint[n][0] / red, tint[n][1]), tint[n][2] / blue); }
                for (int i = 0; i < 2; i++) { for (int x = 0; x < w; x++) { int c = i == 0 ? x & 1 : 1 + (x & 1); double v = l[x / 2] * tint[n][c] / (c == 0 ? red : c == 2 ? blue : 1), e = Math.sqrt(2.7e-4 * v + 2.7e-6) * noise(); row[x] = (short) Math.max(0, Math.min(full, Math.round(black + u * (v + e)))); } s.position((y + i) * st); s.put(row); }
            }
            Arrays.sort(all); double right = all[(int) (all.length * .999)]; long t = System.nanoTime(); double got = X96Big508.brightest(s, st, w, h, red, blue); t = (System.nanoTime() - t) / 100000;
            boolean ok = right > 2.3 || n == 6 ? got >= 2.2 : got > right * .97 && got < right * 1.35 + .05; check(ok, String.format(Locale.US, "%-26s the brightest thousandth is at %.2f, found %.2f (%.1f ms); 2.40 ms planned, viewfinder 8.35 ms: %.2f x the light", name[n], right, got, t / 10.0, X96Big508.more(got, 8352025L * 50, 2399778, 50, false)));
        }
        double[][] c = {{1.45, 8352025L * 50, 2399778, 50, 0, 2}, {2.2, 8352025L * 50, 2399778, 50, 0, 1.78}, {1.45, 8352025L * 50, 4e6, 50, 0, 1.62}, {.5, 8352025L * 50, 4e6, 50, 0, 1.625}, {.85, 6839855L * 50, 6542967, 50, 1, 1}, {.3, 5000000L * 50, 1000000, 50, 0, 3}, {1.18, 1.2e6 * 50, 3e5, 50, 0, 3.81}, {.4, 1.2e6 * 50, 3e5, 50, 0, 4}, {.4, 6e6 * 50, 1.5e6, 50, 0, 2}, {9, 8e6 * 50, 1e6, 50, 0, 1}, {0, 8e6 * 50, 1e6, 50, 0, 1}, {.5, 33e6 * 800, 20e6, 400, 0, 1}, {.8, 10e6 * 100, 5e6, 50, 0, 1.3}, {.8, 10e6 * 100, 5e6, 50, 1, 1}, {.6, 2e6 * 50, 1e6, 50, 1, 2.78}, {1.0, 0, 1e6, 50, 1, 1}};
        for (double[] q : c) { double v = X96Big508.more(q[0], (long) q[1], (long) q[2], (int) q[3], q[4] > 0); check(Math.abs(v - q[5]) < .02, String.format(Locale.US, "%.2f with %.2f ms, planned %.2f ms ISO %d%s: %.2f x", q[0], q[1] / 5e7, q[2] / 1e6, (int) q[3], q[4] > 0 ? " on the 85 mm" : "", v)); }
    }
}
