import android.hardware.camera2.CaptureRequest;
import android.media.Image;
import android.os.*;
import android.util.Pair;
import com.google.googlex.gcam.*;
import java.nio.*;
import java.util.*;
import java.util.concurrent.*;

/** X96Dark483 (as of 485) in the order in which GCam calls it, with made-up frames: a room with a lamp, noise and white level of the 50 MP sensor */
public class Dark486 {
    static boolean loud; static final int W = 2048, H = 1536, ST = 2064 * 2; static int bad, jobs; static final Map P = System.getProperties(); static final Random R = new Random(1); static double range = 2; static int base;       // room / white in GCam's plan; the choice GCam's own copy of the settings has
    static final String OFF483 = "x96_dark483_off.txt", OFF485 = "x96_dark485_off.txt", OFF486 = "x96_dark486_off.txt";

    static class Frame extends Image {
        final ByteBuffer b = ByteBuffer.allocateDirect(ST * H).order(ByteOrder.nativeOrder());
        @Override public int getWidth() { return W; } @Override public int getHeight() { return H; }
        @Override public Plane[] getPlanes() { return new Plane[] {new Plane() { @Override public ByteBuffer getBuffer() { return b; } @Override public int getRowStride() { return ST; } }}; }
    }

    /** lamp: how bright (x white of a regular frame), size (share of the picture); e: true light of the frame, iso: its noise; soft: motion blur in photosites */
    static final Map<String, Frame> made = new LinkedHashMap<>(16, .75f, true) { @Override protected boolean removeEldestEntry(Map.Entry<String, Frame> x) { return size() > 60; } };
    static Frame frame(double lamp, double size, double e, int iso, int soft) { return made.computeIfAbsent(lamp + " " + size + " " + (float) e + " " + iso + " " + soft, k -> make(lamp, size, e, iso, soft)); }
    private static Frame make(double lamp, double size, double e, int iso, int soft) {
        Frame f = new Frame(); double r = Math.sqrt(size * W * H / Math.PI), S = iso / 800.0, O = .3 + 1.25e-6 * iso * iso;
        for (int y = 0; y < H; y++) for (int x = 0; x < W; x++) {
            double in = 0, lines = 0; for (int k = 0; k <= soft; k++) { in += Math.hypot(x + k - 1200, y - 700) < r ? 1.0 / (soft + 1) : 0; lines += ((x + k) / 23 & 1) * 30.0 / (soft + 1); } int c = (y >> 1 & 1) * 2 + (x >> 1 & 1);
            double v = (9.4 + lines) * (1 - in) + 959 * lamp * in * (c == 0 ? 1 : c == 3 ? .15 : .7); v *= e; v += R.nextGaussian() * Math.sqrt(S * v + O); f.b.putShort(y * ST + 2 * x, (short) Math.max(0, Math.min(1023, Math.rint(v + 64))));
        }
        return f;
    }

    static void ok(boolean c, String s) { if (!c) { bad++; System.out.println("   WRONG: " + s); } }
    static boolean logged(String s) { synchronized (acquire.log) { return acquire.log.stream().anyMatch(x -> x.contains(s)); } }

    /** GCam prepares a photo: its settings, our hook, "no choice" written over it, the copy the photo works with; another measurement of the viewfinder in between; the plan */
    static void begin(long et, int iso, int min) {
        ShotParams p = new ShotParams(); X96Dark483.base(); X96Dark483.shot(p); GcamModuleJNI.kept = X96Cfa187.there; GcamModuleJNI.ShotParams_base_frame_override_index_set(p.a, p, -1); base = ShotParams.memory.get(p.a); X96Dark483.base();
        double w = et * (double) iso / 1e6 / min * 1.002; X96Cfa187.plan(w * 1.4, w * .9, 5e3, w * 3); X96Cfa187.plan(w * 1.24, w, w * range * 1.24, w * range);
    }

