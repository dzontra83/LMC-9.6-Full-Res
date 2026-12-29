import android.graphics.Rect;
import android.hardware.HardwareBuffer;
import android.hardware.camera2.CameraCaptureSession;
import android.hardware.camera2.CameraDevice;
import android.hardware.camera2.CaptureRequest;
import android.hardware.camera2.params.OutputConfiguration;
import android.hardware.camera2.params.SessionConfiguration;
import android.media.Image;
import android.media.ImageReader;
import android.os.Handler;
import android.os.Looper;
import android.os.SystemClock;
import android.view.Surface;
import java.lang.reflect.Method;
import java.nio.ByteBuffer;
import java.nio.ByteOrder;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Map;
import java.util.concurrent.ConcurrentLinkedQueue;
import java.util.concurrent.Executor;

/**
 * X200U_V3_0: how a 50 MP photo gets the camera on the vivo X200 Ultra. Nothing may run beside its 50 MP stream (any second stream takes the camera service down, probes v10 and v11), so the
 * photo has a session of its own:
 *   GCam's viewfinder session is closed, a session with the 50 MP stream alone is opened, the whole burst goes out, every frame is copied and given back at once (the camera has only four
 *   buffers), the session is closed and GCam's viewfinder session is made again exactly as GCam made it.
 * GCam notices none of it: its requests wait in X96Hold, which is its session, and it is not told that a session was closed. The copied frames go the way of the X300 Ultra's.
 * The recipe is that of V2.4 (vivo keys 1 = 1, 33 = 2, 40 = 1, forceSensorMode with the session and on every request, reader of GPU data buffers), found with Ed's RawR, which waits for the end of
 * a session as it is done here. With x2_wait300_on.txt, and by itself after a photo that failed: 300 ms more after every closed session, as in V2.4.
 * Locks: acquire.class, then X96Hold, then LOCK; nothing is called with LOCK held.
 */
public final class X96Twin extends CameraCaptureSession.StateCallback implements Runnable, Executor {
    private static final Object LOCK = new Object();
    private static final ArrayList ours = new ArrayList();                                              // sessions of GCam that we closed, until the camera says so
    private static volatile SessionConfiguration view; private static volatile CameraDevice device;     // GCam's viewfinder session as it was made last (null: not a 50 MP lens), its camera
    private static volatile X96Twin cur;                                                                // the photo that has the camera
    private static ImageReader next;                                                                    // the reader of the photo that is being put together
    private static volatile boolean careful; private static boolean later; private static int there;

    private final List burst; private final X96C meta; private final Handler h; private final ImageReader reader; private final CameraDevice dev; private final SessionConfiguration gcam;
    private final CameraCaptureSession old; private final X96Hold hold; private final long t0 = now();
    private volatile boolean over, left, sent; private volatile long last = t0;
    private boolean closing, refused, stuck; private volatile CameraCaptureSession photo, gone; private int n; private long copied;

    private X96Twin(List l, X96C m, Handler h, ImageReader r, CameraCaptureSession s, X96Hold x) { burst = l; meta = m; this.h = h; reader = r; dev = device; gcam = view; old = s; hold = x; }

    // ---------------------------------------------------------------- called from classes5, 2, 6 and 7

    /** pmz.d: GCam is about to make its session c. null: no 50 MP photos with it */
    static void plan(SessionConfiguration c, CameraDevice d) { view = c; device = d; if (c != null) keys(); }

    /** acquire.fire150: where the 50 MP frames of this photo go */
    static Surface surface() {
        if (next != null) next.close();
        String id = String.valueOf(System.getProperties().get("X96ID"));
        next = ImageReader.newInstance(X96Phone.wide(id), X96Phone.high(id), 32, 4, 16777216L); return next.getSurface();
    }

