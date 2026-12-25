package android.os;
import java.util.concurrent.*;
/** a real thread; time runs FAST times faster */
public class Handler {
  public static final double FAST = Double.parseDouble(System.getProperty("fast", "25"));
  public static final ConcurrentLinkedQueue<Throwable> ERR = new ConcurrentLinkedQueue<>();
  final ScheduledThreadPoolExecutor x;
  public Handler(String name) { x = new ScheduledThreadPoolExecutor(1, r -> { Thread t = new Thread(r, name); t.setDaemon(true); return t; }); }
  public final boolean post(Runnable r) { return postDelayed(r, 0); }
  public final boolean postDelayed(Runnable r, long ms) {
    try { x.schedule(() -> { try { r.run(); } catch (Throwable t) { ERR.add(t); } }, (long) (ms * 1e6 / FAST), TimeUnit.NANOSECONDS); return true; } catch (RejectedExecutionException e) { return false; } }
  public void quit() { x.shutdownNow(); } }
