package android.hardware.camera2; public class CaptureResult {
  public static final class Key<T> { }
  public static final Key<float[]> SENSOR_DYNAMIC_BLACK_LEVEL = new Key<>(); public static final Key<Object[]> SENSOR_NOISE_PROFILE = new Key<>();
  public final long ts, n; public CaptureResult(long ts, long n) { this.ts = ts; this.n = n; }
  public <T> T get(Key<T> k) { return null; } public long getFrameNumber() { return n; } public int getSequenceId() { return 0; } }
