import android.hardware.camera2.CameraAccessException;
import android.hardware.camera2.CameraCaptureSession;
import android.hardware.camera2.CameraDevice;
import android.hardware.camera2.CaptureRequest;
import android.hardware.camera2.CaptureResult;
import android.hardware.camera2.TotalCaptureResult;
import android.os.Handler;
import android.os.SystemClock;
import android.view.Surface;
import java.lang.reflect.Field;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;

/**
 * X96_471: stands in for the camera session inside GCam (field a of its wrapper pmw) on the rear 50 MP lenses.
 * From the first to the last frame of our 50 MP burst GCam's own requests wait here, so the camera stays in one mode,
 * and GCam's stills are answered with the 50 MP frames themselves: no 12 MP stills are taken any more. Only in the photo mode: portrait, night
 * and motion modes look at the stills' 12 MP pictures themselves, there the order stays as in 470.
 * Off: x96_order471_off.txt (everything as in 470), x96_native471_off.txt (GCam's 12 MP stills after the burst).
 * X96_472: should GCam ever give such frames back at once (its HDR+ library did not take them), it gets its own stills again until the app is closed.
 * X200U_V3_0: on the vivo X200 Ultra the photo has a camera session of its own (X96Twin). GCam's requests wait here for as long as the camera is away, in every mode and for every shutter time,
 * and the real session behind this one is a new one after every photo.
 * Locks: acquire.class before this, never the other way round; nothing of GCam is called with one of them held.
 */
public final class X96Hold extends CameraCaptureSession implements Runnable {
    private static volatile X96Hold cur;
    private static volatile Object seen;                    // newest viewfinder result
    private static volatile Thread quick;                   // thread that is in GCam's still request hook (acquire.fi)
    static volatile long given, at;                         // time stamp of the last 50 MP frame that stands for a still of GCam / when GCam got it
    private static volatile boolean refused;                // GCam gave such a frame back at once

    private volatile CameraCaptureSession s;                // the real session, a new one after every 50 MP photo
    private final ArrayList held = new ArrayList();         // GCam's requests in their order: {List or CaptureRequest, callback, handler}
    private final ArrayList stills = new ArrayList();       // its stills that wait for a frame
    private final ArrayList frames = new ArrayList();       // 50 MP frames for them: {png, TotalCaptureResult}
    private Object[] last, view;                            // its viewfinder request: the running one (null: none runs) / a newer one that waits here
    private Object shot, mine;                              // X96GEN150 of the open burst / of the last burst that went this way
    private Handler clock;
    private volatile boolean hold;                          // the camera is with X96Twin
    private boolean stopped, nat, ticking, closed;
    private int need, come, got, skip, seq = 0x500000;     // frames GCam needs / that will come (less only when memory is short) / that are in
    private long t0, beat, slow, ready;

    private X96Hold(CameraCaptureSession s) { this.s = s; }

    // ---------------------------------------------------------------- called from classes5

    /** X96V.hw: GCam is about to send a viewfinder request through its wrapper w */
    static void in(Object w) {
        try {
            CameraCaptureSession a = ((pmw) w).a;
            if (a instanceof X96Hold || !acquire.on() || a != System.getProperties().get("X96S") || off("order")) return;
            X96Hold h = new X96Hold(a);
            field(pmw.class, "a").set(w, h);
            cur = h;
            acquire.lg("X96_471 GCam's requests go through our stand-in for this session");
        } catch (Throwable t) { acquire.lg("X96_471 stand-in not possible: " + t); }
    }

    /** X96V.vf: result of a viewfinder frame */
    static void vf(Object result) { seen = result; }

    /** acquire.fire150, just before the burst leaves: the viewfinder stops and GCam's requests wait until all frames are in */
    static void arm(Object session, List burst) {
        X96Hold h = cur;
        if (h != null && h.s == session) h.begin(burst.size());
    }

    /** X96Twin.go: the stand-in that lets GCam's requests wait for this session. null: there is none */
    static X96Hold away(Object session) { X96Hold h = cur; return h != null && session != null && h.s == session && h.hold ? h : null; }

