import android.app.ActivityThread;
import android.content.Context;
import android.content.SharedPreferences;
import android.hardware.HardwareBuffer;
import android.hardware.camera2.CameraCaptureSession;
import android.hardware.camera2.CameraCharacteristics;
import android.hardware.camera2.CameraDevice;
import android.hardware.camera2.CameraManager;
import android.hardware.camera2.params.StreamConfigurationMap;
import android.os.Handler;
import android.os.Looper;
import android.os.SystemClock;
import android.util.Size;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;

/** X96_498. The viewfinder of the rear lenses in Photo gets the size of the screen: 1920 x 1440 instead of 1440 x 1080.
 *  GCam picks the size itself (nip.b): from what the camera offers, the one next to the width of the screen, but in 4:3 never more than 1080 lines. Only that limit is raised here. Front camera, video, 16:9 and all other modes: as before.
 *  Whether a lens takes the size together with our 50 MP stream only the phone can tell, so each lens and profile has to prove it once (30 pictures shown). Until then:
 *    session refused                        -> never again for this lens and profile, the app starts again by itself with the old size
 *    camera error, or no picture for 6 s    -> the same after the second time
 *    the app died on the way                -> counts as one of the two
 *  Off: x96_view498_off.txt in Download (close the app once). */
public final class X96View498 {
    static final String OFF = "x96_view498_off.txt", KEEP = "x96view498"; static final int BIG = 1440, OLD = 1080, ENOUGH = 30, GOOD = 1, BAD = -2;
    private static final ThreadLocal<Boolean> big = new ThreadLocal<>(); private static final HashMap<String, String> known = new HashMap<>(); private static final HashSet<String> not = new HashSet<>(), told = new HashSet<>();
    private static SharedPreferences keep; private static String asked, wait; private static int errors; private static boolean again;
    private static Object cur; private static int serial, n, gaps, spans, w, h; private static long opened, last, sum, worst;                       // the viewfinder that is open

    private static void say(String s) { try { acquire.lg("X96_498 " + s); } catch (Throwable t) { } }
    private static void once(String s) { if (told.add(s)) say(s); }
    private static String name(String k) { return "camera " + k.substring(0, k.length() - 1) + (k.endsWith("h") ? ", 50 MP" : ", 12 MP"); }
    private static boolean of(String k, String id) { return k != null && id != null && k.length() == id.length() + 1 && k.startsWith(id); }
    private static boolean front() { return System.getProperties().get("X96STOP282") == null; }

    /** what is known about the lenses, kept from run to run: 1 = has shown pictures, below 0 = failures */
    private static SharedPreferences keep() {
        if (keep == null) {
            keep = ActivityThread.currentApplication().getSharedPreferences(KEEP, 0); String t = keep.getString("try", null);
            if (t != null) { int s = Math.max(BAD, keep.getInt(t, 0) - 1); keep.edit().remove("try").putInt(t, s).commit(); say(name(t) + ": the app ended before the larger viewfinder had shown anything (" + -s + ")"); }
        }
        return keep;
    }

    // ---- GCam picks the size (nip.b)

    public static void ask(List<pck> l, pby shape, pog side, nne mode, pnx id) {
        big.remove();
        try {
            String k = mode == nne.b && side != pog.a && id != null && id.a != null && Math.abs(shape.a() - 4 / 3.) < .025 ? id.a + (acquire.on() ? "h" : "n") : null;
            synchronized (X96View498.class) { asked = null; if (k != null && may(k, id.a, l)) { asked = k; big.set(true); } }
        } catch (Throwable t) { say("size: " + t); }
    }
    /** v = GCam's limit in lines */
    public static int cap(int v) { Boolean b = big.get(); if (b == null) return v; big.remove(); return Math.max(v, BIG); }

    private static boolean may(String k, String id, List<pck> l) throws Exception {
        if (acquire.flag154(OFF)) { once("viewfinder as before: " + OFF); return false; }
        if (keep().getInt(k, 0) <= BAD) { once(name(k) + ": viewfinder as before, the larger one failed on this lens"); return false; }
        if (errors > 1) { once("viewfinder as before for this run of the app, after two camera errors"); return false; }
        if (not.contains(k)) return false;
        String s = known.get(id); if (s == null) known.put(id, s = look(id, l)); return s.length() == 0;
    }

