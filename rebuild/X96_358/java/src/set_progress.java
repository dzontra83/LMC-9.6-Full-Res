import android.app.Activity;
import android.content.Context;
import android.content.ContextWrapper;
import android.hardware.camera2.CameraManager;
import android.os.Handler;
import android.os.Looper;
import android.os.SystemClock;
import android.view.View;
import android.view.ViewGroup;
import com.google.googlex.gcam.BufferUtils;
import java.lang.reflect.Field;
import java.lang.reflect.Method;
import java.nio.ByteBuffer;
import java.util.AbstractMap;
import java.util.Arrays;
import java.util.Collections;
import java.util.HashSet;
import java.util.List;
import java.util.Set;
import java.util.function.BiFunction;

/**
 * X96_358: full-res capture progress on GCam's own ring, correct colours for the 12 MP stand-in frames, and the viewfinder
 * comes back by itself after a camera-driver crash.
 *
 * Two callers, neither of which can name new classes or methods without rebuilding its id tables, hence the odd shape:
 *  - classes2 ldp.c creates this class by name (the string "set_progress" already exists there) and calls
 *    apply(progress, progress) with the progress object GCam made for the shot it is about to send;
 *  - classes5 finds the instance in the System properties and talks to it as a Map: put("fire", frames) when the 50 MP
 *    burst goes out, put("step", ..) per 50 MP frame, put("src", frame) / put("std", buffer) around the stand-in.
 *
 * HDR+ Enhanced (ktk): GCam counts only its own 12 MP frames, which come after the 50 MP ones, so its ring stood at 0 for
 * seconds. The 50 MP frames are added to the same counter (bigger total, one more step per frame): same ring, same
 * animation, same finishing sound, moving from the first frame.
 * HDR+: GCam shows nothing, because its own shot is over at once, and it passes a dummy progress object (ktn). So the
 * photo-mode ring view (nka) is taken from the screen and driven directly.
 * Everything is best effort: an exception here only means no ring / no recovery for that shot.
 */
public final class set_progress extends AbstractMap<Object, Object> implements BiFunction<Object, Object, Object> {
    static final String KEY = "X96P358";
    /** The ring view fades in for 167 ms; let it finish before the first step. */
    static final long FADE_MS = 200;
    /** No 50 MP frame for this long: the burst is over or dead (272 sends it again after 2 s). */
    static final long QUIET_MS = 5000;
    static final long TICK_MS = 250;

    private static Object offered;
    private static long offeredAt;
    private static volatile Shot shot;

    @Override public Object apply(Object progress, Object same) {
        synchronized (set_progress.class) { offered = progress; offeredAt = now(); }
        System.getProperties().put(KEY, this);
        return null;
    }

    @Override public Object put(Object key, Object value) {
        if ("burst".equals(key)) {                                                                // TRUE = we send the burst ourselves
            try { return Order.take(value) ? Boolean.TRUE : null; }
            catch (Throwable t) { log("X96_358 burst order: " + t); return null; }
        }
        if ("click".equals(key)) {                                                                // TRUE = swallow this shutter press
            try { return Gate.click(value) ? Boolean.TRUE : null; }
            catch (Throwable t) { log("X96_358 click failed: " + t); return null; }
        }
        try {
            if ("step".equals(key)) { Gate.arrived(); Vf.step(); Shot s = shot; if (s != null) s.step(); }
            else if ("ses".equals(key)) { Vf.session = value; Order.session = value; }
            else if ("fire".equals(key)) { Gate.fired((Integer) value); Watch.begin(); Vf.burst((Integer) value); fire((Integer) value); }
            else if ("src".equals(key)) unmeter((prw) value);
            else if ("std".equals(key)) toStandard((ByteBuffer) value);
        } catch (Throwable t) {
            log("X96_358 " + key + " failed: " + t);
        }
        return null;
    }