    /** X96Twin: the camera is GCam's again, with a new session (null: with the old one, or not at all) */
    synchronized void back(CameraCaptureSession n, String why) {
        if (closed) { hold = false; if (n != null) n.close(); return; }
        if (n != null) s = n;
        if (hold) free(why);
        beat = now(); done(0);
    }

    /** acquire.accept150: one more 50 MP frame (with its result) is ready for GCam */
    static void frame(png p) {
        X96Hold h = cur;
        if (h != null) h.add(p);
    }

    /** HDR+ Enhanced that still needs the old order (first frame alone, burst 150 ms after GCam's stills, no early message)? */
    static boolean slow() {
        X96Hold h = cur;
        return acquire.he() && (h == null || h.mine == null || h.mine != gen());
    }

    /** acquire.fi: GCam's still request comes in on this thread; its plan is complete then, nothing to wait for */
    static void fast(boolean on) { quick = on ? Thread.currentThread() : null; }

    /** acquire.zsl186: how often it may look for a second exposure group (3 ms each) */
    static int polls() { return quick == Thread.currentThread() && !off("fast") ? 0 : 10; }

    /** X96F, X96R: GCam lets a 50 MP frame go. A photo that works holds them all until its merge is done, 3.7 s and more (his logs) */
    static void gone(long ts) {
        if (ts != given) return;
        given = 0;
        if (X96Sharp490.ours() || refused || now() - at > 600) return;
        refused = true;
        acquire.lg("X96_472 GCam gave our frames back at once: from the next photo on it gets its own 12 MP stills again, until the app is closed");
    }

    // ---------------------------------------------------------------- one burst

    private synchronized void begin(int atOnce) {
        try {
            if (hold || closed) return;                                              // (the shutter waits until the camera is back)
            if (shot != null) end("next photo");
            Map p = System.getProperties();
            Object g = p.get("X96GEN150"), m = p.get("X96M358"), n = p.get("X96N"), t = p.get("X96ZET"), h = p.get("X96H");
            if (g == null || !(n instanceof Integer) || !(h instanceof Handler)) return;
            long ms = t instanceof Long ? ((Long) t).longValue() / 1000000 : 0;
            int mode = mod.what_now.GetMode;                                         // 1 photo, 7 opened by another app (0: not known yet)
            need = m instanceof Integer ? ((Integer) m).intValue() : atOnce; clock = (Handler) h;
            nat = p.get("X96UREQ189") == null && !off("native") && !refused && (mode == 0 || mode == 1 || mode == 7); given = 0;
            stopped = last == null; view = null; got = 0; skip = -1; held.clear(); stills.clear(); frames.clear();
            t0 = beat = now(); slow = 3 * ms;
            if (!ticking && !(ticking = clock.postDelayed(this, 100))) return;
            hold = true; shot = mine = g;
            try { s.stopRepeating(); } catch (Throwable e) { acquire.lg("X96_471 viewfinder: " + e); }
            int later = Math.min(((Integer) n).intValue(), Math.max(0, need - atOnce));   // a lost frame is asked for again (179), no spares
            p.put("X96N", Integer.valueOf(later)); come = Math.min(need, atOnce + later);
            acquire.lg("X96_471 50 MP burst alone with the camera: " + need + " frames, " + atOnce + " at once; viewfinder stopped, GCam's requests wait" + (nat ? ", its stills get our frames" : ""));
        } catch (Throwable t) { hold = false; acquire.lg("X96_471 no 50 MP burst: " + t); }
    }

    private synchronized void add(png p) {
        if (!open()) return;
        beat = now(); got++;
        if (nat && (skip < 0 || !stills.isEmpty())) {
            Object c = System.getProperties().get("X96CB148");
            Object r = c instanceof X96C ? ((X96C) c).full153.get(Long.valueOf(p.d())) : null;
            if (r != null) { frames.add(new Object[]{p, r}); pair(); }
        }
        if (hold && got >= come) X96Twin.enough("all " + got + " frames are in after " + (beat - t0) + " ms");
        done(0);
    }

    /** the k-th still of GCam gets the frame that acquire.next150 will hand over for it */
    private void pair() {
        while (skip >= 0 && !stills.isEmpty() && !frames.isEmpty()) {
            Object[] f = (Object[]) frames.remove(0);
            if (skip > 0) { skip--; continue; }
            Still x = (Still) stills.remove(0);
            x.p = (png) f[0]; x.r = (TotalCaptureResult) f[1]; x.v = seen;
            x.h.postDelayed(x, Math.max(0, ready - now()));
        }
    }