    /** acquire.fire150, right after X96Hold.arm, in place of captureBurst: the burst l with the callback c on the thread of h */
    static void go(List l, Object c, Object h) {
        ImageReader r = next; next = null; Map p = System.getProperties(); Object s = p.get("X96S"); X96Hold x = X96Hold.away(s);
        String why = cur != null ? "another one has the camera" : x == null ? "GCam's requests do not wait" : view == null || device == null ? "GCam's session is not known" : r == null || !(h instanceof Handler) ? "not ready" : lib() ? null : "our library is not there";
        if (why == null) { cur = new X96Twin(l, (X96C) c, (Handler) h, r, (CameraCaptureSession) s, x); new Thread(cur, "x96twin").start(); return; }
        say("no 50 MP photo: " + why); if (r != null) r.close(); p.put("X96SB273", "X96SB273"); if (x != null && cur == null) x.back(null, "no 50 MP photo");
    }

    /** all frames are in, or no more are wanted */
    static void enough(String why) { X96Twin t = cur; if (t == null || t.over) return; say(why); t.over = true; wake(); }

    /** GCam closes its session while the camera is ours: it does not get it back */
    static void leave() { X96Twin t = cur; if (t != null) t.gone(); }

    /** pne.onClosed, GCam's session s is closed: was that us? GCam does not have to know then */
    public static boolean own(CameraCaptureSession s) { synchronized (LOCK) { boolean b = ours.remove(s); LOCK.notifyAll(); return b; } }

    static boolean preparing() { X96Twin t = cur; return t != null && !t.sent; }
    /** ms since the newest frame, or since the burst went out */
    static long quiet() { X96Twin t = cur; return t == null ? Long.MAX_VALUE : now() - t.last; }

    /** set_progress.Gate.busy: a second press waits; acquire.retry272: nothing to send again */
    public static boolean busy() { return cur != null; }

    /** acquire.next150, for how long GCam has waited for a frame (ms): that counts only when the camera is not on it */
    static long waited(long ms) { return cur == null ? ms : Math.min(ms, 150); }

    /** camera_fast_restart.onRestart, another lens is wanted. true: not before this photo has its frames */
    public static boolean later() {
        if (cur == null) return false;
        if (!later) { later = true; say("other lens: after this photo"); new Handler(Looper.getMainLooper()).postDelayed(new Later(), 50); } return true;
    }
    private static final class Later implements Runnable {
        private final long since = now();
        @Override public void run() { if (busy() && now() - since < 15000) { new Handler(Looper.getMainLooper()).postDelayed(this, 50); return; } cur = null; later = false; camera_fast_restart.onRestart(); }
    }

    // ---------------------------------------------------------------- one photo, on its own thread

    @Override public void run() {
        android.os.Process.setThreadPriority(-4);
        try { take(); } catch (Throwable t) { careful = true; say("50 MP session: " + t); }
        boolean ok = false;
        for (long e = now() + 9000; !ok && !stuck && now() < e; ) try { ok = back(); } catch (Throwable t) { careful = true; say("viewfinder session: " + t); pause(400); }
        if (!ok) { end(null, "the viewfinder did not come back"); new Handler(Looper.getMainLooper()).postDelayed(new Again(), stuck ? 100 : 1500); }
    }

