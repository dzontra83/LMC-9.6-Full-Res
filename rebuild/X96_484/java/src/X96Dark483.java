import android.hardware.camera2.CaptureRequest;
import android.media.Image;
import android.os.Handler;
import android.os.SystemClock;
import android.util.Pair;
import com.google.googlex.gcam.GcamModuleJNI;
import com.google.googlex.gcam.ShotParams;
import java.nio.Buffer;
import java.nio.ByteOrder;
import java.nio.ShortBuffer;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Queue;

/**
 * X96_483: blown lamps in dark places keep their texture in GR1. The first six of the 50 MP frames are taken darker (1/8, 1/8, 1/4, 1/4, 1/2, 1/2 of the light: same shutter time, lower
 * ISO), the rest as before. They come first, and before GCam gets any frame the first eight are looked at: how much of the picture is brighter than the white of the bright frames, than
 * twice that, than four times that. The brightest kind of frame that still holds the lamps becomes GCam's reference frame, and its white the white of the photo (469's switch, pres469).
 * GCam's own merge does the rest: it scales every frame to the reference by its true exposure and leaves out what is blown in the bright ones. The weights are in our merge kernel
 * (glsl/merge483.glsl). Nothing brighter there: a bright frame is the reference and the photo is as before, a little of its light less.
 * X96_484: GCam takes our choice only since then (it wrote "no choice" over it), and it measured the room anew on the dark reference frame, often darker than planned: the native part
 * (native/ae484.c, X96Cfa187.d) lets the choice stand and hands the brightness of the plan on. GCam brightens a frame 26.5 times at most: no reference frame darker than that allows.
 * No dark frames in the burst (GCam plans one itself, a short burst): nothing is held back, the choice is taken back and GCam makes its own, all as in 482.
 * Only in the photo mode, GR1, automatic exposure, dark place (viewfinder over 5 ms x ISO 1000), something blown in the viewfinder, and no dark frame in GCam's own plan (then 470's rule).
 * Off: x96_dark483_off.txt.
 * Locks: acquire.class for everything that touches frames, as in accept150 (X96Hold after it, never the other way round).
 */
public final class X96Dark483 implements Runnable {
    private static final long LIGHT = 5000000000L;      // viewfinder ns x ISO from which 469 / 470 speak of a dark place
    private static final int[] PART = {8, 8, 4, 4, 2, 2};
    private static final int LOOK = PART.length + 2, WHITE = 959, BLACK = 64;

    private static volatile X96Dark483 cur;             // the photo that is prepared or taken; null: nothing of ours in it
    private static volatile long at;                    // the newest viewfinder frame that was looked at: when, and what share of it is blown (millionths)
    private static volatile int blown;
    private static volatile int hook;                   // the native part: 0 not asked yet, 1 there, -1 GCam's library is another one or may not be changed
    private static long asked; private static int taken; // when GCam was given the brightness of the room, and how often it had taken one by then

    private final Thread thread = Thread.currentThread();
    private Object params, gen;                         // GCam's settings of this photo until ours is written into them; its X96GEN150
    private boolean forced, open = true;                // GCam lays all frames on the second one it gets / frames are still held back
    private CaptureRequest[] dark;                      // 1/8, 1/4, 1/2; null: this photo has only regular frames
    private int iso; private long et, until, spent;
    private float room; private double unit, range;     // GCam's plan: measured brightness of the room (0: not known), ns x ISO of its 1 ms, room / white
    private Queue line;                                 // X96Q
    private final ArrayList<png> held = new ArrayList<>(); private final ArrayList<double[]> info = new ArrayList<>();
    private ArrayList<png> out;                         // released, X96Hold does not know yet

    private X96Dark483(Object p) { params = p; }

    private static long now() { return SystemClock.elapsedRealtime(); }
    private static float state(int i) { return Float.intBitsToFloat(X96Cfa187.d(0x485, i, 0)); }
    private static void put(int i, double v) { X96Cfa187.d(0x486, i, Float.floatToRawIntBits((float) v)); }

