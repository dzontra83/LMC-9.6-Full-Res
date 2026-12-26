import java.nio.Buffer;
import java.nio.ByteOrder;
import java.nio.ShortBuffer;
import java.util.Arrays;
import java.util.List;
import java.util.Locale;
import java.util.Map;

/**
 * X96_491: noisy(), so that the noise reduction knows about it. The rest is X96_490.
 * X96_490: the shutter of a 50 MP photo in dim light follows the scene. GCam has a rule for it (at most 4 px of movement per frame), but on this phone it is never told of any movement, and our
 * rule 254 stretches the shutter to 1/30 s to keep the ISO low. Here the RAW pictures of the viewfinder (five a second) are compared, each with the one before: they are laid on each other
 * (hand shake, zoom), changes of the light are taken out, and what still does not fit has changed. Found again a little further on, it has moved.
 *  - Something moves: a shorter shutter, 3 px of movement per frame, whole flicker periods of the lamps (10 or 8.3 ms), at most to a third, and only as far as the ISO of the lens goes.
 *  - Something only changes (a television, a light, hands that turn): a small step, at most to 1 / 1.7 and not over ISO 800.
 *  - Nothing has moved for a second and the ISO is over 400: up to 50 ms by hand (his photos show no more blur up to there; not on the 200 mm, there are none to go by), up to 100 ms when the phone
 *    itself lies still (gyro).
 * Shutter x ISO stays the same, so the photo gets neither darker nor brighter. Daylight, manual exposure, DCG (its frames come from the viewfinder) and 12 MP are not touched.
 * Off: x96_motion490_off.txt
 */
public final class X96Move490 {
    private static final long LIT = 1500000000L;       // as X96Dark483: viewfinder ns x ISO of a room in the evening
    private static final int N = 32, R = 2, EDGES = 4;           // a cell is N x N photosites; what has moved is judged in windows of 2 R + 1 cells
    private static final float SLOW = .045f, EDGE = .1f;                                               // px per ms (of 4080 across): less does no harm at 66 ms; so much of the finest detail may come out differently when the phone moves by half a cell

    private static float[] map, light, detail; private static int gw, gh; private static long ts;               // the last viewfinder picture: contrast, light and finest detail of its cells, its time (ns)
    private static volatile float[][] seen = new float[0][];                                            // the newest first: {ms since the start, 1 changed / 0 not / -1 cannot tell, px per ms, share of the picture, 1 found again elsewhere: it moves}
    private static final Object LOOK = new Object(); private static final long T0 = now(); private static volatile boolean hz60;
    private static Object t0, s0, t1, s1; private static long at, told;                                 // the last photo: shutter and ISO before and after; which one noisy() has written to the log

    private X96Move490() {}

    private static long now() { return android.os.SystemClock.elapsedRealtime(); }
    private static boolean off() { return acquire.flag154("x96_motion490_off.txt"); }

    // ---------------------------------------------------------------- the viewfinder

    /** acquire.apply("raw") */
    static void look(Object o) {
        try {
            if (!(o instanceof prw) || !acquire.on()) return; prw p = (prw) o; int w = p.c(), h = p.b();
            if (p.a() != 32 || w < 1000 || w > 4200 || acquire.vt468() <= LIT || off()) return;
            blink(System.getProperties()); prv l = (prv) p.g().get(0); float[] v = compare(l.getBuffer().duplicate().order(ByteOrder.nativeOrder()).asShortBuffer(), l.getRowStride() / 2, w, h, p.d()); if (v == null) return;
            v[0] = now() - T0; float[][] a = seen, b = new float[Math.min(a.length + 1, 8)][]; b[0] = v; System.arraycopy(a, 0, b, 1, b.length - 1); seen = b;
        } catch (Throwable t) { acquire.lg("X96_490 viewfinder not compared: " + t); seen = new float[0][]; }
    }

    /** one more picture; null: the first one, or the last one is too old */
    static float[] compare(ShortBuffer s, int st, int w, int h, long time) { synchronized (LOOK) { return next(s, st, w, h, time); } }