    @Override public Set<Entry<Object, Object>> entrySet() { return Collections.emptySet(); }

    // ---- ring -------------------------------------------------------------------------------------------------------

    private static void fire(int frames) throws Exception {
        Shot before = shot, next = null;
        try {
            next = create(frames);
        } finally {
            shot = next;
            if (before instanceof Ring && !(next instanceof Counter)) ((Ring) before).dismiss();    // a Counter's ring is GCam's
        }
        if (next != null) next.start();
    }

    private static Shot create(int frames) throws Exception {
        Object p;
        synchronized (set_progress.class) {
            p = now() - offeredAt < 5000 ? offered : null;
            offered = null;
        }
        if (p == null || frames < 1 || acquire.flag154("x96_ring358_off.txt")) return null;
        if (!p.getClass().getName().equals("ktk")) {                                              // ktn / ktl: no counter
            log("X96_358 progress: HDR+, ring over " + frames + " frames of 50 MP");
            return new Ring(frames);
        }
        Object listener = get(get(get(p, "a"), "a"), "b");                                        // ktm -> kmq -> listener
        if (listener != null && listener.getClass().getName().equals("kbl")) listener = get(listener, "a");
        if (listener == null || !listener.getClass().getName().equals("jjw")) return null;       // photo mode only
        log("X96_358 progress: HDR+e, GCam's counter + " + frames + " frames of 50 MP");
        return new Counter(p, frames);
    }

    private abstract static class Shot {
        final int frames;
        final long t0 = now();
        volatile int got;
        long last = t0;
        Shot(int frames) { this.frames = frames; }
        abstract void start() throws Exception;
        abstract void advance() throws Exception;

        synchronized void step() throws Exception {
            if (got >= frames) return;
            got++; last = now();
            advance();
        }
    }

    /**
     * HDR+ Enhanced: GCam's own frame counter (ktk: d = total, a() = one more done) covers the 50 MP frames too. GCam
     * starts the ring before it sends the burst, fills it up when the shot has all its frames and hides it on failure.
     */
    private static final class Counter extends Shot {
        final Object ktk; final Method add;
        Counter(Object ktk, int frames) throws Exception { super(frames); this.ktk = ktk; add = method(ktk, "a", Object.class); }
        @Override void start() throws Exception {
            method(ktk, "e", int.class).invoke(ktk, (Integer) get(ktk, "d") + frames);
        }
        @Override void advance() throws Exception { add.invoke(ktk, (Object) null); }
    }

    /** HDR+: the photo-mode ring view itself: nka.c(percent) draws and at 100 fades out, nka.b() fades out. */
    private static final class Ring extends Shot implements Runnable {
        View view; Method percent, hide; long shownAt; int drawn;           // main thread only
        Ring(int frames) { super(frames); }
        @Override void start() { show(3); Ui.H.postDelayed(this, TICK_MS); }
        /** o: 1 = idle, 3 = the previous shot's ring is still fading out; anything else: GCam draws its own progress. */
        private void show(final int tries) {
            Ui.H.postDelayed(new Runnable() {
                @Override public void run() {
                    try {
                        if (shot != Ring.this) return;
                        View v = ringView();
                        if (v == null) { log("X96_358 ring view not on screen"); return; }
                        int o = (Integer) get(v, "o");
                        if (o == 3 && tries > 0) { show(tries - 1); return; }
                        if (o != 1) return;
                        percent = method(v, "c", int.class); hide = method(v, "b"); view = v; shownAt = now();
                        percent.invoke(view, 0);
                        if (got > 0) draw();                               // frames that came in the meantime
                    } catch (Throwable t) { log("X96_358 ring: " + t); }
                }
            }, tries == 3 ? 0 : 80);
        }
        @Override void advance() { draw(); }
        private void draw() {
            Ui.H.post(new Runnable() {
                @Override public void run() {
                    if (shot != Ring.this || view == null) return;
                    long wait = shownAt + FADE_MS - now();
                    if (wait > 0) { Ui.H.postDelayed(this, wait); return; }
                    int p = got * 100 / frames;
                    if (p <= drawn) return;
                    drawn = p;
                    try { percent.invoke(view, p); } catch (Throwable t) { log("X96_358 ring: " + t); }
                }
            });
        }
        /** Never leave the ring behind when the burst dies. */
        @Override public void run() {
            try {
                boolean full, quiet;
                synchronized (this) { full = got >= frames; quiet = now() - last >= QUIET_MS; }
                if (full || shot != this) return;
                if (!quiet) { Ui.H.postDelayed(this, TICK_MS); return; }
                shot = null; if (view != null) hide.invoke(view);
            } catch (Throwable t) { log("X96_358 ring: " + t); }
        }
        void dismiss() {
            Ui.H.post(new Runnable() {
                @Override public void run() {
                    try { if (shot != Ring.this && view != null && got < frames) hide.invoke(view); } catch (Throwable t) { log("X96_358 ring: " + t); }
                }
            });
        }
    }

