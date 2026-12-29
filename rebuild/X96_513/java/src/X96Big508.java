import android.app.ActivityManager;
import android.app.ActivityThread;
import android.app.Application;
import android.app.ApplicationExitInfo;
import android.content.SharedPreferences;
import android.graphics.BitmapFactory;
import android.hardware.camera2.CameraCaptureSession;
import android.hardware.camera2.CameraCharacteristics;
import android.hardware.camera2.CameraDevice;
import android.hardware.camera2.CameraManager;
import android.hardware.camera2.CaptureFailure;
import android.hardware.camera2.CaptureRequest;
import android.hardware.camera2.CaptureResult;
import android.hardware.camera2.TotalCaptureResult;
import android.hardware.camera2.params.RggbChannelVector;
import android.media.Image;
import android.media.ImageReader;
import android.os.Handler;
import android.os.HandlerThread;
import android.os.Looper;
import android.os.SystemClock;
import android.util.Pair;
import android.util.Range;
import android.view.Surface;
import android.widget.Toast;
import com.google.googlex.gcam.GcamModuleJNI;
import com.google.googlex.gcam.ShotParams;
import java.io.BufferedReader;
import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.FileReader;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.nio.Buffer;
import java.nio.ByteBuffer;
import java.nio.ByteOrder;
import java.nio.ShortBuffer;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Base64;
import java.util.HashSet;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Queue;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.concurrent.atomic.AtomicLong;
import java.util.zip.GZIPInputStream;
import mod.Fix.Pref;
import mod.add;
import mod.lens.LensValue;

/**
 * X96_508, a test: 200 MP. The slot ER takes 3 frames of 200 MP at most from vivo's camera on the 35 mm (camera 3) and the 85 mm (camera 5), tells GCam the real size, and GCam makes one 200 MP photo out of them. The 14 and the
 * 200 mm stay ER with 50 MP, every other mode stays as it is. Off: x96_200mp508_off.txt
 * How vivo's camera hands the frames out was found by RawR (Ed) and tried on this phone with the project's own app P29 (archive/root/XENIUS_P29_F200_2DNG_SOURCE.zip): the keys on the session and on every request, first a short
 * "decision" frame at the lowest gain into the small YUV stream, on which the camera chooses its full sensor mode, then the photos with numbers of their own, nothing repeating meanwhile. They come as plain RGGB, 10 bits in 16.
 * GCam: the frames go in as RAW16 (as RAW10 a row is 20400 bytes long, more than a texture may be wide). X96_508 merged them with 0 (worked at once: 8 to 9 s). X96_509: merge 3, which finds the shift on the graphics chip (1.7 to 2.1 GB of memory, given
 * back before the merge itself runs on the processor). Merge 1 would need 4.3 GB there. Merge 3 takes frames of 16 bits when LMC's "Sabre fix" is on (it is, for all lenses) and when GCam's dark frame (Bento) is off: that step reads frames of 10 bits only.
 * Merge 0 with x96_200merge0_on.txt, when there is too little memory for 3, or when 3 fails.
 * X96_510: more light. The camera has 10 bits, GCam plans the frames of a bright scene so dark that black cloth gets 1 to 3 of its 1023 steps, and the camera smooths them so well that no noise is left to hide the steps: coloured patches in dark places on
 * the 35 mm. When the viewfinder shows that there is room (room()), the frames are taken with up to twice the light GCam planned, and brought back to it before GCam sees them, exactly: what is lost in rounding goes on to the next pixel (level()). Where green was full, red and blue tell how much there must have been. GCam is told
 * the light it planned, so the photo looks as before, with finer steps and less noise. Off: x96_200light510_off.txt
 * X96_511: up to 6 frames (5 on the 35 mm) when it is dim and there is memory for them, 3 by day as before (more would not be seen: x96_200more_on.txt takes as many as fit by day too). In dim light, when nothing moves in the viewfinder, the shutter stays open longer at
 * a lower ISO (calm()): a frame of 30 ms at ISO 100 has the light of 2.4 frames of 12.6 ms at ISO 238, and costs neither memory nor time. Off: x96_200frames511_off.txt (3 frames at most), x96_200shutter511_off.txt
 * And the finished picture gets one step of its own, X96Big511: weak textures and the edges get back what vivo's camera and the lens took.
 * X96_513: raw frames (X96Cell513). No vivo keys on session, viewfinder and stills, no decision frame, forceSensorMode 0 on the still alone: 3 frames as the sensor gives them within a second, on both lenses, put in order by our own code; a third of the noise of vivo's frames.
 *  Never more than 3 at once, and never a second burst before the viewfinder has run again: then the camera service falls over (tried on 29 Dec). When it fails twice, vivo puts the frames in order again, as in 512
 * It is a test, so it looks after itself: what does not work is written down (SharedPreferences x96big508) and the next photo, or the next start of the app, takes the next way: RECIPE. When none is left, or when the camera
 * does not even take the stream, ER is the old ER again. Choosing ER in the menu forgets all of that and starts anew.
 */
public final class X96Big508 {
    private X96Big508() {}

    static final String OFF = "x96_200mp508_off.txt", ZERO = "x96_200merge0_on.txt", LIGHT = "x96_200light510_off.txt", THREE = "x96_200frames511_off.txt", MANY = "x96_200more_on.txt", SHUTTER = "x96_200shutter511_off.txt", KEEP = "x96big513";
    static final int W = 16320, H35 = 12256, H85 = 12288;
    /** merge, frames. The order is 1 2 3, with ZERO 2 3 1; 0 instead of 1 when a photo gets more than 3 frames. When that fails, only that is given up */
    static final int[][] RECIPE = {{3, 6}, {3, 3}, {0, 3}, {0, 1}};
    /** MB that have to be free for 2, 3, 4 ... frames with merge 3. While the frames are taken, one costs 0.4 GB here and as much in vivo's camera on the 35 mm (0.3 on the 85 mm); GCam then needs 2.1 GB of graphics memory besides them, however many there are (measured on 29 Dec).
     *  X96_512: with 4 frames from 3452 MB on the 85 mm Android ended the app (under 390 MB); 3 frames went down to 249 MB from 2814 and lived. So 3 as before, 4 and more only where about 1 GB is left at the lowest point */
    static final int[] ROOM35 = {2200, 2700, 4200, 5000}, ROOM85 = {2200, 2700, 4000, 4400, 4800};
    static final int RAWFIRST = 5000, DECIDE = 2000, FIRST = 12000, MORE = 5000, EACH = 4000, MAKE = 90000, REST = 25000;        // ms: for the decision frame; from the burst to its first frame (RawR: 1 s on the 85 mm, 4.5 s on the 35 mm); to the next one, and more for each that is missing (they may all come together at the end); for GCam's work; for the rest of it when it has given the frames back (3 s with merge 0)

    static volatile boolean raw;                                                       // frames as the sensor gives them, put in order here
    private static volatile int mode, recipe, way, count;                                     // mode: 0 not asked yet, 1 this run of the app takes 200 MP, -1 it does not; way, count: the recipe and the frames of this photo, chosen when the shutter is pressed
    private static volatile CaptureRequest.Builder built;                              // the request of a still, as acquire.fire150 made it
    private static volatile ImageReader small35, small85;                              // GCam's own small RAW stream of the 35 and the 85 mm
    private static volatile Shot shot;                                                 // the photo in work
    private static volatile Object dead;                                               // X96GEN150 of the last photo that came to nothing
    private static Handler own;
    private static final HashSet<String> told = new HashSet<>();

    static final int CHOOSE = 1, CAMERA = 2, GCAM = 3;
    static final class Shot {
        Object gen; CameraCaptureSession s; CameraCaptureSession.CaptureCallback cb; Handler hd; CaptureRequest.Builder b; List<CaptureRequest> l; String cam; ImageReader r;
        int recipe, want, both; final long t0 = now();                                 // both: 1 the stills go to GCam's small RAW stream too
        long et; int iso; double light = 1; int rim = -1;                              // the shutter and ISO GCam planned; so much more light the frames get; black columns at the right edge of a frame, -1 not looked yet
        volatile int phase = CHOOSE, good, bad, given, back; volatile long at = t0, sent, last, alive = t0; volatile boolean twice, full, made, cued; int w, h; long mem = -1; int lines; volatile float loud;            // loud: what GCam is told about the noise, in parts of what the camera says; 0 not measured
        /** the app was left and vivo froze it: that time does not count */
        synchronized long tick() { long t = now(), g = t - alive; alive = t; if (g > 2000) { at += g; last += g; say("the app stood still for " + g + " ms"); } return t; }
        synchronized void given() { given++; } synchronized boolean back() { back++; return full && given >= good && back >= given; }          // true: GCam has let go of all of them
    }

    // ---------------------------------------------------------------- when