    /** GCam's go on: what waited, in its order, then the viewfinder */
    private void free(String why) {
        hold = false;
        Object[] v = view != null ? view : stopped ? null : last; view = null; last = v;
        Object[] a = held.toArray(); held.clear();
        for (int i = 0; i < a.length; i++) send((Object[]) a[i]);
        try {
            if (v != null && v[0] instanceof List) { last = null; s.setRepeatingBurst((List) v[0], (CaptureCallback) v[1], (Handler) v[2]); }
            else if (v != null) s.setRepeatingRequest((CaptureRequest) v[0], (CaptureCallback) v[1], (Handler) v[2]);
        } catch (Throwable t) { acquire.lg("X96_471 viewfinder: " + t); }
        acquire.lg("X96_471 " + why + (v != null ? ": viewfinder back" : ": no viewfinder wanted") + (a.length > 0 ? ", " + a.length + " request(s) of GCam sent" : "") + (stills.isEmpty() ? "" : ", " + stills.size() + " still(s) of GCam open"));
    }

    private void send(Object[] o) {
        if (hold) { held.add(o); return; }
        try {
            if (o[0] instanceof List) s.captureBurst((List) o[0], (CaptureCallback) o[1], (Handler) o[2]);
            else s.capture((CaptureRequest) o[0], (CaptureCallback) o[1], (Handler) o[2]);
        } catch (Throwable t) {
            acquire.lg("X96_471 GCam's request not taken: " + t);
            ArrayList l = new ArrayList();
            if (o[0] instanceof List) l.addAll((List) o[0]); else l.add(o[0]);
            ((Handler) o[2]).post(new Fail(o[1], l));
        }
    }

    /** stills that got no 50 MP frame: the camera takes them, as before */
    private void rest(String why) {
        Object[] a = stills.toArray(); stills.clear();
        ArrayList l = new ArrayList();
        for (int i = 0; i < a.length; i++) l.add(((Still) a[i]).q);
        acquire.lg("X96_471 " + why + ": " + a.length + " still(s) of GCam go to the camera");
        send(new Object[]{l, ((Still) a[0]).c, ((Still) a[0]).h});
    }

    private void end(String why) {
        if (hold) X96Twin.enough(why);
        if (!stills.isEmpty()) rest(why);
        frames.clear(); shot = null;
    }

    /** nothing left to do for this burst? (a photo whose stills never come is closed after a while) */
    private void done(long quiet) {
        if (!hold && stills.isEmpty() && (skip >= 0 || !nat || quiet > 3000 + slow)) { frames.clear(); shot = null; }
    }

    private boolean open() {
        if (shot != null && shot != gen()) end("photo over");
        return shot != null;
    }

    @Override public void run() { synchronized (acquire.class) { tick(); } }

    private synchronized void tick() {
        ticking = false;
        if (!open()) return;
        if (X96Twin.preparing()) beat = now();
        long q = Math.min(now() - beat, hold ? X96Twin.quiet() : Long.MAX_VALUE);
        if (hold && q > (got == 0 ? 3000 : 800) + slow) X96Twin.enough("no 50 MP frame for " + q + " ms, " + got + " of " + need + " in");
        if (!hold && !stills.isEmpty() && q > 1000 + slow) rest("no 50 MP frame for " + q + " ms");
        done(q);
        if (shot != null) ticking = clock.postDelayed(this, 100);
    }

    // ---------------------------------------------------------------- GCam's side of the session

    @Override public synchronized int captureBurst(List l, CaptureCallback c, Handler h) throws CameraAccessException {
        if (open()) {
            if (nat && skip < 0 && split(l, c, h)) { ready = now() + 10; pair(); done(0); return ++seq; }     // GCam books its stills after this call returns
        }
        if (hold) { held.add(new Object[]{l, c, h}); return ++seq; }
        return s.captureBurst(l, c, h);
    }

    @Override public synchronized int capture(CaptureRequest r, CaptureCallback c, Handler h) throws CameraAccessException {
        if (hold) { held.add(new Object[]{r, c, h}); return ++seq; }
        return s.capture(r, c, h);
    }