    private void take() throws Exception {
        long a = now(); synchronized (LOCK) { if (left) return; closing = true; ours.add(old); }
        old.close();
        synchronized (LOCK) { for (long e = a + 2500; ours.contains(old) && !left && now() < e; ) LOCK.wait(50); }
        rest(a); long b = now(); if (left) return;
        keys();
        SessionConfiguration c = new SessionConfiguration(0, Collections.singletonList(new OutputConfiguration(reader.getSurface())), this, this);
        CaptureRequest.Builder q = dev.createCaptureRequest(1); X96Phone.sensor(dev, q); c.setSessionParameters(q.build());
        dev.createCaptureSession(c);
        synchronized (LOCK) { for (long e = now() + 8000; photo == null && !refused && !left && now() < e; ) LOCK.wait(50); }
        long d = now(); if (left) return; if (photo == null) throw new IllegalStateException(refused ? "refused" : "no answer for 8 s");
        synchronized (acquire.class) {
            Map p = System.getProperties(); if (over || p.get("X96CB148") != meta) return;
            p.put("X96S", photo); p.put("X96SES272", photo); photo.captureBurst(burst, meta, h);
        }
        last = now(); sent = true; Object z = System.getProperties().get("X96ZET"); long first = 0, wait = 15000 + (z instanceof Long ? (Long) z / 250000 : 0);
        while (!over && !left) {
            Image i = reader.acquireNextImage();
            if (i == null) { if (now() - last > wait) { say("no frame for " + wait + " ms"); break; } pause(3); continue; }
            last = now(); if (n++ == 0) first = last; Image k = null; long f = SystemClock.elapsedRealtimeNanos();
            try { k = copy(i); } finally { i.close(); }
            copied += SystemClock.elapsedRealtimeNanos() - f; if (k != null) h.post(new Given(k));
        }
        say("50 MP photo: viewfinder closed after " + (b - t0) + " ms, 50 MP session after " + (d - t0) + ", first frame " + (first == 0 ? "never" : first - t0 + "") + ", " + n + " of " + burst.size() + " frames after " + (last - t0) + ", copied in " + (n == 0 ? 0 : copied / n / 1000) + " us each");
        for (Image i; (i = reader.acquireNextImage()) != null; ) i.close();
        if (n == 0) careful = true;
    }

    /** the frame goes the way of the X300 Ultra's (acquire.receive150), on the thread of the results; the copying goes on meanwhile */
    private final class Given implements Runnable { private final Image i; Given(Image i) { this.i = i; } @Override public void run() { give(i); } }
    private void give(Image i) {
        synchronized (acquire.class) {
            Map p = System.getProperties(); Object q = p.get("X96PENDING150");
            if (left || p.get("X96CB148") != meta || !(q instanceof ConcurrentLinkedQueue)) { i.close(); return; }
            ((ConcurrentLinkedQueue) q).offer(i); acquire.drain150();
        }
    }

    /** GCam's viewfinder session again */
    private boolean back() throws Exception {
        long a = now(); CameraCaptureSession s = photo;
        if (s != null) {
            if (n < burst.size() && !left) try { s.abortCaptures(); } catch (Throwable t) { say("abort: " + t); }                 // frames that never came: the camera takes them back, or the session has no end
            s.close(); long e = a + 2500;
            while (gone != s && !left && now() < e) { Image i = reader.acquireNextImage(); if (i == null) { pause(5); continue; } i.close(); e = now() + 2500; }       // what still comes has to go, or the camera never ends
            photo = null; stuck = gone != s && !left; rest(a);
        }
        reader.close();
        if (left) { end(null, "GCam closed the camera"); return true; }
        if (stuck) { careful = true; say("the camera does not end the 50 MP session"); return false; }
        if (!closing) { end(old, "nothing was taken"); return true; }
        keys();
        Back b = new Back(gcam.getStateCallback()); SessionConfiguration c = new SessionConfiguration(gcam.getSessionType(), gcam.getOutputConfigurations(), gcam.getExecutor(), b);
        if (gcam.getSessionParameters() != null) c.setSessionParameters(gcam.getSessionParameters()); if (gcam.getInputConfiguration() != null) c.setInputConfiguration(gcam.getInputConfiguration());
        dev.createCaptureSession(c);
        synchronized (LOCK) { for (long e = now() + 8000; b.s == null && !b.refused && !left && now() < e; ) LOCK.wait(50); }
        if (left) { if (b.s != null) b.s.close(); end(null, "GCam closed the camera"); return true; }
        if (b.s == null) { say("viewfinder session " + (b.refused ? "refused" : "does not come")); careful = true; pause(400); return false; }
        b.on = true; end(b.s, "viewfinder session again after " + (now() - t0) + " ms"); return true;
    }