    /** once per start: GCam's library learns to leave our choice alone, to tell its exposure plans and to take the brightness of a room */
    private static boolean hook() {
        if (hook == 0) synchronized (X96Dark483.class) {
            if (hook == 0) {
                int r = -99; try { long lib = acquire.base469(); if (lib != 0) r = X96Cfa187.d(0x484, lib, 0); } catch (Throwable t) { acquire.lg("X96_484 " + t); }
                acquire.lg(r > 0 ? "X96_484 GCam takes our reference frame and the planned brightness" : "X96_484 GCam's library stays as it is (" + r + "): photos as in 482"); hook = r > 0 ? 1 : -1;
            }
        }
        return hook > 0;
    }

    /** the brightness handed over is for one photo: gone when GCam has taken it, after a while, or with the next burst */
    private static synchronized void told(boolean over) {
        if (asked == 0) return; boolean yes = X96Cfa187.d(0x485, 4, 0) != taken; if (!yes && !over && now() - asked < 5000) return;
        put(1, 0); asked = 0; acquire.lg(yes ? String.format(Locale.US, "X96_484 room as bright as planned: %.1f (GCam measured %.1f on the dark frame)", state(2), state(3)) : "X96_484 GCam did not ask for the planned brightness");
    }
    private static synchronized void ask(double tet, float room) { put(1, 0); taken = X96Cfa187.d(0x485, 4, 0); put(2, room); put(0, tet * .75); put(1, tet * 1.02); asked = now(); }

    // ---------------------------------------------------------------- before the photo

    /** acquire.apply("raw"): GCam measures the light on a viewfinder frame, about five times a second */
    static void look(Object o) {
        try {
            if (!(o instanceof prw) || !acquire.on() || acquire.vt468() <= LIGHT || mod.Fix.Pref.MenuValue("quick_save") != 3) return;
            prw p = (prw) o; int w = p.c(), h = p.b(); if (p.a() != 32 || w < 1000 || w > 4200 || acquire.flag154("x96_dark483_off.txt") || !hook()) return;
            prv l = (prv) p.g().get(0); ShortBuffer s = l.getBuffer().duplicate().order(ByteOrder.nativeOrder()).asShortBuffer(); int st = l.getRowStride() / 2, n = 0, a = 0, b = 0, c = 0, top = 0; short[] r = new short[w];
            for (int y = 16; y < h && y * st + w <= s.capacity(); y += 16) {
                ((Buffer) s).position(y * st); s.get(r);
                for (int x = 0; x + 3 < w; x += 4, n++) {                    // two neighbours of one colour: a single hot photosite does not count
                    int m = Math.max(Math.min(r[x] & 0xffff, r[x + 2] & 0xffff), Math.min(r[x + 1] & 0xffff, r[x + 3] & 0xffff));
                    if (m >= 1000) { a++; if (m > top) top = m; if (m >= 4000) { b++; if (m >= 16000) c++; } }
                }
            }
            if (n > 0) { blown = (int) (1000000L * (top > 4200 ? c : top > 1100 ? b : a) / n); at = now(); }
        } catch (Throwable t) { acquire.lg("X96_483 viewfinder not read: " + t); }
    }

    /** acquire.apply(ShotParams): GCam prepares a photo */
    static void shot(Object p) {
        try {
            synchronized (acquire.class) { X96Dark483 a = cur; cur = null; if (a != null && a.open && !a.held.isEmpty()) a.release("next photo"); }
            if (!(p instanceof ShotParams) || !acquire.on() || mod.Fix.Pref.MenuValue("quick_save") != 3 || acquire.flag154("x96_dark483_off.txt")) return;
            int mode = mod.what_now.GetMode; long t = acquire.vt468(); Map m = System.getProperties();              // 1 photo, 7 opened by another app (0: not known yet), as in X96Hold
            if (mode != 0 && mode != 1 && mode != 7 || t <= LIGHT || m.get("X96MANUALNS") != null || "x".equals(m.get("X96PH469"))) return;
            long old = now() - at;
            if (old > 3000 || blown < 500) { acquire.lg("X96_483 no dark frames: " + (old > 3000 ? "viewfinder not looked at" : blown + " of a million places blown in the viewfinder")); return; }
            if (!hook()) return; ShotParams s = (ShotParams) p; GcamModuleJNI.ShotParams_base_frame_override_index_set(s.a, s, 1); cur = new X96Dark483(s);       // GCam's own -1 comes next and is not taken any more
        } catch (Throwable t) { acquire.lg("X96_483 photo as before: " + t); }
    }

