import android.hardware.camera2.CameraCaptureSession;
import android.os.Handler;
import android.os.SystemClock;
import java.io.*;
import java.util.*;
import mod.add;
import mod.Fix.Pref;
import mod.lens.LensValue;

/** X96_489: a normal (ZSL) 50 MP photo gets as many frames as GCam really wants, on every lens, and never its whole burst twice.
 *
 * LMC writes "ZSL frames" of the selected lens into GCam's settings once, at the start of the app. GCam reads it for each camera it opens, so after a fast lens switch (442) it went on with
 * the number of the first lens while our burst had that of the new one. A burst that is too short makes GCam wait; after 2 s 272 sent all of it again: 27 more frames of 100 MB for 5 missing ones.
 * And a burst that stays short is used as it is (owner, 26 Dec: 27 of 30, 18 of 20): with 9 of 10 frames in, GCam gets them as soon as nothing more comes; with fewer the missing ones are asked for once.
 * A frame that never came is left out, as GCam does it with a missing raw frame, on every lens (388 did so on the 35 mm; the others got GCam's 12 MP frame, enlarged).
 * Off: x96_mem489_off.txt */
public final class X96Mem489 {
    private X96Mem489() {}

    static final int MOST = 26;                 // with GCam's two stills 28 frames, the longest burst we send (358)
    static final int FRAME = 110, KEEP = 700;   // MB of one more frame / that stay free

    private static volatile int gcam;           // the number GCam has now, 0: LMC's setting
    private static Object gen;                  // photo that is counted
    private static int in, gave, before;        // its 50 MP frames: that came / that GCam got; GCam got of the photo before
    private static long last, sent;             // when the newest frame came / when missing ones were asked for, 0: not yet
    private static boolean closed;              // no more waiting for this photo
    private static prw miss;                    // GCam's frame that has no 50 MP frame

    private static boolean off() { return acquire.flag154("x96_mem489_off.txt"); }

    /** hoh (GCam's settings), at the end of its constructor in place of mod.lens.var.SetDefaults: LMC has just written its values */
    public static void start() {
        mod.lens.var.SetDefaults();
        counts("app start");
    }

    /** camera_fast_restart.onRestart, right before the screen is made new for the other lens */
    public static void lens() {
        if (off()) return;
        try { mod.Fix.var.getFrameCount(); } catch (Throwable t) { acquire.lg("X96_489 frame numbers of the new lens failed: " + t); return; }
        counts("lens switch");
    }

    private static void counts(String when) {
        try {
            if (off()) return;
            hoh o = (hoh) mod.Fix.base.object; if (o == null) return;
            int set = add.setZSLFrames(), n = Math.min(set, MOST), ring = Math.max(n, ring());
            o.c(hmu.e, Integer.valueOf(n)); o.c(hmu.q, Integer.valueOf(n)); o.c(hmu.d, Integer.valueOf(ring));
            gcam = n;
            acquire.lg("X96_489 " + when + ", lens '" + LensValue.GetCurrentLens() + "': GCam takes " + n + " ZSL frames (setting " + set + ", at most " + MOST + "), room for " + ring);
        } catch (Throwable t) { gcam = 0; acquire.lg("X96_489 frame numbers failed: " + t); }
    }

    /** GCam makes room for its frames only once, for the first camera: enough for every rear lens of this profile */
    private static int ring() {
        String k = "pref_zsl_frames_key" + LensValue.getCurrentProfileTag(); int most = 7;                       // LMC's number for a lens without a setting
        Map<String, ?> all = Pref.getSafeSharedPreferences().getAll();
        for (int i = 1; i < 7; i++) {
            Object v = all.get(i > 1 ? k + "_" + i : k); if (v == null) continue;
            try { most = Math.max(most, Integer.parseInt(String.valueOf(v).trim())); } catch (NumberFormatException e) { /* not set */ }
        }
        return Math.min(most, MOST);
    }

    /** in place of mod.add.setZSLFrames everywhere in our code */
    public static int frames() { int n = gcam; return n > 0 && !off() ? n : add.setZSLFrames(); }

    /** acquire.accept150, in place of X96Dark483.frame(p): one more 50 MP frame of this photo is in */
    static void frame(png p) {
        try { synchronized (X96Mem489.class) { count(gen()); in++; last = now(); } } catch (Throwable t) { /* only the count */ }
        X96Dark483.frame(p);
    }

    private static Object gen() { return System.getProperties().get("X96GEN150"); }
    private static long now() { return SystemClock.elapsedRealtime(); }
    private static void count(Object g) { if (g != gen) { gen = g; before = gave; in = gave = 0; sent = 0; closed = false; } }
    private static int need(Map p) { Object m = p.get("X96M358"); return m instanceof Integer ? (Integer) m : 0; }
    /** shutter of the 50 MP frames, ms */
    private static long shutter(Map p) { Object t = p.get("X96ZET"); return t instanceof Long ? (Long) t / 1000000 : 0; }