    /** the camera is GCam's again (s), or not any more (null) */
    private void end(CameraCaptureSession s, String why) {
        synchronized (acquire.class) {
            Map p = System.getProperties(); p.remove("X96SES272"); if (s != null) p.put("X96S", s);
            if (n < burst.size() && p.get("X96CB148") == meta) p.put("X96RT272", "X96RT272");                   // nothing more will come: 489 goes on with what there is
            cur = null; hold.back(s, why);
        }
    }

    private void gone() {
        boolean tell; synchronized (LOCK) { if (left) return; left = over = true; tell = closing && !ours.remove(old); LOCK.notifyAll(); }
        if (tell) gcam.getExecutor().execute(new Told(gcam.getStateCallback(), old));                          // closed long ago, by us: now GCam wants to hear it
    }
    private static final class Told implements Runnable {
        private final CameraCaptureSession.StateCallback c; private final CameraCaptureSession s;
        Told(CameraCaptureSession.StateCallback c, CameraCaptureSession s) { this.c = c; this.s = s; }
        @Override public void run() { c.onClosed(s); }
    }

    /** no viewfinder session to be had: the screen is made new, as 366 does it (not when GCam is not in front, or the camera has come back by itself) */
    private static final class Again implements Runnable {
        @Override public void run() {
            Map p = System.getProperties(); Object b = p.get("X96HB366"); if (busy() || p.get("X96STOP282") != null || b instanceof Long && now() - (Long) b < 1200) return;
            say("camera started again"); mod.add.camera_fast_restart = 1; mod.add.onRestart();
        }
    }

    // ---------------------------------------------------------------- the camera's answers: the 50 MP session

    @Override public void execute(Runnable r) { h.post(r); }
    @Override public void onConfigured(CameraCaptureSession s) { synchronized (LOCK) { photo = s; LOCK.notifyAll(); } }
    @Override public void onConfigureFailed(CameraCaptureSession s) { synchronized (LOCK) { refused = true; LOCK.notifyAll(); } }
    @Override public void onClosed(CameraCaptureSession s) { synchronized (LOCK) { gone = s; LOCK.notifyAll(); } }

    /** GCam's viewfinder session made by us: GCam hears of all but its beginning */
    private static final class Back extends CameraCaptureSession.StateCallback {
        private final CameraCaptureSession.StateCallback g; volatile CameraCaptureSession s; volatile boolean refused, on;
        Back(CameraCaptureSession.StateCallback g) { this.g = g; }
        @Override public void onConfigured(CameraCaptureSession x) { s = x; wake(); }
        @Override public void onConfigureFailed(CameraCaptureSession x) { refused = true; wake(); }
        @Override public void onReady(CameraCaptureSession x) { if (on) g.onReady(x); }
        @Override public void onActive(CameraCaptureSession x) { if (on) g.onActive(x); }
        @Override public void onCaptureQueueEmpty(CameraCaptureSession x) { if (on) g.onCaptureQueueEmpty(x); }
        @Override public void onClosed(CameraCaptureSession x) { if (on) g.onClosed(x); }
        @Override public void onSurfacePrepared(CameraCaptureSession x, Surface f) { if (on) g.onSurfacePrepared(x, f); }
    }

    // ---------------------------------------------------------------- frames in our own memory

    /** rows of 16384 bytes, as everything after it wants them; the tele's have 16320 */
    static final int ROW = 16384;

