import android.app.ActivityThread;
import android.graphics.Rect;
import android.hardware.camera2.CameraCaptureSession;
import android.hardware.camera2.CameraCharacteristics;
import android.hardware.camera2.CameraDevice;
import android.hardware.camera2.CameraManager;
import android.hardware.camera2.CaptureRequest;
import android.hardware.camera2.CaptureResult;
import android.hardware.camera2.TotalCaptureResult;
import android.hardware.camera2.params.SessionConfiguration;
import android.os.Handler;
import android.os.SystemClock;
import android.util.Pair;
import com.google.googlex.gcam.AeShotParams;
import com.google.googlex.gcam.FloatArray9;
import com.google.googlex.gcam.GcamModuleJNI;
import com.google.googlex.gcam.ShotParams;
import java.util.Map;
import mod.Fix.Pref;
import mod.deeznutz.NoiseMODELer;
import mod.lens.IdentifyIds;

/**
 * X9U_016: what the OPPO Find X9 Ultra needs in the code of X96_499 (vivo X300 Ultra). Everything else is that code.
 *   camera 2 main 23 mm, 3 = 14 mm, 4 = 70 mm, 5 = 230 mm, 1 front. Our code knows the lenses by the vivo's numbers: 3 main, 4 = 14 mm, 5 = tele, 9 = the longest tele (its session counts as 5).
 *   50 MP: a sensor mode per lens on the burst (com.oplus.engineercamera.agingtest.mode.select + com.qti.sensorbps.mode_index), no vivo keys anywhere. SR takes the modes in which the camera puts the
 *   colours in order itself (RawR's list, Ed); the 70 mm has none, there SR is GR1.
 *   X9U_025: type(), colour(), burst() and moving() know the kind of session 32943 (X96Kind025).
 *   X9U_024: low(), darker(), root(), and gain() knows the lowest ISO. See "the lowest ISO".
 *   X9U_023: tele(), iso(), normal() for X96View023.
 *   X9U_022: deep().
 *   X9U_021: colour(), curve().
 *   X9U_020: noise() for 14 and 230 mm, corner(), even(), photo().
 *   X9U_019: type(), focus(), shade().
 *   X9U_018: the 50 MP frames of 14 and 230 mm hold ISO 1600 at most, whatever is asked for. See "the ISO that is there".
 * From X9U_001 to 015, found with DB's logs: sizes, keys, session (012, 013, 015), exposure limits (002, 009, 010), shutter of the teles (004), OIS (007), noise of the 70 mm (013), frames with the lens on its way (005).
 */
public final class X96Phone {
    private X96Phone() {}

    private static final String OIS = "x9u_vfois007_off.txt", KEYS = "x9u_oplusis012_off.txt", TYPE = "x9u_ses019_off.txt", FOCUS = "x9u_focus019_off.txt", SHADE = "x9u_shade019_off.txt", CORNER = "x9u_corner020_off.txt", MERGE = "x9u_merge020_off.txt", EVEN = "x9u_even020_off.txt",
            COLOUR = "x9u_color021_off.txt", COLOURS = "x9u_color021_all.txt", TONE = "x9u_tone021_off.txt", DEEP = "x9u_12mp022_off.txt", VIEW = "x9u_view023_off.txt", NOISE = "x9u_3xnoise013_off.txt", STILL = "x9u_lensskip005_off.txt", REAL = "x9u_realiso018_off.txt", LOW = "x9u_iso100_024_off.txt";
    static final long LONGEST = 200000000L; static final int TOP = 12800;              // of a 50 MP frame: ns, ISO
    private static volatile String cam = "", sheet = "";                                 // the camera that is open / whose data sheet GCam reads, its own number
    private static boolean ois, noise; private static Object gen; private static int gone; private static float first;

    /** the lens behind a camera, as a session (X96ID) */
    static String role(String id) { String r = lens(id); return "9".equals(r) ? "5" : r; }
    /** the same as an opened camera or a data sheet (X96CAM, X96SM) */
    static String lens(String id) { return id == null || id.length() != 1 ? id : "2".equals(id) ? "3" : "3".equals(id) ? "4" : "4".equals(id) ? "5" : "5".equals(id) ? "9" : id; }
    private static boolean rear(String id) { return id != null && id.length() == 1 && "2345".contains(id); }

    static Object put(Map p, Object key, Object id) {
        if ("X96CAM".equals(key)) { cam = String.valueOf(id); ois = noise = false; } else sheet = String.valueOf(id);
        return p.put(key, id instanceof String ? lens((String) id) : id);
    }

    /** LMC's settings for this camera: its lens button. null: it has none */
    static String suffix(String id) {
        int c; try { c = Integer.parseInt(id); } catch (NumberFormatException e) { return null; }
        return c == IdentifyIds.GetBackId_Main ? "" : c == IdentifyIds.GetBackId_2 ? "_2" : c == IdentifyIds.GetBackId_3 ? "_3" : c == IdentifyIds.GetBackId_4 ? "_4" : c == IdentifyIds.GetBackId_5 ? "_5" : null;
    }

    // ---- the 50 MP mode (menu)