    @Override public synchronized int setRepeatingRequest(CaptureRequest r, CaptureCallback c, Handler h) throws CameraAccessException {
        if (hold) { view = new Object[]{r, c, h}; stopped = false; return ++seq; }
        last = new Object[]{r, c, h};
        return s.setRepeatingRequest(r, c, h);
    }

    @Override public synchronized int setRepeatingBurst(List l, CaptureCallback c, Handler h) throws CameraAccessException {
        if (shot != null) end("other viewfinder");
        if (hold) { view = new Object[]{l, c, h}; stopped = false; return ++seq; }
        last = null;
        return s.setRepeatingBurst(l, c, h);
    }

    @Override public synchronized void stopRepeating() throws CameraAccessException {
        if (hold) { view = null; stopped = true; return; }
        last = null;
        s.stopRepeating();
    }

    /** GCam itself tells the frames it still waits for that they will not come (plm.a) */
    private void drop() { view = last = null; stopped = true; shot = null; given = 0; held.clear(); stills.clear(); frames.clear(); }
    @Override public synchronized void abortCaptures() throws CameraAccessException { drop(); if (hold) X96Twin.enough("GCam wants no more frames"); else s.abortCaptures(); }
    @Override public synchronized void close() { drop(); closed = true; if (hold) X96Twin.leave(); s.close(); }

    @Override public CameraDevice getDevice() { return s.getDevice(); }
    @Override public void prepare(Surface x) throws CameraAccessException { s.prepare(x); }
    @Override public void finalizeOutputConfigurations(List l) throws CameraAccessException { s.finalizeOutputConfigurations(l); }
    @Override public boolean isReprocessable() { return s.isReprocessable(); }
    @Override public Surface getInputSurface() { return s.getInputSurface(); }

    // ---------------------------------------------------------------- GCam's stills

    /** true: l are GCam's stills of this photo and each of them has an empty frame we can fill */
    private boolean split(List l, CaptureCallback c, Handler h) {
        try {
            if (h == null || l.isEmpty() || l.size() > need || !(c instanceof pmv)) return false;
            pll p = (pll) field(pmv.class, "a").get(c);
            ArrayList a = new ArrayList();
            for (int i = 0; i < l.size(); i++) {
                CaptureRequest q = (CaptureRequest) l.get(i);
                Object k = q.get(CaptureRequest.CONTROL_CAPTURE_INTENT), e = q.get(CaptureRequest.CONTROL_AE_MODE), g = q.get(CaptureRequest.CONTROL_MODE);
                if (!(k instanceof Integer) || (((Integer) k).intValue() | 2) != 2 || on(q.get(CaptureRequest.CONTROL_AF_TRIGGER)) || on(q.get(CaptureRequest.CONTROL_AE_PRECAPTURE_TRIGGER))
                        || on(q.get(CaptureRequest.FLASH_MODE)) || !(e instanceof Integer) || ((Integer) e).intValue() != 0 || !(g instanceof Integer) || ((Integer) g).intValue() != 1) {
                    // purpose: still picture (2) or custom (0); 3A on (1) with the exposure given by GCam (0): the stills of its HDR+
                    acquire.lg("X96_471 GCam's stills also do something else (focus, exposure or flash: purpose " + k + ", 3A " + g + ", exposure " + e + "), they go to the camera after the burst"); return false;
                }
                Still x = new Still(p, q, c, h); String s = x.find();
                if (s != null) { acquire.lg("X96_471 GCam's stills look different (" + s + "), they go to the camera after the burst"); return false; }
                a.add(x);
            }
            stills.addAll(a); skip = need - a.size();
            acquire.lg("X96_471 " + a.size() + " still(s) of GCam wait for 50 MP frames, " + skip + " frame(s) before them");
            return true;
        } catch (Throwable t) { acquire.lg("X96_471 GCam's stills go to the camera after the burst: " + t); return false; }
    }

    private static boolean on(Object x) { return x instanceof Integer && ((Integer) x).intValue() != 0; }

