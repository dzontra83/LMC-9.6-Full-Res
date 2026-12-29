package android.os; 
public class HandlerThread extends Thread { private final Looper l = new Looper(); public HandlerThread(String n) { super(n); setDaemon(true); } public Looper getLooper() { return l; } public boolean quitSafely() { l.e.shutdown(); return true; } public void run() {} }
