import android.app.ActivityThread;
import android.content.SharedPreferences;
import android.hardware.camera2.CameraAccessException;
import android.hardware.camera2.CameraCaptureSession;
import android.hardware.camera2.CameraDevice;
import android.hardware.camera2.params.SessionConfiguration;
import android.os.Handler;
import android.os.Looper;
import android.os.SystemClock;
import android.view.Surface;
import java.util.HashSet;

/**
 * X9U_025. The viewfinder of 3x and 10x in the kind of session 32943. MSL's settings for this phone have it for all rear lenses (looked up on 28 Dec; its viewfinder is steady and not grey), 32777 only for the photo itself. Ours takes
 * the 50 MP photo in the session of the viewfinder; whether this kind takes our 50 MP stream, how its colours look and how steady it is only the phone can tell. So each lens, in 50 and in 12 MP, has to prove it:
 *   the camera refuses the session             -> the same session at once in 32777 (as in 024), GCam does not notice; not asked again until the phone has been restarted
 *   no picture in the viewfinder for 5 s       -> the app starts again by itself, 32777 until the phone has been restarted (a camera that hangs, as DB's 3x on 28 Dec, looks the same)
 *   not one 50 MP frame 10 s after the press   -> the same
 *   the app ended before the first pictures    -> the same after the second time
 * 1x, 14 mm, video and the other modes: as in 024. Off: x9u_vfmode025_off.txt in Download (close the app once).
 */
public final class X96Kind025 {
    private X96Kind025() {}
    static final int NEW = 32943, OLD = 32777, ENOUGH = 30; static final String OFF = "x9u_vfmode025_off.txt", KEEP = "x9ukind025";
    private static final int GOOD = 1, BAD = -2;                                             // kept: 0 not known, 1 has shown pictures, -1 the app ended on the way, -2 not until the phone was restarted

    private static final HashSet<String> not = new HashSet<>(), told = new HashSet<>();      // lenses that keep 32777 in this run of the app / said already
    private static SharedPreferences keep; private static String asked, open; private static Object cur; private static boolean again; private static int serial, shots, n, frames; private static long at;
    private static volatile boolean watch, shot;                                             // the first pictures / the first 50 MP frames are waited for

    private static void say(String s) { try { acquire.lg("X9U_025 " + s); } catch (Throwable t) { } }
    private static void once(String s) { if (told.add(s)) say(s); }
    private static String name(String k) { return ("4".equals(k.substring(0, 1)) ? "3x" : "10x") + (k.endsWith("h") ? ", 50 MP" : ", 12 MP"); }
    private static boolean front() { return System.getProperties().get("X96STOP282") == null; }

    private static SharedPreferences keep() {
        if (keep == null) {
            keep = ActivityThread.currentApplication().getSharedPreferences(KEEP, 0); long boot = System.currentTimeMillis() - SystemClock.elapsedRealtime(); SharedPreferences.Editor e = keep.edit();
            if (Math.abs(keep.getLong("boot", 0) - boot) > 120000) { for (String k : keep.getAll().keySet()) if (k.length() == 2 && keep.getInt(k, 0) < 0) e.remove(k); e.remove("try").putLong("boot", boot).commit(); }
            String t = keep.getString("try", null); if (t != null) { int s = Math.max(BAD, Math.min(0, keep.getInt(t, 0)) - 1); keep.edit().remove("try").putInt(t, s).commit(); say(name(t) + ": the app ended before kind 32943 had shown anything (" + -s + " of 2)"); }
        }
        return keep;
    }

    /** X96Phone.type: GCam opens a session of camera cam. The kind it gets */
    static synchronized int want(String cam) {
        asked = null;
        try {
            if (!"4".equals(cam) && !"5".equals(cam) || acquire.flag154(OFF)) return OLD; int m = mod.what_now.GetMode; if (m != 0 && m != 1 && m != 7) return OLD;             // 1 photo, 7 opened by another app, 0 not known yet
            String k = cam + (acquire.on() ? "h" : "n"); int s = keep().getInt(k, 0);
            if (s <= BAD || not.contains(k)) { once(name(k) + ": viewfinder in kind 32777 as in 024, 32943 failed; it is tried again when the phone has been restarted"); return OLD; }
            asked = k; return NEW;
        } catch (Throwable t) { say("kind 32777, " + t); return OLD; }
    }

    /** pmz.d, in place of CameraDevice.createCaptureSession */
    public static void create(CameraDevice d, SessionConfiguration c) throws CameraAccessException {
        String k; synchronized (X96Kind025.class) { k = asked; } if (c.getSessionType() != NEW || k == null) { d.createCaptureSession(c); return; }
        Way w = new Way(d, c, k); try { d.createCaptureSession(like(c, NEW, w)); } catch (CameraAccessException | RuntimeException e) { if (!w.back(String.valueOf(e))) throw e; }
    }

    private static SessionConfiguration like(SessionConfiguration c, int kind, CameraCaptureSession.StateCallback cb) {
        SessionConfiguration o = new SessionConfiguration(kind, c.getOutputConfigurations(), c.getExecutor(), cb);
        if (c.getSessionParameters() != null) o.setSessionParameters(c.getSessionParameters()); if (c.getInputConfiguration() != null) o.setInputConfiguration(c.getInputConfiguration()); return o;
    }

    /** between the camera and GCam's own callback, for a session of the new kind */
    static final class Way extends CameraCaptureSession.StateCallback {
        private final CameraDevice d; private final SessionConfiguration c; private final CameraCaptureSession.StateCallback cb; private final String k; private int state;            // 1 it is there, 2 the old kind was opened in its place, 3 that failed too
        Way(CameraDevice d, SessionConfiguration c, String k) { this.d = d; this.c = c; this.k = k; cb = c.getStateCallback(); }