    private static final CharSequence[] NAMES = {"ER (Ed remosaic, merge 1)", "SR (OPPO remosaic, merge 1; 3x: GR1)", "GR3 (quad RAW, merge 3)", "GR1 (quad RAW, Sabre merge 1)"};
    static CharSequence[] names() { return NAMES.clone(); }
    static int line(int mode) { return mode; }
    static int chosen(int line) { return line; }
    /** quick_save as it is used for the open lens: 0 ER, 1 SR, 2 GR3, 3 GR1 */
    static int mode(String key) { return of(cam, Pref.MenuValue(key)); }
    /** the same for the camera whose data sheet GCam reads (at the start of the app all of them, one after the other) */
    static int sheet(String key) { return of(sheet, Pref.MenuValue(key)); }
    private static int of(String id, int m) { return m == 1 && "4".equals(id) ? 3 : m; }

    // ---- the 50 MP frames

    static int wide(String role) { return "3".equals(role) ? 8160 : 8192; }
    static int high(String role) { return "3".equals(role) ? 6128 : 6144; }

    static int sensor(String id, boolean sr) { return "2".equals(id) ? sr ? 5 : 13 : "3".equals(id) ? sr ? 0 : 5 : "4".equals(id) ? 8 : "5".equals(id) ? sr ? 0 : 25 : -1; }

    static void burst(CameraDevice d, CaptureRequest.Builder b) {
        String id = d.getId(); int m = sensor(id, mode("quick_save") == 1); note(id);
        if (m < 0) { acquire.lg("X9U_016 camera " + id + " has no 50 MP mode"); return; } X96Kind025.fired();
        b.set(new CaptureRequest.Key("com.oplus.engineercamera.agingtest.mode.select", int[].class), new int[] {m});
        b.set(new CaptureRequest.Key("com.qti.sensorbps.mode_index", Integer.class), Integer.valueOf(m));
        acquire.lg("X9U_016 50 MP burst: camera " + id + ", sensor mode " + m);
    }

    private static final java.util.ArrayDeque<long[]> photos = new java.util.ArrayDeque<>();      // lens, light, time of the photos whose picture is not finished yet
    private static void note(String id) { long now = SystemClock.elapsedRealtime(); synchronized (photos) { photos.addLast(new long[] {rear(id) ? Integer.parseInt(id) : 0, acquire.vt468(), now}); while (photos.size() > 12) photos.removeFirst(); } }
    /** a 50 MP picture is finished: the lens it is from (0: photos of more than one lens are in work, so it is not certain) and the light at the press (0: not known) */
    static long[] photo() {
        long now = SystemClock.elapsedRealtime(); synchronized (photos) {
            while (!photos.isEmpty() && now - photos.getFirst()[2] > 90000) photos.removeFirst(); if (photos.isEmpty()) return new long[2];
            long[] f = photos.getFirst(); boolean same = true; for (long[] q : photos) same &= q[0] == f[0]; photos.removeFirst(); return new long[] {same ? f[0] : 0, f[1]};
        }
    }

    /** the whole burst at once (32 frames fit into the reader), until a frame got lost on this lens */
    static boolean whole() { Map m = System.getProperties(); return !acquire.flag154("x96_burst467_off.txt") && m.get("X96LOSS467_" + m.get("X96CAM")) == null; }

    // ---- the viewfinder

    /**
     * pmz.d: GCam is about to make its session. t = the kind it wants, 0 = normal. X9U_019: 32777 again, OPPO's "Professional", as 015 and 016 (017 and 018 left it normal). 3x and 10x stand steadier with it (DB, and the owner
     * asked for it back on 28 Dec); the viewfinder of these two is grey and flat in the dark with it (DB, 27 Dec), so they try 32943 first (025). GCam's normal one: x9u_ses019_off.txt
     */
    public static int type(int t) { int k = t == 0 && rear(cam) && !acquire.flag154(TYPE) ? X96Kind025.want(cam) : t; if (rear(cam)) kind = k; return k; }
    static void kind(int k) { kind = k; }
    private static volatile int kind;

    /** pmz.d, right before it: OPPO's two keys among GCam's own session parameters (never on a request: 011 lost the camera) */
    public static void session(SessionConfiguration c, CameraDevice d) {
        try {
            String id = d.getId(); if (!rear(id) || acquire.flag154(KEYS)) return;
            CaptureRequest own = c.getSessionParameters(); CaptureRequest.Builder b = d.createCaptureRequest(CameraDevice.TEMPLATE_PREVIEW); int n = 0;
            if (own != null) for (Object k : own.getKeys()) { Object v = own.get((CaptureRequest.Key) k); if (v != null) { b.set((CaptureRequest.Key) k, v); n++; } }
            b.set(new CaptureRequest.Key("com.oplus.is.sdk.camera.package", Byte.class), Byte.valueOf((byte) 1)); b.set(new CaptureRequest.Key("com.oplus.is.from.extension", int[].class), new int[] {1});
            c.setSessionParameters(b.build()); acquire.lg("X9U_016 session of camera " + id + ", kind " + c.getSessionType() + ": " + n + " keys of GCam and OPPO's two");
        } catch (Throwable t) { acquire.lg("X9U_016 session as GCam wants it: " + t); }
    }

