import android.hardware.camera2.*;
import android.os.*;
import android.view.Surface;
import java.lang.management.*;
import java.util.*;
import java.util.concurrent.*;

/** the driver: one request after the other on a thread of its own; a change between 50 MP and the rest costs time */
final class FakeSession extends CameraCaptureSession {
  final Random rnd; final LinkedList<Object[]> q = new LinkedList<>(); Object[] rep; boolean closed; final Handler ours; final Queue pics; static long no = 100; static final Object NO = new Object(); final int lossy; volatile boolean mute; final StringBuilder order = new StringBuilder(); int refuse;
  FakeSession(long seed, Handler h, Queue p, int lossy) { rnd = new Random(seed); ours = h; pics = p; this.lossy = lossy; Thread t = new Thread(this::loop, "camera"); t.setDaemon(true); t.start(); }
  synchronized void ours(int n, X96C c) { if (closed) return; for (int i = 0; i < n; i++) q.add(new Object[]{new CaptureRequest('S', null, null), c, ours}); notifyAll(); }
  void loop() { char mode = 'P'; try { while (true) { Object[] x; synchronized (this) { while (q.isEmpty() && rep == null && !closed) wait(); if (closed) return; x = q.isEmpty() ? rep : q.poll(); }
      CaptureRequest r = (CaptureRequest) x[0]; char k = r.kind; char m = k == 'S' ? 'S' : 'P'; if (m != mode) { nap(20 + rnd.nextInt(200)); mode = m; } nap(k == 'P' ? 33 : 10 + rnd.nextInt(40)); long n; synchronized (NO) { n = no++; } long ts = n * 1000; synchronized (this) { order.append(k); }
      TotalCaptureResult t = new TotalCaptureResult(ts, n); Handler h = (Handler) x[2];
      if (k == 'S') { if (mute) continue; if (lossy > 0 && rnd.nextInt(lossy) == 0) { ours(1, (X96C) x[1]); continue; } h.postDelayed(() -> acquire.accept((X96C) x[1], t, pics), 30 + rnd.nextInt(60)); }
      else { pmv c = (pmv) x[1]; puq to = c.of(r); h.post(() -> { to.l(new pgi(ts, n, c.m().g())); Threads472.fill(r, ts); }); h.postDelayed(() -> { if (k == 'P') X96Hold.vf(t); to.a(new pnq(t)); if (k == 'G') synchronized (c.m()) { c.m().k((Long) r.getTag()); } }, 40); } } } catch (InterruptedException e) { } catch (Throwable e) { Handler.ERR.add(e); } }
  static void nap(int ms) throws InterruptedException { TimeUnit.NANOSECONDS.sleep((long) (ms * 1e6 / Handler.FAST)); }
  void live() { if (closed) throw new IllegalStateException("session closed"); }
  @Override public synchronized int capture(CaptureRequest r, CaptureCallback c, Handler h) throws CameraAccessException { live(); if (refuse > 0) { refuse--; throw new CameraAccessException("no"); } q.add(new Object[]{r, c, h}); notifyAll(); return 1; }
  @Override public synchronized int captureBurst(List<CaptureRequest> l, CaptureCallback c, Handler h) throws CameraAccessException { live(); if (refuse > 0) { refuse--; throw new CameraAccessException("no"); } for (CaptureRequest r : l) q.add(new Object[]{r, c, h}); notifyAll(); return 1; }
  @Override public synchronized int setRepeatingRequest(CaptureRequest r, CaptureCallback c, Handler h) { live(); rep = new Object[]{r, c, h}; notifyAll(); return 1; }
  @Override public int setRepeatingBurst(List<CaptureRequest> l, CaptureCallback c, Handler h) { return 1; }
  @Override public synchronized void stopRepeating() { live(); rep = null; }
  @Override public synchronized void abortCaptures() { live(); q.clear(); rep = null; }
  @Override public synchronized void close() { closed = true; notifyAll(); }
  @Override public CameraDevice getDevice() { return null; } @Override public void prepare(Surface s) { } @Override public void finalizeOutputConfigurations(List l) { } @Override public boolean isReprocessable() { return false; } @Override public Surface getInputSurface() { return null; }
}