    /** own: GCam plans a dark frame itself; its request goes first, in the normal mode its frame is known by its time */
    static int heAll = 20;
    static class Photo {
        final ConcurrentLinkedQueue<png> q = new ConcurrentLinkedQueue<>(); final X96C cb = new X96C(); final Handler h = new Handler(); final Object gen = new Object(); List<CaptureRequest> burst; long ts = 1000 * ++jobs; final List<png> in = new ArrayList<>(); final Map<Long, CaptureRequest> of = new HashMap<>();
        CaptureRequest.Builder b = new CaptureRequest.Builder(); int all; final boolean own; CaptureRequest gcams; final ConcurrentHashMap uset = new ConcurrentHashMap(); Boolean ours; final long pet; final int piso;
        Photo(long et, int iso, boolean blown) { this(et, iso, blown, false); }
        Photo(long et, int iso, boolean blown, boolean own) {
            this.own = own; pet = et; piso = iso; for (String k : new String[] {"X96P2", "X96P2BAD", "X96USET189", "X96HL469", "X96RT272"}) P.remove(k); acquire.log.clear(); acquire.patch = -1; X96Hold.got.clear(); view(blown ? .004 : 0, 1023);
            begin(et, iso, 50); P.put("X96GEN150", gen); P.put("X96CB148", cb); P.put("X96H", h); X96Dark483.clear(); all = acquire.he ? heAll : mod.add.zsl + 2; if (acquire.he) P.put("X96PSZ", (long) heAll); b.et = et; b.iso = iso;
            if (own) { P.put("X96P2", new Pair<>(1L, 1)); if (!acquire.he) P.put("X96USET189", uset); gcams = new CaptureRequest(); gcams.et = 8000000L; gcams.iso = Math.max(50, (int) (et * iso / 3 / 8000000L)); }
        }
        /** the exposure is made (470 asks first), the burst is put together */
        Photo go() {
            ours = X96Dark483.ours(b.et, b.iso); ok(ours == X96Dark483.ours(b.et, b.iso), "asked twice, two answers"); if (own && !ours) { b.et = b.et * 3 / 4; b.iso = Math.max(50, b.iso / 2); P.put("X96HL469", "470"); } long et = b.et; int iso = b.iso;
            X96Dark483.plan(b, b.et, b.iso); ok(b.et == et && b.iso == iso, "the regular request was changed"); CaptureRequest reg = b.build(); burst = new ArrayList<>(Collections.nCopies(all, reg)); if (own) burst.set(0, gcams); X96Dark483.mix(burst); return this;
        }
        void in(Image i, CaptureRequest r) { png p = new png(++ts); in.add(p); of.put(ts, r); cb.meta.put(ts, new Pair<>(r.et, r.iso)); if (r == gcams && !acquire.he) uset.put(ts, ts); X96Dark483.offer(q, p, i); X96Dark483.frame(p); }
        int jobTs() { return (int) ts; } void late(Image i, CaptureRequest r) { png p = new png(++ts); in.add(p); of.put(ts, r); X96Dark483.offer(q, p, i); X96Dark483.frame(p); }
        double e(png p) { return e(of.get(p.t)); } double e(CaptureRequest r) { return (double) r.et * r.iso / ((double) b.et * b.iso); }
        int darks() { int n = 0; for (CaptureRequest r : burst) if (r != gcams && e(r) < .8) n++; return n; }
        List<png> mine() { List<png> l = new ArrayList<>(q); if (own && !acquire.he) l.removeIf(p -> of.get(p.t) == gcams); return l; }
        /** the whole burst comes in; soft: which frames of ours are blurred, by how much */
        Photo take(double lamp, double size, java.util.function.IntUnaryOperator soft) { int n = 0; for (CaptureRequest r : burst) in(frame(lamp, size, e(r), r.iso, r == gcams ? 0 : soft.applyAsInt(n++)), r); return this; }
        png ref() { List<png> l = new ArrayList<>(acquire.he || !own ? q : mine()); return l.get(1); }
    }