    /** X96V.pv, a request of the viewfinder (b): OIS on, GCam / LMC can leave it off */
    static void view(CaptureRequest.Builder b) {
        String c = cam; if (!"2".equals(c) && !"4".equals(c) && !"5".equals(c) || acquire.flag154(OIS)) return;
        b.set(CaptureRequest.LENS_OPTICAL_STABILIZATION_MODE, Integer.valueOf(1)); if (!ois) { ois = true; acquire.lg("X9U_016 viewfinder: OIS on, camera " + c); }
    }

    /**
     * fire150, the request of the burst is finished but for its target: 3x and 10x, the lens stays where the viewfinder left it. The burst went out with continuous focus, and in DB's log (018, 27 Dec) the camera began to
     * look for focus again in 5 of 6 bursts of these lenses, mostly after five frames; once the 10x went from 0.004 to 0.066 dioptres while the frames were taken. AUTO without a trigger never moves the lens. A distance set by hand
     * or by 208 / 384 (focus OFF) and a tap (AUTO already) stay as they are.
     */
    static void focus(CaptureRequest.Builder b) {
        try {
            if (!"4".equals(cam) && !"5".equals(cam) || acquire.flag154(FOCUS)) return;
            Object m = b.get(CaptureRequest.CONTROL_AF_MODE), t = b.get(CaptureRequest.CONTROL_AF_TRIGGER); if (!(m instanceof Integer) || (Integer) m != 3 && (Integer) m != 4 || t instanceof Integer && (Integer) t != 0) return;
            b.set(CaptureRequest.CONTROL_AF_MODE, Integer.valueOf(1)); acquire.lg("X9U_019 camera " + cam + ": the lens stays still during the burst (off: " + FOCUS + ")");
        } catch (Throwable e) { acquire.lg("X9U_019 focus as before: " + e); }
    }

    // ---- exposure: the camera takes ISO 12800 in 50 MP (the vivo 3200), a frame at most 200 ms

    static Object planIso(Object et, Object iso) {
        if (!(et instanceof Long) || !(iso instanceof Integer) || (Long) et <= LONGEST) return iso;
        long i = (Long) et * (long) (Integer) iso / LONGEST; acquire.lg("X9U_016 HDR+E plans " + et + " ns ISO " + iso + ": 200 ms, ISO " + Math.min(i, TOP)); return Integer.valueOf((int) Math.min(i, TOP));
    }
    static Object planEt(Object et) { return et instanceof Long && (Long) et > LONGEST ? Long.valueOf(LONGEST) : et; }
    /** longest shutter of the teles in a normal photo: 70 mm 1/50 s, 230 mm 1/125 s */
    static long longest() { return "5".equals(cam) ? 8000000L : 20000000L; }
    static long longest(long t) { return "5".equals(cam) ? Math.min(t, 8000000L) : acquire.uw469(t); }

    // ---- the ISO that is there (018). In these sensor modes the gain of 14 mm and 230 mm ends at 16 (ISO 1600). Asked for more, the camera brightens only its own pictures by the rest and says so in
    // CONTROL_POST_RAW_SENSITIVITY_BOOST (100 = nothing), while SENSOR_SENSITIVITY counts both. In GCam's reports of DB's night photos (27 Dec): 230 mm ISO 938 > 100, 1876 > 117, 3753 > 234, 7131 > 445;
    // 14 mm ISO 5669 > 357; 23 mm ISO 2556 and 70 mm ISO 1200 > 100. GCam took the frames for 3.6 and 4.5 times brighter than they were and brightened them too little (it stops at gain 102): UW 0.4 EV
    // darker than 1x and 3x, 10x 2 EV. All of it off: x9u_realiso018_off.txt, then as 017.

    private static String told = ""; private static long at;                             // what the log knows about the viewfinder's frames, and since when
    private static float share = 1;                                                      // how much of the viewfinder's ISO is in its RAW

    private static boolean ends(String id) { return "3".equals(id) || "5".equals(id); }
    /** the highest ISO of a 50 MP frame of this lens */
    private static int top() { return ends(cam) && !acquire.flag154(REAL) ? 1600 : TOP; }
    /** the same for the shutter that follows the scene (490): on the teles up to 3200 */
    static int top490() { return Math.min(3200, top()); }

    /**
     * More ISO than there is: the same light with a longer shutter, as on the X300 Ultra's 35 mm since 209 / 468 (HDR+ Enhanced 200 ms, else 100 ms, 230 mm 66.7 ms). What is still missing then is missing, and GCam knows.
     * Shutter or ISO set by hand stay as they are.
     */
    private static Object[] fit(Object t, Object s, boolean log) {
        int top = top(); if (!(t instanceof Long) || !(s instanceof Integer) || (Integer) s <= top) return new Object[] {t, s};
        Map m = System.getProperties(); if (m.get("X96MANUALNS") != null || m.get("x96_manualiso238_off.txt") != null) return new Object[] {t, s};
        long e = (Long) t, light = e * (Integer) s, n = Math.max(e, Math.min(light / top, acquire.he() ? LONGEST : "5".equals(cam) ? 66666667L : 100000000L)); int i = (int) Math.min(top, light / n);
        if (log) acquire.lg("X9U_018 the frames of camera " + cam + " end at ISO " + top + ": " + t + " ns ISO " + s + " -> " + n + " ns ISO " + i + " (off: " + REAL + ")");
        return new Object[] {Long.valueOf(n), Integer.valueOf(i)};
    }
    /** fire150 (viewfinder policy), GCam's own dark frame in bracket149 and zsl186, and cap158 */
    static Object lastIso(Object t, Object s) { return fit(t, s, true)[1]; }
    static Object lastEt(Object t, Object s) { return fit(t, s, false)[0]; }
    /** GCam's plan in bracket149 and zsl186, in place of X96Move490.iso and et */
    static Object iso(Object t, Object s) {
        Object[] a = plan(t, s, true); was = 0; if (a[0] instanceof Long && t instanceof Long && (Long) a[0] > (Long) t && s instanceof Integer && (Integer) s > top()) { was = (Long) t; full = (Long) a[0] * (Integer) a[1]; } return a[1];
    }
    static Object et(Object t, Object s) { return plan(t, s, false)[0]; }
    private static Object[] plan(Object t, Object s, boolean log) { Object[] a = fit(t, s, log); return fit(X96Move490.et(a[0], a[1]), X96Move490.iso(a[0], a[1]), false); }

