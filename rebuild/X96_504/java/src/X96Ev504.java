import android.os.Handler;
import android.os.Looper;
import android.os.SystemClock;
import j$.util.Optional;
import java.lang.ref.WeakReference;
import java.util.List;
import java.util.Objects;

/**
 * X96_504: after a tap to focus GCam's own exposure bar is on the viewfinder, and the exposure goes back to 0 after the photo.
 * The bar is the one of the panel (sliders icon, Exposure), at the same place: jrw shows one control at a time (field i) where the 1x / 2 buttons are, and takes it off itself when the zoom is used. Here it is chosen without
 * the panel. Not touched: off after 4 s. With a value it stays until the photo is taken, in the video modes 4 s after the last change (GCam keeps the value).
 * After the photo: when GCam has all frames of it (EndPayloadFrames), so nothing of the photo changes. Only a value set on this bar: one set in the panel stays as before. A value changed after the press is for the next photo and stays too.
 * With shutter and ISO set by hand there is no bar (GCam has no exposure to correct then).
 * Everything runs on the main thread, one step after the other. Off: x96_tapev504_off.txt
 */
public final class X96Ev504 implements Runnable {
    private static final String OFF = "x96_tapev504_off.txt";
    private static final int TAP = 0, PRESS = 1, BEGIN = 2, END = 3, NONE = 4, LATE = 5, TICK = 6;
    private static final long SHOW = 4000;                  // ms, as GCam's own controls after a tap (control_3a_visibility_timeout_ms)

    private static volatile WeakReference<jrw> ui;
    private static volatile Handler main;
    private static volatile jsd bar;                        // the control we showed last
    private static boolean on, ticks;                       // it is on the screen because of us / the clock runs
    private static Object mode, first, seen;                // camera mode it was shown in, its value then, its newest value
    private static long last, tap;                          // last tap or change / last tap
    private static boolean ours;                            // its value was set on it after a tap
    private static long press; private static Object at, shot;          // photo that is being taken: when pressed (0: none), the value then, GCam's object for it

    private final int what; private final Object arg;
    private X96Ev504(int what, Object arg) { this.what = what; this.arg = arg; }
    private static void post(int what, Object arg, long ms) {
        Handler h = main; if (h == null) main = h = new Handler(Looper.getMainLooper());
        h.postDelayed(new X96Ev504(what, arg), ms);
    }

    // ---------------------------------------------------------------- called from GCam

    /** jrw.B: the controls over the viewfinder are made (once per start of the camera screen) */
    public static void ui(jrw u) { ui = new WeakReference<>(u); bar = null; on = ours = false; mode = first = seen = at = shot = null; press = 0; }

    /** mrp.e: a tap to focus */
    public static void tap() { try { if (!acquire.flag154(OFF)) post(TAP, null, 0); } catch (Throwable t) { acquire.lg("X96_504 tap: " + t); } }

    /** jrw.z: the panel opens. It shows the controls itself from here on */
    public static void panel(jrw u) {
        try { if (on) { set(); hide(u); } if (!ours) bar = null; } catch (Throwable t) { on = false; acquire.lg("X96_504 panel: " + t); }
    }

    /** acquire: the shutter was pressed */
    static void press() { try { if (bar != null) post(PRESS, null, 0); } catch (Throwable t) { acquire.lg("X96_504 press: " + t); } }

    /** ila.T: GCam's HDR+ begins a photo / ila.x: it has all frames of it */
    public static void begin(Object photo) { try { if (bar != null) post(BEGIN, photo, 0); } catch (Throwable t) { acquire.lg("X96_504 begin: " + t); } }
    public static void end(Object photo) { try { if (bar != null) post(END, photo, 0); } catch (Throwable t) { acquire.lg("X96_504 end: " + t); } }

    // ---------------------------------------------------------------- main thread

    @Override public void run() {
        try {
            WeakReference<jrw> w = ui; jrw u = w == null ? null : w.get(); if (u == null) return; long now = SystemClock.elapsedRealtime();
            switch (what) {
                case TAP: tapped(u, now); break;
                case PRESS:
                    if (bar == null) break; set(); if (!on && !ours) break;
                    press = now; at = value(bar); shot = null; post(NONE, now, 3000); post(LATE, now, 60000);
                    if (ours) acquire.lg("X96_504 photo with exposure " + at + ", back to 0 after it (off: " + OFF + ")"); break;
                case BEGIN: if (press != 0 && shot == null) shot = arg; break;
                case END: if (press != 0 && shot == arg) done(u, now, "all frames are in"); break;
                case NONE: if (press == (Long) arg && shot == null) done(u, now, "a photo without HDR+"); break;
                case LATE: if (press == (Long) arg) done(u, now, "no end of the photo seen"); break;
                case TICK: ticks = false; tick(u, now);
            }
        } catch (Throwable t) { on = false; press = 0; shot = null; acquire.lg("X96_504 step " + what + ": " + t); }
    }