        /** the same session in the old kind; false: that does not go either (the camera is gone, taken by another app), it was not the kind */
        boolean back(String why) {
            synchronized (this) { if (state != 0) return state == 2; state = 2; }
            X96Phone.kind(OLD); try { d.createCaptureSession(like(c, OLD, cb)); } catch (Throwable t) { synchronized (this) { state = 3; } say(name(k) + ": no session at all: " + t); return false; }
            refused(k, why); return true;
        }
        @Override public void onConfigured(CameraCaptureSession s) { synchronized (this) { if (state == 0) state = 1; } opened(s, k); cb.onConfigured(s); }
        /** not from here: the executor may run this inside the call that opens the refused session, which then would put that one over ours */
        @Override public void onConfigureFailed(final CameraCaptureSession s) {
            later(new Runnable() { public void run() { if (!back("the camera refused it")) c.getExecutor().execute(new Runnable() { public void run() { cb.onConfigureFailed(s); } }); } }, 0);
        }
        @Override public void onReady(CameraCaptureSession s) { cb.onReady(s); }
        @Override public void onActive(CameraCaptureSession s) { cb.onActive(s); }
        @Override public void onCaptureQueueEmpty(CameraCaptureSession s) { cb.onCaptureQueueEmpty(s); }
        @Override public void onSurfacePrepared(CameraCaptureSession s, Surface f) { cb.onSurfacePrepared(s, f); }
        @Override public void onClosed(CameraCaptureSession s) { closed(s); cb.onClosed(s); }
    }

    private static synchronized void refused(String k, String why) { try { not.add(k); asked = null; keep().edit().remove("try").putInt(k, BAD).commit(); say(name(k) + ": kind 32943 does not go, " + why + "; the viewfinder is in 32777 as in 024"); } catch (Throwable t) { say("refused: " + t); } }

    static synchronized void opened(CameraCaptureSession s, String k) {
        try {
            cur = s; open = k; n = 0; at = SystemClock.elapsedRealtimeNanos(); final int i = ++serial; shot = false; boolean good = keep().getInt(k, 0) == GOOD; say(name(k) + ": the viewfinder is in kind 32943 (off: " + OFF + ")"); watch = true;
            if (good) return; keep().edit().putString("try", k).commit(); later(new Runnable() { public void run() { late(i); } }, 5000);
        } catch (Throwable t) { say("opened: " + t); }
    }
    static synchronized void closed(CameraCaptureSession s) { if (s == cur) { cur = null; open = null; serial++; watch = shot = false; untry(); } }
    private static void untry() { try { if (keep().getString("try", null) != null) keep().edit().remove("try").apply(); } catch (Throwable t) { say("closed: " + t); } }
    private static void later(Runnable r, long ms) { new Handler(Looper.getMainLooper()).postDelayed(r, ms); }

    /** X96View498.seen: one more picture on its way to the display */
    static void seen() {
        if (!watch) return;
        synchronized (X96Kind025.class) {
            if (!watch || open == null) return; if (++n == 1) say("the first picture " + (SystemClock.elapsedRealtimeNanos() - at) / 1000000 + " ms after the session"); if (n < ENOUGH) return; watch = false;
            try { if (keep().getInt(open, 0) != GOOD) { keep().edit().remove("try").putInt(open, GOOD).apply(); say(name(open) + ": kind 32943 works in the viewfinder"); } } catch (Throwable t) { say("seen: " + t); }
        }
    }
    private static synchronized void late(int i) { if (i != serial || open == null || n >= 5) return; if (!front()) untry(); else lost(open, "no picture for 5 s"); }                       // a few can still be of the lens before

    /** X96Phone.burst: a 50 MP photo begins */
    static void fired() {
        synchronized (X96Kind025.class) {
            try { if (open == null || !open.endsWith("h") || keep().getInt(open + "p", 0) == GOOD) return; frames = 0; shot = true; final int i = serial, j = ++shots; later(new Runnable() { public void run() { none(i, j); } }, 10000); } catch (Throwable t) { say("photo: " + t); }
        }
    }
    /** X96Phone.moving: a 50 MP frame has come */
    static void frame() {
        if (!shot) return;
        synchronized (X96Kind025.class) { if (!shot || open == null || ++frames < 5) return; shot = false; try { keep().edit().putInt(open + "p", GOOD).apply(); say(name(open) + ": its 50 MP frames come in kind 32943 too"); } catch (Throwable t) { say("frame: " + t); } }
    }
    private static synchronized void none(int i, int j) { if (i == serial && j == shots && open != null && shot && frames == 0) { shot = false; lost(open, "no 50 MP frame for 10 s"); } }

    /** this kind does not do it: 32777 from now on, and the app starts again, as in X96_498 */
    private static void lost(String k, String why) {
        try {
            not.add(k); watch = false; keep().edit().remove("try").putInt(k, BAD).commit(); say(name(k) + ": " + why + " in kind 32943, so 32777 until the phone has been restarted");
            ActivityThread.currentApplication().getSharedPreferences("x96view498", 0).edit().remove("try").commit();                                                                              // not the fault of the larger viewfinder
            if (again) return; again = true; restart(3);
        } catch (Throwable t) { say("lost: " + t); }
    }
    private static void restart(final int tries) {
        later(new Runnable() { public void run() {
            try { if (!front()) { again = false; return; } if (mod.add.hdr_processing > 1 && tries > 0) { restart(tries - 1); return; } say("the app starts again"); mod.add.camera_fast_restart = 1; mod.add.onRestart(); } catch (Throwable t) { say("restart: " + t); }
        } }, tries == 3 ? 500 : 5000);
    }
}
