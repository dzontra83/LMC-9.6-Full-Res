import android.hardware.camera2.CaptureRequest;
import android.media.Image;
import android.os.*;
import android.util.Pair;
import com.google.googlex.gcam.*;
import java.nio.*;
import java.util.*;
import java.util.concurrent.*;

/** X96Dark483 with made-up frames: a dark room with a lamp, noise and white level of the 50 MP sensor */
public class Dark483 {
    static boolean loud; static final int W = 2048, H = 1536, ST = 2064 * 2; static int bad, jobs; static final Map P = System.getProperties(); static final Random R = new Random(1);

    static class Frame extends Image {
        final ByteBuffer b = ByteBuffer.allocateDirect(ST * H).order(ByteOrder.nativeOrder());
        @Override public int getWidth() { return W; } @Override public int getHeight() { return H; }
        @Override public Plane[] getPlanes() { return new Plane[] {new Plane() { @Override public ByteBuffer getBuffer() { return b; } @Override public int getRowStride() { return ST; } }}; }
    }

    /** lamp: how bright (x white of a regular frame), size (share of the picture); e: true light of the frame; soft: motion blur in photosites */
    static final Map<String, Frame> made = new LinkedHashMap<>(16, .75f, true) { @Override protected boolean removeEldestEntry(Map.Entry<String, Frame> x) { return size() > 40; } };
    static Frame frame(double lamp, double size, double e, int soft) { return made.computeIfAbsent(lamp + " " + size + " " + (float) e + " " + soft, k -> make(lamp, size, e, soft)); }

    private static Frame make(double lamp, double size, double e, int soft) {
        Frame f = new Frame(); double r = Math.sqrt(size * W * H / Math.PI), S = 1.12 * e, O = e > .9 ? .96 : .3;
        for (int y = 0; y < H; y++) for (int x = 0; x < W; x++) {
            double in = 0, lines = 0; for (int k = 0; k <= soft; k++) { in += Math.hypot(x + k - 1200, y - 700) < r ? 1.0 / (soft + 1) : 0; lines += ((x + k) / 23 & 1) * 30.0 / (soft + 1); } int c = (y >> 1 & 1) * 2 + (x >> 1 & 1);
            double v = (9.4 + lines) * (1 - in) + 959 * lamp * in * (c == 0 ? 1 : c == 3 ? .15 : .7); v *= e; v += R.nextGaussian() * Math.sqrt(S * v + O); f.b.putShort(y * ST + 2 * x, (short) Math.max(0, Math.min(1023, Math.rint(v + 64))));
        }
        return f;
    }

    static void ok(boolean c, String s) { if (!c) { bad++; System.out.println("   WRONG: " + s); } }

    static class Photo {
        final ConcurrentLinkedQueue<png> q = new ConcurrentLinkedQueue<>(); final X96C cb = new X96C(); final Handler h = new Handler(); final Object gen = new Object(); List<CaptureRequest> burst; long ts = 1000 * ++jobs; final List<png> in = new ArrayList<>(); final Map<Long, CaptureRequest> of = new HashMap<>();
        CaptureRequest.Builder b = new CaptureRequest.Builder(); int all;
        /** GCam's settings, the plan, the burst */
        Photo(long et, int iso, boolean blown) {
            for (String k : new String[] {"X96P2", "X96P2BAD", "X96USET189", "X96HL469", "X96RT272"}) P.remove(k); acquire.log.clear(); acquire.patch = -1; X96Hold.got.clear(); GcamModuleJNI.base = -1; view(blown ? .004 : 0, 1023);
            X96Dark483.shot(new ShotParams()); X96Dark483.base(); P.put("X96GEN150", gen); P.put("X96CB148", cb); P.put("X96H", h); X96Dark483.clear(); all = acquire.he ? 20 : mod.add.zsl + 2; if (acquire.he) P.put("X96PSZ", 20L);
            b.et = et; b.iso = iso; if (acquire.he) P.put("X96PSZ", 20L);
        }
        Photo go() { X96Dark483.plan(b, b.et, b.iso); CaptureRequest reg = b.build(); burst = new ArrayList<>(Collections.nCopies(all, reg)); X96Dark483.mix(burst); return this; }
        void in(Image i, CaptureRequest r) { png p = new png(++ts); in.add(p); of.put(ts, r); cb.meta.put(ts, new Pair<>(r.et, r.iso)); X96Dark483.offer(q, p, i); X96Dark483.frame(p); }
        double e(png p) { CaptureRequest r = of.get(p.t); return (double) r.et * r.iso / ((double) b.et * b.iso); }
    }