    private static void tapped(jrw u, long now) {
        if (u.D() || !u.C()) return;                        // the panel is open, or a mode without controls
        Optional c = (Optional) u.i.cM();
        if (c.isPresent()) { if (on && c.get() == bar.c()) last = tap = now; return; }                     // already there / GCam shows another control
        jsd d = find(u); if (d == null) return;
        jry s = state(d); if (s.d.isPresent() && s.e.isPresent()) return;                                    // shutter and ISO by hand
        if (bar != null) set(); boolean kept = ours;
        d.e.g(); u.i.a(Optional.of(d.c())); u.o = false; u.x(false);                                         // as AmbientModeSupport$AmbientController.c does when it is chosen in the panel
        bar = d; on = true; last = tap = now; mode = u.b.cM(); seen = value(d); if (!kept) first = seen;
        acquire.lg("X96_504 tap: " + d.c() + " on the viewfinder, now " + seen); clock();
    }

    private static void tick(jrw u, long now) {
        if (!on) return; Optional c = (Optional) u.i.cM();
        if (u.D() || !c.isPresent() || c.get() != bar.c()) { set(); on = false; return; }                    // GCam took it off itself (zoom, another control)
        Object v = value(bar);
        if (!Objects.equals(v, seen)) { seen = v; last = now; set(); acquire.lg("X96_504 exposure " + v + ", viewfinder " + acquire.vt468() + " ns x ISO"); }
        if (u.b.cM() != mode || now - last >= SHOW && !(some(v) && photo(mode))) { set(); hide(u); return; }
        clock();
    }

    private static void done(jrw u, long now, String why) {
        long p = press; press = 0; shot = null;
        if (bar != null && ours && Objects.equals(value(bar), at)) { bar.e.f(); ours = false; first = seen = value(bar); acquire.lg("X96_504 " + why + ", " + (now - p) + " ms after the press: exposure back to 0"); }
        if (on && tap <= p && !some(value(bar))) hide(u); else last = now;
        at = null; if (!on && !ours) bar = null;
    }

    // ----------------------------------------------------------------

    private static void clock() { if (!ticks) { ticks = true; post(TICK, null, 500); } }
    /** is the value on the bar one that was set after our tap? */
    private static void set() { Object v = value(bar); ours = v != null && (ours || !Objects.equals(v, first)); }
    /** the bar goes, the zoom buttons come back: as GCam does it. Only if it is still ours */
    private static void hide(jrw u) { on = false; Optional c = (Optional) u.i.cM(); if (c.isPresent() && c.get() == bar.c()) u.p(); }

    private static boolean some(Object v) { return v instanceof Integer ? (Integer) v != 0 : v != null; }
    private static boolean photo(Object m) { String n = m instanceof Enum ? ((Enum) m).name() : ""; return n.equals("PHOTO") || n.equals("PORTRAIT") || n.equals("NIGHT_SIGHT") || n.equals("IMAGE_INTENT") || n.equals("LANDSCAPE"); }

    /** Exposure, or Brightness where GCam has Brightness and Shadows instead: the one that this mode has in the panel */
    private static jsd find(jrw u) {
        jtd t = u.n.e; if (t == null) return null;
        for (Object o : (List) (Object) u.d) { jsd d = (jsd) o; String n = d.c().name(); if ((n.equals("EXPOSURE") && d.e instanceof jsl || n.equals("BRIGHTNESS") && d.e instanceof jsi) && t.d.contains(d.b())) return d; }
        return null;
    }
    private static jry state(jsd d) { return (jry) (d.e instanceof jsl ? ((jsl) d.e).i : ((jsi) d.e).k).cM(); }
    /** null: never touched or reset; steps of the camera, or 0 to 1 for Brightness */
    private static Object value(jsd d) { jry s = state(d); return (d.e instanceof jsl ? s.g : s.b).orElse(null); }
}