    /** does this run of the app take 200 MP in the slot ER? Asked first when GCam builds its data of the cameras, which it keeps until the app ends: so the answer stays */
    static boolean mode() { int m = mode; return m != 0 ? m > 0 : decide(); }
    private static synchronized boolean decide() {
        if (mode != 0) return mode > 0;
        Application a = ActivityThread.currentApplication(); if (a == null) return false;
        int m = -1;
        try {
            if (!acquire.on() || !"0".equals(Pref.MenuValueString("quick_save")) || acquire.flag154(OFF)) { mode = m; return false; }     // chosen in the menu, not only never set
            SharedPreferences k = keep(); int bad = k.getInt("bad", 0), starts = k.getInt("starts", 0) + 1; String open = k.getString("open", ""), why = k.getString("why", "");
            if (why.length() == 0 && open.length() > 0) {
                int e = ended(a); boolean asRaw = open.equals(TOOKRAW), closed = e == 1 || e == 10 || e == 11, memory = e == 2 || e == 3; say("the app ended while " + open + ", reason " + e + " (2, 3 memory, 4, 5 crash, 6 hanging, 1, 10, 11 closed)");
                if (!closed && open.equals(WRITE)) { k.edit().putBoolean("dim", true).commit(); say("no more light for the frames from now on"); } else if (!closed && asRaw && !memory) k.edit().putInt("raw", k.getInt("raw", 0) + 1).commit(); else if (!closed) bad = tried(bad, k.getInt("recipe", 0), memory);
            }
            if (why.length() == 0 && starts > 3) why = "the app ended 3 times right after its start";
            recipe = pick(bad, acquire.flag154(ZERO)); if (why.length() == 0 && recipe < 0) why = "every way to merge was tried";
            way = Math.max(recipe, 1); k.edit().putInt("bad", bad).putInt("starts", starts).putInt("recipe", way).putString("open", "").putString("why", why).commit();
            if (why.length() > 0) { say("off: " + why); tell("200 MP test is off: " + why + ". ER is the normal 50 MP ER. Choose ER again in the menu to start over."); mode = m; return false; }
            raw = !acquire.flag154(X96Cell513.OFF) && k.getInt("raw", 0) < 2 && X96Cell513.lib();
            m = 1; say((raw ? "raw frames, put in order here (off: " + X96Cell513.OFF + "); " : "frames put in order by vivo" + (acquire.flag154(X96Cell513.OFF) ? "" : ", raw ones failed " + k.getInt("raw", 0) + " times") + "; ") + "on: 35 and 85 mm, merge " + RECIPE[recipe][0] + ", " + RECIPE[recipe][1] + " frame(s), stills " + (k.getInt("keys", 0) == 0 ? "to both RAW streams" : "to the 200 MP stream only") + ", given up so far " + bad + (starts > 1 ? ", start " + starts : "") + "; off: " + OFF);
        } catch (Throwable t) { m = -1; say("off: " + t); }
        mode = m; return m > 0;
    }
    static int tried(int bad, int r, boolean memory) { bad |= 1 << r; if (memory && r == 2) bad |= 3; return bad; }                 // merge 3 needs more memory than merge 0
    static int pick(int bad, boolean zero) { int[] o = zero ? new int[] {2, 3, 1} : new int[] {1, 2, 3}; for (int r : o) if ((bad >> r & 1) == 0) return r; return -1; }
    /** how many frames there is memory for */
    static int frames(int merge, int most, long free, boolean tele) { int n = 1; if (merge == 3) { for (int m : tele ? ROOM85 : ROOM35) if (free >= m) n++; } else n = (int) Math.max(1, (free - 1200) / 400); return Math.min(most, n); }
    /** {recipe, frames} of this photo. more: more than 3 are worth it. Merge 3 with one frame only makes no sense, then merge 0 */
    static int[] choose(int base, int bad, long free, boolean tele, boolean more) {
        int r = base, n = frames(RECIPE[r][0], RECIPE[r][1], free, tele);
        if (r == 1 && n < 2) { for (int k = 2; k < RECIPE.length; k++) if ((bad >> k & 1) == 0) { r = k; break; } n = frames(RECIPE[r][0], RECIPE[r][1], free, tele); }
        int m = frames(3, RECIPE[0][1], free, tele); if (r == 1 && more && m > n && (bad & 1) == 0) { r = 0; n = m; } return new int[] {r, n};
    }
    private static int ended(Application a) { List<ApplicationExitInfo> l = ((ActivityManager) a.getSystemService("activity")).getHistoricalProcessExitReasons(a.getPackageName(), 0, 1); return l.isEmpty() ? 0 : l.get(0).getReason(); }

    static boolean cam(Object id) { return ("3".equals(id) || "5".equals(id)) && mode(); }
    /** the camera that is open now. (Not X96ID: that is 5 for the 200 mm as well, the 85 mm camera with its extra lens, 9) */
    static boolean on() { return cam(p().get("X96_388_device")); }

    // ---------------------------------------------------------------- what GCam is told

    /** acquire.apply("sensor"): GCam's data of a camera, the size of its picture */
    static int wide(Object id, int w) { return cam(id) ? W : w; }
    static int high(Object id, int h) { return !cam(id) ? h : "3".equals(id) ? H35 : H85; }
    /** X96Mem489.counts: viewfinder frames GCam puts into a photo; and GCam's HDR+ Enhanced */
    static int few(int n) { try { return cam(LensValue.CurrentLensID()) ? Math.min(n, RECIPE[0][1]) : n; } catch (Throwable t) { return n; } }
    static Object enhanced(Object n) { return n instanceof Integer && on() && acquire.he() ? Integer.valueOf(Math.min((Integer) n, Math.max(1, count))) : n; }
    /** acquire.apply(ShotParams), after everything else */
    static void merge(Object o) {
        try {
            if (!on() || !(o instanceof ShotParams)) return; ShotParams s = (ShotParams) o; int m = RECIPE[way][0];
            GcamModuleJNI.ShotParams_merge_method_override_set(s.a, s, m); GcamModuleJNI.ShotParams_bento_enabled_set(s.a, s, false); GcamModuleJNI.ShotParams_bento_force_apply_set(s.a, s, false);
            // the library he uses (J0qZ96x) has "Bento always on" built in: bento_enabled_set writes 1, whatever it is given. The setter of the byte behind it, given an address that is one lower, writes this one
            boolean b = bento(s); if (b) GcamModuleJNI.ShotParams_bento_use_separable_merge_set(s.a - 1, s, false); say("GCam: merge " + m + ", dark frame (Bento) " + (!b ? "off" : bento(s) ? "STILL ON" : "off, against the library"));
        } catch (Throwable t) { say("merge: " + t); }
    }
    /** ShotParams.bento_enabled. Java has no getter for it; it lies one byte behind cyclops_use_psl_for_base_frame */
    private static boolean bento(ShotParams s) { return GcamModuleJNI.ShotParams_cyclops_use_psl_for_base_frame_get(s.a + 1, s); }
    /** acquire.apply("noise"): what the camera says about the noise of a frame. The usual step halves it in HDR+ Enhanced, which is right for 50 MP and too little here. null: not 200 MP */
    static Object noise(Object o) {
        if (!(o instanceof Pair[]) || !on()) return null; Shot x = shot; double f = x != null && x.loud > 0 ? x.loud : 0.85; Pair<?, ?>[] p = (Pair<?, ?>[]) o, q = new Pair<?, ?>[p.length];
        for (int i = 0; i < p.length; i++) q[i] = p[i] == null ? null : new Pair<>((Double) p[i].first * f, (Double) p[i].second * f); return q;
    }
    /** acquire.apply(black level the camera gives for a frame, what LMC makes of it): for its 200 MP frames vivo's camera says 0 (seen with P29), but black lies at 64 there as it does at 50 MP */
    static Object black(Object said, Object lmc) {
        if (!(lmc instanceof float[]) || !on()) return lmc; float[] f = (float[]) lmc; boolean ok = f.length >= 4; for (int i = 0; ok && i < 4; i++) ok = f[i] > 56 && f[i] < 72;
        if (ok) return lmc; once("black: " + Arrays.toString(f) + ", GCam gets 64"); return new float[] {64, 64, 64, 64};
    }
    /** X96Meta153.a, X96Pro471.a: what the camera says about one of our frames. Its 200 MP frames have no white balance (found by RawR): null sends GCam to the last frame of the viewfinder, for colours and lens shading always, for noise and digital gain
     *  when there is nothing usable */
    static Object said(CaptureResult r, CaptureResult.Key<?> k) {
        Object v = r.get(k); if (v == null || !on()) return v;
        if (k.equals(CaptureResult.COLOR_CORRECTION_GAINS) || k.equals(CaptureResult.COLOR_CORRECTION_TRANSFORM) || k.equals(CaptureResult.STATISTICS_LENS_SHADING_CORRECTION_MAP)) return null;
        if (k.equals(CaptureResult.CONTROL_POST_RAW_SENSITIVITY_BOOST)) return (Integer) v < 100 ? null : v;
        if (k.equals(CaptureResult.SENSOR_EXPOSURE_TIME)) { double[] l = lit; return lifted(v, l) ? (Object) Math.round((Long) v / l[1]) : v; }          // the frame was brought back to the planned light: level()
        if (k.equals(CaptureResult.SENSOR_NOISE_PROFILE)) for (Object p : (Object[]) v) if (!((Double) ((Pair<?, ?>) p).first > 0)) return null;
        return v;
    }
    /** X96Pro471.j, X96Meta153.j: GCam's library reads the lens shading out of the whole result by itself: that of the viewfinder as well */
    static Object whole(Object r, pro view) {
        try { if (on()) { Object v = view.j().a; if (v instanceof TotalCaptureResult) { once("colours and lens shading of the 200 MP frames: from the viewfinder"); return v; } once("no result of the viewfinder for the 200 MP frames"); } } catch (Throwable t) { once("viewfinder's result: " + t); }
        return r;
    }

    // ---------------------------------------------------------------- the session

    private static final String[] KEY = {"vivo.control.ultra_highresolution", "vivo.control.is_ProRaw_on", "vivo.control.echo.mode", "vivo.control.scenery.subfunction", "vivo.control.session.uiSwitch_state"};
    private static final int[] VAL = {1, 2, 2, 5, 2};