    private static View ringView() throws Exception {
        Class<?> global = Class.forName("android.view.WindowManagerGlobal");
        Field views = global.getDeclaredField("mViews"); views.setAccessible(true);
        for (Object root : (List<?>) views.get(global.getDeclaredMethod("getInstance").invoke(null))) {
            View v = find((View) root);
            if (v != null) return v;
        }
        return null;
    }
    private static View find(View v) {
        if (v.getClass().getName().equals("nka")) return v;
        if (v instanceof ViewGroup) {
            ViewGroup g = (ViewGroup) v;
            for (int i = 0; i < g.getChildCount(); i++) { View f = find(g.getChildAt(i)); if (f != null) return f; }
        }
        return null;
    }

    private static final class Ui { static final Handler H = new Handler(Looper.getMainLooper()); }

    // ---- stand-in colours (273) -----------------------------------------------------------------------------------

    /** In GR modes 187 puts the metered 12 MP frame in quad order in place. As a stand-in source it must be standard again. */
    private static void unmeter(prw frame) {
        Object set = System.getProperties().get("X96CFA187");
        if (!(set instanceof HashSet) || !((HashSet<?>) set).remove(frame.d())) return;
        prv plane = (prv) frame.g().get(0);
        int rc = X96Cfa187.q(BufferUtils.a(plane.getBuffer()), frame.c(), frame.b(), plane.getRowStride(), 1);
        log("X96_358 stand-in source was the metered frame, back to standard order rc=" + rc);
    }

    /** The stand-in is built in quad order. ER / SR hand GCam standard Bayer frames, so there it has to be standard too. */
    private static void toStandard(ByteBuffer quad) {
        if (mod.Fix.Pref.MenuValue("quick_save") >= 2) return;
        int rc = X96Cfa187.q(BufferUtils.a(quad), 8192, 6144, 16384, 1);
        log("X96_358 stand-in quad -> standard Bayer for ER / SR rc=" + rc);
    }

    // ---- viewfinder after a driver crash -------------------------------------------------------------------------------

    /**
     * The vivo camera driver can die on a 50 MP burst ("cold start"). GCam then gets onDisconnected, leaves the last
     * viewfinder picture on screen and never opens the camera again until the user leaves the app and comes back. This
     * does it for them. No time-out decides anything here (the 324 watchdog restarted good shots and was switched off in
     * 340): the only trigger is that cameras vanish from the camera service after the shutter, which happens only when the
     * driver process is gone. When all of them are back (about 7 s later; the shot has its frames or stand-ins by then)
     * the activity is recreated, which opens the camera afresh. The process and the shot being processed stay alive.
     * x96_revive358_off.txt = off; x96_revive358_test.txt = pretend the next bursts killed the driver.
     */
    private static final class Watch implements Runnable {
        static final long STEP_MS = 250, WATCH_MS = 20000, BACK_MS = 30000;
        private static Watch running;                                                                // main thread only
        private final Activity activity; private final CameraManager cameras; private final String[] all;
        private final boolean test = acquire.flag154("x96_revive358_test.txt");
        private final long t0 = now();
        private long goneAt; private int back; private Object exposure;

