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
 * X96_483: blown lamps keep their texture in GR1. Some of the 50 MP frames are taken darker (two each of 1/8, 1/4, 1/2 of the light: same shutter time, lower ISO), the rest as before. They
 * come first, and before GCam gets any frame they are looked at together with two regular ones: how much of the picture is brighter than the white of each kind of frame. The brightest kind
 * that still holds the lamps becomes GCam's reference frame, and its white the white of the photo (469's switch, pres469). GCam's own merge does the rest: it scales every frame to the
 * reference by its true exposure and leaves out what is blown in the bright ones. The weights are in our merge kernel (glsl/merge483.glsl). Nothing brighter there: a bright frame is the
 * reference and the photo is as before, a little of its light less.
 * X96_484: GCam takes our choice only since then (it wrote "no choice" over it), and the brightness of the room comes from its plan when it finds less on the dark frame (native/ae485.c, X96Cfa187.d).
 * No dark frames in the burst (a short burst, a plan without room for them): nothing is held back, the choice is taken back and GCam makes its own, all as in 482.
 * X96_485: also where GCam plans a dark frame itself (kitchen lamps, candles: 470 took all frames down to that one, whether the lamp needed it or not), and in lit rooms in the evening.
 *   Only dark frames that can be used: the darkest may stretch the photo (room / white) to 16, in the dark places of 483 to 20 (GCam's own limits: 9.8 usually, 24 when it keeps highlights).
 *   No dark frame is shorter than one flicker of the lamps (10 ms, 8.3 with 60 Hz): no bands in the reference frame. A blurred frame is not the reference when another kind has a sharp one.
 * X96_486: GCam is told more noise for the dark frames (x 2.5 in HDR+ Enhanced, where 131 halves it, else x 1.5). With too little it took the grain of a dark reference frame for movement and left
 *   the other frames out in small spots: dark and coloured dots in dark walls. Bursts of 8 to 11 frames get dark frames too: two of one kind, 1/4 at most. Off: x96_dark486_off.txt.
 * X96_496: hardly anything blown in the viewfinder (under 500 of a million places) means no dark frames of ours; until now 470 then made all regular frames as dark as GCam's own dark frame, up to a fifth
 *   of the light, for a glint or for nothing. Now they keep their light (few). Off: x96_few496_off.txt.
 * X96_500: after a tap (X96Tap500) the room is planned at least as bright as the viewfinder: the dark frames are chosen for that brightness, and the reference frame gets it.
 * X96_505: also outdoors by day (X96Sky505), when the sky is burnt: the sun behind branches. All frames of such a photo had the light of GCam's plan, and the plan is made on the viewfinder, where the sky is burnt
 *   five times over: on the photo itself GCam found it twice too bright (28 Dec, 1.9 to 2.5 times in three photos with the sun behind trees, 1.0 to 1.2 in 36 others) and could not go back. Now one frame gets 1 / 1.75 of
 *   the light and one 1 / 3, by a shorter shutter. More than 1.2 % of the photo burnt in the regular frames: the first is the reference (over 3 % burnt there too: the second), GCam puts the white of the photo on what
 *   it wants, and the ground is not planned brighter than 12 times that white (native/ae505.c): GCam's tone mapping lifts it by 7 to 10 at most and made up for the rest by brightening everything, sky too.
 *   Less burnt: a regular frame is the reference, as before. Not after a tap and not with faces in the picture: then the ground or the face counts. Off: x96_sky505_off.txt.
 * Only in the photo mode, GR1, automatic exposure, something blown in the viewfinder, and its light over 1.5 ms x ISO 1000 or outdoors.
 * Off: x96_dark483_off.txt; x96_dark485_off.txt: as in 484 (dark places only, 5 ms x ISO 1000, and 470's rule where GCam plans a dark frame itself).
 * Locks: acquire.class for everything that touches frames, as in accept150 (X96Hold after it, never the other way round).
 */
public final class X96Dark483 implements Runnable {
    private static final long DARK = 5000000000L, LIT = 1500000000L;     // viewfinder ns x ISO: over the first 469 / 470 speak of a dark place, over the second it is a room in the evening
    private static final int WHITE = 959, BLACK = 64;
    private static final double SUN = 1.75, GLARE = 3, MOST = 12;           // outdoors: 1 / light of the two dark frames; the ground's exposure against the white's

    private static volatile X96Dark483 cur;             // the photo that is prepared or taken; null: nothing of ours in it
    private static volatile long at;                    // the newest viewfinder frame that was looked at: when, and what share of it is blown (millionths)
    private static volatile int blown;
    private static volatile int few = -1;               // this photo gets no dark frames because so few places are blown (millionths); -1: another reason, or it gets some
    private static volatile int hook;                   // the native part: 0 not asked yet, 1 there, -1 GCam's library is another one or may not be changed
    private static long asked; private static int taken; // when GCam was given the brightness of the room, and how often it had taken one by then

    private final Thread thread = Thread.currentThread();
    private Object params, gen;                         // GCam's settings of this photo until ours is written into them; its X96GEN150
    private boolean forced, open = true;                // GCam lays all frames on the second one it gets / frames are still held back
    private boolean day; private int each = 2;          // outdoors; so many frames of every dark kind
    private double noisy = 1;                           // the noise GCam is told for the dark frames, against its own value for them
    private boolean own; private int lead;              // GCam plans a dark frame itself; HDR+ Enhanced: so many of its own come first
    private long[][] kind; private double[] part;       // {ns, ISO} of the dark frames, the darkest first, none: this photo has only regular ones; 1 / the light of every kind, regular (1) first
    private CaptureRequest[] dark;                      // their requests
    private String why;                                 // why none
    private int iso; private long et, until, spent;     // the regular frames
    private float room; private double unit;            // GCam's plan: measured brightness of the room (0: not known), ns x ISO of its 1 ms
    private Queue line;                                 // X96Q
    private final ArrayList<png> held = new ArrayList<>(); private final ArrayList<Image> pics = new ArrayList<>(); private final ArrayList<double[]> info = new ArrayList<>();       // what measure() found; null: the camera had not told the data of the frame yet
    private ArrayList<png> out;                         // released, X96Hold does not know yet

    private X96Dark483(Object p, boolean outside) { params = p; day = outside; if (outside) each = 1; }

    private static long now() { return SystemClock.elapsedRealtime(); }
    private static float state(int i) { return Float.intBitsToFloat(X96Cfa187.d(0x485, i, 0)); }
    private static void put(int i, double v) { X96Cfa187.d(0x486, i, Float.floatToRawIntBits((float) v)); }
    private static boolean as485() { return acquire.flag154("x96_dark486_off.txt"); }
    private static boolean as484() { return acquire.flag154("x96_dark485_off.txt"); }
    /** no daylight: a dark place, or a room with its lamps on */
    private static boolean dim(long t) { return t > LIT && (t > DARK || !as484()); }

    /** once per start: GCam's library learns to leave our choice alone, to tell its exposure plans and to take the brightness of a room */
    static boolean hook() {
        if (hook == 0) synchronized (X96Dark483.class) {
            if (hook == 0) {
                int r = -99; try { long lib = acquire.base469(); if (lib != 0) r = X96Cfa187.d(0x484, lib, 0); } catch (Throwable t) { acquire.lg("X96_484 " + t); }
                acquire.lg(r > 0 ? "X96_484 GCam takes our reference frame and the planned brightness" : "X96_484 GCam's library stays as it is (" + r + "): photos as in 482"); hook = r > 0 ? 1 : -1;
            }
        }
        return hook > 0;
    }

    /** the brightness handed over is for one photo: gone when GCam has measured its reference frame, after a while, or with the next burst */
    private static synchronized void told(boolean over) {
        if (asked == 0) return; boolean yes = X96Cfa187.d(0x485, 4, 0) != taken; if (!yes && !over && now() - asked < 5000) return;
        float want = state(2), own = state(3); put(1, 0); put(28, 0); asked = 0;
        acquire.lg(!yes ? "X96_484 GCam did not ask for the planned brightness" : String.format(Locale.US, own < want ? "X96_484 room as bright as planned: %.1f (GCam measured %.1f on the dark frame)" : "X96_485 room as GCam measured it on the dark frame, not under %.1f: %.1f", want, own));
    }
    /** GCam's own measurement on the dark frame stays when it is brighter (a television, a lamp switched on since); under 0.9 of the plan it is not believed */
    private static synchronized void ask(double tet, float room, boolean day) { put(1, 0); taken = X96Cfa187.d(0x485, 4, 0); put(2, day ? room * .5 : Math.max(room * .9, X96Tap500.floor)); put(28, day ? MOST : 0); put(0, tet * .75); put(1, tet * 1.02); asked = now(); }

    // ---------------------------------------------------------------- before the photo

    /** outdoors by day, and nothing says that the ground or a face is what counts */
    private static boolean sky(long t) { return !dim(t) && X96Sky505.outside(t) && !X96Tap500.tapped && X96Tap500.faces == 0 && !acquire.flag154(X96Sky505.OFF); }

    /** acquire.apply("raw"): GCam measures the light on a viewfinder frame, about five times a second */
    static void look(Object o) {
        try {
            long t = acquire.vt468(); if (!(o instanceof prw) || !acquire.on() || !dim(t) && !sky(t) || mod.Fix.Pref.MenuValue("quick_save") != 3) return;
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
        few = -1;
        try {
            synchronized (acquire.class) { X96Dark483 a = cur; cur = null; if (a != null && a.open && !a.held.isEmpty()) a.release("next photo"); }
            if (!(p instanceof ShotParams) || !acquire.on() || mod.Fix.Pref.MenuValue("quick_save") != 3 || acquire.flag154("x96_dark483_off.txt")) return;
            int mode = mod.what_now.GetMode; Map m = System.getProperties(); long t = acquire.vt468(); boolean day = sky(t);             // 1 photo, 7 opened by another app (0: not known yet), as in X96Hold
            if (mode != 0 && mode != 1 && mode != 7 || !dim(t) && !day || m.get("X96MANUALNS") != null || "x".equals(m.get("X96PH469"))) return;
            long old = now() - at; int b = blown;
            if (day) acquire.lg("X96_505 outdoors by day (" + X96Sky505.tell(t) + "), " + (old > 3000 ? "sky not looked at" : b + " of a million places burnt in the viewfinder" + (b < 3000 ? ": photo as before" : "")) + " (off: " + X96Sky505.OFF + ")");
            if (day && (old > 3000 || b < 3000)) return;
            if (old > 3000 || b < 500) { if (old <= 3000) few = b; acquire.lg("X96_483 no dark frames: " + (old > 3000 ? "viewfinder not looked at" : b + " of a million places blown in the viewfinder")); return; }
            if (!hook()) return; ShotParams s = (ShotParams) p; GcamModuleJNI.ShotParams_base_frame_override_index_set(s.a, s, 1); cur = new X96Dark483(s, day);       // GCam's own -1 comes next and is not taken any more
        } catch (Throwable t) { acquire.lg("X96_483 photo as before: " + t); }
    }

    /** acquire.apply(AeShotParams): GCam plans the exposure, the photo has begun with its settings. Is our choice in them? */
    static void base() {
        X96Dark483 a = cur; if (a == null || a.params == null || a.thread != Thread.currentThread()) return;
        ShotParams p = (ShotParams) a.params; a.params = null;
        try { int i = p.a == 0 ? -9 : X96Cfa187.d(0x487, p.a + 0x154, 0); a.forced = i == 1; if (!a.forced) { cur = null; acquire.lg("X96_484 photo as before, GCam's own reference frame: " + i); } }
        catch (Throwable t) { cur = null; acquire.lg("X96_483 photo as before: " + t); }
    }

    /** does this photo get dark frames, and which? t, s: shutter and ISO of its regular frames. The first answer stays */
    private boolean fits(long t, int s) {
        if (kind != null) return kind.length > 0 && et == t && iso == s;
        kind = new long[0][]; et = t; iso = s; if (day) return sun(t, s); Map m = System.getProperties(); Object n = m.get("X96PSZ"), v = m.get("X96VET"); int all = acquire.he() ? n instanceof Long ? ((Long) n).intValue() : 0 : X96Mem489.frames() + 2;
        own = m.get("X96P2") != null; boolean mild = own || acquire.vt468() <= DARK;
        if (own && as484() || m.get("X96P2BAD") != null) { why = "GCam plans one itself"; return false; }
        boolean few = all < 12, before = as485(); if (all < (before ? 12 : 8) || t > 200000000L || t < 1000000L || s < 50) { why = all + " frames, " + t + " ns, ISO " + s; return false; }
        int q = 8 + 4 * (X96Cfa187.d(0x485, 5, 0) - 1 & 3); float white = state(q + 1), far = state(q + 2), big = state(q + 3), tap = X96Tap500.floor; if (far > 0 && tap > far) { big *= tap / far; far = tap; } double u = t * (double) s / 1e6 / white, most = 4;       // its newest exposure measurement; u: the lowest ISO, 50 or 72
        if (u > 45 && u < 110 && far > 0 && big >= white) { unit = u * 1e6; room = far; most = (mild ? 14.5 : 18) * white / big; }       // the photo's white is the reference frame's / 1.1, so room / white becomes 16 or 20 at most. GCam stops at 24, and brightens that frame 26.5 times at most
        why = String.format(Locale.US, "GCam's plan: white %.1f ms, room %.1f ms%s", white, big, room > 0 ? "" : ", does not fit");
        double z = v instanceof Long ? ((Long) v).longValue() / 1e7 : 0, blink = Math.abs(z - Math.rint(z)) > .01 && Math.abs(z * 1.2 - Math.rint(z * 1.2)) < .01 ? 1e8 / 12 : 1e7, last = 99;      // the viewfinder's shutter is a multiple of this
        int low = u > 69 && u < 75 ? 72 : 50; ArrayList<long[]> k = new ArrayList<>(); ArrayList<Double> f = new ArrayList<>();
        for (double d = Math.min(mild || few ? 4 : 8, most); d >= 1.5; d /= 2) {
            double want = t * (double) s / d; int i = Math.max(low, (int) (s / d + 1e-6)); double e = Math.min(t, want / i), w = Math.floor(e / blink + .02) * blink;
            if (e < blink * .98) { e = Math.min(t, blink); i = low; } else if (e < blink * 2.9 && w >= .55 * e) { e = Math.min(t, w); i = Math.max(low, (int) Math.rint(want / e)); }
            double g = t * (double) s / (e * i); if (g < 1.48 || g * 1.35 > last) continue; last = g; k.add(new long[] {(long) e, i}); f.add(0, g);
        }
        if (few && k.size() > 1) { long[] a = k.get(0); double g = f.get(f.size() - 1); k.clear(); f.clear(); k.add(a); f.add(g); }
        noisy = before ? 1 : acquire.he() ? 2.5 : 1.5;
        if (k.isEmpty()) { why = "none fits, " + why; return false; }
        part = new double[f.size() + 1]; part[0] = 1; for (int j = 1; j < part.length; j++) part[j] = f.get(j - 1); kind = k.toArray(kind); return true;
    }

    /** the same outdoors. The shutter alone, no lamps are to be thought of; the ISO stays, so GCam's noise values fit */
    private boolean sun(long t, int s) {
        Map m = System.getProperties(); Object n = m.get("X96PSZ"); int all = acquire.he() ? n instanceof Long ? ((Long) n).intValue() : 0 : X96Mem489.frames() + 2; own = m.get("X96P2") != null;
        int q = 8 + 4 * (X96Cfa187.d(0x485, 5, 0) - 1 & 3); float white = state(q + 1), far = state(q + 2); double u = t * (double) s / 1e6 / white;
        why = String.format(Locale.US, "outdoors, GCam's plan: white %.2f ms, ground %.2f ms", white, far);
        if (m.get("X96P2BAD") != null || all < 8 || t > 40000000L || !(u > 45 && u < 110 && far > 0) || t / SUN < 60000) { why += "; " + all + " frames, " + t + " ns, ISO " + s + ": does not fit"; return false; }
        unit = u * 1e6; room = far; boolean two = all >= 12 && t / GLARE >= 60000;
        part = two ? new double[] {1, SUN, GLARE} : new double[] {1, SUN}; kind = two ? new long[][] {{(long) (t / GLARE), s}, {(long) (t / SUN), s}} : new long[][] {{(long) (t / SUN), s}}; return true;
    }

    /** acquire.hl469: t, s are the regular frames of a photo for which GCam plans a dark frame itself. With dark frames of ours they keep the light of the plan (else 470 makes all of them as dark as GCam's) */
    static boolean ours(long t, int s) {
        X96Dark483 a = cur; if (a == null || !a.forced) return false;
        try { return a.fits(t, s); } catch (Throwable x) { a.kind = new long[0][]; a.why = String.valueOf(x); return false; }
    }

    /** acquire.hl469, when 470 is about to make all regular frames (t, s) as dark as GCam's own dark frame: not for a photo in which hardly anything is blown. The viewfinder must have had about as much light
     *  as they get, else it does not tell. "Keep highlights" is on, as in every photo with a dark frame in GCam's plan: the photo shows all that its frames hold */
    static boolean few(long t, int s) {
        int f = few; if (f < 0 || t * (double) s > acquire.vt468() * 1.5 || acquire.flag154("x96_few496_off.txt")) return false;
        if (System.getProperties().put("X96HL469", "X96HL469") == null) acquire.lg("X96_496 only " + f + " of a million places blown in the viewfinder: the regular frames keep their light, " + t + " ns ISO " + s);
        return true;
    }

    /** end of acquire.zsl186 and of bracket149: the regular request is built, b still has its values */
    static void plan(CaptureRequest.Builder b, Object time, Object sens) {
        X96Dark483 a = cur; if (a == null || !a.forced || a.dark != null) return;
        try {
            if (!a.fits(((Long) time).longValue(), ((Integer) sens).intValue())) { acquire.lg("X96_483 no dark frames: " + a.why); return; }
            CaptureRequest[] d = new CaptureRequest[a.kind.length]; StringBuilder l = new StringBuilder();
            for (int k = 0; k < d.length; k++) {
                long[] v = a.kind[k]; b.set(CaptureRequest.SENSOR_EXPOSURE_TIME, Long.valueOf(v[0])); b.set(CaptureRequest.SENSOR_SENSITIVITY, Integer.valueOf((int) v[1])); d[k] = b.build();
                l.append(String.format(Locale.US, "  1/%.1f: ", a.part[d.length - k])).append(v[0]).append(" ns ISO ").append(v[1]);
            }
            b.set(CaptureRequest.SENSOR_EXPOSURE_TIME, (Long) time); b.set(CaptureRequest.SENSOR_SENSITIVITY, (Integer) sens); a.until = now() + 20000; a.dark = d;
            acquire.lg("X96_483 blown in the viewfinder: " + blown + " of a million places; " + (a.day ? "one dark frame each," : "two dark frames each,") + l + ", regular " + a.et + " ns ISO " + a.iso + "; " + a.why + (a.own ? "; it plans a dark frame itself" : "") + (a.noisy == 1 ? "" : "; X96_486 noise of the dark frames x " + a.noisy));
        } catch (Throwable t) { acquire.lg("X96_483 no dark frames: " + t); }
    }

    /** acquire.fire150: the burst is put together */
    static void mix(List l) { mixed(l); X96Tap500.frames(l); }
    private static void mixed(List l) {
        told(true); X96Dark483 a = cur; if (a == null) return;
        if (a.dark == null) { if (a.forced) { a.forced = false; X96Cfa187.d(0x486, 24, 1); } return; }                       // GCam forgets our choice when it comes to it
        int n = l.size(), o = 0; while (o < n && l.get(o) != l.get(n - 1)) o++;                                              // GCam's own dark frame goes first
        a.lead = acquire.he() ? o : 0; a.own |= o > 0; a.gen = System.getProperties().get("X96GEN150"); for (int i = 0; i < a.each * a.dark.length && o + i < n; i++) l.set(o + i, a.dark[i / a.each]);
    }

    /** acquire.apply("noise"): GCam's noise values (S, O) for a frame of ISO_RESULT. Its O for low ISO is far over the measured one; scaled to the bright frames it would make the finished photo too smooth. Both times noisy: see 486 above */
    static Object noise(Object o) {
        X96Dark483 a = cur; int i = mod.deeznutz.NoiseMODELer.ISO_RESULT;
        if (a == null || a.dark == null || !(o instanceof Pair[]) || i <= 0 || i * 4 > a.iso * 3 || now() > a.until) return o;
        Pair[] p = (Pair[]) o, r = new Pair[p.length]; double f = Math.sqrt((double) i / a.iso);
        for (int k = 0; k < p.length; k++) r[k] = p[k] == null ? null : new Pair(a.noisy == 1 ? p[k].first : Double.valueOf(((Double) p[k].first).doubleValue() * a.noisy), Double.valueOf(((Double) p[k].second).doubleValue() * f * a.noisy));
        return r;
    }

    // ---------------------------------------------------------------- the frames

    /** acquire.accept150, in place of q.offer(p): one more 50 MP frame is in */
    static void offer(Queue q, png p, Image im) {
        X96Dark483 a = cur;
        if (a == null || !a.forced || !a.open || !a.mine(p)) { q.offer(p); return; }
        if (a.lead > 0) { a.lead = -1; q.offer(p); return; }                                      // HDR+ Enhanced: GCam's own dark frame is the first it gets, our reference frame the second
        a.held.add(p); a.pics.add(im); a.line = q; a.info.add(a.read(im, p));
        if (a.held.size() == 1) { a.clock(); System.getProperties().put("X96RT272", "X96RT272"); }          // the burst runs: 272 need not send it again after 2 s
        int n = 0; for (png h : a.held) if (!gcams(h)) n++;
        if (n >= a.look()) a.release(null);
    }

    private double[] read(Image im, png p) { long t0 = now(); try { return measure(im, p.d()); } catch (Throwable t) { acquire.lg("X96_483 frame not read: " + t); return null; } finally { spent += now() - t0; } }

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
        a.held.clear(); a.pics.clear(); a.info.clear(); a.out = null; a.open = false;
    }

    private void tell() { ArrayList<png> o = out; out = null; if (o != null) for (png p : o) X96Hold.frame(p); }
    /** so many frames are held back: the dark ones and two regular ones */
    private int look() { return each * dark.length + 2; }

    private boolean mine(png p) { Object g = System.getProperties().get("X96GEN150"); return g != null && gen == g && !gcams(p); }
    /** GCam's own dark frame goes its own way (189); it is known by its time as soon as the camera has told its data, mostly before the frame itself comes */
    private static boolean gcams(png p) { Object u = System.getProperties().get("X96USET189"); return u instanceof Map && ((Map) u).containsKey(Long.valueOf(p.d())); }

    private void clock() {
        Object h = System.getProperties().get("X96H");
        if (h instanceof Handler) ((Handler) h).postDelayed(this, 1200 + look() * (et / 1000000));
    }

    /** a frame is missing: go on with those that are there */
    @Override public void run() { synchronized (acquire.class) { if (cur == this && open && !held.isEmpty()) { release("a frame is missing"); tell(); } } if (!open) told(false); }

    /** what is in a frame: its kind (0 regular, then darker and darker); its light, ns x ISO; mean of the picture in 10 bit steps of its own; contrast of it, in those of a regular frame, noise taken off;
     *  1 / its light; the noise that was taken off; then the share that is brighter than the white of each kind */
    private double[] measure(Image im, long ts) {
        Object c = System.getProperties().get("X96CB148"); if (!(c instanceof X96C)) return null;
        Object v = ((X96C) c).meta.get(Long.valueOf(ts)); if (!(v instanceof Pair)) return null;
        Pair g = (Pair) v; int s = ((Integer) g.second).intValue(), k = 0, n = 0, z = part.length; double tet = ((Long) g.first).doubleValue() * s, f = (double) et * iso / tet;
        int[] over = new int[z], step = new int[z]; for (int j = 0; j < z; j++) { step[j] = (int) Math.min(BLACK + WHITE * part[j] / f, 1015); if (j > 0 && f * f > part[j] * part[j - 1]) k = j; }
        Image.Plane l = im.getPlanes()[0]; int st = l.getRowStride() / 2, w = Math.min(8160, im.getWidth()), h = Math.min(6128, im.getHeight()), cap = 2 * (int) (BLACK + 480 / f); long sum = 0, con = 0;
        ShortBuffer r = l.getBuffer().duplicate().order(ByteOrder.nativeOrder()).asShortBuffer(); short[] a = new short[w], b = new short[w];
        for (int y = 16; y + 8 < h && (y + 2) * st + w <= r.capacity(); y += 32) {                   // quad pattern R R G G over G G B B: two of a colour side by side
            ((Buffer) r).position(y * st); r.get(a); ((Buffer) r).position((y + 2) * st); r.get(b);
            for (int x = 0; x + 8 <= w; x += 8, n++) {
                int m = Math.max(Math.min(a[x], a[x + 1]), Math.max(Math.min(a[x + 2], a[x + 3]), Math.min(b[x + 2], b[x + 3]))), q = Math.min(a[x + 2] + a[x + 3], cap), d = q - Math.min(a[x + 6] + a[x + 7], cap);
                for (int j = 0; j < z && m >= step[j]; j++) over[j]++;
                sum += q; con += d * d;
            }
        }
        if (n == 0) return null; double mean = .5 * sum / n - BLACK, own = 4 * (s / 800.0 * Math.max(mean, 0) + .3 + 1.25e-6 * s * s) * f * f; double[] o = new double[6 + z];
        o[0] = k; o[1] = tet; o[2] = mean; o[3] = con * f * f / n - own; o[4] = f; o[5] = own; for (int j = 0; j < z; j++) o[6 + j] = (double) over[j] / n; return o;
    }

    /** which of the held frames all others are laid on; -1: none can be used */
    private int choose(StringBuilder l) {
        int z = part.length, top = 0, n = 0, k = 0, any = -1; double ref = 0, best = 0; double[] up = new double[z];
        for (double[] d : info) if (d != null && d[0] == 0) ref = Math.max(ref, d[2]);
        for (double[] d : info) {
            if (d == null) { l.append(" ?"); continue; }
            double q = ref > 3 ? d[2] * d[4] / ref : 1;                              // the frame's light against its exposure: the camera must have done what its data say
            l.append(String.format(Locale.US, " 1/%.1f %.2f %.0f", d[4], q, d[3])); if (q < (day ? .75 : .6) || q > (day ? 1.33 : 1.7)) d[0] = -1; else { top = Math.max(top, (int) d[0]); best = Math.max(best, d[3]); }
        }
        for (double[] d : info) if (d != null && d[0] == top) { n++; for (int j = 0; j < z; j++) up[j] += d[6 + j]; }
        l.append("; brighter than the white of"); for (int j = 0; j <= top; j++) l.append(String.format(Locale.US, " 1/%.1f %.3f %%", part[j], 100 * up[j] / Math.max(n, 1)));
        while (k < top && up[k] > (day ? k == 0 ? .012 : .03 : part[k] < 3 ? 2e-4 : 4e-4) * n) k++;             // the brightest kind that holds the lamps, else the darkest there is
        for (int i = 0; i < z; i++) {                                                // the sharpest frame of that kind, else of a darker one, else of a brighter one
            int c = k + i < z ? k + i : z - 1 - i, b = -1; for (int j = 0; j < info.size(); j++) { double[] d = info.get(j); if (d != null && d[0] == c && (b < 0 || d[3] > info.get(b)[3])) b = j; }
            if (b < 0) continue; if (any < 0) any = b;
            if (best <= 3 * info.get(b)[5] || info.get(b)[3] >= .6 * best) return b;
            l.append(String.format(Locale.US, "; 1/%.1f only blurred", part[c]));
        }
        return any;
    }

    private void release(String why) {
        open = false; int b = -1; ArrayList<png> gcams = new ArrayList<>();
        for (int i = held.size() - 1; i >= 0; i--) if (gcams(held.get(i))) { gcams.add(0, held.remove(i)); info.remove(i); pics.remove(i); } else if (info.get(i) == null) info.set(i, read(pics.get(i), held.get(i)));
        pics.clear();
        StringBuilder l = new StringBuilder("X96_483 ").append(why == null ? "" : why + ", ").append(held.size()).append(" frames (light, own light / expected, contrast):");
        try { b = choose(l); } catch (Throwable t) { l.append(' ').append(t); }
        double[] d = b < 0 ? null : info.get(b); boolean darker = d != null && d[0] > 0; if (b < 0) b = held.size() - 1;
        out = new ArrayList<>(held); Map m = System.getProperties(); if (b >= 0) { png p = out.remove(b); out.add(lead < 0 ? 0 : Math.min(1, out.size()), p); }
        out.addAll(0, gcams); X96Cfa187.d(0x486, 24, 0);                                                // GCam takes the second frame it gets (its own dark one not counted): ours, and it stays
        if (!day && (darker || own)) { m.put("X96HL469", "X96HL469"); acquire.pres469(1); }
        if (darker && room > 0) { ask(d[1] / unit, room, day); Object h = m.get("X96H"); if (h instanceof Handler) ((Handler) h).postDelayed(this, 7000); }
        for (png q : out) line.offer(q);
        held.clear();
        acquire.lg(l.append("; reference: number ").append(b + 1).append(" of the burst, ").append(d == null ? "not read" : String.format(Locale.US, "1/%.1f of the light", d[4])).append("; looked at in ").append(spent).append(" ms").toString());
    }
}