    /** acquire.apply(CameraDevice, request of GCam): the same keys on the session and on every request. No is_pro_mode and no ui module here: the first freezes GCam's exposure, the second its picture */
    static boolean view(Object id, Object o) {
        if (!cam(id)) return false; if (raw) { once("camera " + id + ": no vivo keys on GCam's requests, for raw frames"); return true; }
        for (int i = 0; i < KEY.length; i++) try { ((pic) o).q(new CaptureRequest.Key<>(KEY[i], Integer.class), VAL[i]); } catch (Throwable t) { once("key " + KEY[i] + ": " + t); }
        once("camera " + id + ": GCam's requests carry the 200 MP keys"); return true;
    }
    /** acquire.apply(CameraDevice, streams): our reader; null: the one for 50 MP */
    static ImageReader reader(Object id) {
        if (!cam(id)) return null; int h = high(id, 0); int n = RECIPE[0][1] + 2; ImageReader r = ImageReader.newInstance(W, h, 32, n, 0x1000000L); say("camera " + id + ": RAW16 stream " + W + "x" + h + " for " + n + " pictures"); return r;
    }
    /** pox.a: GCam made a picture reader */
    public static void seen(Object o) {
        try { ImageReader r = (ImageReader) o; if (r.getImageFormat() == 32 && r.getWidth() == 4080) { if (r.getHeight() == 3064) small35 = r; else if (r.getHeight() == 3072) small85 = r; } } catch (Throwable t) { }
    }
    /** acquire.apply("onConfigured"): the camera took the streams */
    static void ready(final Object s) {
        try {
            if (!on()) return; starAt = 0; final long t = now(); say("camera " + p().get("X96_388_device") + ": session ready");
            hand().postDelayed(new Runnable() { public void run() { keep().edit().putInt("starts", 0).apply(); } }, 1500);
            hand().postDelayed(new Runnable() { public void run() {
                Object b = p().get("X96HB366"); if (p().get("X96S") != s || p().get("X96STOP282") != null || shot != null) return;
                if (b instanceof Long && (Long) b >= t) say("viewfinder runs"); else if (raw) unraw("no picture in the viewfinder for 6 s"); else refused("no picture in the viewfinder for 6 s");
            } }, 6000);
        } catch (Throwable t) { say("ready: " + t); }
    }
    /** X96View498.failed, .error */
    static void failed(Object s) { try { if (cam(((CameraCaptureSession) s).getDevice().getId())) if (raw) unraw("the camera did not take the streams"); else refused("the camera did not take the 200 MP stream"); } catch (Throwable t) { say("failed: " + t); } }
    static void error(Object d, int code) {
        try {
            if (!cam(((CameraDevice) d).getId())) return; int n = keep().getInt("errors", 0) + 1; say("camera error " + code + (n > 1 ? ", number " + n : "")); Shot x = shot; if (x != null && x.phase != GCAM) { over(x, "camera error " + code); return; }
            if (code > 3) { keep().edit().putInt("errors", n).commit(); if (n >= 3) refused("camera error " + code + ", 3 times"); }
        } catch (Throwable t) { say("error: " + t); }
    }
    private static synchronized void refused(String why) {
        if (mode < 0) return; mode = -1; say("off: " + why + ", the app starts anew with the old ER"); keep().edit().putString("why", why).putString("open", "").commit(); again();
    }
    static void again() { new Handler(Looper.getMainLooper()).postDelayed(new Runnable() { public void run() { try { add.camera_fast_restart = 1; add.onRestart(); } catch (Throwable t) { say("restart: " + t); } } }, 300); }
    /** acquire.onClick: a mode was chosen in the menu */
    static void chosen(int m) { if (m == 0) keep().edit().putInt("bad", 0).putInt("starts", 0).putInt("errors", 0).putInt("keys", 0).putInt("raw", 0).putBoolean("dim", false).putString("why", "").putString("open", "").commit(); }

    // ---------------------------------------------------------------- more light

    private static final String TOOK = "the camera took the 200 MP frames", TOOKRAW = "the camera took raw 200 MP frames", WRITE = "a 200 MP frame was brought back to the planned light";
    private static final long LIT = 1500000000L;                                                           // ns x ISO of the viewfinder, as X96Dark483: over it, it is a room, not daylight
    private static volatile double star, red = 2, blue = 1.6; private static volatile long starAt, starLight;    // the viewfinder: how bright its brightest thousandth is, in parts of what a pixel holds; its white balance; when; with how much light (ns x ISO)
    private static volatile double[] lit;                                                                  // {shutter, so many times the light GCam planned} of this photo; null: as planned
    private static boolean lifted(Object ns, double[] l) { return l != null && ns instanceof Long && Math.abs((Long) ns - l[0]) < l[0] * .02; }