    /** a viewfinder frame of 4080 x 3072 with a blown share */
    static void view(double share, int white) {
        final int w = 4080, h = 3072, st = 8160; final ByteBuffer b = ByteBuffer.allocateDirect(st * h).order(ByteOrder.nativeOrder()); int n = (int) (h * Math.sqrt(share)), m = (int) (w * Math.sqrt(share));
        for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) b.putShort(y * st + 2 * x, (short) (y < n && x < m ? white : R.nextInt(3000) == 0 ? white : 90));       // and some hot photosites
        X96Dark483.look(new prw() { public int a() { return 32; } public int b() { return h; } public int c() { return w; } public long d() { return 0; } public List g() { return List.of(new prv() { public ByteBuffer getBuffer() { return b; } public int getRowStride() { return st; } }); } });
    }

    /** one photo from the press to the measured reference frame. kinds: the dark frames that must be in it, shutter ms / ISO; want: 1 / light of the reference */
    static void scene(String name, long et, int iso, boolean own, String kinds, double lamp, double size, double want, int sharp) {
        boolean he = acquire.he; Photo p = new Photo(et, iso, true, own).go(); ok(base == 1, name + ": reference not forced"); ok(p.ours && p.b.et == et && p.b.iso == iso, name + ": regular frames darker than planned"); int o = own ? 1 : 0; StringBuilder k = new StringBuilder();
        ok(!own || p.burst.get(0) == p.gcams, name + ": GCam's own dark frame is gone"); for (int i = o; i < p.all; i += 2) { CaptureRequest r = p.burst.get(i); if (p.e(r) > .8) break; ok(p.burst.get(i + 1) == r, name + ": not two alike"); k.append(k.length() > 0 ? " " : "").append(Math.round(r.et / 1e5) / 10.0).append('/').append(r.iso); }
        ok(k.toString().equals(kinds), name + ": dark frames " + k + ", wanted " + kinds); int d = p.darks(), mine = 0; for (int i = o + d; i < p.all; i++) ok(p.burst.get(i).et == et && p.burst.get(i).iso == iso, name + ": regular frame " + i + " " + p.burst.get(i));
        for (int i = 0; i < p.all; i++) { CaptureRequest r = p.burst.get(i); if (i < o + d + 2) ok(p.q.size() == Math.min(i, o), name + ": GCam got a frame too early, " + p.q.size()); p.in(frame(lamp, size, p.e(r), r.iso, r == p.gcams || mine % 2 == sharp ? 0 : 9), r); if (r != p.gcams) mine++; }
        List<png> l = new ArrayList<>(p.q); ok(l.size() == p.all && new HashSet<>(l).size() == p.all, name + ": frames lost"); ok(l.equals(X96Hold.got), name + ": order for GCam's stills differs"); ok(!own || p.of.get(l.get(0).t) == p.gcams, name + ": GCam's own dark frame is not its first");
        png x = p.ref(); double e = p.e(x); int nr = p.in.indexOf(x) - o; ok(Math.abs(e * want - 1) < .03, name + ": reference 1/" + 1 / e + " of the light, wanted 1/" + want); ok(nr % 2 == sharp, name + ": the blurred one of the two"); ok((P.get("X96HL469") != null) == (want > 1 || own) && (acquire.patch == 1) == (want > 1 || own), name + ": white of the photo");
        ok(X96Cfa187.choice(base) == 1 && base == 1, name + ": GCam does not take our frame"); double tet = e * et * iso / 5e7, far = et * (double) iso / 5e7 * 1.002 * range * 1.24, own1 = far * .4, r = X96Cfa187.reference(tet, own1); ok(want == 1 ? r == own1 : Math.abs(r / far / .9 - 1) < 1e-5, name + ": room " + r + ", plan " + far);
        ok(X96Cfa187.reference(tet, far * 1.7) == far * 1.7, name + ": a brighter room is not taken as measured"); ok(X96Cfa187.reference(tet * 2, own1) == own1 && X96Cfa187.reference(tet / 2, own1) == own1 && X96Cfa187.reference(.044, own1) == own1, name + ": another frame got the brightness"); X96Cfa187.reference(tet, own1);
        if (want > 1) { ok(p.h.d == 7000, "clock for the room " + p.h.d); int n = acquire.log.size(); p.h.r.run(); ok(X96Cfa187.reference(tet, own1) == own1 && acquire.log.size() == n + 1 && acquire.log.get(n).contains("as bright as planned"), name + ": brightness still handed out " + acquire.log.subList(n, acquire.log.size())); }
        List<png> rest = new ArrayList<>(l); rest.remove(x); List<png> r2 = new ArrayList<>(p.in); r2.remove(x); ok(rest.equals(r2), name + ": order of the others");
        System.out.printf("%-56s %-7s dark: %-20s reference: number %d, 1/%.1f of the light%n", name, he ? "HDR+E" : "normal", k, nr + 1, 1 / e);
    }

    /** no dark frames of ours: the burst as it was, every frame goes on at once, GCam chooses (unless it had chosen before) */
    static void none(String name, Photo p, String why) {
        ok(!p.ours && p.darks() == 0, name + ": burst changed " + p.burst); ok(why == null ? !logged("X96_483 no dark frames") : logged(why), name + ": log " + acquire.log); for (int i = 0; i < p.all; i++) { p.in(null, p.burst.get(i)); ok(p.q.size() == i + 1 && X96Hold.got.size() == i + 1, name + ": frame held back"); }
        ok(new ArrayList<>(p.q).equals(p.in) && X96Cfa187.f(1) == 0 && X96Cfa187.choice(base) == -1 && (P.get("X96HL469") != null) == p.own && acquire.patch == -1, name + ": not as before"); System.out.println(name + ": as before, GCam chooses");
    }

    public static void main(String[] a) {
        loud = a.length > 0; final long T = 66666667L; P.put("X96VET", 29999993L);
        for (boolean he : new boolean[] {false, true}) {
            acquire.he = he; range = 2; String K = "66.7/113 66.7/226 66.7/452";
            // dark places as in 483 / 484
            scene("lamp 6 x white, 0.3 % of the picture", T, 905, false, K, 6, .003, 8, 0); scene("lamp 3 x white", T, 905, false, K, 3, .003, 4, 1); scene("lamp 1.7 x white", T, 905, false, K, 1.7, .003, 2, 0); scene("nothing over white", T, 905, false, K, .8, .003, 1, 1);
            scene("lamp 6 x white, but tiny (0.01 %)", T, 905, false, K, 6, .0001, 1, 0); scene("lamp 30 x white", T, 905, false, K, 30, .002, 8, 1);
            // GCam plans a dark frame itself: the kitchen of 25 Dec 22:04
            acquire.vt = 24300000000L; range = 2.93; K = "33.3/69 33.3/139"; for (double[] q : new double[][] {{30, 4}, {3, 4}, {1.7, 2}, {.8, 1}}) scene("GCam plans one, lamp " + q[0] + " x white", 33333333L, 278, true, K, q[0], .003, q[1], (int) q[1] & 1);
            acquire.vt = 77500000000L; range = 4.23; scene("GCam plans one, 85 mm", 60914008L, 428, true, "60.9/124 60.9/249", 30, .003, 3.45, 1); acquire.vt = 7900000000L; range = 2.6; scene("GCam plans one, ISO 115", 33333333L, 115, true, "19.2/50 33.3/57", 30, .003, 4, 0);
            range = 5.5; scene("GCam plans one, dark against the lamp", 33333333L, 278, true, "33.3/105", 30, .003, 2.65, 0);
            // lit rooms, with and without a dark frame of GCam's
            for (boolean own : new boolean[] {true, false}) {
                String w = own ? ", GCam plans one" : ""; acquire.vt = 3400000000L; range = 3.77; scene("lit room, 24 ms ISO 50" + w, 24000000L, 50, own, "10.0/50", 30, .02, 2.4, 1); scene("lit room, nothing over white" + w, 24000000L, 50, own, "10.0/50", .8, .02, 1, 0);
                acquire.vt = 1780000000L; range = 2.43; scene("lit room, 20.7 ms ISO 50" + w, 20731590L, 50, own, "10.0/50", 1.6, .003, 2.073, 0); acquire.vt = 4620000000L; range = 1.97; scene("lit room, 33.3 ms ISO 68" + w, 33333333L, 68, own, "10.0/57 20.0/57", 30, .003, 3.98, 1); scene("lit room, lamp 1.5 x white" + w, 33333333L, 68, own, "10.0/57 20.0/57", 1.5, .003, 1.99, 0);
            }
            acquire.vt = 3400000000L; range = 2; P.put("X96VET", 16666666L); scene("lit room, 60 Hz", 24000000L, 50, false, "8.3/50 8.3/72", 30, .003, 2.88, 1); P.put("X96VET", 33333333L); scene("lit room, 60 Hz, viewfinder 33 ms", 24000000L, 50, false, "8.3/50 8.3/72", 30, .003, 2.88, 1); P.put("X96VET", 49999957L); scene("lit room, viewfinder 50 ms", 24000000L, 50, false, "10.0/50", 30, .003, 2.4, 1); P.put("X96VET", 29999993L);
            none("lit room, 12 ms ISO 50" + (he ? ", HDR+E" : ""), new Photo(12000000L, 50, true, true).go(), "none fits"); none("daylight" + (he ? ", HDR+E" : ""), day(new Runnable() { public void run() { acquire.vt = 1400000000L; } }), null);
            // off file of 485: as in 484
            acquire.off.add(OFF485); acquire.vt = 24300000000L; none("off file, GCam plans one" + (he ? ", HDR+E" : ""), new Photo(33333333L, 278, true, true).go(), "GCam plans one itself"); none("off file, lit room" + (he ? ", HDR+E" : ""), day(() -> acquire.vt = 3400000000L), null); acquire.vt = 270000000000L; range = 2; scene("off file, dark place", T, 905, false, "66.7/113 66.7/226 66.7/452", 6, .003, 8, 0); acquire.off.clear();
        }
        acquire.he = false; acquire.vt = 270000000000L;
        // how far a photo is stretched: the wider GCam's plan, the brighter the darkest frame
        for (double[] q : new double[][] {{2, 8, 6}, {2.6, 6.94, 6}, {3.3, 5.48, 4}, {4.3, 4.19, 4}, {6.3, 2.86, 2}, {8, 2.25, 2}, {11.5, 1.565, 2}, {18, 1, 0}, {0, 4, 4}}) {
            range = q[0]; Photo p = new Photo(T, 905, true); if (range == 0) X96Cfa187.plan(1, 2, 3, 4); p.go(); ok(p.darks() == q[2], "range " + range + ": " + p.darks() + " dark frames"); if (q[2] == 0) { ok(X96Cfa187.state[24] == 1 && logged("none fits"), "range " + range); System.out.println("room / white in the plan 18: no dark frames"); X96Cfa187.choice(1); continue; } p.take(6, .003, i -> 0); double e = p.e(p.ref()); ok(Math.abs(e * q[1] - 1) < .02, "range " + range + ": 1/" + 1 / e);
            double tet = e * T * 905 / 5e7, own = 777; ok((X96Cfa187.reference(tet, own) == own) == (range == 0), "range " + range + ": room"); System.out.printf("room / white in the plan %4.1f%s: %d dark frames, reference 1/%.1f of the light, room %s%n", range, range == 0 ? " (plan does not fit)" : "", p.darks(), 1 / e, range == 0 ? "as GCam measures it" : "as planned");
        }
        range = 2;
        // the frames of the kind that is needed are all blurred: a sharp one of another kind; flat pictures and small differences do not count
        { Photo p = new Photo(T, 905, true).go().take(6, .003, i -> i < 2 ? 40 : 0); double e = p.e(p.ref()); ok(Math.abs(e * 4 - 1) < .02 && logged("only blurred"), "blurred 1/8 frames: 1/" + 1 / e); System.out.println("both 1/8 frames blurred: reference 1/" + Math.round(1 / e)); }
        { Photo p = new Photo(T, 905, true).go().take(1.7, .003, i -> i == 4 || i == 5 ? 40 : 0); double e = p.e(p.ref()); ok(Math.abs(e * 4 - 1) < .02, "blurred 1/2 frames: 1/" + 1 / e); System.out.println("both 1/2 frames blurred: reference 1/" + Math.round(1 / e)); }
        { Photo p = new Photo(T, 905, true).go().take(6, .003, i -> 40); double e = p.e(p.ref()); ok(Math.abs(e * 8 - 1) < .02, "all blurred: 1/" + 1 / e); System.out.println("all blurred: reference 1/" + Math.round(1 / e)); }
        { Photo p = new Photo(T, 905, true).go().take(6, .003, i -> i < 2 ? 4 : 0); double e = p.e(p.ref()); ok(Math.abs(e * 8 - 1) < .02, "slightly blurred 1/8 frames: 1/" + 1 / e); System.out.println("1/8 frames slightly soft: reference 1/" + Math.round(1 / e)); }
        // a lens with ISO 72 as its lowest; the brightness is not asked for (GCam took another frame): gone after a while, not for the next photo
        { Photo p = new Photo(30000000L, 1200, true); X96Cfa187.plan(1, 30000000L * 1200.0 / 72e6, 900, 700); p.go().take(3, .003, i -> 0); double e = p.e(p.ref()); ok(Math.abs(e * 4 - 1) < .02, "ISO 72: 1/" + 1 / e);
          double tet = e * 30000000L * 1200 / 72e6; p.h.r.run(); ok(X96Cfa187.f(1) > 0, "brightness taken back too early"); ok(X96Cfa187.reference(tet, 5) == 900 * .9f, "ISO 72: room"); p = new Photo(30000000L, 300, true); X96Cfa187.plan(1, 30000000L * 300.0 / 72e6, 900, 300); p.go(); for (CaptureRequest r : p.burst) ok(r.iso >= 72 && r.et >= 10000000L, "ISO 72: " + r); p = new Photo(20000000L, 150, true); X96Cfa187.plan(1, 20000000L * 150.0 / 72e6, 900, 100); p.go(); ok(p.burst.get(0).iso == 72 && p.burst.get(0).et == 10000000L, "ISO 72 at the floor: " + p.burst.get(0)); System.out.println("lens with ISO 72: room as planned, dark frames " + p.burst.get(0) + ", " + p.burst.get(2)); X96Dark483.clear(); }
        { Photo p = new Photo(T, 905, true).go().take(6, .003, i -> 0); p.h.r.run(); ok(X96Cfa187.f(1) > 0, "taken back too early"); SystemClock.now += 7000; p.h.r.run(); ok(X96Cfa187.f(1) == 0 && acquire.log.get(acquire.log.size() - 1).contains("did not ask"), "not taken back");
          new Photo(T, 905, true); ok(X96Cfa187.f(1) == 0, "next photo"); System.out.println("brightness not asked for: taken back"); }
        // a photo without our dark frames that never gets to the reference frame, then one with: that one keeps its own
        { mod.add.zsl = 5; new Photo(39000000L, 433, true, true).go(); mod.add.zsl = 15; ok(X96Cfa187.state[24] == 1, "short burst: not told"); Photo p = new Photo(T, 905, true).go().take(6, .003, i -> 0); ok(X96Cfa187.choice(base) == 1, "after a photo that was given up"); System.out.println("after a photo that was given up: ours"); }
        // the exposure is another one in the end than 470 was told: no dark frames
        { Photo p = new Photo(33333333L, 278, true, true); ok(X96Dark483.ours(33333333L, 278), "ours"); X96Dark483.plan(p.b, 33333333L, 200); List<CaptureRequest> l = new ArrayList<>(Collections.nCopies(17, p.b.build())); X96Dark483.mix(l); ok(l.get(0).iso == 278 && X96Cfa187.choice(1) == -1, "other exposure"); System.out.println("another exposure than announced: as before"); }
        // GCam's own choice (another way of taking a photo), its library not the expected one: photos as before
        { ShotParams s = new ShotParams(); acquire.log.clear(); view(.004, 1023); X96Dark483.shot(s); GcamModuleJNI.ShotParams_base_frame_override_index_set(s.a, s, 4); X96Dark483.base(); CaptureRequest.Builder b = new CaptureRequest.Builder(); b.et = T; b.iso = 905; ok(!X96Dark483.ours(T, 905), "GCam's own choice: 470"); X96Dark483.plan(b, b.et, b.iso); List<CaptureRequest> l = new ArrayList<>(Collections.nCopies(17, b.build())); X96Dark483.mix(l);
          ok(l.get(0).iso == 905 && logged("own reference frame: 4"), "GCam's own choice " + acquire.log); System.out.println("GCam chooses itself: as before"); }
        // the camera takes one of the dark frames with another light than it says; no frame can be read
        { Photo p = new Photo(T, 905, true).go(); for (int i = 0; i < p.all; i++) { CaptureRequest r = p.burst.get(i); p.in(frame(6, .003, i == 0 ? 1 : p.e(r), r.iso, i == 1 ? 9 : 0), r); } ok(p.in.indexOf(p.ref()) == 1, "wrongly exposed frame as reference"); System.out.println("first frame wrongly exposed: reference number " + (p.in.indexOf(p.ref()) + 1)); }
        { Photo p = new Photo(T, 905, true).go(); for (int i = 0; i < p.all; i++) { CaptureRequest r = p.burst.get(i); p.in(frame(6, .003, 1, 905, 0), r); } ok(p.e(p.ref()) == 1 && P.get("X96HL469") == null, "all dark frames wrong: " + p.e(p.ref())); System.out.println("all dark frames wrongly exposed: regular frame as reference, photo as before"); }
        { Photo p = new Photo(T, 905, true).go(); for (int i = 0; i < p.all; i++) p.in(null, p.burst.get(i)); ok(p.e(p.ref()) == 1 && P.get("X96HL469") == null && p.q.size() == 17, "no frame readable: " + p.e(p.ref())); System.out.println("no frame can be read: regular frame as reference"); }
        // the camera tells the data of its frames a little late: read again before the choice
        { Photo p = new Photo(T, 905, true).go(); Map<Long, Object> later = new HashMap<>(); for (int i = 0; i < p.all; i++) { CaptureRequest r = p.burst.get(i); p.cb.meta.putAll(later); later.clear(); later.put(p.ts + 1, new Pair<>(r.et, r.iso)); if (i != 7) p.late(frame(6, .003, p.e(r), r.iso, i == 0 ? 9 : 0), r); else { p.cb.meta.putAll(later); later.clear(); p.late(frame(6, .003, p.e(r), r.iso, 0), r); } }
          ok(p.in.indexOf(p.ref()) == 1 && p.q.size() == 17 && logged("reference: number 2"), "late data: " + p.in.indexOf(p.ref())); System.out.println("camera data late: reference number " + (p.in.indexOf(p.ref()) + 1)); }
        // a dark frame gets lost and comes again at the end; the burst stops after five
        { Photo p = new Photo(T, 905, true).go(); List<CaptureRequest> l = new ArrayList<>(p.burst); l.add(l.remove(0)); for (CaptureRequest r : l) p.in(frame(6, .003, p.e(r), r.iso, 0), r); List<png> g = new ArrayList<>(p.q); ok(g.size() == 17 && p.of.get(g.get(1).t).iso == 113, "first frame lost"); System.out.println("first frame lost, comes last: reference 1/" + Math.round(1 / p.e(g.get(1)))); }
        { Photo p = new Photo(T, 905, true).go(); for (int i = 0; i < 5; i++) p.in(frame(6, .003, p.e(p.burst.get(i)), p.burst.get(i).iso, 0), p.burst.get(i)); ok(p.q.isEmpty() && p.h.d == 1200 + 8 * 66, "clock " + p.h.d); p.h.r.run(); ok(p.q.size() == 5 && X96Hold.got.equals(new ArrayList<>(p.q)), "frames not released"); p.in(frame(6, .003, 1, 905, 0), p.burst.get(8)); ok(p.q.size() == 6 && X96Hold.got.size() == 6, "later frame"); p.h.r.run(); ok(p.q.size() == 6, "clock twice"); System.out.println("burst stops after five: released by the clock"); }
        // HDR+ Enhanced, GCam's own dark frame gets lost: our first dark one goes in its place, the reference stays GCam's second
        { acquire.he = true; acquire.vt = 24300000000L; Photo p = new Photo(33333333L, 278, true, true).go(); for (int i = 1; i < 20; i++) p.in(frame(30, .003, p.e(p.burst.get(i)), p.burst.get(i).iso, 0), p.burst.get(i)); List<png> l = new ArrayList<>(p.q); ok(l.size() == 19 && p.e(l.get(1)) < .3, "GCam's own dark frame lost " + l.size()); acquire.he = false; acquire.vt = 270000000000L; System.out.println("HDR+E, GCam's own dark frame lost: reference 1/" + Math.round(1 / p.e(l.get(1)))); }
        // normal mode, the camera tells the data of GCam's own dark frame after the frame itself (late), or never: the reference is GCam's second of the others all the same
        for (int late : new int[] {1, 3, 5, 99}) { acquire.vt = 24300000000L; range = 2.93; Photo p = new Photo(33333333L, 278, true, true).go(); final int from = p.jobTs(); for (int i = 0; i < p.all; i++) { CaptureRequest r = p.burst.get(i); if (i == late) p.uset.put(from + 1L, from + 1L); if (i > 0 || late == 1) p.cb.meta.put(p.ts + 1, new Pair<>(r.et, r.iso)); p.late(frame(.8, .003, p.e(r), r.iso, 0), r); }
            p.uset.remove(-1L); List<png> l = new ArrayList<>(p.q); png g = p.in.get(0); boolean known = late < 7; if (known) l.remove(g); ok(p.q.size() == 17 && X96Hold.got.equals(new ArrayList<>(p.q)) && Math.abs(p.e(l.get(1)) - 1) < .01 && (!known || p.e(l.get(0)) < .3), "GCam's dark frame known after " + late + " frames: " + p.e(l.get(1))); System.out.println("data of GCam's own dark frame " + (known ? "known before frame " + (late + 1) : "never known") + ": reference 1/" + Math.round(1 / p.e(l.get(1)))); acquire.vt = 270000000000L; range = 2; }
        // the next photo, the lens closed
        { Photo p = new Photo(T, 905, true).go(); for (int i = 0; i < 3; i++) p.in(frame(6, .003, .125, 113, 0), p.burst.get(i)); X96Dark483.shot(new ShotParams()); ok(p.q.size() == 3, "next photo: held frames go to their own queue"); png late = new png(9); X96Dark483.offer(p.q, late, null); X96Dark483.frame(late); ok(p.q.size() == 4, "late frame of the photo before"); }
        { Photo p = new Photo(T, 905, true).go(); for (int i = 0; i < 3; i++) p.in(frame(6, .003, .125, 113, 0), p.burst.get(i)); X96Dark483.clear(); X96Dark483.clear(); for (png x : p.in) ok(x.closed, "frame not closed"); p.h.r.run(); ok(p.q.isEmpty(), "closed frame handed over"); System.out.println("next photo / lens closed in the middle: ok"); }
        // short burst, long shutter, three groups in GCam's plan: 470 decides, GCam chooses
        for (boolean he : new boolean[] {false, true}) { acquire.he = he; String w = he ? ", HDR+E" : ""; mod.add.zsl = 5; if (!he) none("short burst", new Photo(39000000L, 433, true, true).go(), "7 frames"); mod.add.zsl = 15; none("long shutter" + w, new Photo(250000000L, 433, true, true).go(), "250000000 ns"); Photo p = new Photo(39000000L, 433, true, true); P.put("X96P2BAD", 1); none("three groups in the plan" + w, p.go(), "GCam plans one itself"); }
        acquire.he = false;
        // light: ISO floor
        { Photo p = new Photo(20000000L, 200, true).go(); CaptureRequest r = p.burst.get(0), s = p.burst.get(2); ok(r.iso == 50 && r.et == 10000000L && s.iso == 50 && s.et == 20000000L, "ISO floor " + r + " " + s); System.out.println("ISO 200 / 20 ms: " + r + ", " + s + ", " + p.burst.get(4)); }
        { Photo p = new Photo(33333333L, 107, true).go(); CaptureRequest r = p.burst.get(0), s = p.burst.get(2), t = p.burst.get(4); ok(r.iso == 50 && r.et == 10000000L && s.iso == 89 && s.et == 10000000L && t.iso == 53 && t.et == 33333333L, "no frame under 10 ms: " + r + " " + s + " " + t); System.out.println("ISO 107 / 33 ms: " + r + ", " + s + ", " + t); X96Dark483.clear(); }
        Object[][] no = {{"no light needed", (Runnable) () -> acquire.vt = 900000000L}, {"manual", (Runnable) () -> P.put("X96MANUALNS", 1L)}, {"GR3", (Runnable) () -> mod.Fix.Pref.merge = 2}, {"off file", (Runnable) () -> acquire.off.add(OFF483)}, {"12 MP", (Runnable) () -> acquire.on = false}, {"portrait", (Runnable) () -> mod.what_now.GetMode = 3}, {"code of 469 not found", (Runnable) () -> P.put("X96PH469", "x")}};
        for (Object[] n : no) {
            ((Runnable) n[1]).run(); Photo p = new Photo(T, 905, true).go(); ok(base == -1 && !p.ours && p.burst.get(0).iso == 905, n[0] + ": changed"); p.in(null, p.burst.get(0)); ok(p.q.size() == 1 && X96Hold.got.size() == 1, n[0] + ": frame held back");
            acquire.vt = 270000000000L; P.remove("X96MANUALNS"); P.remove("X96PH469"); mod.Fix.Pref.merge = 3; acquire.off.clear(); acquire.on = true; mod.what_now.GetMode = 0;
        }
        { Photo p = new Photo(T, 905, false).go(); ok(base == -1 && !p.ours && p.burst.get(0).iso == 905, "nothing blown: changed"); view(.004, 1023); SystemClock.now += 4000; begin(T, 905, 50); ok(base == -1, "old look at the viewfinder"); System.out.println("no dark frames where none belong: ok"); }
        for (int white : new int[] {1023, 4095, 16383}) { view(.0025, white); SystemClock.now += 10; begin(T, 905, 50); ok(base == 1, "white " + white); }
        // GCam's noise values: 113 / 905 of the light, S and O x 1.5, in HDR+ Enhanced x 2.5; off file: only O, as in 485
        for (int c = 0; c < 4; c++) {
            boolean he = (c & 1) > 0, off = c > 1; double k = off ? 1 : he ? 2.5 : 1.5; acquire.he = he; if (off) acquire.off.add(OFF486); Photo p = new Photo(T, 905, true).go(); String w = "noise, HDR+E " + he + ", off file " + off;
            Pair[] v = {new Pair<>(.0005, 2.4e-6), null}; mod.deeznutz.NoiseMODELer.ISO_RESULT = 113; Pair[] n = (Pair[]) X96Dark483.noise(v);
            ok(Math.abs((Double) n[0].second / 2.4e-6 - k * Math.sqrt(113 / 905.0)) < 1e-9 && Math.abs((Double) n[0].first / .0005 - k) < 1e-9 && n[1] == null && v[0].second.equals(2.4e-6) && v[0].first.equals(.0005), w); ok(logged("X96_486 noise") != off, w + ": log");
            mod.deeznutz.NoiseMODELer.ISO_RESULT = 905; ok(X96Dark483.noise(v) == v, w + ": regular frame"); mod.deeznutz.NoiseMODELer.ISO_RESULT = 113; SystemClock.now += 21000; ok(X96Dark483.noise(v) == v, w + ": long after"); ok("s".equals(X96Dark483.noise("s")), w + ": something else"); acquire.off.clear(); acquire.he = false;
        }
        // short bursts: 7 none, 8 to 11 two dark frames of one kind, 1/4 at most, 12 as before; every frame gets to GCam once, the dark one second
        for (int c = 0; c < 4; c++) for (int all : new int[] {7, 8, 9, 11, 12}) for (double lamp : new double[] {30, .8}) {
            boolean he = (c & 1) > 0, own = c > 1; acquire.he = he; heAll = all; mod.add.zsl = all - 2; acquire.vt = own ? 24300000000L : 270000000000L; range = 2.93; long t = own ? 33333333L : T; int iso = own ? 278 : 905; String w = all + " frames, HDR+E " + he + ", GCam's own " + own + ", lamp " + lamp;
            Photo p = new Photo(t, iso, true, own).go(); int d = p.darks(); if (all == 7) { ok(!p.ours && d == 0 && logged("7 frames"), w + " " + d); continue; }
            ok(all < 12 ? d == 2 : d >= 4, w + ": " + d + " dark frames"); p.take(lamp, .003, i -> 0); double e = p.e(p.ref()); if (all < 12) ok(lamp > 1 ? e > .24 && e < .27 : e == 1, w + ": reference " + e);
            ok(p.q.size() == all && new HashSet<>(p.q).size() == all && new HashSet<>(p.q).equals(new HashSet<>(p.in)), w + ": " + p.q.size() + " frames");
            acquire.off.add(OFF486); p = new Photo(t, iso, true, own).go(); ok((p.darks() == 0) == (all < 12), w + ": off file"); acquire.off.clear();
        }
        acquire.he = false; heAll = 20; mod.add.zsl = 15; acquire.vt = 270000000000L; range = 2; System.out.println("short bursts: 8 to 11 frames get two dark ones");
        ok(X96Cfa187.asked == 1, "library changed " + X96Cfa187.asked + " times"); for (String s : acquire.log) if (s.contains("Exception")) ok(false, s);
        System.out.println(bad == 0 ? "ALL OK" : bad + " WRONG"); System.exit(bad == 0 ? 0 : 1);
    }
    /** a photo in a light where nothing of ours belongs: base stays -1 */
    static Photo day(Runnable r) { r.run(); Photo p = new Photo(20000000L, 60, true, true).go(); ok(base == -1, "reference forced in this light"); base = -1; return p; }
}