    private static long was, full;                                                       // iso() made the shutter longer: from this, and the light the frames were to have
    /** right after 469 / 470 (regular frames as dark as GCam's own dark frame): they need less light now, so back towards the planned shutter */
    private static Object[] back(Object t, Object s) {
        if (was > 0 && t instanceof Long && s instanceof Integer && (Long) t > was) { long l = (Long) t * (Integer) s, n = Math.max(was, l / 1600); if (l < full * .97 && n < (Long) t) return new Object[] {Long.valueOf(n), Integer.valueOf((int) Math.min(1600, l / n))}; }
        return new Object[] {t, s};
    }
    static Object backIso(Object t, Object s) { return back(t, s)[1]; }
    static Object backEt(Object t, Object s) { return back(t, s)[0]; }

    /**
     * The brightening of a frame beside its RAW, in percent (100: none). Of the viewfinder's frames of the two lenses at least what GCam's two measurements of one place say (night photos of 27 Dec: the
     * viewfinder's RAW 2.1 times darker than ISO 6400 on 14 mm, 1.8 times darker than ISO 16000 on 230 mm; 23 and 70 mm agree), should the phone not tell it there.
     */
    private static int boost(pro p, String id, boolean burst) {
        Object b = p.a(CaptureResult.CONTROL_POST_RAW_SENSITIVITY_BOOST), s = p.a(CaptureResult.SENSOR_SENSITIVITY); int x = b instanceof Integer && (Integer) b <= 6400 ? Math.max(100, (Integer) b) : 100;
        return burst || !ends(id) || !(s instanceof Integer) ? x : Math.max(x, (Integer) s / ("3".equals(id) ? 32 : 88));
    }
    /** acquire.apply("ISO", data of the viewfinder frame), the shutter was pressed: 0 to 1 of its ISO is in its RAW */
    static void look(Object r) {
        float f = 1; try { if (ends(cam) && r instanceof pro && !acquire.flag154(REAL)) f = 100f / boost((pro) r, cam, false); } catch (Throwable t) { acquire.lg("X9U_018 viewfinder as shown: " + t); }
        share = f;
    }
    /** its light, to which bracket149 and zsl186 compare GCam's plan: the plan knows the true one now (gain) */
    static long vf(Object t, Object s) { return (long) (acquire.vf158(t, s) * (double) share); }

    /**
     * acquire.apply(data of a frame, its gains), the last step before GCam is told them: the gain that is in the RAW. All frames of a burst; of the viewfinder's frames, on which GCam plans a photo, only
     * those of the two lenses (1x and 3x are right as they are, DB).
     */
    static Object gain(Object r, Object g) { Object o = real(r, g); note(r); return o; }
    private static Object real(Object r, Object g) {
        try {
            if (!(r instanceof pro) || !(g instanceof float[]) || ((float[]) g).length < 2) return g;
            pro p = (pro) r; String id = p.b(); if (!rear(id)) id = cam; if (!rear(id) || !acquire.on() || acquire.flag154(REAL)) return g;
            Object c = System.getProperties().get("X96CB148"), z = p.a(CaptureResult.SENSOR_TIMESTAMP); boolean burst = r instanceof X96Meta153 || c instanceof X96C && z != null && ((X96C) c).meta.containsKey(z), use = burst || ends(id);
            if (burst && NoiseMODELer.ISO_RESULT > 0 && NoiseMODELer.ISO_RESULT < 98 && !acquire.flag154(LOW)) return least((float[]) g);
            int b = boost(p, id, burst); if (b < 104) return g;
            float f = 100f / b; int iso = NoiseMODELer.ISO_RESULT, real = Math.round(iso * f); long now = SystemClock.elapsedRealtime(); String what = id + burst + b / 25;
            if (!what.equals(told) && now - at > 2000) { told = what; at = now; acquire.lg("X9U_018 " + (burst ? "50 MP frame" : "viewfinder") + " of camera " + id + ": ISO " + iso + " shown, " + real + " in its RAW (x " + f + ", the phone says " + p.a(CaptureResult.CONTROL_POST_RAW_SENSITIVITY_BOOST) + ")" + (use ? "" : ", GCam keeps the one shown")); }
            if (!use) return g;
            float[] n = ((float[]) g).clone(); float a = n[0] * f; if (a < 1) { n[1] *= a; a = 1; } n[0] = a; NoiseMODELer.ISO_RESULT = real; return n;
        } catch (Throwable t) { acquire.lg("X9U_018 gain as shown: " + t); return g; }
    }