    /** acquire.apply(AeShotParams): GCam plans the exposure, the photo has begun with its settings. Is our choice in them? */
    static void base() {
        X96Dark483 a = cur; if (a == null || a.params == null || a.thread != Thread.currentThread()) return;
        ShotParams p = (ShotParams) a.params; a.params = null;
        try { int i = p.a == 0 ? -9 : X96Cfa187.d(0x487, p.a + 0x154, 0); a.forced = i == 1; if (!a.forced) { cur = null; acquire.lg("X96_484 photo as before, GCam's own reference frame: " + i); } }
        catch (Throwable t) { cur = null; acquire.lg("X96_483 photo as before: " + t); }
    }

    /** end of acquire.zsl186 and of bracket149 without a second exposure: the regular request is built, b still has its values */
    static void plan(CaptureRequest.Builder b, Object time, Object sens) {
        X96Dark483 a = cur; if (a == null || !a.forced || a.dark != null) return;
        try {
            Map m = System.getProperties(); Object n = m.get("X96PSZ"); int all = acquire.he() ? n instanceof Long ? ((Long) n).intValue() : 0 : mod.add.setZSLFrames() + 2;
            long t = ((Long) time).longValue(); int s = ((Integer) sens).intValue();
            if (m.get("X96P2") != null || m.get("X96P2BAD") != null) { acquire.lg("X96_483 no dark frames: GCam plans one itself"); return; }
            if (all < 12 || t > 200000000L || t < 1000000L || s < 50) { acquire.lg("X96_483 no dark frames: " + all + " frames, " + t + " ns, ISO " + s); return; }
            CaptureRequest[] d = new CaptureRequest[3]; StringBuilder l = new StringBuilder();
            for (int k = 0; k < 3; k++) {
                long want = t * s / PART[2 * k]; int i = Math.max(50, s / PART[2 * k]); long e = Math.min(t, want / i);
                b.set(CaptureRequest.SENSOR_EXPOSURE_TIME, Long.valueOf(e)); b.set(CaptureRequest.SENSOR_SENSITIVITY, Integer.valueOf(i)); d[k] = b.build(); l.append("  1/").append(PART[2 * k]).append(": ").append(e).append(" ns ISO ").append(i);
            }
            b.set(CaptureRequest.SENSOR_EXPOSURE_TIME, (Long) time); b.set(CaptureRequest.SENSOR_SENSITIVITY, (Integer) sens);
            int q = 8 + 4 * (X96Cfa187.d(0x485, 5, 0) - 1 & 3); float white = state(q + 1), far = state(q + 2), big = state(q + 3); double u = t * (double) s / 1e6 / white;       // its newest exposure measurement; u: the lowest ISO, 50 or 72
            if (u > 45 && u < 110 && far > 0 && big >= white) { a.unit = u * 1e6; a.room = far; a.range = big / white; }
            a.et = t; a.iso = s; a.until = now() + 20000; a.dark = d;
            acquire.lg("X96_483 blown in the viewfinder: " + blown + " of a million places; two dark frames each," + l + ", regular " + t + " ns ISO " + s + String.format(Locale.US, "; GCam's plan: white %.1f ms, room %.1f ms%s", white, big, a.room > 0 ? "" : ", does not fit"));
        } catch (Throwable t) { acquire.lg("X96_483 no dark frames: " + t); }
    }

    /** acquire.fire150: the burst is put together */
    static void mix(List l) {
        told(true); X96Dark483 a = cur; if (a == null) return;
        if (a.dark == null) { if (a.forced) { a.forced = false; X96Cfa187.d(0x486, 24, 1); } return; }                       // GCam forgets our choice when it comes to it
        a.gen = System.getProperties().get("X96GEN150"); for (int i = 0; i < PART.length && i < l.size(); i++) l.set(i, a.dark[i / 2]);
    }