    private static float[] next(ShortBuffer s, int st, int w, int h, long time) {
        int cw = w / N, ch = h / N, n = cw * ch; float[] fine = cells(s, st, w, 2 * cw, 2 * ch), m = half(fine, cw, ch), a = new float[(n + 4) / 5]; float low = m[0]; for (int i = 0; i < n; i++) { low = Math.min(low, m[i]); if (i % 5 == 0) a[i / 5] = m[i]; } Arrays.sort(a);
        float black = low > 990 ? 1024 : low > 250 ? 256 : 64, mid = Math.max(a[a.length / 2] - black, black / 64), dark = .2f * mid + black / 40;
        for (int i = 0; i < n; i++) m[i] = Math.max(0, m[i] - black); for (int i = 0; i < fine.length; i++) fine[i] = (float) Math.log(Math.max(0, fine[i] - black) + dark);
        float[] c = half(fine, cw, ch), e = rest(fine, c, cw, ch), around = box(c, cw, ch, 4), old = map, dim = light, edge = detail; for (int i = 0; i < n; i++) c[i] -= around[i];      // logarithm less its surroundings: a lamp that gets brighter, another exposure or a shadow over half of the room change nothing here
        long dt = (time - ts) / 1000000; boolean fits = old != null && old.length == n && gw == cw && dt >= 60 && dt <= 450;
        if (old != null && dt >= 0 && dt < 60) return null;                                              // the same picture again, or one right after it
        map = c; light = m; detail = e; gw = cw; gh = ch; ts = time; if (!fits) { seen = new float[0][]; return null; }
        for (int i = 0; i < n; i++) edge[i] += e[i]; return moved(c, old, m, dim, edge, cw, ch, mid, black, dt);
    }

    /** every second cell of a picture of 2 cw x 2 ch cells, smoothed before (1 3 3 1): fine detail that falls between the cells would look like movement */
    private static float[] half(float[] a, int cw, int ch) {
        int w = 2 * cw, h = 2 * ch; float[] t = new float[cw * h], o = new float[cw * ch];
        for (int j = 0; j < h; j++) for (int x = 0, i = j * w; x < cw; x++, i += 2) t[j * cw + x] = .375f * (a[i] + a[i + 1]) + .125f * (a[x > 0 ? i - 1 : i] + a[x < cw - 1 ? i + 2 : i + 1]);
        for (int j = 0; j < ch; j++) for (int x = 0, i = 2 * j * cw; x < cw; x++, i++) o[j * cw + x] = .375f * (t[i] + t[i + cw]) + .125f * (t[j > 0 ? i - cw : i] + t[j < ch - 1 ? i + 2 * cw : i + cw]);
        return o;
    }

    /** how much detail of every cell the smoothing took away (mean square) */
    private static float[] rest(float[] a, float[] c, int cw, int ch) {
        float[] o = new float[cw * ch]; int w = 2 * cw;
        for (int j = 0; j < 2 * ch; j++) for (int i = 0; i < w; i++) {          // against the coarse picture drawn at this place
            float u = i / 2f - .25f, v = j / 2f - .25f; int e = Math.max(0, Math.min(cw - 2, (int) Math.floor(u))), f = Math.max(0, Math.min(ch - 2, (int) Math.floor(v))), k = f * cw + e; u -= e; v -= f;
            float d = a[j * w + i] - ((1 - v) * ((1 - u) * c[k] + u * c[k + 1]) + v * ((1 - u) * c[k + cw] + u * c[k + cw + 1])); o[(j >> 1) * cw + (i >> 1)] += .25f * d * d;
        }
        return o;
    }

