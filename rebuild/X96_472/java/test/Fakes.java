import android.hardware.camera2.*;
import android.os.Handler;
import java.util.*;
import java.util.concurrent.*;

/** GCam's frame classes as far as X96Hold touches them: same names, fields, locks and complaints as in the app, nothing else. */
interface pci extends AutoCloseable { void close(); }
interface pre { Object dy(Class c); }
interface prd { pic j(); }
interface prk extends pre { Object a(CaptureResult.Key k); String b(); int d(); long e(); prj f(); List g(); }
interface pro extends prk, prd { Map h(); Map i(); }
interface prj extends prd, pre { Object a(CaptureRequest.Key k); Object b(); }
interface prw extends prd, pci { long d(); }
interface phh { int a(); pnx d(); }
interface pmo { phh d(); void i(phk k); }
final class pic { pic(Object o) { } }
final class pna { }
final class pnx { }
final class rzd extends HashMap { }
class prt implements prw { final prw e; prt(prw p) { e = p; } public long d() { return e.d(); } public void close() { e.close(); } public pic j() { return null; } }
final class png implements prw, prd { final long ts; volatile int closed; png(long t) { ts = t; } public long d() { return ts; } public synchronized void close() { closed++; } public pic j() { return null; } }
final class pgi { final long b, c, d; pgi(long ts, long frame, long seq) { b = ts; c = frame; d = seq; } }
final class phk { final pnx a; final prw b; phk(pnx c, prw p) { a = c; b = p; } }
final class pnb implements prj { final CaptureRequest a; pnb(CaptureRequest r) { a = r; } public Object a(CaptureRequest.Key k) { return a.get(k); } public Object b() { return a.getTag(); } public Object dy(Class c) { return null; } public pic j() { return null; } }
class Meta implements pro { final CaptureResult r; Meta(CaptureResult r) { this.r = r; } public Object a(CaptureResult.Key k) { return r.get(k); } public String b() { return "3"; } public int d() { return 0; } public long e() { return r.getFrameNumber(); } public prj f() { return null; }
  public List g() { return new ArrayList(); } public Map h() { return null; } public Map i() { return null; } public pic j() { return null; } public Object dy(Class c) { return r; } }
final class pnq extends Meta { pnq(TotalCaptureResult r) { super(r); } }
class X96Meta153 extends Meta { final pro o; X96Meta153(pro o, TotalCaptureResult r) { super(r); this.o = o; } }

class Bad { static void on(boolean b, String s) { if (!b) throw new IllegalStateException(s); } }
class puq { public void l(pgi g) { } public void a(pro o) { } public void cI(pna n) { } }
final class pgj extends puq { private final List a; pgj(List l) { a = l; }
  @Override public void l(pgi g) { for (Object o : a) ((puq) o).l(g); } @Override public void a(pro p) { for (Object o : a) ((puq) o).a(p); } @Override public void cI(pna n) { for (Object o : a) ((puq) o).cI(n); } }
final class phg extends puq { private boolean a; private final puq b; phg(puq p) { b = p; }
  @Override public void a(pro o) { synchronized (this) { if (a) return; a = true; b.a(o); } } @Override public void cI(pna n) { synchronized (this) { if (a) return; a = true; b.cI(n); } } @Override public void l(pgi g) { b.l(g); } }
final class piv extends puq { private final Set c = new HashSet();                                                  // metadata by frame number
  @Override public synchronized void a(pro o) { for (Iterator i = c.iterator(); i.hasNext(); ) { pir p = (pir) i.next(); if (p.c != null && p.c.c == o.e()) { p.k(o); i.remove(); } } }
  synchronized void r(Collection s) { c.addAll(s); } synchronized void q() { for (Object p : c) ((pir) p).k(null); c.clear(); } synchronized int left() { return c.size(); } }