    /** a viewfinder frame of 4080 x 3072 with a blown share */
    static void view(double share, int white) {
        final int w = 4080, h = 3072, st = 8160; final ByteBuffer b = ByteBuffer.allocateDirect(st * h).order(ByteOrder.nativeOrder()); int n = (int) (h * Math.sqrt(share)), m = (int) (w * Math.sqrt(share));
        for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) b.putShort(y * st + 2 * x, (short) (y < n && x < m ? white : R.nextInt(3000) == 0 ? white : 90));       // and some hot photosites
        X96Dark483.look(new prw() { public int a() { return 32; } public int b() { return h; } public int c() { return w; } public long d() { return 0; } public List g() { return List.of(new prv() { public ByteBuffer getBuffer() { return b; } public int getRowStride() { return st; } }); } });
    }

    static void scene(String name, double lamp, double size, double want, int sharp, boolean he) {
        acquire.he = he; Photo p = new Photo(66666667L, 905, true).go(); ok(GcamModuleJNI.base == 1, name + ": reference not forced"); String b = p.burst.toString();
        ok(p.burst.get(0).iso == 113 && p.burst.get(1).iso == 113 && p.burst.get(2).iso == 226 && p.burst.get(4).iso == 452 && p.burst.get(6).iso == 905 && p.burst.get(0).et == 66666667L && p.b.iso == 905 && p.b.et == 66666667L, name + ": burst " + b);
        for (int i = 0; i < p.all; i++) { CaptureRequest r = p.burst.get(i); if (i == 7) ok(p.q.isEmpty() && X96Hold.got.isEmpty(), name + ": GCam got a frame too early"); p.in(frame(lamp, size, r.iso / 905.0, i % 2 == sharp ? 0 : 9), r); }
        List<png> l = new ArrayList<>(p.q); ok(l.size() == p.all && new HashSet<>(l).size() == p.all, name + ": frames lost"); ok(l.equals(X96Hold.got), name + ": order for GCam's stills differs"); double e = p.e(l.get(1)); int nr = p.in.indexOf(l.get(1));
        ok(Math.abs(e / want - 1) < .02, name + ": reference has " + e + " of the light, wanted " + want); ok(nr % 2 == sharp, name + ": the blurred one of the two"); ok((P.get("X96HL469") != null) == (want < 1) && (acquire.patch == 1) == (want < 1), name + ": white of the photo");
        List<png> rest = new ArrayList<>(l); rest.remove(1); List<png> r2 = new ArrayList<>(p.in); r2.remove(l.get(1)); ok(rest.equals(r2), name + ": order of the others");
        System.out.printf("%-44s %-9s reference: number %d, 1/%.0f of the light%n", name, he ? "HDR+E" : "normal", nr + 1, 1 / e);
    }

    public static void main(String[] a) {
        loud = a.length > 0;
        for (boolean he : new boolean[] {false, true}) {
            scene("lamp 6 x white, 0.3 % of the picture", 6, .003, 1 / 8.0, 0, he); scene("lamp 3 x white", 3, .003, 1 / 4.0, 1, he); scene("lamp 1.7 x white", 1.7, .003, 1 / 2.0, 0, he); scene("nothing over white", .8, .003, 1, 1, he);
            scene("lamp 6 x white, but tiny (0.01 %)", 6, .0001, 1, 0, he); scene("lamp 30 x white", 30, .002, 1 / 8.0, 1, he);
        }
        acquire.he = false;
        // the camera takes one of the dark frames with another light than it says
        { Photo p = new Photo(66666667L, 905, true).go(); for (int i = 0; i < p.all; i++) { CaptureRequest r = p.burst.get(i); p.in(frame(6, .003, i == 0 ? 1 : i == 1 ? 1 / 8.0 : r.iso / 905.0, i == 1 ? 9 : 0), r); } png x = new ArrayList<>(p.q).get(1); ok(p.in.indexOf(x) == 1, "wrongly exposed frame as reference"); System.out.println("first frame wrongly exposed: reference number " + (p.in.indexOf(x) + 1)); }
        { Photo p = new Photo(66666667L, 905, true).go(); for (int i = 0; i < p.all; i++) { CaptureRequest r = p.burst.get(i); p.in(frame(6, .003, 1, 0), r); } png x = new ArrayList<>(p.q).get(1); ok(p.e(x) == 1 && P.get("X96HL469") == null, "all dark frames wrong: " + p.e(x)); System.out.println("all dark frames wrongly exposed: regular frame as reference, photo as before"); }
        // a dark frame gets lost and comes again at the end; the burst stops after five
        { Photo p = new Photo(66666667L, 905, true).go(); List<CaptureRequest> l = new ArrayList<>(p.burst); l.add(l.remove(0)); for (CaptureRequest r : l) p.in(frame(6, .003, r.iso / 905.0, 0), r); List<png> g = new ArrayList<>(p.q); ok(g.size() == 17 && p.of.get(g.get(1).t).iso == 113, "first frame lost"); System.out.println("first frame lost, comes last: reference 1/" + Math.round(1 / p.e(g.get(1)))); }
        { Photo p = new Photo(66666667L, 905, true).go(); for (int i = 0; i < 5; i++) p.in(frame(6, .003, p.burst.get(i).iso / 905.0, 0), p.burst.get(i)); ok(p.q.isEmpty() && p.h.d == 1200 + 8 * 66, "clock " + p.h.d); p.h.r.run(); ok(p.q.size() == 5 && X96Hold.got.equals(new ArrayList<>(p.q)), "frames not released"); p.in(frame(6, .003, 1, 0), p.burst.get(8)); ok(p.q.size() == 6 && X96Hold.got.size() == 6, "later frame"); p.h.r.run(); ok(p.q.size() == 6, "clock twice"); System.out.println("burst stops after five: released by the clock"); }
        // the next photo, the lens closed
        { Photo p = new Photo(66666667L, 905, true).go(); for (int i = 0; i < 3; i++) p.in(frame(6, .003, .125, 0), p.burst.get(i)); X96Dark483.shot(new ShotParams()); ok(p.q.size() == 3, "next photo: held frames go to their own queue"); png late = new png(9); X96Dark483.offer(p.q, late, null); X96Dark483.frame(late); ok(p.q.size() == 4, "late frame of the photo before"); }
        { Photo p = new Photo(66666667L, 905, true).go(); for (int i = 0; i < 3; i++) p.in(frame(6, .003, .125, 0), p.burst.get(i)); X96Dark483.clear(); X96Dark483.clear(); for (png x : p.in) ok(x.closed, "frame not closed"); p.h.r.run(); ok(p.q.isEmpty(), "closed frame handed over"); System.out.println("next photo / lens closed in the middle: ok"); }
        // GCam plans a dark frame itself (469 / 470): no dark frames of ours, its own one passes at once, the sharpest of the first five regular ones is the reference
        for (boolean he : new boolean[] {false, true}) {
            acquire.he = he; Photo p = new Photo(39000000L, 433, true); P.put("X96P2", new Pair<>(1L, 1)); ConcurrentHashMap u = new ConcurrentHashMap(); P.put("X96USET189", u); P.put("X96HL469", "x"); p.go(); ok(p.burst.get(0).iso == 433, "P2: burst changed"); u.put(p.ts + 1, 1L);
            CaptureRequest ultra = new CaptureRequest(); ultra.et = 14900000; ultra.iso = 493; p.in(frame(1, .003, .4, 0), ultra); ok(p.q.size() == 1 && X96Hold.got.size() == 1, "P2: GCam's dark frame held back"); for (int i = 0; i < 16; i++) p.in(frame(1, .003, 1, i == 3 ? 0 : 9), p.burst.get(5));
            List<png> l = new ArrayList<>(p.q); ok(l.size() == 17 && p.in.indexOf(l.get(he ? 1 : 2)) == 4 && P.get("X96HL469") != null, "P2 " + he + ": " + p.in.indexOf(l.get(1)) + " " + p.in.indexOf(l.get(2))); System.out.println("GCam plans a dark frame, " + (he ? "HDR+E" : "normal") + ": reference is regular frame " + p.in.indexOf(l.get(he ? 1 : 2)));
        }
        acquire.he = false;
        // light: ISO floor, short burst, long shutter, manual, daylight, another merge, off file, nothing blown, old look, portrait mode
        { Photo p = new Photo(20000000L, 200, true).go(); CaptureRequest r = p.burst.get(0); ok(r.iso == 50 && r.et == 10000000L && p.burst.get(2).iso == 50 && p.burst.get(2).et == 20000000L, "ISO floor " + r + " " + p.burst.get(2)); System.out.println("ISO 200 / 20 ms: " + p.burst.get(0) + ", " + p.burst.get(2) + ", " + p.burst.get(4)); }
        Object[][] no = {{"no light needed", (Runnable) () -> acquire.vt = 900000000L}, {"manual", (Runnable) () -> P.put("X96MANUALNS", 1L)}, {"GR3", (Runnable) () -> mod.Fix.Pref.merge = 2}, {"off file", (Runnable) () -> acquire.off = true}, {"12 MP", (Runnable) () -> acquire.on = false}, {"portrait", (Runnable) () -> mod.what_now.GetMode = 3}, {"code of 469 not found", (Runnable) () -> P.put("X96PH469", "x")}};
        for (Object[] n : no) {
            ((Runnable) n[1]).run(); Photo p = new Photo(66666667L, 905, true).go(); ok(GcamModuleJNI.base == -1 && p.burst.get(0).iso == 905, n[0] + ": changed"); p.in(null, p.burst.get(0)); ok(p.q.size() == 1 && X96Hold.got.size() == 1, n[0] + ": frame held back");
            acquire.vt = 270000000000L; P.remove("X96MANUALNS"); P.remove("X96PH469"); mod.Fix.Pref.merge = 3; acquire.off = false; acquire.on = true; mod.what_now.GetMode = 0;
        }
        { Photo p = new Photo(66666667L, 905, false).go(); ok(GcamModuleJNI.base == -1 && p.burst.get(0).iso == 905, "nothing blown: changed"); view(.004, 1023); SystemClock.now += 4000; X96Dark483.shot(new ShotParams()); X96Dark483.base(); ok(GcamModuleJNI.base == -1, "old look at the viewfinder"); System.out.println("no dark frames where none belong: ok"); }
        for (int white : new int[] {1023, 4095, 16383}) { view(.0025, white); SystemClock.now += 10; GcamModuleJNI.base = -1; X96Dark483.shot(new ShotParams()); X96Dark483.base(); ok(GcamModuleJNI.base == 1, "white " + white); }
        mod.add.zsl = 8; { Photo p = new Photo(66666667L, 905, true).go(); ok(p.burst.get(0).iso == 905, "short burst"); for (int i = 0; i < 10; i++) p.in(frame(1, .003, 1, i == 4 ? 0 : 9), p.burst.get(0)); ok(new ArrayList<>(p.q).size() == 10 && p.in.indexOf(new ArrayList<>(p.q).get(1)) == 4, "short burst: reference"); } mod.add.zsl = 15;
        { new Photo(250000000L, 905, true).go(); Photo p = new Photo(250000000L, 905, true).go(); ok(p.burst.get(0).iso == 905, "long shutter"); }
        // GCam's noise values
        { Photo p = new Photo(66666667L, 905, true).go(); Pair[] v = {new Pair<>(.0005, 2.4e-6), null}; mod.deeznutz.NoiseMODELer.ISO_RESULT = 113; Pair[] w = (Pair[]) X96Dark483.noise(v); ok(Math.abs((Double) w[0].second / 2.4e-6 - Math.sqrt(113 / 905.0)) < 1e-9 && w[0].first.equals(.0005) && w[1] == null && v[0].second.equals(2.4e-6), "noise of a dark frame");
          mod.deeznutz.NoiseMODELer.ISO_RESULT = 905; ok(X96Dark483.noise(v) == v, "noise of a regular frame"); mod.deeznutz.NoiseMODELer.ISO_RESULT = 113; SystemClock.now += 21000; ok(X96Dark483.noise(v) == v, "noise long after"); ok("s".equals(X96Dark483.noise("s")), "noise: something else"); }
        for (String s : acquire.log) if (s.contains("Exception")) ok(false, s);
        System.out.println(bad == 0 ? "ALL OK" : bad + " WRONG"); System.exit(bad == 0 ? 0 : 1);
    }
}