    /** acquire.apply("raw"): GCam measures the light on a viewfinder frame, about five times a second. How far is it from being blown out? */
    static void look(Object o) {
        try {
            if (!(o instanceof prw) || !on() || shot != null) return; prw q = (prw) o; int w = q.c() & ~7, h = q.b(); if (q.a() != 32 || w < 1000 || w > 4200) return;
            prv l = (prv) q.g().get(0); Object g = p().get("X96WB382"); double r = red, b = blue; if (g instanceof RggbChannelVector) { RggbChannelVector v = (RggbChannelVector) g; r = v.getRed() / v.getGreenEven(); b = v.getBlue() / v.getGreenEven(); }
            ShortBuffer m = l.getBuffer().duplicate().order(ByteOrder.nativeOrder()).asShortBuffer(); int st = l.getRowStride() / 2; middle = middle(m, st, w, h, w / 8);
            star = brightest(l.getBuffer().duplicate().order(ByteOrder.nativeOrder()).asShortBuffer(), l.getRowStride() / 2, w, h, r, b); red = r; blue = b; starLight = acquire.vt468(); starAt = now(); if (raw && scale > 1023) unraw("the viewfinder comes with " + scale + " steps");
        } catch (Throwable t) { once("viewfinder not read: " + t); }
    }
    private static volatile double middle; private static volatile int scale;                                   // the mean green in the middle of the viewfinder, over black; the value of a full pixel there
    /** mean green over black (64) in the middle quarter: R G / G B */
    private static double middle(ShortBuffer b, int st, int w, int h, int step) { long v = 0; int n = 0; step = Math.max(2, step / 32 & ~1); for (int y = h * 3 / 8 & ~1; y < h * 5 / 8; y += step) for (int x = w * 3 / 8 | 1; x < w * 5 / 8; x += step, n++) v += b.get(y * st + x) & 0xffff; return (double) v / n - 64; }
    /** vivo puts the frames in order again, from the next session on */
    private static synchronized void unraw(String why) { if (!raw) return; raw = false; say("no raw frames: " + why); keep().edit().putInt("raw", 2).commit(); again(); }
    /** 1 cell in 1000 is brighter than this, 1: full. Green is full first; from there on red and blue tell, by the white balance, how bright a white or grey place really is, up to 2.4. 9: more than that. s: a frame of the viewfinder, RGGB of 10 (12, 14) bits */
    static double brightest(ShortBuffer s, int st, int w, int h, double red, double blue) {
        short[] a = new short[w], c = new short[w]; int[] n = new int[129]; int top = 0, all = 0;
        for (int y = 16; y + 1 < h; y += 32) { ((Buffer) s).position(y * st); s.get(a); for (int x = 0; x < w; x++) top = Math.max(top, a[x] & 0xffff); }
        int full = top > 4200 ? 16383 : top > 1100 ? 4095 : 1023; scale = full; double black = full / 16.0, k = 1 / (full - black);
        for (int y = 16; y + 1 < h; y += 16) {
            ((Buffer) s).position(y * st); s.get(a); ((Buffer) s).position((y + 1) * st); s.get(c);
            for (int x = 0; x + 3 < w; x += 4, all++) {                                                    // two cells side by side: a single hot pixel does not count
                double r = (Math.min(a[x] & 0xffff, a[x + 2] & 0xffff) - black) * k, b = (Math.min(c[x + 1] & 0xffff, c[x + 3] & 0xffff) - black) * k;
                double g = (Math.min(Math.max(a[x + 1] & 0xffff, c[x] & 0xffff), Math.max(a[x + 3] & 0xffff, c[x + 2] & 0xffff)) - black) * k, m = Math.max(g, Math.max(r, b));
                if (m > .94) m = r > .94 ? 9 : b > .94 ? Math.max(1.5, r * red * 1.15) : Math.max(m, Math.max(r * red, b * blue));
                n[(int) Math.max(0, Math.min(128, m * 40))]++;
            }
        }
        int t = 0; for (int i = 128; i >= 0; i--) if ((t += n[i]) * 1000L > all) return i == 128 ? 9 : (i + 1) / 40.0; return 9;
    }
    /** how much more light than planned: the brightest thousandth of the frames comes to 0.9 of what a pixel holds, twice at most (more would make what moves softer), up to 4 times (X96_511) while the shutter stays at 3 ms or shorter: the more light, the
     *  less the camera smooths away; never over 6.5 ms, 5 on the 85 mm. At the same shutter and ISO a 200 MP frame of the 35 mm has 0.76 of the light of a viewfinder frame,
     *  one of the 85 mm 1.06 (GCam's own measurements, 29 Dec) */
    static double more(double star, long seen, long et, int iso, boolean tele) {
        if (!(star > 0) || star > 2.4 || seen <= 0 || et <= 0 || iso <= 0) return 1;
        double k = Math.min(Math.min(.9 * seen / (star * (tele ? 1.08 : .8)) / ((double) et * iso), Math.max(2, Math.min(4, 3e6 / et))), (tele ? 5e6 : 6.5e6) / et); return k < 1.25 ? 1 : k;
    }
    /** the shutter in dim light when nothing moves (ns): up to 30 ms on the 35 mm, 20 on the 85 mm, whole flickers of the lamps, not under ISO 50. One step under a quarter longer is not worth it */
    static long steady(long et, int iso, double flicker, boolean tele) { double t = Math.min((double) et * iso / 50, tele ? 2e7 : 3e7); if (t >= flicker * .98) t = Math.floor(t / flicker + .02) * flicker; return t >= 1.25 * et ? Math.round(t) : et; }
    /** X96_490 compares the viewfinder frames, five a second. Nothing has moved for a second: each frame gets more light, at a lower ISO, the photo stays as bright */
    private static void calm(Shot x) {
        try {
            if (x.iso <= 60 || acquire.vt468() <= LIT || p().get("X96MANUALNS") != null || acquire.flag154(SHUTTER)) return;
            float[] a = X96Move490.scene((float[][]) X96Hold.field(X96Move490.class, "seen").get(null), now() - X96Hold.field(X96Move490.class, "T0").getLong(null)); if (a[0] != 0) { say("shutter: as planned, " + (a[0] > 0 ? "something moves" : "not known if something moves")); return; }
            Object v = p().get("X96VET"); double z = v instanceof Long ? (Long) v / 1e7 : 0, k = Math.rint(z * 1.2); boolean sixty = z > .8 && Math.abs(z * 1.2 - k) < .01 && k % 4 != 0 && Math.abs(z - Math.rint(z)) > .01;                       // the viewfinder's shutter is a multiple of one flicker
            long e = steady(x.et, x.iso, sixty ? 1e8 / 12 : 1e7, "5".equals(x.cam)); if (e == x.et) { say("shutter: as planned"); return; }
            int i = (int) Math.max(50, Math.rint((double) x.et * x.iso / e)); say(String.format(Locale.US, "shutter: nothing moves, %.1f ms ISO %d in place of %.1f ms ISO %d, %.1f x the light; off: %s", e / 1e6, i, x.et / 1e6, x.iso, (double) e / x.et, SHUTTER)); x.et = e; x.iso = i;
        } catch (Throwable t) { say("shutter: as planned, " + t); }
    }
    private static double room(Shot x) {
        lit = null; int i = x.iso; long old = now() - starAt, seen = starLight; double s = star; boolean off = acquire.flag154(LIGHT) || keep().getBoolean("dim", false);
        if (off || old > 3000 || p().get("X96MANUALNS") != null) { say("light: as planned, " + (off ? "more is switched off" : old > 3000 ? "viewfinder not looked at" : "set by hand")); return 1; }
        double k = more(s, seen, x.et, i, "5".equals(x.cam)); if (k > 1) lit = new double[] {Math.round(x.et * k), k};
        say(String.format(Locale.US, "light: the brightest thousandth of the viewfinder is at %.2f of what a pixel holds, with %.2f ms at ISO 50; GCam plans %.2f ms: %s; off: %s", s, seen / 5e7, x.et / 5e7 * i, k > 1 ? String.format(Locale.US, "the frames get %.2f x that", k) : "no more", LIGHT)); return k;
    }
    /** a frame came with more light than planned: back to the planned one. And the camera's 200 MP frames of the 35 mm end with some black columns: they get the pixels beside them. What was done; null: the frame is lost */
    private static String bring(ByteBuffer b, int rs, int h, Shot x, double light) {
        boolean half = false;
        try {
            if (x.rim < 0) x.rim = rim(b, rs, h); if (light == 1 && x.rim == 0) return "";
            if (b.isReadOnly()) { lit = null; x.light = 1; x.rim = 0; return "the frames cannot be written to: GCam is told their real light"; }
            SharedPreferences k = keep(); boolean first = !k.getBoolean("written", false); if (first) k.edit().putString("open", WRITE).commit();
            long t = now(); half = true; long[] f = light == 1 ? null : level(b, rs, h, light, x.rim, red, blue, full(b, rs, h)); if (f == null) fill(b, rs, h, x.rim); t = now() - t;
            if (first) k.edit().putBoolean("written", true).putString("open", raw ? TOOKRAW : TOOK).commit();
            return (f == null ? "" : String.format(Locale.US, "%.2f x the planned light, brought back; brightest %d, green full in %d cells of 50 million; ", light, f[1], f[0])) + x.rim + " dark columns at the right edge" + (x.rim > 0 ? " filled" : "") + "; " + t + " ms";
        } catch (Throwable t) { say("frame not brought back: " + t); if (half) return null; lit = null; x.light = 1; x.rim = 0; return ""; }
    }
    /** how many columns at the right edge are darker than they should be (an even number, 0: none): on the 35 mm the last 6, black in one photo, down to half in the next. In at least half of 16 bands across the picture, so an object there does not count; and nothing that goes on for 10 and more, that is a shadow */
    static int rim(ByteBuffer b, int rs, int h) {
        double[][] r = new double[32][16]; int k = 0;
        for (int d = 0; d < 16; d++) {
            double[] m = new double[32], u = new double[2]; for (int n = 0; n < 60; n++) { int y = (int) ((d * 60L + n) * h / 960) & ~1; for (int i = 0; i < 32; i++) m[i] += (b.getShort(y * rs + (W - 32 + i) * 2) & 0xffff) - 64; }
            for (int i = 0; i < 16; i++) u[i & 1] += m[i] / 8; if (u[0] < 180 || u[1] < 180) continue; for (int i = 0; i < 32; i++) r[i][k] = m[i] / u[i & 1]; k++;                            // under 3 steps of light: too dark there to tell
        }
        if (k < 3) return 0; int n = 0; while (n < 10) { double[] q = Arrays.copyOf(r[31 - n], k); Arrays.sort(q); if (q[k / 2] > .94) break; n++; } return n < 2 || n == 10 ? 0 : n + 1 & ~1;
    }
    private static void fill(ByteBuffer b, int rs, int h, int rim) { for (int y = 0; y < h; y++) for (int x = W - rim; x < W; x++) b.putShort(y * rs + x * 2, b.getShort(y * rs + (x - rim) * 2)); }
    /** every value over black / light. red, blue: the white balance, full: the value of a full pixel. {cells with a full green, brightest value of the frame} */
    static long[] level(final ByteBuffer b, final int rs, final int h, double light, final int rim, double red, double blue, final int full) throws Exception {
        final int q = (int) Math.rint(65536 / light), wr = (int) Math.rint(red * 256), wb = (int) Math.rint(blue * 256); final AtomicInteger next = new AtomicInteger(), top = new AtomicInteger(); final AtomicLong cells = new AtomicLong(); final Throwable[] bad = new Throwable[1];
        Runnable r = new Runnable() { public void run() {
            try {
                short[] a = new short[W], c = new short[W], d = new short[W], e = new short[W]; ShortBuffer s = b.duplicate().order(ByteOrder.LITTLE_ENDIAN).asShortBuffer(); int st = rs / 2, m = 0; long n = 0;
                for (int y; (y = next.getAndAdd(64)) < h; ) for (int z = Math.min(y + 64, h); y + 1 < z; y += 2) {
                    ((Buffer) s).position(y * st); s.get(a); ((Buffer) s).position((y + 1) * st); s.get(c);
                    int t = Math.max(row(a, d, q, y), row(c, e, q, y + 1)); if (t > full - 63) n += refill(a, c, d, e, q, wr, wb, full - 64); m = Math.max(m, t);
                    for (int x = W - rim; x < W; x++) { d[x] = d[x - rim]; e[x] = e[x - rim]; }
                    ((Buffer) s).position(y * st); s.put(d); ((Buffer) s).position((y + 1) * st); s.put(e);
                }
                cells.addAndGet(n); for (int t; (t = top.get()) < m && !top.compareAndSet(t, m); ) { }
            } catch (Throwable t) { bad[0] = t; }
        } };
        Thread[] l = new Thread[3]; for (int i = 0; i < 3; i++) { l[i] = new Thread(r, "x510"); l[i].start(); } r.run(); for (Thread t : l) t.join();
        if (bad[0] != null) throw new Exception(bad[0]); return new long[] {cells.get(), top.get()};
    }
    /** one row, from s to d. A value between two steps becomes the lower or the upper one, and the difference goes on to the next pixel of the same colour: over a few pixels nothing is lost. A little chance in it, so that no pattern comes out. Returns the brightest */
    private static int row(short[] s, short[] d, int q, int y) {
        int r = y * 0x9E3779B1 + 0x3C6EF372, e = r >> 16, f = r * 0x2C1B3C6D >> 16, top = 0;
        for (int x = 0; x + 1 < s.length; x += 2) {
            int v = Math.min(s[x] & 0xffff, 1023), w = Math.min(s[x + 1] & 0xffff, 1023); top = Math.max(top, Math.max(v, w));
            r = r * 1664525 + 1013904223; int t = (v - 64) * q + e, o = t + 32768 + (r >> 17) >> 16; e = t - (o << 16); d[x] = (short) (o + 64);
            r = r * 1664525 + 1013904223; t = (w - 64) * q + f; o = t + 32768 + (r >> 17) >> 16; f = t - (o << 16); d[x + 1] = (short) (o + 64);
        }
        return top;
    }
    /** Green is full first, at 2.4 x less light than red. Where it is (or blue), it is worked out from red and blue by the white balance, so a bright cloud stays as bright, and as white, as in a frame with the planned light. a, c: two rows as they came
     *  (R G, G B), d, e: brought back; wr, wb: white balance x 256; top: a full pixel, over black. Returns the number of cells with a full green */
    private static int refill(short[] a, short[] c, short[] d, short[] e, int q, int wr, int wb, int top) {
        int n = 0, lo = top - 63;
        for (int x = 0; x + 1 < a.length; x += 2) {
            int r = a[x] - 64, g = a[x + 1] - 64, h = c[x] - 64, b = c[x + 1] - 64; if (Math.max(Math.max(g, h), b) <= lo) continue; if (Math.max(g, h) >= top - 13) n++;
            int s = r * wr >> 8; if (b <= lo) s = Math.max(s, b * wb >> 8);                                // how much green there must be
            if (g > lo) d[x + 1] = less(g + Math.max(s - g, 0) * Math.min(g - lo, 50) / 50, q); if (h > lo) e[x] = less(h + Math.max(s - h, 0) * Math.min(h - lo, 50) / 50, q);
            if (b > lo) e[x + 1] = less(b + Math.max(r * wr / wb - b, 0) * Math.min(b - lo, 50) / 50, q);
        }
        return n;
    }
    private static short less(int v, int q) { return (short) Math.min(1023, 64 + (v * q + 32768 >> 16)); }
    /** the value of a full pixel: the highest one there is, when it is there often enough */
    static int full(ByteBuffer b, int rs, int h) {
        int m = 0, n = 0; for (int i = 0; i < 400000; i++) { int v = b.getShort((int) ((i * 1789L + 7) % h) * rs + (int) ((i * 2671L + 5) % W) * 2) & 0xffff; if (v > m) { m = v; n = 1; } else if (v == m) n++; } return m >= 900 && m < 1023 && n > 40 ? m : 1023;
    }

    // ---------------------------------------------------------------- the photo: camera