    /** mean of cells of 16 x 16 photosites, 32 of them read (all colours alike) */
    private static float[] cells(ShortBuffer s, int st, int w, int cw, int ch) {
        float[] m = new float[cw * ch]; short[] r = new short[w]; int[] sum = new int[cw]; int cap = s.capacity(), M = N / 2;
        for (int j = 0; j < ch; j++) {
            Arrays.fill(sum, 0);
            for (int k = 0; k < M; k += 8) for (int q = 0; q < 2; q++) {
                int y = j * M + k + q; if (y * st + w > cap) continue; ((Buffer) s).position(y * st); s.get(r);
                for (int i = 0, x = 0; i < cw; i++) { int a = 0; for (int e = x + M; x < e; x += 4) a += (r[x] & 0xffff) + (r[x + 1] & 0xffff); sum[i] += a; }
            }
            for (int i = 0; i < cw; i++) m[j * cw + i] = sum[i] / 32f;
        }
        return m;
    }

    /** mean over windows of 2 r + 1 cells, at the edges over what there is */
    private static float[] box(float[] a, int cw, int ch, int r) {
        float[] t = new float[a.length], o = new float[a.length];
        for (int j = 0; j < ch; j++) { float s = 0; int c = 0; for (int x = -r; x < cw; x++) { if (x + r < cw) { s += a[j * cw + x + r]; c++; } if (x - r > 0) { s -= a[j * cw + x - r - 1]; c--; } if (x >= 0) t[j * cw + x] = s / c; } }
        for (int x = 0; x < cw; x++) { float s = 0; int c = 0; for (int j = -r; j < ch; j++) { if (j + r < ch) { s += t[(j + r) * cw + x]; c++; } if (j - r > 0) { s -= t[(j - r - 1) * cw + x]; c--; } if (j >= 0) o[j * cw + x] = s / c; } }
        return o;
    }