    /**
     * one still of GCam; run() gives it the 50 MP frame, on GCam's camera thread, in the order of a real capture. Its frame distributor (phx) is
     * left out and only told that the still is over: it would also put the frame into GCam's own 12 MP frame buffers and let the 12 MP picture reader look for it.
     */
    private static final class Still implements Runnable {
        final pll a; final CaptureRequest q; final CaptureCallback c; final Handler h;
        puq to; List all; phx dist; Set set; pmo raw; ArrayList view = new ArrayList();
        png p; TotalCaptureResult r; Object v;

        Still(pll a, CaptureRequest q, CaptureCallback c, Handler h) { this.a = a; this.q = q; this.c = c; this.h = h; }

        /** null: this still has one empty frame that wants the RAW picture only; else what is different */
        String find() throws Exception {
            to = (puq) ((Map) (Object) a.a).get(q.getTag());
            puq x = to instanceof phg ? (puq) field(phg.class, "b").get(to) : to;
            if (!(x instanceof pgj)) return "listener " + x;
            all = (List) field(pgj.class, "a").get(x);
            for (int i = 0; i < all.size(); i++) if (all.get(i) instanceof phx) {
                if (dist != null) return "two distributors";
                dist = (phx) all.get(i); set = (Set) field(phx.class, "d").get(dist);
            }
            if (set == null || set.size() != 1) return set == null ? "no frame" : set.size() + " frames";
            Object[] m = ((pir) set.iterator().next()).b.toArray();
            for (int i = 0; i < m.length; i++) if (m[i] instanceof pmh) {          // (a surface that is no picture reader is another class and needs nothing)
                int k = ((pmo) m[i]).d().a();
                if (k == 34) view.add(m[i]);                                       // PRIVATE: the viewfinder's own picture, shown and never read: it can miss
                else if (raw == null && (k == 32 || k == 37 || k == 38)) raw = (pmo) m[i];      // RAW_SENSOR, RAW10, RAW12
                else return "picture format " + k;                                  // only the camera can give it
            }
            return raw != null ? null : "no RAW picture";
        }

        @Override public void run() {
            pir f = (pir) set.iterator().next();
            try {
                at = now(); given = p.d();                                          // before GCam can have it
                long n = r.getFrameNumber();
                prj k = new pnb(q);
                pro o = v instanceof TotalCaptureResult ? new pnq((TotalCaptureResult) v) : new pnq(r);
                pgi g = new pgi(p.d(), n, a.c.g());
                for (int i = 0; i < all.size(); i++) if (all.get(i) != dist) ((puq) all.get(i)).l(g);
                o = new X96Pro471(o, r, q, k, n);
                f.j(g);
                raw.i(new phk(raw.d().d(), new X96Still471(p)));
                for (int i = 0; i < view.size(); i++) ((pmo) view.get(i)).i(null);
                f.k(o);
                dist.close();
                to.a(o);
                synchronized (a.c) { a.c.k(((Long) q.getTag()).longValue()); }
            } catch (Throwable t) {
                acquire.lg("X96_471 still of GCam not filled: " + t);
                try { to.cI(null); } catch (Throwable e) { }
                f.h(); f.g();                                                       // as for a capture that failed: GCam goes on without it
            }
        }
    }

    /** a request that the camera did not take after it had waited here */
    private static final class Fail implements Runnable {
        final Object c; final List l;
        Fail(Object c, List l) { this.c = c; this.l = l; }
        @Override public void run() {
            try {
                if (!(c instanceof pmv)) return;
                pll p = (pll) field(pmv.class, "a").get(c);
                for (int i = 0; i < l.size(); i++) p.b(new pnb((CaptureRequest) l.get(i)), null);
            } catch (Throwable t) { acquire.lg("X96_471 " + t); }
        }
    }

    // ---------------------------------------------------------------- small things

    private static final HashMap FIELDS = new HashMap();
    static Field field(Class c, String n) throws Exception {
        synchronized (FIELDS) {
            String k = c.getName() + "." + n; Field f = (Field) FIELDS.get(k);
            if (f == null) { f = c.getDeclaredField(n); f.setAccessible(true); FIELDS.put(k, f); }
            return f;
        }
    }
    private static Object gen() { return System.getProperties().get("X96GEN150"); }
    static long now() { return SystemClock.elapsedRealtime(); }
    private static boolean off(String what) { return acquire.flag154("x96_" + what + "471_off.txt"); }
}