    /** the camera's own list: "" = it has something larger, fast enough */
    private static String look(String id, List<pck> l) throws Exception {
        long a = SystemClock.elapsedRealtime(); StringBuilder b = new StringBuilder(); int x = 0, y = 0;                               // the largest that fits
        for (pck p : l) if (p.b >= 900 && p.b <= 2300 && Math.abs(p.a / (double) p.b - 4 / 3.) < .02) { b.append(' ').append(p.a).append('x').append(p.b); if (p.b > OLD && p.b <= BIG && p.b > y) { x = p.a; y = p.b; } }
        String why = ""; long d = 0, o = 0;
        if (y == 0) why = "nothing between 1080 and 1440 lines";
        else {
            StreamConfigurationMap m = ((CameraManager) ActivityThread.currentApplication().getSystemService(Context.CAMERA_SERVICE)).getCameraCharacteristics(id).get(CameraCharacteristics.SCALER_STREAM_CONFIGURATION_MAP);
            d = m.getOutputMinFrameDuration(34, new Size(x, y)); try { o = m.getOutputMinFrameDuration(34, new Size(1440, 1080)); } catch (IllegalArgumentException e) { /* not in the list */ }
            if (d > 34000000 && d > o) why = "too slow, " + d / 1000 + " us for a picture";
        }
        say("camera " + id + " offers in 4:3:" + b + "; " + (y == 0 ? "" : x + "x" + y + " in " + d / 1000 + " us (1440x1080 in " + o / 1000 + "); ") + (why.length() == 0 ? "used" : "viewfinder as before: " + why) + "; " + (SystemClock.elapsedRealtime() - a) + " ms"); return why;
    }

    // ---- what became of it

    /** GCam's session is there (pne.onConfigured) */
    public static void open(CameraCaptureSession s) {
        try {
            String id = s.getDevice().getId();
            synchronized (X96View498.class) {
                report(); cur = s; opened = SystemClock.elapsedRealtimeNanos(); final int i = ++serial; wait = null; if (!of(asked, id) || keep().getInt(asked, 0) == GOOD) return;
                wait = asked; keep().edit().putString("try", wait).commit();
                new Handler(Looper.getMainLooper()).postDelayed(new Runnable() { public void run() { try { late(i); } catch (Throwable t) { say("late: " + t); } } }, 6000);
            }
        } catch (Throwable t) { say("open: " + t); }
    }
    /** and gone again (pne.onClosed) */
    public static void closed(CameraCaptureSession s) { try { synchronized (X96View498.class) { if (s == cur) { report(); forget(); } } } catch (Throwable t) { say("closed: " + t); } }
    /** the camera does not take the streams (pne.onConfigureFailed) */
    public static void failed(CameraCaptureSession s) { try { lost(s.getDevice().getId(), "the camera refused the session", 2); } catch (Throwable t) { say("failed: " + t); } }
    /** pdn.onError; 1 to 3 = in use, too many, not allowed: nothing to do with the size */
    public static void error(CameraDevice d, int code) { try { if (code > 3) lost(d.getId(), "camera error " + code, 1); } catch (Throwable t) { say("error: " + t); } }

    private static void forget() { if (wait != null) { wait = null; keep().edit().remove("try").apply(); } }
    private static synchronized void late(int i) { if (i != serial || wait == null || n > 0) return; String k = wait; if (!front()) forget(); else lost(k.substring(0, k.length() - 1), "no picture for 6 s", 1); }

    private static synchronized void lost(String id, String why, int points) {
        String k = asked; if (!of(k, id)) return;
        int s = keep().getInt(k, 0); if (s == GOOD) { errors++; say(name(k) + ": " + why + ", with the larger viewfinder (it has worked on this lens before)"); return; }
        s = Math.max(BAD, s - points); keep().edit().remove("try").putInt(k, s).commit(); wait = null; asked = null; not.add(k); say(name(k) + ": " + why + " with the larger viewfinder" + (s <= BAD ? ", this lens keeps the old size from now on" : " (1 of 2)"));
        if (again || !front() || mod.add.hdr_processing != 0) return; again = true;
        new Handler(Looper.getMainLooper()).postDelayed(new Runnable() { public void run() { try { if (!front() || mod.add.hdr_processing != 0) return; say("the app starts again"); mod.add.camera_fast_restart = 1; mod.add.onRestart(); } catch (Throwable t) { say("restart: " + t); } } }, 500);
    }

    /** every picture on its way to the display (nrj.u) */
    public static void seen(HardwareBuffer b) {
        try {
            synchronized (X96View498.class) {
                long t = SystemClock.elapsedRealtimeNanos(), d = t - last; if (last != 0 && d < 1000000000L) { sum += d; spans++; if (d > worst) worst = d; if (d > 60000000) gaps++; } last = t;
                if (++n != 1 && n != ENOUGH) return;
                w = b.getWidth(); h = b.getHeight(); boolean larger = Math.min(w, h) > OLD;
                if (n == 1) { if (cur != null) say("viewfinder pictures " + w + "x" + h + ", the first one " + (t - opened) / 1000000 + " ms after the session"); if (!larger) forget(); }
                else if (larger && wait != null) { keep().edit().remove("try").putInt(wait, GOOD).apply(); say(name(wait) + ": the larger viewfinder works"); wait = null; }
            }
        } catch (Throwable t) { say("seen: " + t); }
    }

    private static void report() {
        if (cur != null && spans > 0) say("viewfinder " + w + "x" + h + ": " + n + " pictures, " + sum / spans / 10000 / 100f + " ms apart, " + gaps + " times more than 60 ms, longest " + worst / 1000000 + " ms");
        cur = null; n = gaps = spans = w = h = 0; last = sum = worst = 0;
    }
}