    /** acquire.apply("acquire"): the shutter was pressed. True: not now, one 200 MP photo at a time */
    static boolean busy() {
        Shot x = shot; if (x == null) { press(); return false; }
        tell(x.phase == GCAM ? "The 200 MP photo before is still being made (" + (now() - x.t0) / 1000 + " s)" : x.cued ? "The 200 MP frames are still coming" : "Hold still, the 200 MP frames are being taken"); return true;
    }
    /** which merge this photo gets; it is in the name of the file, so it is chosen before GCam makes that */
    private static void press() {
        try { if (!on()) return; long free = mem("MemAvailable:"); boolean dim = acquire.vt468() > LIT, more = !raw && (dim || acquire.flag154(MANY)) && !acquire.flag154(THREE);
            int[] c = choose(recipe, keep().getInt("bad", 0), free, "5".equals(p().get("X96_388_device")), more); if (RECIPE[c[0]][0] != RECIPE[recipe][0]) say("only " + free + " MB free, this photo gets merge " + RECIPE[c[0]][0]); way = c[0]; count = c[1];
            say(count + " frame(s): " + free + " MB free, " + (raw ? "raw, 3 at most" : more ? dim ? "dim light, as many as fit" : "as many as fit, " + MANY : dim ? "3 at most, " + THREE : "3 at most by day")); acquire.tg(); } catch (Throwable t) { say("press: " + t); }
    }
    /** what acquire.fire150 has put on the still by then: a raw frame wants none of it */
    private static final String[] VIVO = {"vivo.control.is_ProRaw_on", "vivo.control.echo.mode", "vivo.control.scenery.subfunction", "vivo.control.session.uiSwitch_state", "vivo.control.is_pro_mode", "com.vivo.current_ui_module", "vivo.control.ai_highresolution", "vivo.control.ultra_highresolution"};
    /** acquire.fire150: keys of the still. The first two (50 MP) are left out there when this is on(). True: no forceSensorMode */
    static boolean still(Object o) {
        if (!on()) return false; CaptureRequest.Builder b = (CaptureRequest.Builder) o; if (raw) { for (String k : VIVO) b.set(new CaptureRequest.Key<Integer>(k, Integer.class), null); set(b, X96Cell513.MODE, new int[] {0}); built = b; return true; }
        set(b, KEY[0], 1); set(b, "vivo.control.camera_scenery_pro", (byte) 1);
        set(b, "vivo.control.onlyDng", 1); set(b, "vivo.control.isCapture", 0); set(b, "vivo.control.sensorMode", 0); set(b, "vivo.control.isUpscale", 1); set(b, "vivo.control.isPAPNeeded", (byte) 1); built = b; return true;
    }
    @SuppressWarnings({"unchecked", "rawtypes"})
    static void set(CaptureRequest.Builder b, String k, Object v) { try { b.set(new CaptureRequest.Key(k, v.getClass()), v); } catch (Throwable t) { once("key " + k + ": " + t); } }

    /** acquire.fire150, in place of sending the 50 MP burst. GCam's thread, under the lock of acquire */
    static void go(Object s, Object cb, Object h) {
        Shot x = new Shot();
        try {
            Map<Object, Object> p = p(); x.gen = p.get("X96GEN150"); x.s = (CameraCaptureSession) s; x.cb = (CameraCaptureSession.CaptureCallback) cb; x.hd = (Handler) h; x.b = built; x.cam = String.valueOf(p.get("X96_388_device")); x.r = (ImageReader) p.get("X96R");
            long free = mem("MemAvailable:"); x.recipe = way; x.want = Math.max(1, count); x.both = !raw && keep().getInt("keys", 0) == 0 ? 1 : 0;
            x.et = x.b.get(CaptureRequest.SENSOR_EXPOSURE_TIME); x.iso = x.b.get(CaptureRequest.SENSOR_SENSITIVITY); calm(x); x.light = room(x); x.l = list(x); p.put("X96N", 0); p.put("X96M358", x.want); p.put("X96ZP222", 1); p.put("X96RC", 99); p.put("X96Sent392", x.gen); p.remove("X96UREQ189"); p.remove("X96USET189"); p.remove("X96SHORT149"); p.remove("X96GF366G");
            shot = x; X96Dark483.mix(x.l); X96Hold.arm(s, x.l);
            CaptureRequest q = x.l.get(x.l.size() - 1); say("photo: camera " + x.cam + ", " + x.want + " frame(s) of " + q.get(CaptureRequest.SENSOR_EXPOSURE_TIME) + " ns (planned " + x.et + ") ISO " + q.get(CaptureRequest.SENSOR_SENSITIVITY) + ", merge " + RECIPE[way][0] + ", " + free + " MB free, Java may use " + (Runtime.getRuntime().maxMemory() >> 20) + " MB");
            hand().post(new Step(x, 0));
        } catch (Throwable t) { say("photo: " + t); over(x, String.valueOf(t)); }
    }
    /** the stills; HDR+ Enhanced takes its first frame shorter. Every one has numbers of its own */
    private static List<CaptureRequest> list(Shot x) {
        CaptureRequest.Builder b = x.b; Surface u = small(x.cam); if (u == null) x.both = 0; if (x.both > 0) b.addTarget(u);
        List<CaptureRequest> l = new ArrayList<>(); Object f = p().get("X96SHORT149"); Long e = Math.round(x.et * x.light); Integer i = x.iso; long id = SystemClock.elapsedRealtimeNanos();
        for (int n = 0; n < x.want; n++, id += 1000) {
            boolean dark = n == 0 && x.want > 1 && f instanceof CaptureRequest; b.set(CaptureRequest.SENSOR_EXPOSURE_TIME, dark ? ((CaptureRequest) f).get(CaptureRequest.SENSOR_EXPOSURE_TIME) : e); b.set(CaptureRequest.SENSOR_SENSITIVITY, dark ? ((CaptureRequest) f).get(CaptureRequest.SENSOR_SENSITIVITY) : i);
            if (!raw) { set(b, "vivo.control.requestId", id); set(b, "vivo.control.frameFlag", id); set(b, "vivo.control.globalCaptureId", id + 5); } l.add(b.build());
        }
        return l;
    }
    private static Surface small(String cam) { ImageReader r = "3".equals(cam) ? small35 : small85; try { return r == null ? null : r.getSurface(); } catch (Throwable t) { return null; } }

    /** what happens on our own thread. 0: the decision frame, 1: it is there, or took too long, 2: look after the photo */
    static final class Step implements Runnable {
        final Shot x; final int what; final long at; Step(Shot x, int what) { this.x = x; this.what = what; at = x.at; }
        public void run() {
            try { if (what == 0 && raw) { hand().postDelayed(new Step(x, 2), 200); burst(x); } else if (what == 0) choose(x); else if (what == 1) { if (x.phase == CHOOSE && x.at == at) { say("no decision frame for " + DECIDE + " ms, the stills go anyway"); burst(x); } } else watch(x); }
            catch (Throwable t) { say("step " + what + ": " + t); over(x, String.valueOf(t)); }
        }
    }
    static final class Choice extends CameraCaptureSession.CaptureCallback {
        final Shot x; Choice(Shot x) { this.x = x; }
        public void onCaptureCompleted(CameraCaptureSession s, CaptureRequest q, TotalCaptureResult r) {
            if (x.phase != CHOOSE) return;
            try { say("decision frame after " + (now() - x.at) + " ms: ISO " + r.get(CaptureResult.SENSOR_SENSITIVITY) + ", sensor mode " + seamless(r)); burst(x); } catch (Throwable t) { say("burst: " + t); over(x, String.valueOf(t)); }
        }
        public void onCaptureFailed(CameraCaptureSession s, CaptureRequest q, CaptureFailure f) { say("decision frame failed, reason " + f.getReason()); }
    }
    /** closes the pictures of the small YUV stream, nobody looks at them */
    static final class Drain implements ImageReader.OnImageAvailableListener {
        public void onImageAvailable(ImageReader r) { try { for (Image i; (i = r.acquireLatestImage()) != null; ) i.close(); } catch (Throwable t) { once("YUV: " + t); } }
    }

    /** one frame at the lowest gain into the small YUV stream: on it the camera chooses between its full sensor mode and the binned one, for the stills to come */
    static void choose(Shot x) throws Exception {
        if (gone(x)) return; x.phase = CHOOSE; x.at = now(); if (x.lines == 0) hand().postDelayed(new Step(x, 2), 200);
        ImageReader y = (ImageReader) p().get("X96Y413"); if (y == null) { say("no YUV stream, no decision frame"); burst(x); return; }
        Drain d = new Drain(); d.onImageAvailable(y); y.setOnImageAvailableListener(d, hand());
        CaptureRequest.Builder b = x.s.getDevice().createCaptureRequest(1); for (int i = 0; i < KEY.length; i++) set(b, KEY[i], VAL[i]);
        set(b, "vivo.control.is_pro_mode", 1); set(b, "vivo.control.camera_scenery_pro", (byte) 1); set(b, "com.vivo.current_ui_module", 74);
        Object v = p().get("X96VET"); long e = v instanceof Long ? (Long) v : 33333333L; int iso = 50; Range<Integer> fps = null;
        try {
            CameraCharacteristics c = ((CameraManager) ActivityThread.currentApplication().getSystemService("camera")).getCameraCharacteristics(x.cam);
            Range<Integer> i = c.get(CameraCharacteristics.SENSOR_INFO_SENSITIVITY_RANGE); if (i != null) iso = i.getLower();
            for (Range<Integer> f : c.get(CameraCharacteristics.CONTROL_AE_AVAILABLE_TARGET_FPS_RANGES)) if (fps == null || f.getUpper() - f.getLower() > fps.getUpper() - fps.getLower()) fps = f;
        } catch (Throwable t) { once("what the camera can do: " + t); }
        b.set(CaptureRequest.CONTROL_AE_MODE, 0); b.set(CaptureRequest.SENSOR_SENSITIVITY, iso); b.set(CaptureRequest.SENSOR_EXPOSURE_TIME, Math.max(100000L, Math.min(e, 100000000L))); if (fps != null) b.set(CaptureRequest.CONTROL_AE_TARGET_FPS_RANGE, fps);
        copy(CaptureRequest.CONTROL_AF_MODE, x.b, b); copy(CaptureRequest.LENS_FOCUS_DISTANCE, x.b, b); copy(CaptureRequest.LENS_OPTICAL_STABILIZATION_MODE, x.b, b);       // focus and steadiness as in the stills
        b.addTarget(y.getSurface()); x.s.setRepeatingRequest(b.build(), new Choice(x), hand()); hand().postDelayed(new Step(x, 1), DECIDE);
        say("decision frame asked for: ISO " + iso + ", " + e + " ns, pictures per second " + fps);
    }
    private static <T> void copy(CaptureRequest.Key<T> k, CaptureRequest.Builder from, CaptureRequest.Builder to) { try { T v = from.get(k); if (v != null) to.set(k, v); } catch (Throwable t) { once("copy: " + t); } }