    // ---- the lowest ISO (024). The gain of all four cameras begins at 1 = ISO 100. Asked for less, the camera takes ISO 100 and writes down what was asked for. Our dark frames for lamps (X96Dark483: the vivo goes down to 50)
    // asked for less: ISO 50, 53, 54, 67, 90 in DB's logs of 27 and 28 Dec, and in normal mode 254's rule (a longer shutter for less ISO) would have, from ISO 100 to 50 in any daylight: twice the light that was planned. Their own light, the lamps cut off, was 1.68, 1.26, 1.36, 1.19, 1.09 times the one written down (from ISO 100 up 0.96 to 1.04, on the vivo always
    // 0.97 to 1.03), and GCam complained: "actual_analog_gain (0.500000) < 1". As the reference frame such a frame did not fit the others, GCam left them out in ragged patches round the lamps: other grain, other colour, and a
    // LUT makes it plain ("discolored patches", 1x, "strong sources of light in the frame"). Off: x9u_iso100_024_off.txt

    /** the lowest ISO: X96Dark483.fits (dark frames; what is missing the shutter does, in whole flickers of the lamps as before), balET254 and balISO254 (normal mode), fire150 (exposure of the viewfinder) */
    static int low(int i) { return rear(cam) && !acquire.flag154(LOW) ? 100 : i; }

    private static volatile Object[] last;                                               // the frame GCam has just been told the gain of: thread, ISO, shutter
    private static void note(Object r) {
        try { Object t = r instanceof pro ? ((pro) r).a(CaptureResult.SENSOR_EXPOSURE_TIME) : null; last = t instanceof Long ? new Object[] {Thread.currentThread(), Integer.valueOf(NoiseMODELer.ISO_RESULT), t} : null; } catch (Throwable e) { last = null; }
    }
    /** X96Dark483.noise: is this frame (ISO i) one of our dark ones? iso: the regular ones; kind: shutter and ISO of the dark ones. Until now only by its ISO; now a dark frame can have the ISO of the regular ones and a shorter shutter */
    static boolean darker(int i, int iso, long[][] kind) {
        if (i * 4 <= iso * 3) return true; Object[] l = last; if (l == null || kind == null || l[0] != Thread.currentThread() || (Integer) l[1] != i || !rear(cam) || acquire.flag154(LOW)) return false;
        for (long[] k : kind) if (Math.abs((Long) l[2] - k[0]) * 50 <= k[0] && Math.abs(i - k[1]) * 33 <= k[1]) return true; return false;
    }
    /** X96Dark483.noise: how much its O shrinks, never more than it is */
    static double root(double x) { return Math.sqrt(Math.min(1, x)); }

    private static long least;
    /** a 50 MP frame that came with less than ISO 100 all the same */
    private static float[] least(float[] g) {
        int iso = NoiseMODELer.ISO_RESULT; float[] n = g.clone(); float a = n[0] * 100f / iso; if (a < 1) { n[1] *= a; a = 1; } n[0] = a; NoiseMODELer.ISO_RESULT = 100; long now = SystemClock.elapsedRealtime();
        if (now - least > 2000) { least = now; acquire.lg("X9U_024 50 MP frame of camera " + cam + ": ISO " + iso + " shown, 100 in its RAW (off: " + LOW + ")"); } return n;
    }

    /** X96Dark483.fits, dark frames for lamps: the white of GCam's plan in ms at gain 1. Frames that cannot have the planned light have their own */
    static float white(float w, long t, int s) { float r = (float) (t * (double) s / 1e8); return ends(cam) && r < w && !acquire.flag154(REAL) ? r : w; }
    /** and the light it plans for the room: it never gets more than gain 102 at the shutter of the frames */
    static float room(float b, long t) { float m = t / 1e6f * 102; return ends(cam) && m < b && !acquire.flag154(REAL) ? m : b; }

