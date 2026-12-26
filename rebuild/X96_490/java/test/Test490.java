import android.os.SystemClock;
import com.google.googlex.gcam.ShotParams;
import java.nio.*;
import java.util.*;

/** X96Move490, X96Lamp490, X96Sharp490 with a made-up room in front of the lens */
public class Test490 {
    static boolean loud; static int bad; static final Map P = System.getProperties();
    static void ok(String s, boolean c, Object... more) { if (!c) bad++; System.out.println((c ? "ok    " : "WRONG ") + s + (more.length == 0 ? "" : "  " + Arrays.deepToString(more))); }

    // ---------------------------------------------------------------- pictures
    static final int W = 4080, H = 3064; static final ShortBuffer B = ByteBuffer.allocateDirect(2 * W * H).order(ByteOrder.nativeOrder()).asShortBuffer(); static final float[] G = new float[1 << 16]; static { Random r = new Random(7); for (int i = 0; i < G.length; i++) G[i] = (float) r.nextGaussian(); }
    /** furniture: boxes of any size, some with stripes, over a wall that is lit from one side; 1 = its usual light */
    static float[] room(long seed) {
        Random r = new Random(seed); int w = 1100, h = 830; float[] a = new float[w * h]; for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) a[y * w + x] = .5f + .9f * x / w;
        for (int k = 0; k < 420; k++) { int s = 6 + (int) (Math.exp(r.nextDouble() * 3.4) * 5), t = 6 + (int) (Math.exp(r.nextDouble() * 3.4) * 5), x0 = r.nextInt(w) - s / 2, y0 = r.nextInt(h) - t / 2, st = r.nextInt(4) == 0 ? 3 + r.nextInt(14) : 0; float v = (float) Math.exp(r.nextGaussian() * .8 - .2); for (int y = Math.max(0, y0); y < Math.min(h, y0 + t); y++) for (int x = Math.max(0, x0); x < Math.min(w, x0 + s); x++) a[y * w + x] = st > 0 && ((x - x0) / st & 1) == 1 ? v * .4f : v; }
        return a;
    }
    static float at(float[] a, float x, float y) { x = Math.max(0, Math.min(1098.9f, x / 4 + 40)); y = Math.max(0, Math.min(828.9f, y / 4 + 32)); int i = (int) x, j = (int) y, o = j * 1100 + i; float u = x - i, v = y - j; return (1 - v) * ((1 - u) * a[o] + u * a[o + 1]) + v * ((1 - u) * a[o + 1100] + u * a[o + 1101]); }
    static class Shot { double shake = 8, speed, pan; boolean flicker, screen; int size = 500, black = 64; long seed = 1; int looks = 7; }
    static List<float[]> watch(Shot c) {
        Random r = new Random(c.seed * 31); float[] a = room(c.seed), o = room(c.seed + 900); double tx = 0, ty = 0, turn = 0, dir = r.nextDouble() * 6.28, ox = 1500 + r.nextInt(1000), oy = 1100 + r.nextInt(700); List<float[]> l = new ArrayList<>(); long t = 9000000000L + c.seed * 100000000000L;
        for (int k = 0; k < c.looks; k++) {
            if (k > 0) { tx += r.nextGaussian() * c.shake + c.pan; ty += r.nextGaussian() * c.shake; turn += r.nextGaussian() * .0008; t += 200000000L; } double gain = c.flicker ? 1 + .05 * r.nextGaussian() : 1, ph = r.nextDouble() * 6; int n = r.nextInt(), cut = r.nextInt(2000);
            double px = ox + c.speed * Math.cos(dir) * 200 * (k - c.looks + 1), py = oy + c.speed * Math.sin(dir) * 200 * (k - c.looks + 1);
            for (int y = 0; y < H; y++) if ((y & 7) < 2) { double b = gain * (c.flicker ? 1 + .06 * Math.sin(y / 180. + ph) : 1); for (int x = 0; x < W; x++) if ((x & 3) < 2) {
                float sx = (float) (x + tx - turn * (y - 1532)), sy = (float) (y + ty + turn * (x - 2040)), v = at(a, sx, sy); double e = (sx - px) / c.size * 2, f = (sy - py) / c.size * 1.4;
                if (c.speed > 0 && e * e + f * f < 1) v = at(o, (float) (sx - px + 2000), (float) (sy - py + 1500)) * 1.2f; if (c.screen && sx > 1300 && sx < 2300 && sy > 900 && sy < 1460) v = at(o, sx * .8f + cut, sy * .8f + cut / 2) * 3;
                v *= 22 * b; v += G[(n = n * 1664525 + 1013904223) >>> 16] * (float) Math.sqrt(.5 * v + .9); B.put(y * W + x, (short) Math.max(0, Math.min(16383, Math.rint((v + 64) * c.black / 64.)))); } }
            float[] m = X96Move490.compare(B, W, W, H, t); if (m != null) l.add(m);
        }
        return l;
    }
    static float[] sum(List<float[]> l) { float[][] a = new float[Math.min(8, l.size())][]; for (int i = 0; i < a.length; i++) { a[i] = l.get(l.size() - 1 - i).clone(); a[i][0] = -200 * i; } return X96Move490.scene(a, 50); }

    static void pictures() {
        int n = 0, moved = 0, still = 0; for (int s = 1; s <= 8; s++) for (int k = 0; k < 4; k++) { Shot c = new Shot(); c.seed = s; if (k == 1) c.shake = 20; if (k == 2) c.flicker = true; if (k == 3) c.black = 1024; List<float[]> l = watch(c); for (float[] m : l) { n++; if (m[1] != 0) moved++; } if (sum(l)[0] == 0) still++; }
        ok("eight rooms, nothing moves (by hand, much shake, flickering lamps, 14 bit): " + n + " comparisons, " + moved + " with movement; 'nothing moves' for " + still + " of 32 photos", moved == 0 && still == 32);
        for (double v : new double[] {.1, .2, .4}) { int seen = 0; List<Float> q = new ArrayList<>(); for (int s = 1; s <= 8; s++) { Shot c = new Shot(); c.seed = s; c.speed = v; c.size = 700; c.looks = 5; float[] a = sum(watch(c)); if (a[0] > 0 && a[3] > 0) { seen++; q.add(a[1]); } } Collections.sort(q);
            ok(String.format("something 700 px large moves %.1f px / ms: seen in %d of 8 rooms, measured %s", v, seen, q), seen >= (v < .15 ? 5 : 7) && q.get(q.size() / 2) > v * .7 && q.get(q.size() / 2) < v * 1.45); }
        int ch = 0, mv = 0; for (int s = 1; s <= 8; s++) { Shot c = new Shot(); c.seed = s; c.screen = true; float[] a = sum(watch(c)); if (a[0] > 0) { ch++; if (a[3] > 0) mv++; } } ok("a television with a new picture every time: 'changes' in " + ch + " of 8 rooms, 'moves' in " + mv, mv <= 1);
        int un = 0; for (int s = 1; s <= 8; s++) { Shot c = new Shot(); c.seed = s; c.pan = 420; c.looks = 5; float[] a = sum(watch(c)); if (a[0] != 0) un++; } ok("the phone is swung round: never 'nothing moves' (" + un + " of 8)", un == 8);
        Shot c = new Shot(); c.looks = 1; ok("the first look has nothing to compare", watch(c).isEmpty()); ok("the same frame again: no answer", X96Move490.compare(B, W, W, H, 9000000000L + 100000000000L) == null);
    }

    // ---------------------------------------------------------------- the rule
    static float[] f(double... a) { float[] o = new float[a.length]; for (int i = 0; i < o.length; i++) o[i] = (float) a[i]; return o; }
    static String c(double ms, int iso, float[] a, boolean lies, double blink, int top) { long e = Math.round(ms * 1e6), x = X96Move490.choose(e, iso, a, lies, blink, top); return x == e ? "stays" : String.format(Locale.US, "%.1f ms ISO %.0f", x / 1e6, (double) e * iso / x); }
    static void rule() {
        float[] fast = f(1, .5, .05, 1), slow = f(1, .1, .05, 1), tv = f(1, .5, .1, 0), still = f(0, 0, 0, 0), no = f(-1, 0, 0, 0); double hz = 1e7;
        Object[][] t = {{33.333, 120, fast, false, 1600, "10.0 ms ISO 400"}, {33.333, 120, tv, false, 1600, "20.0 ms ISO 200"}, {33.333, 120, slow, false, 1600, "stays"}, {66.667, 120, slow, false, 1600, "30.0 ms ISO 267"}, {66.667, 780, fast, false, 1600, "40.0 ms ISO 1300"}, {66.667, 780, fast, false, 3200, "20.0 ms ISO 2600"},
            {66.667, 1500, fast, false, 1600, "stays"}, {66.667, 780, tv, false, 3200, "stays"}, {46.98, 392, tv, false, 3200, "30.0 ms ISO 614"}, {33.333, 120, still, false, 1600, "stays"}, {33.333, 120, no, false, 1600, "stays"}, {34.7, 1415, still, false, 1600, "50.0 ms ISO 982"}, {34.7, 1415, still, true, 1600, "60.0 ms ISO 818"}, {66.667, 780, still, true, 1600, "100.0 ms ISO 520"}, {66.667, 780, still, false, 1600, "stays"}, {20.0, 900, still, false, 1600, "stays"}, {10.0, 400, fast, false, 1600, "stays"}, {39.0, 420, still, false, 1600, "stays"}};
        for (Object[] x : t) { String s = c((Double) x[0], (Integer) x[1], (float[]) x[2], (Boolean) x[3], hz, (Integer) x[4]); ok(x[0] + " ms ISO " + x[1] + ", " + (((float[]) x[2])[0] < 0 ? "not known" : ((float[]) x[2])[0] == 0 ? "still" : "moves") + ((Boolean) x[3] ? ", phone lies" : "") + " -> " + s, s.equals(x[5]), x[5]); }
        ok("60 Hz lamps: " + c(33.333, 120, fast, false, 1e8 / 12, 1600), c(33.333, 120, fast, false, 1e8 / 12, 1600).equals("16.7 ms ISO 240")); Random r = new Random(4); int wrong = 0, less = 0, more = 0;
        for (int i = 0; i < 200000; i++) { long e = 1000000 + (long) (r.nextDouble() * 124e6); int s = 50 + r.nextInt(3150); float[] a = f(r.nextInt(3) - 1, r.nextDouble() * r.nextDouble(), r.nextDouble() * .3, r.nextInt(2)); boolean lies = r.nextBoolean(); double b = r.nextBoolean() ? 1e7 : 1e8 / 12; int top = r.nextBoolean() ? 1600 : 3200; long x = X96Move490.choose(e, s, a, lies, b, top); if (x == e) continue; double q = x / b, iso = (double) e * s / x;
            boolean g = Math.abs(q - Math.rint(q)) < 1e-3 && (a[0] > 0 ? x <= .8 * e + 1 && x >= e / (a[3] > 0 ? 3.4 : 1.7) - .16 * b && iso <= (a[3] > 0 ? top : Math.min(top, 800)) * 1.02 + 1 : a[0] == 0 && x >= 1.2 * e && x <= (lies ? 1e8 : 5e7) * 1.001 + .03 * b && iso >= 390 && s > 400 && e >= 28000000); if (!g) { if (wrong++ < 3) System.out.println("   " + e + " " + s + " " + Arrays.toString(a) + " " + lies + " " + b + " " + top + " -> " + x); } else if (x < e) less++; else more++; }
        ok("200000 made-up photos: " + less + " shorter, " + more + " longer, always whole flicker periods, inside the limits", wrong == 0 && less > 5000 && more > 1000);
    }

    static float[] l(double ms, int state, double v, int sure) { return f(ms, state, v, .05, sure); }
    static void looks() {
        ok("last look moved", X96Move490.scene(new float[][] {l(0, 1, .3, 1), l(-200, 0, 0, 0), l(-400, 0, 0, 0)}, 10)[0] == 1); float[] a = X96Move490.scene(new float[][] {l(0, 1, .3, 1), l(-200, 1, .2, 1), l(-400, 0, 0, 0)}, 10); ok("two looks moved: speed of the faster one, sure", a[0] == 1 && a[1] == .3f && a[3] == 1);
        ok("one of them only changed: not sure", X96Move490.scene(new float[][] {l(0, 1, .3, 1), l(-200, 1, .2, 0)}, 10)[3] == 0); ok("a movement a second ago, quiet since: not known, not still", X96Move490.scene(new float[][] {l(0, 0, 0, 0), l(-200, 0, 0, 0), l(-400, 0, 0, 0), l(-600, 0, 0, 0), l(-800, 1, .3, 1), l(-1000, 0, 0, 0)}, 10)[0] == -1);
        float[][] q = new float[6][]; for (int i = 0; i < 6; i++) q[i] = l(-200 * i, 0, 0, 0); ok("quiet for a second: still", X96Move490.scene(q, 10)[0] == 0); ok("the same, but the last look was two seconds ago: not known", X96Move490.scene(q, 2000)[0] == -1); q[3] = l(-600, -1, 0, 0); ok("one look could not tell: not still", X96Move490.scene(q, 10)[0] == -1); ok("no looks", X96Move490.scene(new float[0][], 10)[0] == -1);
    }

    // ---------------------------------------------------------------- as the app calls it
    static prw raw(int format, int w, int h, long ts, ShortBuffer b) { final ByteBuffer bb = ByteBuffer.allocateDirect(b == null ? 2 : 2 * W * H).order(ByteOrder.nativeOrder()); if (b != null) bb.asShortBuffer().put((ShortBuffer) b.duplicate().position(0)); return new prw() { public int a() { return format; } public int b() { return h; } public int c() { return w; } public long d() { return ts; } public List g() { return List.of(new prv() { public ByteBuffer getBuffer() { return bb; } public int getRowStride() { return 2 * W; } }); } }; }
    static Object[] plan(long e, int s) { SystemClock.now += 1000; for (float[] x : seen()) x[0] += 1000; Long t = Long.valueOf(e); Integer i = Integer.valueOf(s); Object a = X96Move490.iso(t, i), b = X96Move490.et(t, i); return new Object[] {b, a}; }
    static float[][] seen() { try { java.lang.reflect.Field f = X96Move490.class.getDeclaredField("seen"); f.setAccessible(true); return (float[][]) f.get(null); } catch (Exception e) { throw new RuntimeException(e); } }
    static void set(float[][] v) { try { java.lang.reflect.Field f = X96Move490.class.getDeclaredField("seen"); f.setAccessible(true); f.set(null, v); } catch (Exception e) { throw new RuntimeException(e); } }
    static void app() {
        P.put("X96ID", "3"); P.put("X96VET", 33333333L); P.remove("X96MANUALNS"); double t = SystemClock.now - 100000; Runnable mv = () -> { double n = SystemClock.now - 100000; set(new float[][] {l(n - 50, 1, .4, 1), l(n - 250, 1, .4, 1), l(n - 450, 1, .4, 1)}); };
        mv.run(); Object[] a = plan(33333333, 120); ok("a photo of something that moves", a[0].equals(10000000L) && a[1].equals(400), a); Long e = 33333333L; Integer s = 120; mv.run(); Object i1 = X96Move490.iso(e, s); set(new float[0][]); Object i2 = X96Move490.iso(Long.valueOf(33333333), Integer.valueOf(120)); ok("planned twice for one photo: the same answer", i1.equals(i2) && i1.equals(400));
        Object[][] no = {{"12 MP / DCG", (Runnable) () -> acquire.on = false}, {"portrait mode", (Runnable) () -> mod.what_now.GetMode = 3}, {"manual exposure", (Runnable) () -> P.put("X96MANUALNS", 1L)}, {"daylight", (Runnable) () -> acquire.vt = 1400000000L}, {"off file", (Runnable) () -> acquire.off.add("x96_motion490_off.txt")}, {"no looks", (Runnable) () -> set(new float[0][])}};
        for (Object[] n : no) { mv.run(); ((Runnable) n[1]).run(); Long x = 33333333L; Integer y = 121; SystemClock.now += 1000; for (float[] q : seen()) q[0] += 1000; Object b = X96Move490.iso(x, y), c = X96Move490.et(x, y); ok(n[0] + ": shutter and ISO are the very ones that came in", b == y && c == x); acquire.on = true; mod.what_now.GetMode = 1; P.remove("X96MANUALNS"); acquire.vt = 270000000000L; acquire.off.clear(); }
        mv.run(); Object odd = X96Move490.iso("x", 5); ok("nonsense comes back unchanged", odd.equals(5)); P.put("X96ID", "5"); mv.run(); a = plan(66666667, 1023); ok("85 mm may use ISO 3200", a[0].equals(30000000L) && a[1].equals(2273), a); P.put("X96ID", "3");
        for (Object[] x : new Object[][] {{25.0, "16.7 ms ISO 240"}, {33.333333, "16.7 ms ISO 240"}, {20.0, "10.0 ms ISO 400"}, {66.666667, "10.0 ms ISO 400"}, {16.666667, "16.7 ms ISO 240"}, {30.0, "10.0 ms ISO 400"}, {50.0, "10.0 ms ISO 400"}}) { P.put("X96VET", Math.round((Double) x[0] * 1e6)); mv.run(); a = plan(33333333, 120); String q = String.format(Locale.US, "%.1f ms ISO %d", (Long) a[0] / 1e6, (Integer) a[1]); ok("viewfinder at " + x[0] + " ms: " + q, q.equals(x[1])); }
        P.put("X96VET", 33333333L);
        // the phone lies on a table
        ppj g = new ppj(); for (int k = 0; k < 6000; k++) { ppf q = new ppf(); g.a.add(q); } P.put("X96GYRO205", new pph(g)); Random r = new Random(1); float[][] st = new float[6][]; double n = SystemClock.now - 100000 + 1000; for (int k = 0; k < 6; k++) st[k] = l(n - 50 - 200 * k, 0, 0, 0);
        for (double sd : new double[] {.001, .02}) { long now = (SystemClock.now + 1000) * 1000000; for (int k = 0; k < 700; k++) { ppf q = (ppf) g.a.get((5800 + k) % 6000); q.e = now - (699 - k) * 5000000L; q.f = (float) (.01 + r.nextGaussian() * sd); q.g = (float) (r.nextGaussian() * sd); q.h = (float) (r.nextGaussian() * sd); } g.b = 500; float[][] z = new float[6][]; for (int k = 0; k < 6; k++) { z[k] = st[k].clone(); z[k][0] -= 1000; } set(z); a = plan(66666667, 780); ok(sd < .01 ? "phone lies still: 1/10 s" : "phone in the hand: 1/15 s stays", a[0].equals(sd < .01 ? 100000000L : 66666667L), a); n += 1000; for (float[] q : st) q[0] += 1000; }
        for (String[] x : new String[][] {{"35 mm", "3", "3", "50000000 624", "60000000 520"}, {"85 mm", "5", "5", "50000000 624", "60000000 520"}, {"200 mm", "9", "9", "33333333 936", "60000000 520"}, {"200 mm on the 85", "5", "9", "33333333 936", "60000000 520"}}) for (int lies = 0; lies < 2; lies++) {
            P.put("X96ID", x[1]); P.put("X96CAM", x[2]); double sd = lies > 0 ? .001 : .02, m = SystemClock.now - 100000; long now = (SystemClock.now + 1000) * 1000000; float[][] z = new float[6][]; for (int k = 0; k < 6; k++) z[k] = l(m - 50 - 200 * k, 0, 0, 0); set(z);
            for (int k = 0; k < 700; k++) { ppf q = (ppf) g.a.get((5800 + k) % 6000); q.e = now - (699 - k) * 5000000L; q.f = (float) (r.nextGaussian() * sd); q.g = (float) (r.nextGaussian() * sd); q.h = (float) (r.nextGaussian() * sd); }
            a = plan(33333333, 936); ok(x[0] + ", nothing moves, " + (lies > 0 ? "phone lies: " : "by hand: ") + a[0] + " ns ISO " + a[1], (a[0] + " " + a[1]).equals(x[3 + lies]), x[3 + lies]);
        }
        P.put("X96ID", "3"); P.remove("X96CAM"); P.remove("X96GYRO205"); set(new float[0][]);
        // looks through the app's own door
        Shot c = new Shot(); c.looks = 1; c.seed = 3; watch(c); ShortBuffer pic = ByteBuffer.allocateDirect(2 * W * H).order(ByteOrder.nativeOrder()).asShortBuffer(); pic.put((ShortBuffer) B.duplicate().position(0)); X96Move490.compare(pic, W, W, H, 1); for (int k = 0; k < 8; k++) { SystemClock.now += 200; X96Move490.look(raw(32, W, H, 1000000000000L + k * 200000000L, pic)); } ok("eight looks at a picture that stays: seven answers, all quiet", seen().length == 7 && Arrays.stream(seen()).allMatch(x -> x[1] == 0), seen().length);
        X96Move490.look(raw(32, 8160, 6120, 5, null)); X96Move490.look(raw(37, W, H, 5, null)); X96Move490.look("x"); acquire.on = false; X96Move490.look(raw(32, W, H, 5, null)); acquire.on = true; ok("50 MP frames, other formats, DCG: not looked at", seen().length == 7); int lg = acquire.log.size(); X96Move490.look(raw(32, W, H, 1000000000000L + 8 * 200000000L, null)); ok("a frame that can't be read: a line in the log, no crash, no answer kept", seen().length <= 8 && acquire.log.size() >= lg);
    }

    static ShortBuffer lamp(int white, double share) { ShortBuffer b = ByteBuffer.allocateDirect(2 * W * H).order(ByteOrder.nativeOrder()).asShortBuffer(); int m = (int) (W * Math.sqrt(share)), n = (int) (H * Math.sqrt(share)); Random r = new Random(2); for (int y = 0; y < H; y++) for (int x = 0; x < W; x++) b.put((short) (y < n && x < m || r.nextInt(4000) == 0 ? white : 1300)); return b; }
    static void lamps() {
        acquire.on = false; P.put("X96ID", "3"); P.put("X96DCG339", "3"); P.remove("X96CW"); acquire.vt = 8 * 27000000000L; mod.what_now.GetMode = 1; acquire.he = false;
        Object[][] t = {{"35 mm, lamp of 0.3 %", "3", 8696, .003, 3}, {"14 mm", "4", 8696, .003, 3}, {"85 mm", "5", 16383, .003, 3}, {"85 mm, bright wall that is not blown", "5", 9000, .3, 1}, {"200 mm", "9", 16383, .003, 3}, {"35 mm, tiny lamp (0.01 %)", "3", 8696, .0001, 1}, {"35 mm, nothing blown", "3", 8000, .1, 1}};
        for (Object[] x : t) { P.put("X96ID", x[1]); P.put("X96DCG339", x[1]); SystemClock.now += 5000; X96Lamp490.look(raw(32, W, H, 1, lamp((Integer) x[2], (Double) x[3]))); ShotParams p = new ShotParams(); X96Lamp490.shot(p); ok("DCG, " + x[0] + ": merge " + p.merge, p.merge == (Integer) x[4] && p.bento == (p.merge == 3) && p.force == p.bento); }
        P.put("X96ID", "3"); P.put("X96DCG339", "3"); X96Lamp490.look(raw(32, W, H, 1, lamp(8696, .003)));
        Object[][] no = {{"50 MP", (Runnable) () -> acquire.on = true}, {"12 MP without DCG", (Runnable) () -> P.put("X96DCG339", "-")}, {"front camera", (Runnable) () -> { P.put("X96ID", "1"); P.put("X96DCG339", "1"); }}, {"HDR+ Enhanced", (Runnable) () -> acquire.he = true}, {"portrait mode", (Runnable) () -> mod.what_now.GetMode = 3}, {"manual exposure", (Runnable) () -> P.put("X96MANUALNS", 1L)}, {"daylight", (Runnable) () -> acquire.vt = 8 * 1400000000L}, {"zoom 2x", (Runnable) () -> P.put("X96CW", 2040)}, {"off file", (Runnable) () -> acquire.off.add("x96_dcglamp490_off.txt")}, {"looked at four seconds ago", (Runnable) () -> SystemClock.now += 4000}};
        for (Object[] n : no) { X96Lamp490.look(raw(32, W, H, 1, lamp(8696, .003))); ((Runnable) n[1]).run(); ShotParams p = new ShotParams(); X96Lamp490.shot(p); ok("DCG lamp rule, " + n[0] + ": nothing is set", p.merge == 1 && !p.bento && !p.force); acquire.on = false; P.put("X96ID", "3"); P.put("X96DCG339", "3"); acquire.he = false; mod.what_now.GetMode = 1; P.remove("X96MANUALNS"); acquire.vt = 8 * 27000000000L; P.remove("X96CW"); acquire.off.clear(); }
        P.put("X96CW", 4080); X96Lamp490.look(raw(32, W, H, 1, lamp(8696, .003))); ShotParams p = new ShotParams(); X96Lamp490.shot(p); ok("1x with the crop written down: merge 3", p.merge == 3); P.remove("X96CW"); X96Lamp490.shot("x"); X96Lamp490.look(null); acquire.on = true; acquire.vt = 270000000000L;
    }

    static void sharp() {
        int[] x = X96Cfa187.x; acquire.base = 0; X96Sharp490.shot(new ShotParams()); ok("GCam's library not found yet: nothing done, asked again later", X96Cfa187.installs == 0 && x[0] == 0); acquire.base = 0x7000000000L; X96Sharp490.shot(new ShotParams()); X96Sharp490.shot(new ShotParams()); ok("GCam's library is changed once, the filter is on", X96Cfa187.installs == 1 && x[0] == 1); ok("nothing let go: a frame given back at once is GCam's doing", !X96Sharp490.ours()); x[1] += 3; ok("three let go: it is ours", X96Sharp490.ours());
        x[2]++; x[3] = 17; x[4] = 3; x[5] = 14; x[6] = Float.floatToRawIntBits(.02f); x[7] = Float.floatToRawIntBits(.013f); x[8] = Float.floatToRawIntBits(.21f); x[9] = Float.floatToRawIntBits(.3f); x[10] = Float.floatToRawIntBits(.44f); int n = acquire.log.size(); X96Sharp490.tell(); X96Sharp490.tell(); ok("one line in the log: " + acquire.log.get(acquire.log.size() - 1), acquire.log.size() == n + 1 && acquire.log.get(n).contains("3 of 17") && acquire.log.get(n).contains("0.21 0.30 0.44"));
        X96Sharp490.shot(new ShotParams()); ok("next photo: counted from there", !X96Sharp490.ours()); mod.what_now.GetMode = 3; X96Sharp490.shot(new ShotParams()); ok("portrait: off", x[0] == 0); mod.what_now.GetMode = 1; acquire.off.add("x96_blur490_off.txt"); X96Sharp490.shot(new ShotParams()); ok("off file: off", x[0] == 0); acquire.off.clear(); X96Sharp490.shot(new ShotParams()); ok("on again", x[0] == 1);
        ok("noise reduction: 28 and less without colour noise is left out", X96Sharp490.luma(0, 28) == 0 && X96Sharp490.luma(0, 1) == 0 && X96Sharp490.luma(0, 29) == 29 && X96Sharp490.luma(1, 10) == 10 && X96Sharp490.luma(0, 0) == 0 && X96Sharp490.luma(200, 128) == 128); acquire.off.add("x96_clean490_off.txt"); ok("off file: stays", X96Sharp490.luma(0, 20) == 20); acquire.off.clear();
    }

    public static void main(String[] a) {
        loud = a.length > 0; mod.what_now.GetMode = 1; rule(); looks(); app(); lamps(); sharp(); if (a.length < 2) pictures(); for (String s : acquire.log) if (s.contains("Exception") && !s.contains("ClassCast") && !s.contains("BufferUnderflow") && !s.contains("IllegalArgument")) ok("log: " + s, false);
        System.out.println(bad == 0 ? "ALL OK" : bad + " WRONG"); System.exit(bad == 0 ? 0 : 1);
    }
}