    /** {0, 1 / 0 / -1, px per ms, share, 1: found again elsewhere} */
    private static float[] moved(float[] c, float[] p, float[] m, float[] pm, float[] edge, int cw, int ch, float mid, float black, long dt) {
        int n = cw * ch; float[] w = new float[n], none = {0, -1, 0, 0, 0};
        // how the two pictures lie on each other: first in whole cells, then shift, turn and size
        int bx = 0, by = 0; float best = Float.MAX_VALUE, all = 0; for (int i = 0; i < n; i++) all += c[i] * c[i]; all /= n;
        for (int dy = -6; dy <= 6; dy++) for (int dx = -6; dx <= 6; dx++) {
            float s = 0; int k = 0; for (int y = EDGES + Math.max(0, -dy); y < ch - EDGES - Math.max(0, dy); y += 2) for (int x = EDGES + Math.max(0, -dx) + (y >> 1 & 1); x < cw - EDGES - Math.max(0, dx); x += 2, k++) { float d = c[y * cw + x] - p[(y + dy) * cw + x + dx]; s += d * d; }
            s = s / k * (1 + .002f * (dx * dx + dy * dy)); if (s < best) { best = s; bx = dx; by = dy; }
        }
        double[] a = {bx, 0, 0, by, 0, 0}; float cx = (cw - 1) / 2f, cy = (ch - 1) / 2f, k = 2f / cw, sig = (float) Math.sqrt(best) + 1e-6f; float[] r = new float[n], gx = new float[n], gy = new float[n], q = new float[n];
        for (int it = 0; ; it++) {
            warp(p, w, cw, ch, a, cx, cy, k); int z = 0;
            for (int i = 0; i < n; i++) if (w[i] == w[i]) { r[i] = c[i] - w[i]; if (i % 7 == 0) q[z++] = Math.abs(r[i]); }
            if (z < n / 21) return none; Arrays.sort(q, 0, z); sig = Math.max(1.5f * q[z / 2], 1e-5f);
            for (int y = 0, i = 0; y < ch; y++) for (int x = 0; x < cw; x++, i++) {
                boolean in = x > 0 && y > 0 && x < cw - 1 && y < ch - 1 && w[i] == w[i]; float e = in ? .5f * (w[i + 1] - w[i - 1]) : 0, f = in ? .5f * (w[i + cw] - w[i - cw]) : 0; if (!in || e != e || f != f) { e = f = 0; if (w[i] != w[i] || !in) r[i] = 0; }
                gx[i] = e; gy[i] = f;
            }
            if (it == 6) break;
            double[][] g = new double[6][7]; double[] u = new double[6];
            for (int y = 1, i; y < ch - 1; y++) for (int x = 1; x < cw - 1; x++) {
                i = y * cw + x; float e = gx[i], f = gy[i]; if (e == 0 && f == 0) continue; float X = (x - cx) * k, Y = (y - cy) * k, d = r[i] / (2 * sig), v = 1 / (1 + d * d); v *= v;
                u[0] = e; u[1] = e * X; u[2] = e * Y; u[3] = f; u[4] = f * X; u[5] = f * Y; for (int b = 0; b < 6; b++) { double t = v * u[b]; for (int q2 = 0; q2 < 6; q2++) g[b][q2] += t * u[q2]; g[b][6] += t * r[i]; }
            }
            double[] s = solve(g); if (s == null) return none; double big = 0; for (int b = 0; b < 6; b++) { a[b] += s[b]; big = Math.max(big, Math.abs(s[b])); } if (it < 5 && big < .003) it = 5;
        }
        if (Math.hypot(a[0], a[3]) > 8 || Math.abs(a[1]) + Math.abs(a[2]) + Math.abs(a[4]) + Math.abs(a[5]) > 6) return none;
        // noise: its size from the cells themselves, its course from the light
        float dark = .2f * mid + black / 40, read = black / 64; float[] f = new float[n]; int z = 0;
        for (int i = 0; i < n; i++) { float d = m[i] + dark; f[i] = (m[i] + 2 * read) / (d * d); if (i % 5 == 0 && (gx[i] != 0 || gy[i] != 0)) q[z++] = r[i] * r[i] / f[i]; }
        if (z < n / 15) return none; Arrays.sort(q, 0, z); float unit = q[z / 2] / .455f, left = 0;
        // lamps and screens: they change by themselves
        boolean[] lamp = new boolean[n]; for (int i = 0; i < n; i++) if (m[i] > 8 * mid || pm[i] > 8 * mid) for (int y = Math.max(0, i / cw - 1); y <= Math.min(ch - 1, i / cw + 1); y++) for (int x = Math.max(0, i % cw - 1); x <= Math.min(cw - 1, i % cw + 1); x++) lamp[y * cw + x] = true;
        float[] rr = new float[n], gg = new float[n], nn = new float[n];
        for (int i = 0; i < n; i++) if (!lamp[i] && (gx[i] != 0 || gy[i] != 0)) { rr[i] = r[i] * r[i]; gg[i] = gx[i] * gx[i] + gy[i] * gy[i]; nn[i] = unit * f[i] + EDGE * edge[i]; left += rr[i]; }
        rr = box(rr, cw, ch, R); gg = box(gg, cw, ch, R); nn = box(nn, cw, ch, R); int k2 = 0; boolean[] on = new boolean[n];
        for (int i = 0; i < n; i++) {
            if (lamp[i] || nn[i] == 0 || w[i] != w[i] || rr[i] < 4 * nn[i] || gg[i] < nn[i]) continue;
            float v = (float) Math.sqrt((rr[i] - 2 * nn[i]) / gg[i]) * N / dt; if (v >= SLOW) { q[k2++] = v; on[i] = true; }
        }
        float share = (float) k2 / n; if (left / n > .6f * all && share > .3f) return none;                // the pictures do not fit at all: the phone is being swung round
        if (k2 < .005f * n) return new float[] {0, 0, 0, share, 0}; Arrays.sort(q, 0, k2); float v = q[(int) (.8f * k2)]; float[] g = again(c, w, on, cw, ch);
        return g[1] >= Math.max(.003f * n, .1f * k2) ? new float[] {0, 1, g[0] * N / dt, share, 1} : new float[] {0, 1, v, share, 0};
    }