    private static Image copy(Image i) throws Exception {
        Image.Plane p = i.getPlanes()[0]; ByteBuffer b = p.getBuffer(); int row = p.getRowStride(), w = i.getWidth(), high = i.getHeight(); long size = (long) ROW * high, from = at(b), to;
        if (2 * w > row || row > ROW || (long) row * (high - 1) + 2 * w > b.capacity() || from == 0) { say("frame " + w + "x" + high + " with rows of " + row + " not taken"); return null; }
        if ((to = make(size)) == 0) { say("no memory for a frame"); return null; }
        Thread[] t = new Thread[3]; for (int k = 0; k < 3; k++) (t[k] = new Thread(new Part(to, from, row, w, high * k / 4 & ~7, high * (k + 1) / 4 & ~7), "x96copy")).start();
        copy(to, from, row, w, high * 3 / 4 & ~7, high); for (int k = 0; k < 3; k++) t[k].join();
        return new Frame(to, size, w, high, i.getTimestamp());
    }
    private static final class Part implements Runnable {
        private final long to, from; private final int row, w, a, b;
        Part(long to, long from, int row, int w, int a, int b) { this.to = to; this.from = from; this.row = row; this.w = w; this.a = a; this.b = b; }
        @Override public void run() { android.os.Process.setThreadPriority(-4); copy(to, from, row, w, a, b); }
    }

    /** one frame, as GCam and our steps want it: an Image */
    static final class Frame extends Image {
        private long at, ts; private final long size; private final int w, high; private final Plane[] p;
        Frame(long at, long size, int w, int high, long ts) { this.at = at; this.size = size; this.w = w; this.high = high; this.ts = ts; p = new Plane[] {new Rows(wrap(at, size))}; }
        @Override public synchronized void close() { long a = at; at = 0; if (a != 0) drop(a, size); }
        @Override protected void finalize() { close(); }
        @Override public int getFormat() { return 32; }
        @Override public int getWidth() { return w; }
        @Override public int getHeight() { return high; }
        @Override public long getTimestamp() { return ts; }
        @Override public void setTimestamp(long t) { ts = t; }
        @Override public Plane[] getPlanes() { return p; }
        @Override public Rect getCropRect() { return new Rect(0, 0, w, high); }
        @Override public HardwareBuffer getHardwareBuffer() { return null; }
    }
    private static final class Rows extends Image.Plane {
        private final ByteBuffer b; Rows(ByteBuffer b) { this.b = b.order(ByteOrder.nativeOrder()); }
        @Override public ByteBuffer getBuffer() { return b; }
        @Override public int getRowStride() { return ROW; }
        @Override public int getPixelStride() { return 2; }
    }

    private static synchronized boolean lib() {
        if (there == 0) try { there = -1; System.loadLibrary("x96twin"); there = 1; } catch (Throwable t) { say("library: " + t); }
        return there > 0;
    }
    /** native/twin.c: fresh memory (0: none) and back; a buffer over it; the address of a buffer; rows a to b of a frame */
    private static native long make(long size);
    private static native void drop(long at, long size);
    private static native ByteBuffer wrap(long at, long size);
    private static native long at(ByteBuffer b);
    private static native void copy(long to, long from, int row, int w, int a, int b);

    // ---------------------------------------------------------------- small things

    /** the vivo keys of its 50 MP mode, before every session (V2.4): 1 = 1, 33 = 2, 40 = 1 */
    private static void keys() {
        if (System.getProperties().get("X96STOP282") != null) return;                                           // GCam is not in front any more: key 40 stays off
        try {
            Class c = Class.forName("android.hardware.vivocamera.VivoCameraManager"); Object m = c.getMethod("getInstance").invoke(null); Method s = c.getMethod("setValue", int.class, int.class);
            s.invoke(m, 1, 1); s.invoke(m, 33, 2); s.invoke(m, 40, 1);
        } catch (Throwable t) { say("vivo keys: " + t); }
    }
    /** V2.4 waited 300 ms after a session was closed, whatever the camera said */
    private static void rest(long since) { long m = since + 300 - now(); if (m > 0 && (careful || acquire.flag154("x2_wait300_on.txt"))) SystemClock.sleep(m); }
    private static void wake() { synchronized (LOCK) { LOCK.notifyAll(); } }
    private static void pause(long ms) { synchronized (LOCK) { try { LOCK.wait(ms); } catch (InterruptedException e) { } } }
    private static long now() { return SystemClock.elapsedRealtime(); }
    private static void say(String s) { acquire.lg("X200U_V3_0 " + s); }
}