    /** nothing repeats while the stills are taken */
    private static void burst(Shot x) throws Exception {
        if (gone(x)) return; x.phase = CAMERA; x.at = x.sent = now(); x.last = 0; p().put("X96WD324", "X96WD324");                                                               // X96_366 would reset a camera that is silent for 6 s
        keep().edit().putString("open", raw ? TOOKRAW : TOOK).putInt("recipe", x.recipe).commit(); x.s.stopRepeating();
        try { x.s.captureBurst(x.l, new Cue(x), x.hd); }
        catch (IllegalArgumentException t) { if (x.both == 0) throw t; say("not with GCam's small stream: " + t); alone(x); x.s.captureBurst(x.l, new Cue(x), x.hd); }
        say(x.l.size() + " still(s) sent" + (x.both > 0 ? ", to both RAW streams" : ", to the 200 MP stream only"));
    }
    /** the burst's callback. Everything goes on to X96C; it only notes when the last frame is exposed, which is seconds before that frame arrives. And a picture lost for GCam's small stream is no lost frame */
    static final class Cue extends CameraCaptureSession.CaptureCallback {
        final Shot x; private int n; Cue(Shot x) { this.x = x; }
        public void onCaptureStarted(CameraCaptureSession s, CaptureRequest q, long at, long frame) {
            try {
                Long e = q.get(CaptureRequest.SENSOR_EXPOSURE_TIME); long t = now(), a = at / 1000000, end = Math.max(t, (a > t - 5000 && a < t + 5000 ? a : t) + (e == null ? 0 : e / 1000000) + 300); say("frame " + ++n + " exposed from " + (a - x.t0) + " ms after the press (told at " + (t - x.t0) + ")");
                if (n == x.l.size()) hand().postDelayed(new Runnable() { public void run() { cue(x); } }, end - t);
            } catch (Throwable t) { once("cue: " + t); }
        }
        public void onCaptureCompleted(CameraCaptureSession s, CaptureRequest q, TotalCaptureResult r) { x.cb.onCaptureCompleted(s, q, r); }
        public void onCaptureFailed(CameraCaptureSession s, CaptureRequest q, CaptureFailure f) { x.cb.onCaptureFailed(s, q, f); }
        public void onCaptureBufferLost(CameraCaptureSession s, CaptureRequest q, Surface u, long frame) { try { if (x.r != null && u != x.r.getSurface()) { say("GCam's small stream lost a picture, never mind"); return; } } catch (Throwable t) { } x.cb.onCaptureBufferLost(s, q, u, frame); }
        public void onCaptureSequenceCompleted(CameraCaptureSession s, int id, long frame) { x.cb.onCaptureSequenceCompleted(s, id, frame); }
        public void onCaptureSequenceAborted(CameraCaptureSession s, int id) { x.cb.onCaptureSequenceAborted(s, id); }
    }
    private static void cue(Shot x) { if (shot != x || x.cued) return; x.cued = true; tell("Captured, you can move the phone. The 200 MP photo (" + x.want + " frames) is ready in about " + (raw ? 8 + 2 * x.want : "5".equals(x.cam) ? 10 + 2 * x.want : 10 + 4 * x.want) + " s, please stay in the app"); }
    private static void alone(Shot x) { Surface u = small(x.cam); if (u != null) x.b.removeTarget(u); x.both = 0; x.l = list(x); }

    /** acquire.accept150: a picture came out of our stream. True: it is no 200 MP picture (or nobody waits for it) and is closed */
    static boolean bad(Image i) {
        try {
            if (i == null || i.getWidth() != W || !on()) return false; Shot x = shot; long t = i.getTimestamp(); if (x == null || gone(x) || x.phase == GCAM && x.full) { i.close(); say("a 200 MP picture nobody waits for"); return true; }
            Image.Plane pl = i.getPlanes()[0]; ByteBuffer b = pl.getBuffer().duplicate(); b.order(ByteOrder.LITTLE_ENDIAN); int rs = pl.getRowStride(), h = i.getHeight(); boolean none = !any(b, rs, h, 4200, 3200); String s = none ? any(b, rs, h, 0, 0) ? "12 MP in the corner" : "empty" : plain(b, rs, h); long came = now();
            Object r = x.cb instanceof X96C ? ((X96C) x.cb).full153.get(t) : null; TotalCaptureResult m = r instanceof TotalCaptureResult ? (TotalCaptureResult) r : null; x.last = came;
            say("picture " + (x.good + x.bad + 1) + ", " + (x.last - x.sent) + " ms after the burst: " + s + "; row " + rs + " bytes, " + b.capacity() + " in all" + (m == null ? "" : ", " + m.get(CaptureResult.SENSOR_EXPOSURE_TIME) + " ns ISO " + m.get(CaptureResult.SENSOR_SENSITIVITY) + ", sensor mode " + seamless(m)));
            if (!none && raw) { String f = X96Cell513.sort(b, rs, W, h, red, blue); if (f == null) { x.bad++; i.close(); return true; } say(f + ": " + plain(b, rs, h) + (x.good > 0 || m == null ? "" : against(b, rs, h, m))); x.last = now(); }
            if (!none) { String f = bring(b, rs, h, x, x.light > 1 && (m == null || lifted(m.get(CaptureResult.SENSOR_EXPOSURE_TIME), lit)) ? x.light : 1); if (f == null) { x.bad++; i.close(); return true; } if (f.length() > 0) say(f); }
            if (!none && x.good == 0) say(light(b, rs, h, x, m == null ? null : m.get(CaptureResult.SENSOR_NOISE_PROFILE)) + (m == null ? "" : "; the camera says: black " + Arrays.toString(m.get(CaptureResult.SENSOR_DYNAMIC_BLACK_LEVEL)) + ", " + m.get(CaptureResult.COLOR_CORRECTION_GAINS) + ", lens shading " + (m.get(CaptureResult.STATISTICS_LENS_SHADING_CORRECTION_MAP) != null)
                    + ", gain " + m.get(CaptureResult.CONTROL_POST_RAW_SENSITIVITY_BOOST)));
            if (none) { x.bad++; i.close(); return true; }
            if (++x.good == 1 && !raw) keep().edit().putInt("keys", x.both > 0 ? 0 : 1).apply();                                                    // this way it works
            if (x.good >= x.want) { x.full = true; if (raw) keep().edit().putInt("raw", 0).apply(); cue(x); say("all " + x.good + " frame(s) are in after " + (now() - x.t0) + " ms"); }
        } catch (Throwable t) { say("picture: " + t); }
        return false;
    }
    /** for the log: how bright a frame is against the viewfinder, at the same shutter and ISO */
    private static String against(ByteBuffer b, int rs, int h, TotalCaptureResult m) {
        try { double v = middle, l = starLight, f = middle(b.duplicate().order(ByteOrder.LITTLE_ENDIAN).asShortBuffer(), rs / 2, W, h, W / 8), e = (double) m.get(CaptureResult.SENSOR_EXPOSURE_TIME) * m.get(CaptureResult.SENSOR_SENSITIVITY); return String.format(Locale.US, "; middle %.1f over black, viewfinder %.1f: %.2f x its light at the same shutter and ISO", f, v, f / e / (v / l)); } catch (Throwable t) { return "; " + t; }
    }
    /** is anything but 0 out there? 200 places right of x0 or under y0 (black is 64) */
    static boolean any(ByteBuffer b, int rs, int h, int x0, int y0) {
        for (int n = 0; n < 200; n++) { int x = (n * 2671 + 37) % W, y = (n * 1789 + 11) % h; if (x0 > 0 && x < x0 && y < y0) x += x0; if (x0 == 0) { x = x % 4000; y = y % 3000; } if (b.getShort(y * rs + x * 2) != 0) return true; }
        return false;
    }
    /** for the log: the four colours in the middle, and how much a pixel differs from the 1st, 2nd, 4th one beside it (plain RGGB: much, little, little; blocks of 2 or 4 of one colour look different) */
    static String plain(ByteBuffer b, int rs, int h) {
        long[] c = new long[4], d = new long[3]; int x0 = W / 2 - 512 & ~7, y0 = h / 2 - 512 & ~7, n = 0;
        for (int y = y0; y < y0 + 1024; y += 16) for (int x = x0; x < x0 + 1024; x += 16, n++) {
            for (int k = 0; k < 4; k++) c[k] += b.getShort((y + (k >> 1)) * rs + (x + (k & 1)) * 2) & 0xffff;
            int s = n % 4, a = b.getShort(y * rs + (x + s) * 2) & 0xffff; for (int k = 0; k < 3; k++) d[k] += Math.abs(a - (b.getShort(y * rs + (x + s + (1 << k)) * 2) & 0xffff));
        }
        return String.format(Locale.US, "200 MP, middle R %d G %d G %d B %d, beside 1: %d 2: %d 4: %d", c[0] / n, c[1] / n, c[2] / n, c[3] / n, d[0] / n, d[1] / n, d[2] / n);
    }
    /** for the log: 1 pixel in 1000 is darker, 1 in 1000 brighter than this; and the noise by brightness over black: how much a green pixel differs from the next green one, in the calmest quarter of 1500 places.
     *  x.loud: GCam is told 1.5 x the noise measured there, as it is with the 50 MP photos (X96_131). Told less than there is, merge 3 leaves out parts of the frames, in blocks; told much more, it lets things through that have moved, and smooths. Leaves and grass all over look like noise, so 1.2 at most. The 35 mm
     *  frames, smoothed by the camera, have 0.15 of what it says: X96_509 told 0.5 at least and GCam smoothed too much. (What is left there is the same over a few pixels, so there is a little more of it than is measured between neighbours: not under 0.25) */
    static String light(ByteBuffer b, int rs, int h, Shot x, Pair<?, ?>[] says) {
        int[] v = new int[40000]; for (int n = 0; n < v.length; n++) v[n] = b.getShort((int) ((n * 1789L + 11) % h) * rs + (int) ((n * 2671L + 37) % W) * 2) & 0xffff; Arrays.sort(v);
        double[][] d = new double[8][1500], q3 = new double[4][1500]; double[] part = new double[1500]; int[] k = new int[8]; int places = 0; StringBuilder s = new StringBuilder("darkest " + v[40] + ", brightest " + v[39959] + ", noise");
        double shot = says != null && says.length > 1 && says[1] != null ? (Double) says[1].first * 959 : 0, read = shot > 0 ? (Double) says[1].second * 959 * 959 : 0;       // for a green pixel, white 1023 less black 64
        for (int t = 0; t < 1500; t++) {
            int x0 = (int) (t * 10687L % (W - 32)) | 1, y0 = (int) (t * 7159L % (h - 32)) & ~1; long m = 0, u = 0, f = 0, g = 0;
            for (int y = y0; y < y0 + 24; y += 2) for (int c = x0; c < x0 + 24; c += 2) { int p = b.getShort(y * rs + c * 2) & 0xffff, q = b.getShort(y * rs + c * 2 + 4) & 0xffff; m += p; u += Math.abs(p - q); f += b.getShort(y * rs + c * 2 - 2) & 0xffff; g += b.getShort((y + 1) * rs + c * 2) & 0xffff; }
            double l = m / 144.0 - 64, e = u / 144.0 / 1.128; q3[0][t] = f / 144.0 - 64; q3[1][t] = q3[3][t] = l; q3[2][t] = g / 144.0 - 64; if (l < 4 || l >= 900) continue; int c = (int) (Math.log(l / 4) / Math.log(2)); d[c][k[c]++] = e; if (shot > 0) part[places++] = e * e / (shot * l + read);
        }
        for (int c = 0; c < 8; c++) if (k[c] > 7) { Arrays.sort(d[c], 0, k[c]); s.append(String.format(Locale.US, " %d-%d: %.2f", 4 << c, 8 << c, d[c][k[c] / 4])); }
        if (places > 100) { Arrays.sort(part, 0, places); x.loud = (float) Math.max(0.25, Math.min(1.2, 1.5 * part[places / 4])); s.append(String.format(Locale.US, "; that is %.2f of what the camera says, GCam is told %.2f of it", part[places / 4], x.loud)); }
        Arrays.sort(q3[3]); double[] a = new double[3]; int n = 0; for (int t = 0; t < 1500; t++) if (q3[1][t] <= q3[3][75]) { n++; for (int i = 0; i < 3; i++) a[i] += q3[i][t] * x.light; }                    // is black really at 64? Then red and blue are there what the white balance says
        s.append(String.format(Locale.US, "; darkest places over black: R %.2f G %.2f B %.2f, grey would be %.2f %.2f %.2f", a[0] / n, a[1] / n, a[2] / n, a[1] / n / red, a[1] / n, a[1] / n / blue));
        return s.toString();
    }
    /** 768: the full sensor mode, 259: 50 MP */
    static String seamless(TotalCaptureResult r) {
        try { return String.valueOf(r.get(new CaptureResult.Key<>("vcf.parameter.seamlessMode", Integer.class))); } catch (Throwable t) { return "?"; }
    }