    /**
     * EV offsets by the light of the viewfinder, now that the photos have the light GCam is told. DB finds 1x and 3x right: 141 000 and 150 000 (final long TET x sensitivity) in the same street, at -1.3 and -0.7 EV.
     * 14 mm: GCam would like 265 000 there. In the dark on from -0.5 (462) to -0.9 = 142 000, over the same light as on the 23 mm (468; f/2.05 instead of f/1.58: 1.7 times as much ns x ISO).
     */
    static float uw(float ev, Object slider) {
        if (!"3".equals(cam) || !acquire.on() || acquire.flag154(REAL)) return ev;                       // 12 MP: as before
        float d = acquire.dark468((long) (acquire.vt468() * .594), 0, slider); return d < 0 ? ev + .4f * (d + .3f) : ev;
    }
    /**
     * acquire.apply(AeShotParams), GCam plans a photo: in daylight its shadows and middle tones 20 of 255 brighter, by GCam's own long_ae_brightness_bias (at 0x5c of AeShotParams, no setter of its own: the one of
     * general_brightness_preference, 0x54, eight bytes on). The highlights keep their own plan (the short exposure). In DB's four daylight pairs with MSL (28 Dec) GCam planned 115 to 132 for our photos and 147 to 153
     * for MSL's; between its two plans lay 0.85 to 1.15 times the light, MSL 1.26 to 1.69. Under 1.2 GCam leaves its local tone mapping out altogether, over 1.5 it is there in full: that is why the trees were so dark.
     * Full in daylight, nothing from about 1000 lux down (rooms, evenings).
     */
    static void shade(Object o) {
        try {
            if (!(o instanceof AeShotParams) || !rear(cam) || !acquire.on()) return; Map m = System.getProperties(); Object t = m.get("X96VET"), s = m.get("X96VISO");
            if (!(t instanceof Long) || !(s instanceof Integer) || m.get("X96MANUALNS") != null || acquire.flag154(SHADE)) return;
            float v = bright((Long) t * (double) (Integer) s); if (v <= 0) return;
            AeShotParams a = (AeShotParams) o; GcamModuleJNI.AeShotParams_general_brightness_preference_set(a.a + 8, a, v);
            acquire.lg("X9U_019 daylight: shadows and middle tones planned " + v + " of 255 brighter (off: " + SHADE + ")");
        } catch (Throwable e) { acquire.lg("X9U_019 brightness as before: " + e); }
    }
    /** acquire.apply(ShotParams), GCam prepares a photo: its own vignette off, as X96_502. In little light it takes a part of the lens correction back: half a stop in the corners in a lit room, over a stop at night */
    static void corner(Object o) {
        try { if (o instanceof ShotParams && rear(cam) && !acquire.flag154(CORNER)) { ShotParams p = (ShotParams) o; GcamModuleJNI.ShotParams_extra_finish_vignetting_enabled_set(p.a, p, false); if (!dark) { dark = true; acquire.lg("X9U_020 GCam's own vignette is off (off: " + CORNER + ")"); } } }
        catch (Throwable e) { acquire.lg("X9U_020 corners as before: " + e); }
    }
    private static boolean dark;

    /**
     * tbt, the lens correction of a frame on its way to GCam, one value of it (column x of w, row y of h): a little more towards the corners. The camera's own map leaves some of the lens' fall-off in; DB's daylight
     * photos near the corners against MSL, the middle set equal: 018, same minutes, 0.6 to 1 stop darker on all four lenses; 019, an hour and a half later, 0.2 (10x) to 1 stop (1x). On the RAW 0.65 stops more in the corner itself (0.35 at 0.8 of the way, 0.1 at half),
     * the tone curve makes more of it; 10x 0.3. Less in little light (0.4 of it at night), for the noise. Off: x9u_even020_off.txt
     */
    public static float even(int x, int y, int w, int h, float g) {
        try {
            if ((x | y) == 0) even = stops(); if (!(even > 0) || w < 2 || h < 2) return g;
            float u = 2f * x / (w - 1) - 1, v = 2f * y / (h - 1) - 1; return g * (float) Math.pow(2, even * Math.pow((16 * u * u + 9 * v * v) / 25, 1.25));
        } catch (Throwable e) { return g; }
    }
    private static volatile float even; private static boolean evened;

    // ---- 12 MP

    /**
     * RamPatcher.NoiseModelLock: LMC's "Sabre MTK fix" (v, lib_merge3_sabre_fix_key of the lens) as it is going to be written into GCam. With it GCam's merge takes every frame for one of 16 bits. The 50 MP frames are, and need
     * it; in 12 MP this phone sends GCam packed frames of 10 bits (RAW on Auto or RAW10), the merge read bytes as 16-bit numbers and the photo was white (DB, 28 Dec 13:29 to 13:31). There it stays off, GCam unpacks 10 bits
     * itself. The camera app starts again when the resolution is changed, so the merge is always made after this. As it was: x9u_12mp022_off.txt
     */
    public static int deep(int v) {
        try {
            if (v == 0 || acquire.on() || X96Side494.side() != 0 || acquire.flag154(DEEP)) return v; int r = Pref.MenuValueLens("raw_key"); if (r == 0x20 || r == -1 || r == 0x24) return v;            // RAW16 chosen by hand
            acquire.lg("X9U_022 12 MP: frames of 10 bits, GCam unpacks them itself (Sabre MTK fix not used; as it was: " + DEEP + ")"); return 0;
        } catch (Throwable e) { return v; }
    }

    // ---- colour

    /**
     * What the camera's colour matrix has to be multiplied by to be the one of a normal session, camera 2, 3, 4, 5, each by day and at night. In the kind of session 019 asks for (32777) the camera hands out a flatter matrix on
     * all four lenses, 10x most: colours reach 0.72 of the normal strength by day (1x 0.88, 14 mm 0.86, 3x 0.90), and an orange wall turns khaki. From the matrices in GCam's own reports of DB's photos, the same lens and
     * the same kind of light with both sessions (016, 019, 020 against 018); every row adds up to 1, so grey stays grey.
     */
    private static final float[][] NORMAL = {
        {1.1381f, -.1459f, .0078f, -.0344f, 1.0095f, .0249f, .0109f, -.1429f, 1.1320f}, {1.1657f, -.1484f, -.0173f, -.0436f, 1.0380f, .0056f, .0026f, -.1387f, 1.1361f},
        {1.1870f, -.1446f, -.0424f, -.0690f, 1.0603f, .0087f, -.0295f, -.0670f, 1.0965f}, {1.2550f, -.1779f, -.0771f, -.0485f, 1.1348f, -.0863f, -.0574f, -.1832f, 1.2406f},
        {1.0351f, .0688f, -.1039f, -.0422f, 1.0544f, -.0122f, -.0141f, -.0929f, 1.1070f}, {1.0247f, .0295f, -.0542f, -.0128f, 1.0646f, -.0518f, -.0247f, -.0295f, 1.0542f},
        {1.4198f, -.3637f, -.0561f, -.2849f, 1.3084f, -.0235f, -.1503f, -.0248f, 1.1751f}, {1.2266f, -.2058f, -.0208f, -.1857f, 1.1462f, .0395f, -.0545f, .0096f, 1.0449f}};
    private static String coloured = "", shown = "";