    /** acquire.apply("noise"): GCam's noise values (S, O) for a frame of ISO_RESULT. Its O for low ISO is far over the measured one; scaled to the bright frames it would make the finished photo too smooth */
    static Object noise(Object o) {
        X96Dark483 a = cur; int i = mod.deeznutz.NoiseMODELer.ISO_RESULT;
        if (a == null || a.dark == null || !(o instanceof Pair[]) || i <= 0 || i * 4 > a.iso * 3 || now() > a.until) return o;
        Pair[] p = (Pair[]) o, r = new Pair[p.length]; double f = Math.sqrt((double) i / a.iso);
        for (int k = 0; k < p.length; k++) r[k] = p[k] == null ? null : new Pair(p[k].first, Double.valueOf(((Double) p[k].second).doubleValue() * f));
        return r;
    }

    // ---------------------------------------------------------------- the frames

    /** acquire.accept150, in place of q.offer(p): one more 50 MP frame is in */
    static void offer(Queue q, png p, Image im) {
        X96Dark483 a = cur;
        if (a == null || !a.forced || !a.open || !a.mine(p)) { q.offer(p); return; }
        a.held.add(p); a.line = q; double[] d = null;
        long t0 = now(); try { d = a.measure(im, p.d()); } catch (Throwable t) { acquire.lg("X96_483 frame not read: " + t); } a.spent += now() - t0;
        a.info.add(d);
        if (a.held.size() == 1) { a.clock(); System.getProperties().put("X96RT272", "X96RT272"); }          // the burst runs: 272 need not send it again after 2 s
        if (a.held.size() >= LOOK) a.release(null);
    }

    /** acquire.accept150, in place of X96Hold.frame(p) */
    static void frame(png p) {
        X96Dark483 a = cur;
        if (a != null && a.out != null) { a.tell(); return; }
        if (a != null && a.open && a.held.contains(p)) return;
        X96Hold.frame(p);
    }

    /** acquire.clear150: the frames of this burst are given back */
    static void clear() {
        X96Dark483 a = cur; if (a == null || a.held.isEmpty()) return;
        if (a.open) for (png p : a.held) p.close();
        a.held.clear(); a.info.clear(); a.out = null; a.open = false;
    }

    private void tell() { ArrayList<png> o = out; out = null; if (o != null) for (png p : o) X96Hold.frame(p); }

    private boolean mine(png p) {
        Object g = System.getProperties().get("X96GEN150"); return g != null && gen == g;
    }

    private void clock() {
        Object h = System.getProperties().get("X96H");
        if (h instanceof Handler) ((Handler) h).postDelayed(this, 1200 + LOOK * (et / 1000000));
    }

    /** a frame is missing: go on with those that are there */
    @Override public void run() { synchronized (acquire.class) { if (cur == this && open && !held.isEmpty()) { release("a frame is missing"); tell(); } } if (!open) told(false); }

    /** what is in a frame: 1 / its light, ISO, mean light and contrast in 10 bit steps of its own, share brighter than the white of the regular frames, than twice that, than four times that */
    private double[] measure(Image im, long ts) {
        Object c = System.getProperties().get("X96CB148"); if (!(c instanceof X96C)) return null;
        Object v = ((X96C) c).meta.get(Long.valueOf(ts)); if (!(v instanceof Pair)) return null;
        Pair g = (Pair) v; double tet = ((Long) g.first).doubleValue() * ((Integer) g.second).intValue(), f = (double) et * iso / tet; int part = f > 5.7 ? 8 : f > 2.8 ? 4 : f > 1.4 ? 2 : 1;
        Image.Plane l = im.getPlanes()[0]; int st = l.getRowStride() / 2, w = Math.min(8160, im.getWidth()), h = Math.min(6128, im.getHeight());
        ShortBuffer s = l.getBuffer().duplicate().order(ByteOrder.nativeOrder()).asShortBuffer(); short[] a = new short[w], b = new short[w];
        int e1 = (int) (BLACK + WHITE / f), e2 = (int) (BLACK + 2 * WHITE / f), e4 = (int) (BLACK + 4 * WHITE / f), cap = 2 * (int) (BLACK + 480 / f); long sum = 0, con = 0; int n = 0, n1 = 0, n2 = 0, n4 = 0;
        for (int y = 16; y + 8 < h && (y + 2) * st + w <= s.capacity(); y += 32) {                   // quad pattern R R G G over G G B B: two of a colour side by side
            ((Buffer) s).position(y * st); s.get(a); ((Buffer) s).position((y + 2) * st); s.get(b);
            for (int x = 0; x + 8 <= w; x += 8, n++) {
                int m = Math.max(Math.min(a[x], a[x + 1]), Math.max(Math.min(a[x + 2], a[x + 3]), Math.min(b[x + 2], b[x + 3]))), q = a[x + 2] + a[x + 3], d = q - a[x + 6] - a[x + 7];
                if (m >= e1) { n1++; if (m >= e2) { n2++; if (m >= e4) n4++; } }
                sum += Math.min(q, cap); con += d * d;
            }
        }
        return n == 0 ? null : new double[] {part, tet, .5 * sum / n - BLACK, (double) con / n, (double) n1 / n, (double) n2 / n, (double) n4 / n, f};
    }