/** X96Hold with real threads: many photos with random timing, another thread that disturbs, sessions that go away in the middle */
public class Threads472 {
  static final Map<Object, pmh> SLOT = new ConcurrentHashMap<>();
  static void fill(CaptureRequest r, long ts) { if (r.kind != 'G') return; pmh m = SLOT.get(r.getTag()); if (m == null || !m.started()) return; m.i(new phk(null, new png(ts))); pmh y = TWIN.get(r.getTag()); if (y != null) y.i(null); }
  static void need(boolean b, String s) { if (!b) throw new AssertionError(s); }
  static long now() { return SystemClock.elapsedRealtime(); }
  static int filled, real, given, photos, shots, sessions, cut, refusals;

  public static void main(String[] a) throws Exception {
    int rounds = Integer.parseInt(a[0]); long seed0 = Long.parseLong(a[1]); Map P = System.getProperties(); int bad = 0;
    Thread dog = new Thread(() -> { while (true) { try { Thread.sleep(2000); } catch (InterruptedException e) { return; } long[] d = ManagementFactory.getThreadMXBean().findDeadlockedThreads(); if (d != null) { System.out.println("DEADLOCK " + Arrays.toString(ManagementFactory.getThreadMXBean().getThreadInfo(d, true, true))); System.exit(3); } } }); dog.setDaemon(true); dog.start();
    for (int n = 0; n < rounds; n++) { long seed = seed0 + n; try { session(seed, P); } catch (Throwable t) { bad++; System.out.println("WRONG seed " + seed + ": " + t); for (String s : acquire.L) System.out.println("    " + s); if (bad > 3) break; }
      for (Throwable t; (t = Handler.ERR.poll()) != null; ) { bad++; System.out.println("WRONG seed " + seed + " exception: "); t.printStackTrace(System.out); } acquire.L.clear(); }
    System.out.println((bad == 0 ? "ALL OK" : bad + " WRONG") + ": " + sessions + " sessions (" + cut + " closed in the middle of a photo), " + photos + " photos, " + shots + " stills of GCam: " + filled + " filled with 50 MP frames, " + real + " taken by the camera, " + given + " given up; library refused in " + refusals + " sessions"); System.exit(bad == 0 ? 0 : 1);
  }