    /** acquire.next150, each time GCam waits and no 50 MP frame is there: go on without? */
    static boolean enough(Object g) {
        if (off()) return false;
        try {
            Map p = System.getProperties();
            synchronized (X96Mem489.class) {
                if (g == null || g != p.get("X96GEN150")) return false;
                count(g); if (closed) return true;
                int need = need(p); if (in == 0 || need < 1) return false;
                boolean asked = sent > 0 || p.get("X96RT272") != null; long quiet = now() - Math.max(last, sent);
                if (!over(in, need, asked, quiet, shutter(p))) return false;
                closed = true; acquire.lg("X96_489 no 50 MP frame for " + quiet + " ms: GCam goes on with " + in + " of " + need);
                return true;
            }
        } catch (Throwable t) { return false; }
    }

    /** had of need frames are in and none came for quiet ms (shutter ms each): is that all? 9 of 10 are enough; with fewer the missing ones are asked for first */
    static boolean over(int had, int need, boolean asked, long quiet, long shutter) {
        if (had >= need) return quiet >= 300;
        if (had >= need - Math.max(1, (need + 5) / 10)) return quiet >= 1200 + 3 * shutter;
        return asked && quiet >= 2000 + 3 * shutter;
    }

    /** acquire.apply, in place of next150: the 50 MP frame for GCam's frame q */
    static png next(prw q) {
        png p = acquire.next150(q);
        try {
            synchronized (X96Mem489.class) {
                count(gen()); boolean old = acquire.cls223(q);
                miss = p == null && (old ? before : gave) > 0 ? q : null;
                if (p != null) if (old) before++; else gave++;
            }
        } catch (Throwable t) { miss = null; }
        return p;
    }

    /** acquire.apply, no 50 MP frame for q. true: closed, GCam gets none; false (not one 50 MP frame in this photo, or off): as before */
    static boolean leave(prw q) {
        if (off() || q == null || q != miss) return false;
        miss = null; q.close(); acquire.lg("X96_489 this frame is left out");
        return true;
    }

    /** acquire.retry272: GCam waits 2 s and more for a frame. true: done here, false: the old way */
    static boolean retry() {
        if (off()) return false;
        try {
            Map p = System.getProperties(); List some = new ArrayList(); CameraCaptureSession s; CameraCaptureSession.CaptureCallback c; Handler h; int need, had, free;
            synchronized (X96Mem489.class) {
                Object g = p.get("X96GEN150"); if (g == null || p.get("X96RT272") != null) return true;
                count(g); if (closed) return true;
                Object b = p.get("X96BL272"); s = (CameraCaptureSession) p.get("X96SES272"); c = (CameraCaptureSession.CaptureCallback) p.get("X96CB148"); h = (Handler) p.get("X96H");
                if (!(b instanceof List) || s == null || c == null || h == null) return true;
                List all = (List) b; need = need(p); if (need < 1) need = all.size(); had = in; if (had >= need) return true;
                free = free(); int k = missing(all.size(), need, had, free); sent = now(); p.put("X96RT272", "X96RT272");
                for (int i = all.size() - k; i < all.size(); i++) some.add(all.get(i));               // the last ones: a dark frame of the plan stands in front
                if (k < 1) closed = had > 0;
            }
            if (some.isEmpty()) { acquire.lg("X96_489 RETRY not sent: " + had + " of " + need + " frames are in, only " + free + " MB free"); return true; }
            s.captureBurst(some, c, h);
            acquire.lg("X96_489 RETRY: GCam waits 2 s for a 50 MP frame, " + had + " of " + need + " are in, " + some.size() + " more sent, " + free + " MB free");
        } catch (Throwable t) { acquire.lg("X96_489 RETRY failed: " + t); }
        return true;
    }

    /** how many frames to send: those that did not come, never more than the memory takes (free < 0: not known) */
    static int missing(int size, int need, int had, int free) {
        int k = Math.min(size, need - had);
        return free < 0 ? k : Math.min(k, Math.max(0, (free - KEEP) / FRAME));
    }

    private static int free() {
        try (BufferedReader r = new BufferedReader(new FileReader("/proc/meminfo"))) {
            for (String l; (l = r.readLine()) != null; ) if (l.startsWith("MemAvailable:")) return (int) (Long.parseLong(l.replaceAll("[^0-9]", "")) / 1024);
        } catch (Throwable t) { /* not known */ }
        return -1;
    }
}