    /** which of the held frames all others are laid on */
    private int choose(StringBuilder l) {
        double ref = 0, need = 1; int k8 = 0; double[] up = new double[3];
        for (double[] d : info) if (d != null && d[0] == 1) ref = Math.max(ref, d[2]);
        for (int i = 0; i < info.size(); i++) {
            double[] d = info.get(i); if (d == null) { l.append(" ?"); continue; }
            double q = ref > 3 ? d[2] * d[7] / ref : 1;                              // the frame's light against its exposure: the camera must have done what its data say
            if (q < .6 || q > 1.7) d[3] = -1;
            l.append(String.format(Locale.US, " 1/%.0f %.2f %.1f", d[0], q, d[3]));
            if (d[0] == 8 && d[3] >= 0) { k8++; for (int j = 0; j < 3; j++) up[j] += d[4 + j]; }
        }
        if (k8 > 0) {
            for (int j = 0; j < 3; j++) up[j] /= k8;
            need = up[0] <= 2e-4 ? 1 : up[1] <= 2e-4 ? 2 : up[2] <= 4e-4 ? 4 : 8;
            l.append(String.format(Locale.US, "; brighter than the regular white %.3f %%, than 2 x %.3f %%, than 4 x %.3f %%", up[0] * 100, up[1] * 100, up[2] * 100));
            double most = room > 0 ? 26.5 / range : 4;                                   // GCam brightens its reference frame 26.5 times at most (max_post_capture_gain)
            if (need > most * 1.15) { l.append(String.format(Locale.US, "; it would be 1/%.0f, but GCam brightens 1/%.1f at most", need, most)); while (need > most * 1.15 && need > 1) need /= 2; }
        }
        for (double c = need; ; c = c == 8 ? 0 : c * 2) {                            // the sharpest of the kind that is needed, else of the next darker one, else any regular one
            int b = -1; for (int i = 0; i < info.size(); i++) { double[] d = info.get(i); if (d != null && d[3] >= 0 && d[0] == (c == 0 ? 1 : c) && (b < 0 || d[3] > info.get(b)[3])) b = i; }
            if (b >= 0 || c == 0) return b;
        }
    }

    private void release(String why) {
        open = false; int b = -1; StringBuilder l = new StringBuilder("X96_483 ").append(why == null ? "" : why + ", ").append(held.size()).append(" frames (light, own light / expected, contrast):");
        try { b = choose(l); } catch (Throwable t) { l.append(' ').append(t); }
        double part = b < 0 || info.get(b) == null ? 1 : info.get(b)[0]; if (b < 0) b = Math.min(1, held.size() - 1);
        out = new ArrayList<>(held); png p = out.remove(b); Map m = System.getProperties();
        out.add(Math.min(1, out.size()), p); X96Cfa187.d(0x486, 24, 0);                                // GCam takes the second frame it gets: ours, and it stays
        if (part > 1) { m.put("X96HL469", "X96HL469"); acquire.pres469(1); if (room > 0) { ask(info.get(b)[1] / unit, room); Object h = m.get("X96H"); if (h instanceof Handler) ((Handler) h).postDelayed(this, 7000); } }
        for (png q : out) line.offer(q);
        held.clear();
        acquire.lg(l.append("; reference: number ").append(b + 1).append(" of the burst, 1/").append((int) part).append(" of the light; looked at in ").append(spent).append(" ms").toString());
    }
}