        private Watch(Activity a) throws Exception {
            activity = a; cameras = (CameraManager) a.getSystemService(Context.CAMERA_SERVICE); all = cameras.getCameraIdList();
        }
        static void begin() {
            if (acquire.flag154("x96_revive358_off.txt")) return;
            Ui.H.post(new Runnable() {
                @Override public void run() {
                    try {
                        View v = ringView(); Activity a = v == null ? null : activity(v.getContext());
                        if (a == null || running != null && running.goneAt != 0) return;             // a recovery is under way
                        running = new Watch(a);
                        if (running.all.length == 0) running = null; else Ui.H.postDelayed(running, STEP_MS);
                    } catch (Throwable t) { log("X96_358 watch: " + t); }
                }
            });
        }
        @Override public void run() {
            if (running != this) return;                                                             // a newer burst took over
            try { if (step()) { Ui.H.postDelayed(this, STEP_MS); return; } } catch (Throwable t) { log("X96_358 watch: " + t); }
            running = null;
        }
        /** @return false when there is nothing left to do. */
        private boolean step() {
            if (activity.isFinishing() || activity.isDestroyed()) return false;                      // left: it reopens anyway
            boolean here = here() && !(test && now() - t0 < 6000);
            if (goneAt == 0) {
                if (here) return now() - t0 < WATCH_MS;                                              // the normal case
                goneAt = now();
                log("X96_358 the camera driver died, waiting for it to come back");
                return true;
            }
            if (now() - goneAt > BACK_MS) { log("X96_358 the camera driver did not come back"); return false; }
            if (!here) { back = 0; return true; }
            if (back++ == 0) exposure = viewfinder();                                                // compare from here on only
            else if (exposure != viewfinder() && !test) { log("X96_358 the viewfinder runs again by itself"); return false; }
            if (back < 5 || !activity.hasWindowFocus()) return true;                                 // 1 s without a gap, app in front
            log("X96_358 driver back after " + (now() - goneAt) + " ms: reopening the viewfinder");
            activity.recreate();
            return false;
        }
        /** The list CameraManager keeps from the camera service's own status messages: no call into a dying service. */
        private boolean here() {
            try { return Arrays.asList(cameras.getCameraIdList()).containsAll(Arrays.asList(all)); } catch (Exception e) { return false; }
        }
        /** The exposure of the latest viewfinder frame: a new object each time. */
        private static Object viewfinder() { return System.getProperties().get("X96VET"); }
        private static Activity activity(Context c) {
            while (c instanceof ContextWrapper) {
                if (c instanceof Activity) return (Activity) c;
                c = ((ContextWrapper) c).getBaseContext();
            }
            return null;
        }
    }

    // ---- GCam's own stills first (test switch) -----------------------------------------------------------------------------