    /** every 200 ms until the photo is done */
    private static void watch(Shot x) throws Exception {
        if (shot != x) return; if (x.phase != GCAM && gone(x)) return; x.lines++; memory(x); long t = x.tick();
        if (x.phase == CAMERA && x.good == 0 && (x.bad >= x.l.size() || t - x.at > (raw ? RAWFIRST : FIRST))) {
            String w = x.bad > 0 ? "the camera sent small pictures" : "no picture from the camera for " + (t - x.at) + " ms"; if (x.twice || raw) { over(x, w); return; }
            x.twice = true; say(w + ", once more " + (x.both > 0 ? "with the 200 MP stream only" : "with both RAW streams")); x.bad = 0; x.cued = false; tell("200 MP: once more, please hold still"); if (x.both > 0) alone(x); else { x.both = 1; x.l = list(x); } choose(x);
        }
        if (x.phase == GCAM && t - x.at > MAKE) { over(x, "GCam made no photo of it"); return; }
        if (x.phase == GCAM && x.full && !x.made && x.given >= x.good && x.back >= x.given && t - x.last > REST) { over(x, "GCam gave the frames back and made no photo of them"); return; }
        hand().postDelayed(new Step(x, 2), 200);
    }
    /** the photo was given up: other lens, app closed, or the next photo */
    private static boolean gone(Shot x) {
        if (shot == x && x.gen != null && x.gen == p().get("X96GEN150")) return false;
        if (shot == x) { dead = x.gen; shot = null; say("photo over: lens or photo changed"); hand().post(new Runnable() { public void run() { keep().edit().putString("open", "").commit(); } }); } return true;
    }
    /** no 200 MP photo: the viewfinder comes back, and the next photo goes another way */
    static void over(Shot x, String why) {
        if (shot != x) return; dead = x.gen; shot = null;
        boolean gcam = x.phase == GCAM; say("NO PHOTO: " + why + " (" + (now() - x.t0) + " ms after the press)"); loose(); tidy(x);
        SharedPreferences k = keep(); SharedPreferences.Editor e = k.edit().putString("open", "");
        if (gcam) { int bad = tried(k.getInt("bad", 0), x.recipe, false), r = pick(bad, acquire.flag154(ZERO)); e.putInt("bad", bad); if (r >= 0) { recipe = r; e.putInt("recipe", r); why += ". The next photo: merge " + RECIPE[r][0] + ", " + RECIPE[r][1] + " frame(s)"; } }
        else if (raw) { int n = k.getInt("raw", 0) + 1; e.putInt("raw", n); if (n >= 2) { raw = false; why += ". From now on vivo puts the frames in order again (slower)"; } hand().postDelayed(new Runnable() { public void run() { again(); } }, 1000); }
        else e.putInt("keys", x.both > 0 ? 1 : 0);                                                                                             // the next photo asks the camera the other way
        e.commit(); tell("200 MP: " + why); if (gcam && pick(k.getInt("bad", 0), acquire.flag154(ZERO)) < 0) refused("every way to merge was tried");
    }
    /** X96Hold: how much longer than usual the viewfinder waits (its first limit is 3 s, 0.8 s for each further frame). Only a net: watch() and next() let it go when no more frames come; it must not start again while the camera still works, or because the app stood frozen */
    static long slow(long ms) { return on() ? ms + 60000 : ms; }
    private static void loose() { patience(0); }
    private static void patience(int ms) { try { Object h = X96Hold.field(X96Hold.class, "cur").get(null); if (h != null) X96Hold.field(X96Hold.class, "slow").setLong(h, ms); } catch (Throwable t) { say("viewfinder: " + t); } }

    // ---------------------------------------------------------------- the photo: GCam

    /** acquire.next150, in place of its own waiting (which sends the burst again after 2 s): GCam wants a frame for this one of its own. null: none any more, it goes on with what it has */
    static png next(Object gen, prw o) {
        long t = now();
        while (p().get("X96GEN150") == gen) {
            png f = acquire.take150(gen, o); Shot x = shot;
            if (f != null) { if (x != null) { x.given(); if (x.given == 1) { x.phase = GCAM; x.at = now(); hand().post(new Open(x)); } x.last = now(); } return f; }
            if (x == null) { long w = now() - t; if (gen == dead || w > 4000) return null; if (w >= 100 && p().get("X96T") == null) acquire.start150(gen); }                                                                    // GCam asks before it builds its stills
            else if (x.gen != gen || gen == dead || x.full && x.given >= x.good) return null;
            else if (x.good > 0 && x.given >= x.good && x.tick() - x.last > MORE + (long) EACH * (x.want - x.good)) { x.full = true; loose(); cue(x); say("goes on with " + x.good + " of " + x.want + " frame(s)"); return null; }
            acquire.pump224(); SystemClock.sleep(10);
        }
        return null;
    }
    /** what the next start of the app has to know when this one ends now */
    static final class Open implements Runnable { final Shot x; Open(Shot x) { this.x = x; } public void run() { if (shot == x) keep().edit().putString("open", "GCam made the 200 MP photo").putInt("recipe", x.recipe).commit(); } }

    /** X96Mem489.leave: there is no 200 MP frame for this one of GCam's: it is left out, never GCam's own small one */
    static boolean leave(prw o) { if (o == null || !on()) return false; o.close(); return true; }

    /** acquire.mg160: a frame for GCam, as the camera made it. null: no 200 MP frame */
    static Object wrap(Object o) {
        if (!(o instanceof png) || ((png) o).c() != W || !mode()) return null;
        prv v = (prv) ((png) o).g().get(0); Frame f = new Frame((png) o, v.getBuffer()); f.geomW306 = W; f.geomH306 = ((png) o).b(); f.geomStride306 = v.getRowStride(); f.x = shot; say("frame to GCam: " + W + "x" + f.geomH306 + ", row " + f.geomStride306 + " bytes"); return f;
    }
    /** when GCam has merged them, the memory of the frames is given back before it goes on */
    static final class Frame extends X96F {
        Shot x; private boolean shut; Frame(png p, ByteBuffer b) { super(p, b); }
        public void close() { synchronized (this) { if (shut) return; shut = true; } super.close(); final Shot s = x; if (s == null) return; s.last = now(); if (s.back()) hand().post(new Runnable() { public void run() { say("GCam gave back " + s.back + " frame(s) after " + (now() - s.t0) + " ms"); tidy(s); } }); }
    }
    @SuppressWarnings("unchecked")
    private static void tidy(Shot x) {
        try {
            Object q = p().get("X96Q"); if (q instanceof Queue && x.gen == p().get("X96GEN150")) for (png f; (f = ((Queue<png>) q).poll()) != null; ) { f.close(); say("a frame GCam did not take is closed"); }
            if (x.r != null) { long a = mem("MemAvailable:"); x.r.discardFreeBuffers(); say("memory of the frames given back: " + a + " -> " + mem("MemAvailable:") + " MB free"); }
        } catch (Throwable t) { say("give back: " + t); }
    }

