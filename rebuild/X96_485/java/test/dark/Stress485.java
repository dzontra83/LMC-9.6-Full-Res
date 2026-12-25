import android.hardware.camera2.CaptureRequest;
import android.media.Image;
import android.os.*;
import android.util.Pair;
import com.google.googlex.gcam.*;
import java.nio.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;

/** X96Dark483 (as of 485) with real threads: camera (frames, some lost), clock, GCam taking frames, the user pressing again or leaving at any moment. Every frame ends in one place, once; nothing hangs. */
public class Stress485 {
    static final int W = 512, H = 96, ST = 1056; static final Map P = System.getProperties();
    static class Frame extends Image {
        final ByteBuffer b = ByteBuffer.allocateDirect(ST * H).order(ByteOrder.nativeOrder());
        Frame(int v) { for (int i = 0; i + 1 < ST * H; i += 2) b.putShort(i, (short) v); }
        @Override public int getWidth() { return W; } @Override public int getHeight() { return H; }
        @Override public Plane[] getPlanes() { return new Plane[] {new Plane() { @Override public ByteBuffer getBuffer() { return b; } @Override public int getRowStride() { return ST; } }}; }
    }
    static int run(int photos, long seed) throws Exception {
        Random r = new Random(seed); ScheduledExecutorService clock = Executors.newScheduledThreadPool(1); ExecutorService cam = Executors.newSingleThreadExecutor(); Frame im = new Frame(300);
        ConcurrentHashMap<png, AtomicInteger> seen = new ConcurrentHashMap<>(); List<png> all = Collections.synchronizedList(new ArrayList<>()); AtomicReference<Throwable> err = new AtomicReference<>(); AtomicLong ts = new AtomicLong(seed * 1000000);
        AtomicReference<ConcurrentLinkedQueue<png>> q = new AtomicReference<>(new ConcurrentLinkedQueue<>()); AtomicBoolean end = new AtomicBoolean();
        Thread gcam = new Thread(() -> { try { while (!end.get()) { png p = q.get().poll(); if (p == null) Thread.sleep(0, 200000); else seen.computeIfAbsent(p, k -> new AtomicInteger()).incrementAndGet(); } } catch (Throwable t) { err.set(t); } }); gcam.start();
        List<ConcurrentLinkedQueue<png>> old = new ArrayList<>(); List<Future<?>> jobs = new ArrayList<>();
        for (int n = 0; n < photos; n++) {
            boolean he = r.nextInt(4) == 0, own = r.nextInt(3) == 0; acquire.he = he; acquire.vt = r.nextInt(4) == 0 ? 3000000000L : 270000000000L; ConcurrentHashMap uset = new ConcurrentHashMap(); int len = he ? 20 : 17, lost = r.nextInt(5) == 0 ? r.nextInt(len) : -1, stop = r.nextInt(6) == 0 ? r.nextInt(len) : 99; Object gen = new Object(); X96C cb = new X96C();
            Handler h = new Handler() { }; ShotParams sp = new ShotParams(); X96Dark483.shot(sp); GcamModuleJNI.kept = X96Cfa187.there; GcamModuleJNI.ShotParams_base_frame_override_index_set(sp.a, sp, -1); X96Cfa187.plan(1500, 1206, 3000, 2400); X96Dark483.base(); ConcurrentLinkedQueue<png> mine = new ConcurrentLinkedQueue<>();
            synchronized (acquire.class) { X96Dark483.clear(); old.add(q.getAndSet(mine)); P.put("X96GEN150", gen); P.put("X96CB148", cb); P.put("X96H", h); P.put("X96PSZ", 20L); if (own) P.put("X96P2", 1); else P.remove("X96P2"); if (own && !he) P.put("X96USET189", uset); else P.remove("X96USET189"); }
            CaptureRequest.Builder b = new CaptureRequest.Builder(); b.et = 66666667L; b.iso = 905; X96Dark483.ours(b.et, b.iso); X96Dark483.plan(b, b.et, b.iso); List<CaptureRequest> l = new ArrayList<>(Collections.nCopies(len, b.build())); if (own) { CaptureRequest g = new CaptureRequest(); g.et = 20000000L; g.iso = 900; l.set(0, g); } X96Dark483.mix(l); long s = r.nextLong();
            clock.schedule(() -> { Runnable x = h.r; if (x != null) x.run(); }, r.nextInt(12), TimeUnit.MILLISECONDS);                       // at any moment, also far too early or for a photo that is over
            jobs.add(cam.submit(() -> { try {
                Random z = new Random(s); long g0 = 0; int late = z.nextInt(9);
                for (int i = 0; i < l.size() && i < stop; i++) {
                    if (z.nextInt(3) == 0) Thread.sleep(0, z.nextInt(900000)); if (i == lost) continue;
                    synchronized (acquire.class) { if (P.get("X96GEN150") != gen) return; png p = new png(ts.incrementAndGet()); all.add(p); if (i == 0) g0 = p.t; if (own && i == late && g0 != 0) uset.put(g0, g0); if (z.nextInt(9) > 0) cb.meta.put(p.t, new Pair<>(l.get(i).et, l.get(i).iso)); X96Dark483.offer(mine, p, im); X96Dark483.frame(p); }
                }
            } catch (Throwable t) { err.set(t); } }));
            if (r.nextInt(3) > 0) Thread.sleep(r.nextInt(14)); if (r.nextInt(8) == 0) synchronized (acquire.class) { X96Dark483.clear(); }          // the lens is closed
        }
        for (Future<?> f : jobs) f.get(20, TimeUnit.SECONDS); Thread.sleep(30); X96Dark483.shot(new ShotParams()); Thread.sleep(20); end.set(true); gcam.join(5000); clock.shutdown(); cam.shutdown(); int bad = 0;
        old.add(q.get()); for (ConcurrentLinkedQueue<png> x : old) for (png p : x) seen.computeIfAbsent(p, k -> new AtomicInteger()).incrementAndGet();
        for (png p : all) { int k = (seen.containsKey(p) ? seen.get(p).get() : 0) + (p.closed ? 1 : 0); if (k != 1) { bad++; if (bad < 4) System.out.println("   frame " + p + " in " + k + " places"); } }
        if (err.get() != null) { bad++; System.out.println("   " + err.get()); } for (String x : acquire.log) if (x.contains("Exception")) { bad++; System.out.println("   " + x); }
        System.out.println((bad == 0 ? "ok    " : "WRONG ") + "threads, seed " + seed + ": " + photos + " photos, " + all.size() + " frames, " + all.stream().filter(p -> p.closed).count() + " given back unused"); return bad;
    }
    public static void main(String[] a) throws Exception {
        acquire.log.clear(); SystemClock.now = 200000; Dark485.view(.004, 1023); int bad = 0; Thread w = new Thread(() -> { try { Thread.sleep(90000); System.out.println("HANGS"); Runtime.getRuntime().halt(2); } catch (InterruptedException e) { } }); w.setDaemon(true); w.start();
        for (long s = 1; s <= 6; s++) bad += run(250, s); System.out.println(bad == 0 ? "ALL OK" : bad + " WRONG"); System.exit(bad == 0 ? 0 : 1);
    }
}