    /**
     * GCam sends its own 12 MP stills right after our hook returns, so they land between our first 50 MP request and the
     * rest: two more session rebuilds, and one 50 MP frame far from the others. With x96_gfirst358_on.txt the 50 MP burst of
     * an HDR+ shot (GCam's part there is two frames, about 70 ms) goes out 60 ms later instead: GCam's stills run first, with
     * the viewfinder's session keys and so without a rebuild, then all 50 MP frames in one row. HDR+e is left alone: its
     * first GCam frame is handed over early and waits only 3 s for a 50 MP frame, which a long GCam burst would exceed.
     * Returns false, and classes5 sends the burst as before, unless everything needed is there.
     */
    private static final class Order {
        static final long DELAY_MS = 60;
        static volatile Object session;
        static boolean take(final Object list) throws Exception {
            if (!acquire.flag154("x96_gfirst358_on.txt") || acquire.he()) return false;
            java.util.Map<Object, Object> p = System.getProperties();
            final Object ses = session, cb = p.get("X96CB148"), h = p.get("X96H");
            if (!(list instanceof List) || ((List<?>) list).size() < 2 || ses == null || cb == null || !(h instanceof Handler)) return false;
            final Method send = Class.forName("android.hardware.camera2.CameraCaptureSession").getMethod("captureBurst", List.class,
                    Class.forName("android.hardware.camera2.CameraCaptureSession$CaptureCallback"), Handler.class);
            return ((Handler) h).postDelayed(new Runnable() {
                @Override public void run() {
                    try { send.invoke(ses, list, cb, h); log("X96_358 50 MP burst sent after GCam's own stills"); }
                    catch (Throwable t) { log("X96_358 50 MP burst not sent: " + (t.getCause() != null ? t.getCause() : t)); }
                }
            }, DELAY_MS);
        }
    }

    // ---- shutter waits for the previous shot's frames ---------------------------------------------------------------------

    /**
     * A new shot empties the 50 MP frame queue (150 RESET). If the previous shot has not handed all its frames to GCam yet,
     * it finishes with enlarged 12 MP frames (3 of 6 shots taken 5 s apart). So a shutter press in that time is held back
     * and repeated when the frames are through, the way the 310 AE guard does it: the press is swallowed and performClick()
     * comes later. "Through" = all frames GCam needs have arrived and the queue is empty, or nobody has taken a frame from
     * it for 2.5 s (GCam used fewer). Never later than 12 s after the previous burst went out. x96_wait358_off.txt = off.
     */
    private static final class Gate implements Runnable {
        static final long MAX_MS = 12000, IDLE_MS = 2500, POLL_MS = 100;
        private static volatile long firedAt, lastChange;
        private static volatile int need, got, lastSize, generation;
        private static Gate pending; private static boolean releasing;                                // main thread only
        private final View view; private final long since = now();
        private Gate(View view) { this.view = view; }

        static void fired(int frames) {
            firedAt = lastChange = now(); need = frames; got = 0; lastSize = -1;
            final int g = ++generation;
            Ui.H.postDelayed(new Runnable() {                                                         // watches the queue
                @Override public void run() {
                    if (g != generation || now() - firedAt >= MAX_MS) return;
                    int s = size();
                    if (s != lastSize) { lastSize = s; lastChange = now(); }
                    Ui.H.postDelayed(this, 2 * POLL_MS);
                }
            }, 2 * POLL_MS);
        }
        static void arrived() { got++; }
        private static int size() {
            Object q = System.getProperties().get("X96Q");
            return q instanceof java.util.Collection ? ((java.util.Collection<?>) q).size() : 0;
        }
        static boolean busy() {
            long t = now();
            if (need == 0 || t - firedAt >= MAX_MS) return false;
            if (got < need) return true;
            return size() > 0 && t - lastChange < IDLE_MS;
        }
        static boolean click(Object v) {
            if (releasing || !(v instanceof View)) return false;                                     // our own repeated press
            if (pending != null) return true;                                                        // one is waiting already
            if (!busy() || acquire.flag154("x96_wait358_off.txt")) return false;
            pending = new Gate((View) v);
            log("X96_358 shutter held back: the previous shot is still handing its frames to GCam");
            Ui.H.postDelayed(pending, POLL_MS);
            return true;
        }
        @Override public void run() {
            if (pending != this) return;
            if (busy()) { Ui.H.postDelayed(this, POLL_MS); return; }
            pending = null;
            try {
                if (!view.isAttachedToWindow() || !view.isShown() || !view.isEnabled()) { log("X96_358 held shutter press dropped"); return; }
                log("X96_358 shutter released after " + (now() - since) + " ms");
                releasing = true; view.performClick();
            } catch (Throwable t) { log("X96_358 shutter: " + t); }
            finally { releasing = false; }
        }
    }