    /** What has changed, is it found again a little further on? A thing that moves is, and what is beside it has gone the same way; another picture on a television is not. {how far in cells, for how many cells} */
    private static float[] again(float[] c, float[] w, boolean[] on, int cw, int ch) {
        int n = cw * ch, r = 3; float[] gx = new float[n], gy = new float[n]; Arrays.fill(gx, Float.NaN);
        for (int y = r; y < ch - r; y++) for (int x = r; x < cw - r; x++) if (on[y * cw + x] && (x + y & 1) == 0) {
            float same = 0, own = 0, sum = 0; for (int j = -r; j <= r; j++) for (int i = -r; i <= r; i++) { float a = c[(y + j) * cw + x + i], b = w[(y + j) * cw + x + i]; if (b != b) b = a; same += (a - b) * (a - b); sum += a; own += a * a; } own -= sum * sum / ((2 * r + 1) * (2 * r + 1));
            float best = Float.MAX_VALUE, bx = 0, by = 0;
            for (int f = -5; f <= 5; f++) for (int e = -5; e <= 5; e++) { float t = far(c, w, cw, ch, x, y, e, f, r, best); if (t < best) { best = t; bx = e; by = f; } }
            float ox = bx, oy = by; for (int f = -1; f <= 1; f++) for (int e = -1; e <= 1; e++) if (e != 0 || f != 0) { float t = far(c, w, cw, ch, x, y, ox + e / 2f, oy + f / 2f, r, best); if (t < best) { best = t; bx = ox + e / 2f; by = oy + f / 2f; } }
            if ((bx != 0 || by != 0) && best < .4f * same && best < .25f * own) { gx[y * cw + x] = bx; gy[y * cw + x] = by; }
        }
        float[] d = new float[n]; int k = 0;
        for (int y = 2; y < ch - 2; y++) for (int x = 2; x < cw - 2; x++) { int i = y * cw + x; if (gx[i] != gx[i]) continue; int m = 0;
            for (int f = -2; f <= 2; f++) for (int e = -2; e <= 2; e++) { int j = i + f * cw + e; if (j != i && gx[j] == gx[j] && Math.abs(gx[j] - gx[i]) <= 1 && Math.abs(gy[j] - gy[i]) <= 1) m++; } if (m >= 4) d[k++] = (float) Math.hypot(gx[i], gy[i]); }
        if (k == 0) return new float[2]; Arrays.sort(d, 0, k); return new float[] {d[(int) (.7f * k)], 2 * k};
    }

    /** how badly the 7 x 7 cells around x, y fit the last picture e, f cells away; stops when worse than best */
    private static float far(float[] c, float[] w, int cw, int ch, int x, int y, float e, float f, int r, float best) {
        float s = 0; boolean half = e != Math.rint(e) || f != Math.rint(f); int ex = (int) Math.floor(e), fy = (int) Math.floor(f); float u = e - ex, v = f - fy;
        for (int j = -r; j <= r; j++) { for (int i = -r; i <= r; i++) {
            int X = x + i + ex, Y = y + j + fy; if (X < 0 || Y < 0 || X > cw - 2 || Y > ch - 2) return Float.MAX_VALUE; int o = Y * cw + X; float b = !half ? w[o] : (1 - v) * ((1 - u) * w[o] + u * w[o + 1]) + v * ((1 - u) * w[o + cw] + u * w[o + cw + 1]); if (b != b) return Float.MAX_VALUE;
            float d = c[(y + j) * cw + x + i] - b; s += d * d; } if (s >= best) return Float.MAX_VALUE; }
        return s;
    }

    private static void warp(float[] p, float[] o, int cw, int ch, double[] a, float cx, float cy, float k) {
        for (int y = 0, i = 0; y < ch; y++) for (int x = 0; x < cw; x++, i++) {
            float X = (x - cx) * k, Y = (y - cy) * k, u = (float) (x + a[0] + a[1] * X + a[2] * Y), v = (float) (y + a[3] + a[4] * X + a[5] * Y);
            if (x < EDGES || y < EDGES || x >= cw - EDGES || y >= ch - EDGES || !(u >= EDGES && v >= EDGES && u <= cw - 1 - EDGES && v <= ch - 1 - EDGES)) { o[i] = Float.NaN; continue; }
            int e = Math.min((int) u, cw - 2), f = Math.min((int) v, ch - 2), j = f * cw + e; u -= e; v -= f; o[i] = (1 - v) * ((1 - u) * p[j] + u * p[j + 1]) + v * ((1 - u) * p[j + cw] + u * p[j + cw + 1]);
        }
    }