    /** NORMAL for a camera at the light there is now */
    static float[] normal(String id) {
        long l = acquire.vt468(); float t = l <= 0 ? 0 : (float) Math.max(0, Math.min(1, Math.log(l / 1e10) / 3.4)); int k = 2 * (Integer.parseInt(id) - 2); float[] d = NORMAL[k], n = NORMAL[k + 1], o = new float[9];     // lamps in a room 1e10, night 3e11
        for (int i = 0; i < 9; i++) o[i] = d[i] + (n[i] - d[i]) * t; return o;
    }
    /** the camera whose viewfinder is grey, null: none is open */
    static String tele() { String c = cam; return kind == 32777 && ("4".equals(c) || "5".equals(c)) && !acquire.flag154(VIEW) ? c : null; }
    static int iso() { Object i = System.getProperties().get("X96VISO"); return i instanceof Integer ? (Integer) i : 0; }

    /** tbt.k, the camera's colour matrix (m, row by row) of a frame (r, a pro) on its way to GCam, before LMC's own saturation. 10x; the other lenses only with x9u_color021_all.txt. Off: x9u_color021_off.txt */
    public static FloatArray9 colour(FloatArray9 m, Object r) {
        try {
            String id = r instanceof pro ? ((pro) r).b() : null; if (!rear(id)) id = cam; if (m == null || kind != 32777 && kind != X96Kind025.NEW || !rear(cam) || !rear(id)) return m;
            float[] a = new float[9], o = new float[9]; for (int i = 0; i < 9; i++) a[i] = m.a(i); boolean fresh = kind == X96Kind025.NEW; if (fresh && !id.equals(shown)) { shown = id; acquire.lg("X9U_025 colour matrix of camera " + id + " in kind 32943: " + java.util.Arrays.toString(a)); }
            if (acquire.flag154(COLOUR) || !"5".equals(id) && (fresh || !acquire.flag154(COLOURS))) return m;
            if (Math.abs(a[1]) + Math.abs(a[3]) + Math.abs(a[5]) + Math.abs(a[7]) < .05f || "5".equals(id) && a[3] < -.1f) return m;          // no matrix at all, or the 10x has its normal one already
            float[] c = normal(id); for (int i = 0; i < 9; i++) for (int j = 0; j < 3; j++) o[i] += c[i / 3 * 3 + j] * a[j * 3 + i % 3];
            for (int i = 0; i < 9; i++) m.b(i, o[i]);
            if (!id.equals(coloured)) { coloured = id; acquire.lg("X9U_021 colours of camera " + id + " as in a normal session: red " + a[0] + " -> " + o[0] + ", green " + a[4] + " -> " + o[4] + ", blue " + a[8] + " -> " + o[8] + " (off: " + COLOUR + ")"); }
        } catch (Throwable e) { acquire.lg("X9U_021 colours as they were: " + e); }
        return m;
    }

    /** a part of the tone curve's 17 points (1 to 6 of 0 to 16) for the 10x: darkest places as in ARK, MSL and the phone's own camera on the same scene (47 of 255 in 020, there 39, 35, 36), the middle and above stay */
    private static final float[] DARK = {1, .74f, .76f, .81f, .86f, .92f, .98f};

    /** RamPatcher.setToneCurve, the curve of the lens whose settings are written into GCam. In LMC itself points 2 to 5 of a lens can't differ from the main lens' (their names end in _2 to _5, taken for a lens). Off: x9u_tone021_off.txt */
    public static double[] curve(double[] c) {
        try {
            if (c == null || c.length != 17 || X96Side494.side() != 0 || !X96Side494.back().equals(suffix("5")) || acquire.flag154(TONE)) return c;
            double[] n = c.clone(); for (int i = 1; i < DARK.length; i++) n[i] = c[i] * DARK[i]; for (int i = 1; i < 17; i++) if (n[i] < n[i - 1]) return c;
            acquire.lg("X9U_021 10x: darker blacks, point 3 of the tone curve " + c[3] + " -> " + n[3] + " (off: " + TONE + ")"); return n;
        } catch (Throwable e) { return c; }
    }
    private static float stops() {
        if (!rear(cam) || acquire.flag154(EVEN)) return 0; long l = acquire.vt468(); float s = ("5".equals(cam) ? .3f : .65f) * (l < 3000000000L ? 1 : l < 15000000000L ? .7f : .4f);
        if (!evened) { evened = true; acquire.lg("X9U_020 lens correction " + s + " stops more in the corners (off: " + EVEN + ")"); } return s;
    }

