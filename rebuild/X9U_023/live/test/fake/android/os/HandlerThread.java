package android.os;
public class HandlerThread extends Thread { public static java.util.List<HandlerThread> made = new java.util.concurrent.CopyOnWriteArrayList<>(); final Looper l = new Looper();
    public HandlerThread(String n, int p) { super(n); setDaemon(true); made.add(this); if (p != -8) throw new IllegalStateException(); }
    public Looper getLooper() { return l; } public boolean quitSafely() { synchronized (l) { l.quit = true; l.q.clear(); l.notifyAll(); } return true; }
    @Override public void run() { for (Runnable r; (r = l.next()) != null; ) r.run(); } }