    private static double[] solve(double[][] g) {
        int n = g.length; for (int i = 0; i < n; i++) g[i][i] *= 1.0001;
        for (int i = 0; i < n; i++) {
            int b = i; for (int j = i + 1; j < n; j++) if (Math.abs(g[j][i]) > Math.abs(g[b][i])) b = j; double[] t = g[i]; g[i] = g[b]; g[b] = t; if (Math.abs(g[i][i]) < 1e-12) return null;
            for (int j = 0; j < n; j++) if (j != i) { double f = g[j][i] / g[i][i]; for (int k = i; k <= n; k++) g[j][k] -= f * g[i][k]; }
        }
        double[] o = new double[n]; for (int i = 0; i < n; i++) o[i] = g[i][n] / g[i][i]; return o;
    }

    // ---------------------------------------------------------------- the photo

    /** acquire.zsl186 and bracket149, when shutter (Long, ns) and ISO (Integer) of the regular frames are found: the ISO for this photo; et() with the same two gives its shutter */
    static Object iso(Object t, Object s) { work(t, s); return s1; }
    static Object et(Object t, Object s) { if (t != t0 || s != s0) work(t, s); return t1; }

    /**
     * acquire.freeze212, right after the photo was planned: the viewfinder's ISO, which says how strong our noise reduction is (212, 242). A photo with a shorter shutter has less light in each of its
     * frames, it is as noisy as one of a darker scene, whose viewfinder ISO is higher by as much; with a longer shutter it is the other way round.
     */
    static synchronized Object noisy(Object v) {
        try {
            if (!(v instanceof Integer) || s1 == s0 || now() - at > 800) return v;
            int i = ((Integer) v).intValue(), n = (int) Math.min(25600, Math.rint((double) i * ((Integer) s1).intValue() / ((Integer) s0).intValue()));
            if (told != at) { told = at; acquire.lg("X96_491 noise reduction as for viewfinder ISO " + n + " (it shows " + i + "): each frame of this photo has other light than usual"); } return Integer.valueOf(n);
        } catch (Throwable t) { return v; }
    }

    private static synchronized void work(Object t, Object s) {
        long n = now(); if (t0 != null && t.equals(t0) && s.equals(s0) && n - at < 800) { t0 = t; s0 = s; return; }          // the same photo is planned again
        t0 = t1 = t; s0 = s1 = s; at = n;
        try {
            Map m = System.getProperties(); int mode = mod.what_now.GetMode;
            if (!acquire.on() || mode != 0 && mode != 1 && mode != 7 || m.get("X96MANUALNS") != null || acquire.vt468() <= LIT || off()) return;
            long e = ((Long) t).longValue(); int i = ((Integer) s).intValue(); Object id = m.get("X96ID"); double blink = blink(m);
            float[] a = scene(seen, n - T0); boolean lies = a[0] == 0 && lies(m), tc = "9".equals(id) || "9".equals(m.get("X96CAM")); long x = tc && a[0] == 0 && !lies ? e : choose(e, i, a, lies, blink, tc || "5".equals(id) ? 3200 : 1600);
            String w = a[0] < 0 ? "not known if something moves" : a[0] > 0 ? String.format(Locale.US, a[3] > 0 ? "movement in the viewfinder, %.0f px in 100 ms, on %.1f %% of the picture" : "something changes in the viewfinder (%.0f), on %.1f %% of the picture", 100 * a[1], 100 * a[2]) : lies ? "nothing moves, the phone lies still" : "nothing moves";
            if (x != e) { t1 = Long.valueOf(x); s1 = Integer.valueOf((int) Math.rint((double) e * i / x)); }
            acquire.lg("X96_490 " + w + ": " + e + " ns ISO " + i + (x == e ? " stay" : " -> " + t1 + " ns ISO " + s1));
        } catch (Throwable f) { t1 = t; s1 = s; acquire.lg("X96_490 shutter stays: " + f); }
    }