    // ---- no viewfinder frames inside a burst (test switch) ---------------------------------------------------------------

    /**
     * Viewfinder and full-res requests carry different session keys, so the driver rebuilds the camera session at every
     * switch between them (0.3-0.7 s without frames; the lens stabiliser clicks). A burst is paced by its own frames; when
     * one is late the request queue runs empty and the camera service fills in a viewfinder frame: two more rebuilds in
     * the middle of the burst. With x96_novf358_on.txt the repeating viewfinder request is stopped while the burst is out
     * (again at every frame, in case GCam set a new one) and sent again when the frames GCam needs are in, or after 5 s
     * without a frame. Sending it again is X96V.ri(), which the 136 / 152 viewfinder code and 191's VF_PAUSE already use.
     */
    private static final class Vf implements Runnable {
        static volatile Object session;
        private static Vf cur;                                                                       // guarded by Vf.class
        private final Object ses; private final Method stop; private final int total;
        private int got; private long last = now(); private boolean stopped;

        private Vf(Object ses, int total) throws Exception {
            this.ses = ses; this.total = total;
            stop = Class.forName("android.hardware.camera2.CameraCaptureSession").getMethod("stopRepeating");
        }
        static synchronized void burst(int frames) {
            try {
                if (cur != null) { cur.restore("next burst"); cur = null; }
                Object s = session; session = null;
                if (s == null || frames < 2 || !acquire.flag154("x96_novf358_on.txt")) return;
                cur = new Vf(s, frames); cur.stop(); Ui.H.postDelayed(cur, TICK_MS);
            } catch (Throwable t) { log("X96_358 viewfinder: " + t); }
        }
        static synchronized void step() {
            Vf v = cur;
            if (v == null) return;
            v.last = now();
            if (++v.got >= v.total) { v.restore("burst complete"); cur = null; } else v.stop();
        }
        @Override public void run() {
            synchronized (Vf.class) {
                if (cur != this) return;
                if (now() - last >= QUIET_MS) { restore("no frame for 5 s"); cur = null; return; }
            }
            Ui.H.postDelayed(this, TICK_MS);
        }
        private void stop() {
            try {
                stop.invoke(ses);
                if (!stopped) log("X96_358 viewfinder paused for the burst");
                stopped = true;
            } catch (Throwable t) { log("X96_358 viewfinder: " + (t.getCause() != null ? t.getCause() : t)); }
        }
        private void restore(String why) {
            if (!stopped) return;
            stopped = false;
            try {
                Class<?> c = Class.forName("X96V");
                Method g = c.getDeclaredMethod("g"), ri = c.getDeclaredMethod("ri"); g.setAccessible(true); ri.setAccessible(true);
                ri.invoke(g.invoke(null));
                log("X96_358 viewfinder back (" + why + ")");
            } catch (Throwable t) { log("X96_358 viewfinder not put back (" + why + "): " + (t.getCause() != null ? t.getCause() : t)); }
        }
    }

    // ---- helpers ----------------------------------------------------------------------------------------------------

    static long now() { return SystemClock.elapsedRealtime(); }
    static void log(String s) { try { acquire.lg(s); } catch (Throwable t) { /* no log */ } }

    private static Object get(Object o, String name) throws Exception {
        if (o == null) return null;
        for (Class<?> c = o.getClass(); ; c = c.getSuperclass()) {
            try { Field f = c.getDeclaredField(name); f.setAccessible(true); return f.get(o); }
            catch (NoSuchFieldException e) { if (c.getSuperclass() == null) throw e; }
        }
    }
    private static Method method(Object o, String name, Class<?>... args) throws Exception {
        Method m = o.getClass().getDeclaredMethod(name, args);
        m.setAccessible(true);
        return m;
    }
}