    /** acquire.rg: GCam's finished picture (address, size, bytes from pixel to pixel, row to row, colour to colour, colours). True: 200 MP. Our own steps do not know this size; only the shadow curve every 50 MP photo gets has no size: the picture is
     *  one piece of memory, so it goes through as four pieces of 50 MP */
    static boolean rgb(long at, int w, int h, int xs, int ys, int cs, int ch) {
        final Shot x = shot; if (x != null && x.phase == GCAM) {
            x.made = true; x.w = w; x.h = h; say("GCam's picture: " + w + "x" + h + " after " + (now() - x.t0) + " ms"); if (x.given < x.good || x.back < x.given) hand().post(new Runnable() { public void run() { say("GCam took " + x.given + " of " + x.good + " frame(s), " + x.back + " came back"); tidy(x); } });
        }
        if ((long) w * h < 100000000L) return false;
        try {
            int a = Math.max(w, h), b = Math.min(w, h), r = 0; boolean ok = a == W && (b == H35 || b == H85) && xs == 3 && cs == 1 && ch == 3 && ys == 3 * w && !acquire.he200();
            if (ok) for (int i = 0; i < 4; i++) r = r * 10 + X96Lift154.apply(at + (long) i * 3 * (W / 2) * (b / 2), W / 2, b / 2, 3, 3 * W / 2, 1, 3); say("shadow curve: " + (ok ? "" + r : acquire.he200() ? "none, as in every HDR+ Enhanced photo" : "not for " + xs + " " + ys + " " + cs + " " + ch));
        } catch (Throwable t) { say("shadow curve: " + t); }
        say(X96Big511.go(at, w, h, xs, ys, cs, ch));
        return true;
    }
    /** acquire.exif162: the JPEG is made */
    static void jpeg() {
        final Shot x = shot; if (x == null || !x.made) return; shot = null; long t = (now() - x.t0 + 500) / 1000; say("DONE: JPEG " + x.w + "x" + x.h + ", merge " + RECIPE[x.recipe][0] + ", " + x.good + " frame(s), " + (now() - x.t0) + " ms after the press, " + mem("MemAvailable:") + " MB free");
        hand().post(new Runnable() { public void run() { keep().edit().putString("open", "").putInt("errors", 0).commit(); } }); tell("Photo ready: " + x.w + " x " + x.h + ", " + Math.round(x.w / 1e3 * x.h / 1e3) + " MP, merge " + RECIPE[x.recipe][0] + ", after " + t + " s");
    }
    /** X96Saved495.ready: LUT and watermark take a whole picture into memory three times, 800 MB each */
    static boolean large(String path) {
        try { BitmapFactory.Options o = new BitmapFactory.Options(); o.inJustDecodeBounds = true; BitmapFactory.decodeFile(path, o); if ((long) o.outWidth * o.outHeight < 100000000L) return false; say("saved: " + new java.io.File(path).getName() + ", " + (new java.io.File(path).length() >> 20) + " MB; no LUT and no watermark on 200 MP"); return true; }
        catch (Throwable t) { return false; }
    }
    /** the name of the mode in the file name, and in the menu */
    // ---- saving
    private static final ThreadLocal<Object[]> rest = new ThreadLocal<Object[]>();
    /** lwo.run, a photo gets saved: GCam copies the whole JPEG six times on that way, each time to change its head. A 200 MP JPEG has about 100 MB and an app may have 512 MB, so only the head and a piece of the picture go that way; the rest is written straight
     *  behind them (write). The file is the same */
    static byte[] cut(byte[] b, Object exif) {
        try {
            rest.remove(); if (b == null || b.length < 40000000 || exif == null) return b; int p = 2;
            while (p < 4000000 && (b[p] & 255) == 255 && (b[p + 1] & 255) != 0xda) p += (b[p + 1] & 255) == 255 ? 1 : 2 + ((b[p + 2] & 255) << 8 | b[p + 3] & 255);
            if ((b[p] & 255) != 255 || (b[p + 1] & 255) != 0xda) { say("a JPEG of " + (b.length >> 20) + " MB saved the usual way, its head ends in a strange way at " + p); return b; }
            p += 4096; rest.set(new Object[] {b, p}); return Arrays.copyOf(b, p);
        } catch (Throwable t) { rest.remove(); once("cut: " + t); return b; }
    }
    /** puq.aY, the write to the file */
    static void write(OutputStream o, final byte[] n) throws IOException {
        Object[] l = rest.get(); rest.remove(); if (l == null) { o.write(n); return; }
        byte[] b = (byte[]) l[0]; int from = (Integer) l[1], e = n.length; while (e >= 256 && !same(n, e - 256, b, from - 256)) e--;
        if (e < 256) throw new IOException("200 MP: the picture is not where it should be");
        o.write(n, 0, e); o.write(b, from, b.length - from); if (e < n.length) o.write(n, e, n.length - e); say("JPEG of " + (b.length >> 20) + " MB saved, head " + (e - 4096) + " bytes");
        try { hand().post(new Runnable() { public void run() { try { for (String s : report(n)) say(s); } catch (Throwable t) { say("report: " + t); } } }); } catch (Throwable t) { say("report: " + t); }
    }
    /** GCam puts a report of its work into every photo (XMP, HdrPlusMakernote). What it says about the merge, and every step of 0.2 s and more, goes into the log: a photo of 100 MB is not sent around easily */
    static List<String> report(byte[] b) throws IOException {
        ByteArrayOutputStream x = new ByteArrayOutputStream(); List<String> l = new ArrayList<>(); byte[] id = "http://ns.adobe.com/xmp/extension/".getBytes("ISO-8859-1");
        for (int p = 2; p + 4 < b.length && (b[p] & 255) == 255 && (b[p + 1] & 255) != 0xda; ) { int n = (b[p + 2] & 255) << 8 | b[p + 3] & 255; if ((b[p + 1] & 255) == 0xe1 && n > 77 && p + 2 + n <= b.length && Arrays.equals(Arrays.copyOfRange(b, p + 4, p + 4 + id.length), id)) x.write(b, p + 79, n - 77); p += 2 + n; }
        String s = x.toString("ISO-8859-1"), key = "HdrPlusMakernote=\""; int i = s.indexOf(key); if (i < 0) { l.add("no report of GCam in the photo"); return l; } i += key.length();
        byte[] r = Base64.getMimeDecoder().decode(s.substring(i, s.indexOf('"', i))); int m = r.length - 5; ByteBuffer q = ByteBuffer.allocate(m + 7 & ~7).order(ByteOrder.LITTLE_ENDIAN); q.put(r, 5, m); long k = 0x2515606b4a7791cdL;
        for (int n = 0; n < q.capacity(); n += 8) { k ^= k >>> 12; k ^= k << 25; k ^= k >>> 27; k *= 0x2545F4914F6CDD1DL; q.putLong(n, q.getLong(n) ^ k); }
        x.reset(); try (InputStream z = new GZIPInputStream(new ByteArrayInputStream(q.array(), 0, m))) { byte[] c = new byte[8192]; for (int n; (n = z.read(c)) > 0; ) x.write(c, 0, n); }
        s = x.toString("ISO-8859-1"); StringBuilder time = new StringBuilder("GCam, ms:");
        for (String y : s.split("\n")) {
            String w = y.trim(); int c = w.lastIndexOf("  "); if (w.endsWith(" ms") && c > 0) { try { double v = Double.parseDouble(w.substring(c, w.length() - 3).trim()); if (v >= 200) time.append(' ').append(w.substring(0, c).trim()).append(' ').append(Math.round(v)).append(';'); } catch (NumberFormatException e) { } continue; }
            for (String t : ABOUT) if (w.contains(t) && l.size() < 40) { l.add("GCam: " + (w.length() > 200 ? w.substring(0, 200) : w)); break; }
        }
        l.add(0, time.toString()); return l;
    }
    private static final String[] ABOUT = {"Merge method", "Merge frame count", "Base frame index", "Base frame SNR", "Merged frame", " frames.", "erge factor", "merge weight", "Bento", "Processor.", "iscard", "Dropping", "ERROR", "erge failed", "TET ratio", "too much gain", "input frame SNR"};
    private static boolean same(byte[] a, int i, byte[] b, int k) { for (int n = 0; n < 256; n++) if (a[i + n] != b[k + n]) return false; return true; }
    static String name(String s) { return on() ? "'_9.6-200MP-M" + RECIPE[way][0] + "-" + count + "F'" : s; }
    /** acquire.toString: the tile that opens the list of modes, it was called ER ("fix the ER tile - rename to 200MP") */
    static String tile(String s) { try { return "ER".equals(s) && !acquire.flag154(OFF) && keep().getString("why", "").length() == 0 ? "200MP" : s; } catch (Throwable t) { return s; } }
    static String menu(String s) { return acquire.flag154(OFF) ? s : "200MP (35 and 85 mm), 50 MP on the others"; }

    // ---------------------------------------------------------------- small things

    static Map<Object, Object> p() { return System.getProperties(); }
    static long now() { return SystemClock.elapsedRealtime(); }
    static void say(String s) { try { acquire.lg("X96_513 " + s); } catch (Throwable t) { } }
    private static void once(String s) { synchronized (told) { if (!told.add(s)) return; } say(s); }
    static SharedPreferences keep() { return ActivityThread.currentApplication().getSharedPreferences(KEEP, 0); }
    static synchronized Handler hand() { if (own == null) { HandlerThread t = new HandlerThread("x508"); t.start(); own = new Handler(t.getLooper()); } return own; }
    static void tell(final String s) { try { new Handler(Looper.getMainLooper()).post(new Runnable() { public void run() { try { Toast.makeText(ActivityThread.currentApplication(), s, 1).show(); } catch (Throwable t) { } } }); } catch (Throwable t) { } }
    /** MB */
    private static long mem(String what) {
        try (BufferedReader r = new BufferedReader(new FileReader("/proc/meminfo"))) { for (String l; (l = r.readLine()) != null; ) if (l.startsWith(what)) return Long.parseLong(l.replaceAll("[^0-9]", "")) >> 10; } catch (Throwable t) { } return -1;
    }
    /** into the log when it changed by 150 MB: when the app is killed, the last line tells where */
    private static void memory(Shot x) { long m = mem("MemAvailable:"); if (Math.abs(m - x.mem) < 150 || x.lines > 600) return; x.mem = m; say("memory after " + (now() - x.t0) + " ms: " + m + " MB free, swap " + mem("SwapFree:") + " MB free"); }
}