  static void session(long seed, Map P) throws Exception {
    Random r = new Random(seed); sessions++; Handler ours = new Handler("X96H"), cam = new Handler("gcam-camera"); Queue pics = new ConcurrentLinkedQueue(); FakeSession s = new FakeSession(seed, ours, pics, r.nextInt(4) == 0 ? 12 : 0); P.put("X96S", s); P.put("X96H", ours);
    pmw w = new pmw(s); plm m = new plm(); piv meta = new piv(); synchronized (acquire.class) { P.remove("X96GEN150"); }
    X96Hold.in(w); need(w.a instanceof X96Hold, "stand-in not in place"); view(w, m, cam); boolean he = r.nextBoolean(); acquire.he = he; boolean[] stop = {false}; boolean odd = r.nextInt(3) == 0; acquire.off.clear(); if (r.nextInt(8) == 0) acquire.off.add("x96_native471_off.txt");
    Thread noise = new Thread(() -> { Random z = new Random(seed * 7); try { while (!stop[0]) { FakeSession.nap(z.nextInt(400)); int k = z.nextInt(10); try { if (k < 6) view(w, m, cam); else if (k < 8 && odd) one(w, m, cam); else if (k == 8 && odd) { w.a.stopRepeating(); FakeSession.nap(z.nextInt(50)); view(w, m, cam); } } catch (IllegalStateException e) { if (!s.closed) throw e; } } } catch (InterruptedException e) { } catch (Throwable e) { Handler.ERR.add(e); } }, "gcam-other"); noise.setDaemon(true); noise.start();
    int end = r.nextInt(4) == 0 ? r.nextInt(5) : 99; List<List<pir>> all = new CopyOnWriteArrayList<>(); FakeSession.nap(200);
    // GCam's HDR+ library: lets our frames go after the merge (3.7 s and more) - or never takes them and gives them back at once
    boolean deaf = r.nextInt(4) == 0; setStatic("refused", false); setStatic("given", 0L); Handler lib = new Handler("library"); Set<Object> had = Collections.newSetFromMap(new IdentityHashMap<>()); Set<List<pir>> after = Collections.newSetFromMap(new IdentityHashMap<>());
    Thread look = new Thread(() -> { while (!stop[0]) { for (List<pir> fr : all) for (pir f : fr) { prw p = f.l() && !f.dropped() ? pic(f) : null; if (p instanceof X96Still471 && had.add(p)) { if (deaf) X96Hold.gone(p.d()); else lib.postDelayed(() -> X96Hold.gone(p.d()), 3700); } }
      try { TimeUnit.MICROSECONDS.sleep(100); } catch (InterruptedException e) { return; } } }, "look"); look.setDaemon(true); look.start();
    for (int k = 0; k < 5; k++) { photos++; boolean mute = r.nextInt(12) == 0; s.mute = mute; int need = he ? 8 + r.nextInt(14) : 17, still = he ? need : 2, once = Math.min(need, 1 + r.nextInt(need)); Object gen = new Object(); X96C cb = new X96C();
      boolean was = (Boolean) getStatic("refused");
      // the shutter: acquire.fi on GCam's thread
      synchronized (acquire.class) { P.put("X96GEN150", gen); P.put("X96CB148", cb); pics.clear(); P.put("X96M358", need); P.put("X96N", need - once + (he ? 3 : 0)); P.put("X96ZET", 20000000L); List b = new ArrayList(Collections.nCopies(once, null)); X96Hold.arm(s, b); s.ours(once, cb); }
      if (r.nextInt(3) == 0) FakeSession.nap(r.nextInt(900));
      List<pir> fr = new ArrayList<>(); List<CaptureRequest> l = new ArrayList<>(); pll c = new pll(m); boolean twin = r.nextInt(5) == 0, af = r.nextInt(8) == 0;
      for (int i = 0; i < still; i++) { shots++; pmh raw = new pmh(new Stream(32)); Set sl = new LinkedHashSet(); sl.add(raw); pmh y = null; if (twin) sl.add(y = new pmh(new Stream(35))); pir f = new pir(sl); raw.w[0] = f; if (y != null) { y.w[0] = f; }
        long tag = TAG.incrementAndGet(); synchronized (m) { m.d.add(tag); } SLOT.put(tag, raw); CaptureRequest q = new CaptureRequest('G', tag, af && i == 0 ? 1 : 0); c.a.put(tag, new phg(new pgj(Arrays.asList(new puq(), new phx(meta, new HashSet(Collections.singleton(f))), meta)))); l.add(q); fr.add(f); if (y != null) TWIN.put(tag, y); }
      if (r.nextInt(15) == 0) synchronized (s) { s.refuse = 1; }
      try { synchronized (m) { w.a.captureBurst(l, new pmv(c), cam); } } catch (CameraAccessException | IllegalStateException e) { cam.post(() -> { for (CaptureRequest q : l) c.b(new pnb(q), null); }); }
      view(w, m, cam); all.add(fr); if (was) after.add(fr);
      if (k == end) { cut++; FakeSession.nap(r.nextInt(1200)); if (r.nextBoolean()) { w.a.abortCaptures(); cam.post(() -> { for (CaptureRequest q : l) if (m.d.contains(q.getTag())) c.b(new pnb(q), null); }); } w.a.close(); cam.postDelayed(meta::q, 5); cam.postDelayed(() -> { for (List<pir> x : all) for (pir f : x) f.g(); }, 10); }
      // GCam's photo thread waits for its frames (or is not patient and takes the next photo)
      long t0 = now(); boolean hurry = r.nextInt(6) == 0; while (now() - t0 < (hurry ? r.nextInt(700) : 15000)) { boolean ok = true; for (pir f : fr) ok &= f.l(); if (ok) break; TimeUnit.MICROSECONDS.sleep(200); }
      if (!hurry) for (int i = 0; i < fr.size(); i++) need(fr.get(i).l(), "photo " + k + ": still " + i + " of " + fr.size() + " never came (need " + need + ", at once " + once + ", mute " + mute + ", " + s.order + ")");
      if (k == end) break; if (r.nextInt(3) == 0) FakeSession.nap(r.nextInt(500)); }
    stop[0] = true; noise.join(); look.join(); boolean closed = s.closed; FakeSession.nap(6000);
    for (long e = System.nanoTime() + 4000000000L; System.nanoTime() < e; Thread.sleep(1)) { boolean ok = closed || m.d.isEmpty() && get(w.a, "shot") == null; for (List<pir> fr : all) for (pir f : fr) ok &= f.l(); if (ok) break; }
    for (List<pir> fr : all) for (pir f : fr) { need(f.l(), "a still was forgotten"); if (f.dropped()) given++; else { prw p = null; for (Object o : f.b) if (((pmh) o).pic() != null) p = ((pmh) o).pic(); need(p != null, "complete without a picture"); if (p instanceof X96Still471) { filled++; need(f.d() instanceof X96Pro471 && p.d() == ((CaptureResult) f.d().dy(null)).ts && f.c.b == p.d() && f.c.c == f.d().e(), "picture and data do not belong together"); need(Integer.valueOf(0).equals(f.d().a(CaptureResult.CONTROL_AE_MODE)) && Integer.valueOf(1).equals(f.d().a(CaptureResult.CONTROL_MODE)), "GCam's library would not know this still"); need(!after.contains(fr), "a 50 MP frame as still after a refusal"); } else real++; } }
    X96Hold h = (X96Hold) w.a; synchronized (h) { need(!(Boolean) get(h, "hold") && ((List) get(h, "held")).isEmpty() && ((List) get(h, "stills")).isEmpty() && (closed || get(h, "shot") == null), "stand-in still busy: hold " + get(h, "hold") + " held " + get(h, "held") + " stills " + get(h, "stills") + " shot " + get(h, "shot")); }
    synchronized (s) { need(closed || s.rep != null, "no viewfinder at the end"); } need(closed || m.twice.isEmpty(), "a request was reported twice"); if (!closed) need(m.d.isEmpty(), "a request was never reported: " + m.d.size());
    if ((Boolean) getStatic("refused")) refusals++; need(deaf || !(Boolean) getStatic("refused"), "false alarm"); s.close(); FakeSession.nap(50); ours.quit(); cam.quit(); lib.quit(); SLOT.clear(); TWIN.clear();
  }
  static final java.util.concurrent.atomic.AtomicLong TAG = new java.util.concurrent.atomic.AtomicLong(1); static final Map<Object, pmh> TWIN = new ConcurrentHashMap<>();
  static prw pic(pir f) { for (Object o : f.b) if (((pmh) o).pic() != null) return ((pmh) o).pic(); return null; }
  static Object getStatic(String f) throws Exception { java.lang.reflect.Field x = X96Hold.class.getDeclaredField(f); x.setAccessible(true); return x.get(null); }
  static void setStatic(String f, Object v) throws Exception { java.lang.reflect.Field x = X96Hold.class.getDeclaredField(f); x.setAccessible(true); x.set(null, v); }
  static Object get(Object o, String f) throws Exception { java.lang.reflect.Field x = X96Hold.class.getDeclaredField(f); x.setAccessible(true); return x.get(o); }
  static void view(pmw w, plm m, Handler cam) { pll c = new pll(m); long t = TAG.incrementAndGet(); c.a.put(t, new pgj(Arrays.asList(new puq()))); try { w.a.setRepeatingRequest(new CaptureRequest('P', t, 0), new pmv(c), cam); } catch (CameraAccessException e) { throw new IllegalStateException(e); } catch (IllegalStateException e) { if (!((FakeSession) System.getProperties().get("X96S")).closed) throw e; } }
  static void one(pmw w, plm m, Handler cam) { pll c = new pll(m); long t = TAG.incrementAndGet(); synchronized (m) { m.d.add(t); } c.a.put(t, new phg(new pgj(Arrays.asList(new puq())))); CaptureRequest q = new CaptureRequest('G', t, 1); try { w.a.capture(q, new pmv(c), cam); } catch (CameraAccessException | IllegalStateException e) { cam.post(() -> c.b(new pnb(q), null)); } }
  static final class Stream implements phh { final int f; Stream(int f) { this.f = f; } public int a() { return f; } public pnx d() { return null; } }
}
