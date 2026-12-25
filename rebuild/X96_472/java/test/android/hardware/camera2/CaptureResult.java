package android.hardware.camera2; public class CaptureResult {
  public static final class Key<T> { }
  public static final Key<float[]> SENSOR_DYNAMIC_BLACK_LEVEL = new Key<>(); public static final Key<Object[]> SENSOR_NOISE_PROFILE = new Key<>();
  public static final Key<Integer> CONTROL_MODE = new Key<>(), CONTROL_AE_MODE = new Key<>(), CONTROL_AE_EXPOSURE_COMPENSATION = new Key<>(), CONTROL_AE_PRECAPTURE_TRIGGER = new Key<>(), CONTROL_AWB_MODE = new Key<>(),
      CONTROL_AF_MODE = new Key<>(), CONTROL_AF_TRIGGER = new Key<>();
  public static final Key<Boolean> CONTROL_AE_LOCK = new Key<>(), CONTROL_AWB_LOCK = new Key<>();
  public final long ts, n; public CaptureResult(long ts, long n) { this.ts = ts; this.n = n; }
  /** the viewfinder's result: exposure mode on */
  @SuppressWarnings("unchecked") public <T> T get(Key<T> k) { return (T) (k == CONTROL_MODE || k == CONTROL_AE_MODE ? Integer.valueOf(1) : null); } public long getFrameNumber() { return n; } public int getSequenceId() { return 0; } }