    /** one flicker of the lamps (ns). The viewfinder's shutter is a multiple of it, so 20 or 30 ms mean 50 Hz and 16.7 or 25 ms mean 60 Hz; 33.3 and 66.7 ms are only its frame rate, then the last clear one counts */
    private static double blink(Map m) {
        Object v = m.get("X96VET"); double z = v instanceof Long ? ((Long) v).longValue() / 1e7 : 0, k = Math.rint(z * 1.2); boolean ten = z > .9 && Math.abs(z - Math.rint(z)) < .01, eight = z > .8 && Math.abs(z * 1.2 - k) < .01;
        if (ten && !eight) hz60 = false; else if (eight && !ten && k % 4 != 0) hz60 = true; return hz60 ? 1e8 / 12 : 1e7;
    }

    /** the last looks together: {1 something moves / 0 nothing / -1 not known, px per ms, share, 1: it really moves / 0: it only changes (a television, a light)} */
    static float[] scene(float[][] l, long n) {
        int k = 0, on = 0, off = 0, sure = 0; float v = 0, u = 0, s = 0;
        for (; k < l.length && n - l[k][0] < 1300; k++) if (l[k][1] > 0 && k < 4) { on++; s = Math.max(s, l[k][3]); if (l[k][4] > 0) { sure++; v = Math.max(v, l[k][2]); } else u = Math.max(u, l[k][2]); } else if (l[k][1] == 0) off++;
        if (k > 0 && (l[0][1] > 0 || on > 1)) return new float[] {1, sure > 1 ? v : Math.max(u, v), s, sure > 1 ? 1 : 0}; return new float[] {k >= 5 && off == k ? 0 : -1, 0, 0, 0};
    }

    /** the shutter for this scene (ns); e, i: shutter and ISO as planned */
    static long choose(long e, int i, float[] a, boolean lies, double blink, int top) {
        double tet = (double) e * i;
        if (a[0] > 0) {
            double want = Math.max(Math.max(3e6 / Math.max(a[1], .01), e / (a[3] > 0 ? 3.4 : 1.7)), blink);
            if (a[3] == 0) top = Math.min(top, 800);                                 // not sure enough for a noisier photo
            for (int k = Math.max(1, (int) Math.ceil(want / blink - .15)); k * blink <= .8 * e; k++) if (tet / (k * blink) <= top * 1.02) return Math.round(k * blink);
            return e;
        }
        if (a[0] == 0 && i > 400 && e >= 28000000) {
            double x = Math.floor(Math.min(Math.min(lies ? 1e8 : 5e7, tet / 400), e * (lies ? 2 : 1.6)) / blink + .02) * blink; if (x >= 1.2 * e) return Math.round(x);
        }
        return e;
    }

    /** the gyro of the last 1.5 s: does the phone stand or lie? (by hand it turns by 0.01 rad/s and more, up and down) */
    private static boolean lies(Map m) {
        Object o = m.get("X96GYRO205"); if (!(o instanceof pph) || !(((pph) o).b instanceof ppj)) return false; ppj g = (ppj) ((pph) o).b;
        double[] s = new double[3], q = new double[3]; int n = 0; long last = 0;
        synchronized (g) {
            List l = g.a; int z = l.size(); if (z == 0) return false;
            for (int k = 1; k <= z; k++) {
                ppf f = (ppf) l.get(((g.b - k) % z + z) % z); if (f.e <= 0) break; if (last == 0) last = f.e; if (last - f.e > 1500000000L) break;
                float[] v = {f.f, f.g, f.h}; for (int c = 0; c < 3; c++) { s[c] += v[c]; q[c] += v[c] * v[c]; } n++;
            }
        }
        if (n < 60 || Math.abs(android.os.SystemClock.elapsedRealtimeNanos() - last) > 500000000L) return false; double var = 0; for (int c = 0; c < 3; c++) var += q[c] / n - s[c] / n * (s[c] / n); return var < 9e-6;
    }
}