    /** l: ns x ISO of the viewfinder. The lenses let in different amounts of light (f/1.6, 2.05, 2.1, 3.5) */
    static float bright(double l) { float k = "2".equals(cam) ? 1 : "5".equals(cam) ? 3 : 1.5f, x = l <= 0 ? 0 : (float) (2 - l / (4e8 * k)); return 20 * Math.max(0, Math.min(1, x)); }

    /** 230 mm: GCam would like 150 000 there, that is what it gets: 477 (down to -0.7, made for the 85 mm) stays off. 231 / 469 (-0.3 in lamp light, back to 0 in the dark) as before */
    static float tele(long l, float ev, Object slider) { return "5".equals(cam) && acquire.on() && !acquire.flag154(REAL) ? ev : X96Tele477.ev(l, ev, slider); }

    // ---- noise: OPPO's values for the 70 mm are far too low (013: S x 8, O x 40)

    /**
     * X9U_020, 14 and 230 mm: four pixels share one micro lens there and differ by up to 3 % from place to place. GCam does not know, takes that for movement and leaves frames out: of DB's 10x photos in daylight it used 55 to
     * 59 % of the light (230 mm at 10 ms 67 %, 1x 98 %, 3x 99 %), one frame alone shows the grid of the cells. The unevenness goes with the light like S: S + 4e-3 brings the 10x to where the 3x stands (signal to noise of one
     * frame about 5 to 6, MSL tells 3), S + 4e-4 the 14 mm. From some ISO 800 up the noise itself is over it, so less of it, and nothing from about ISO 1600.
     */
    static Object noise(Object o) {
        if (!(o instanceof Pair[])) return o; boolean tele = "4".equals(cam); if (tele ? acquire.flag154(NOISE) : !ends(cam) || acquire.flag154(MERGE)) return o;
        Pair[] p = (Pair[]) o, r = new Pair[p.length]; double was = 0, now = 0; boolean ten = "5".equals(cam);
        for (int i = 0; i < p.length; i++) {
            if (p[i] == null) continue; double n = was = (Double) p[i].first, m = (Double) p[i].second, x = Math.max(0, Math.min(1, (3e-3 - n) / 2.5e-3)); n = tele ? n * 8 : n + x * (ten ? 4e-3 : 4e-4); m = tele ? m * 40 : m + x * (ten ? 5e-5 : 5e-6);
            r[i] = new Pair(Double.valueOf(n), Double.valueOf(m)); now = n;
        }
        if (!noise) { noise = true; acquire.lg(tele ? "X9U_016 70 mm: noise S x 8, O x 40" : "X9U_020 camera " + cam + ": noise " + was + " told as " + now + " (off: " + MERGE + ")"); } return r;
    }

    // ---- a frame that was taken with the lens on its way (autofocus in the dark) stays out, another one is asked for, at most 8 times

    static boolean moving(png p) {
        X96Kind025.frame();
        try {
            Map m = System.getProperties(); Object g = m.get("X96GEN150"), c = m.get("X96CB148"); if (g == null || !(c instanceof X96C)) return false;
            if (g != gen) { gen = g; gone = 0; first = -1; }
            Object o = ((X96C) c).full153.get(Long.valueOf(p.d())); if (!(o instanceof TotalCaptureResult) || gone >= 8) return false;
            CaptureResult r = (CaptureResult) o; Object e = r.get(CaptureResult.SENSOR_EXPOSURE_TIME), i = r.get(CaptureResult.SENSOR_SENSITIVITY), s = r.get(CaptureResult.LENS_STATE), f = r.get(CaptureResult.LENS_FOCUS_DISTANCE);
            CaptureRequest q = (CaptureRequest) m.get("X96REQ"); if (q == null || e == null || i == null || !like(q.get(CaptureRequest.SENSOR_EXPOSURE_TIME), e) || !like(q.get(CaptureRequest.SENSOR_SENSITIVITY), i)) return false;       // dark frames are few and stay
            boolean way = s instanceof Integer && (Integer) s != 0;
            if (!way && f instanceof Float) { if (first < 0) first = (Float) f; else way = Math.abs((Float) f - first) > .05f; }
            if (!way || m.get("X96S") == null || acquire.flag154(STILL)) return false;
            ((CameraCaptureSession) m.get("X96S")).capture(q, (X96C) c, (Handler) m.get("X96H")); gone++; p.close();
            acquire.lg("X9U_016 lens on its way: this 50 MP frame stays out, another one is asked for (" + gone + ")"); return true;
        } catch (Throwable t) { acquire.lg("X9U_016 lens: " + t); return false; }
    }
    private static boolean like(Object a, Object b) { if (!(a instanceof Number) || !(b instanceof Number)) return false; double x = ((Number) a).doubleValue(), y = ((Number) b).doubleValue(); return Math.abs(x - y) <= .1 * x; }

    // ---- the front camera

    private static int front = -1;
    /** the X300 Ultra's gives 4096 x 3072 for an active area of 4080 x 3064 and gets a cut (135): only where it is the same */
    static boolean front() {
        if (front < 0) try {
            Rect r = (Rect) ((CameraManager) ActivityThread.currentApplication().getSystemService("camera")).getCameraCharacteristics("1").get(CameraCharacteristics.SENSOR_INFO_ACTIVE_ARRAY_SIZE); front = r.width() == 4080 && r.height() == 3064 ? 1 : 0;
        } catch (Throwable t) { front = 0; }
        return front == 1;
    }
}