final class phx extends puq implements pci { private final piv a; private Set d; private boolean f; phx(piv m, Set s) { a = m; d = s; }
  public void close() { synchronized (this) { if (f) return; f = true; Set s = d; d = null; if (s == null) return; for (Object p : s) ((pir) p).h(); } }
  @Override public synchronized void l(pgi g) { Bad.on(!f, "on started invoked after FrameDistributor was closed!"); Set s = d; d = null; if (s == null || s.isEmpty()) return; for (Object p : s) ((pir) p).j(g); a.r(s); for (Object p : s) ((pir) p).h(); f = true; }
  @Override public synchronized void cI(pna n) { if (d != null) for (Object p : d) { ((pir) p).h(); ((pir) p).g(); } d = null; } }
final class pir { public final Set b; pgi c; private pro e; private int f; private boolean g, h; int fills;
  pir(Set s) { b = s; } synchronized void j(pgi x) { if (!h) { Bad.on(c == null, "FrameId should only be set once"); Bad.on(!g, "metadata before frame id"); } c = x; for (Object o : b) ((pmh) o).j(x); }
  synchronized void k(pro o) { if (h) return; Bad.on(o == null || c != null, "setFrameId must ALWAYS come before setMetadata."); Bad.on(!g, "Metadata was already set for frame"); g = true; e = o; }
  synchronized void i() { f++; Bad.on(f <= b.size(), "too many pictures"); } synchronized boolean l() { return c != null && g && f == b.size() || h; } synchronized boolean dropped() { return h; } synchronized pro d() { return e; }
  public final synchronized void g() { if (!h && !(c != null && g && f == b.size())) h = true; } final void h() { } }
final class pmh implements pmo { private final phh a; private pgi d; private phk e; private boolean f; final pir[] w = new pir[1]; pmh(phh s) { a = s; }
  public phh d() { return a; } synchronized void j(pgi x) { Bad.on(!f, "An image was already set"); d = x; } synchronized prw pic() { return e == null ? null : e.b; } synchronized boolean started() { return d != null; }
  public synchronized void i(phk k) { prw p = k == null ? null : k.b; Bad.on(p == null || d != null, "picture before frame id"); if (f) { Bad.on(p == null || e == null || e.b == null, "Received a valid image but a non-null image was already set"); return; } f = true; e = k; w[0].i(); } }
final class plm { private long j; final Set d = Collections.synchronizedSet(new HashSet()); final Set twice = Collections.synchronizedSet(new HashSet()); public synchronized long g() { return j++; } public void k(long t) { synchronized (this) { if (!d.remove(t)) twice.add(t); } } }
final class pll { public final rzd a = new rzd(); public final plm c; pll(plm p) { c = p; } public void b(prj r, pna n) { puq x = (puq) a.get(r.b()); x.cI(n); synchronized (c) { c.k((Long) r.b()); } } }
final class pmv extends CameraCaptureSession.CaptureCallback { private final pll a; pmv(pll p) { a = p; } puq of(CaptureRequest q) { return (puq) a.a.get(q.getTag()); } plm m() { return a.c; } }
class pmw { public final CameraCaptureSession a; pmw(CameraCaptureSession s) { a = s; } }

/** our classes5 as far as X96Hold touches it */
class X96C extends CameraCaptureSession.CaptureCallback { public ConcurrentHashMap full153 = new ConcurrentHashMap(); }
class acquire { static volatile boolean he, log; static final Set<String> off = ConcurrentHashMap.newKeySet(); static final ConcurrentLinkedQueue<String> L = new ConcurrentLinkedQueue<>();
  static boolean on() { return true; } static boolean he() { return he; } static boolean flag154(String s) { return off.contains(s); } static void lg(String s) { L.add(s); if (L.size() > 400) L.poll(); if (log) System.out.println("    " + s); }
  /** accept150: a 50 MP frame with its result */
  static synchronized void accept(X96C c, TotalCaptureResult r, Queue q) { Map p = System.getProperties(); if (p.get("X96CB148") != c) return; png x = new png(r.ts); c.full153.put(Long.valueOf(r.ts), r); q.add(x);
    int n = (Integer) p.get("X96N"); if (n > 0) { p.put("X96N", n - 1); ((FakeSession) p.get("X96S")).ours(1, c); } X96Hold.frame(x); } }
