package android.hardware.camera2; public class CaptureResult {
  public static final class Key<T> { }
  public static final Key<float[]> SENSOR_DYNAMIC_BLACK_LEVEL = null; public static final Key<Object[]> SENSOR_NOISE_PROFILE = null;
  public static final Key<Integer> CONTROL_MODE = null, CONTROL_AE_MODE = null, CONTROL_AE_EXPOSURE_COMPENSATION = null, CONTROL_AE_PRECAPTURE_TRIGGER = null, CONTROL_AWB_MODE = null,
      CONTROL_AF_MODE = null, CONTROL_AF_TRIGGER = null, LENS_STATE = null, SENSOR_SENSITIVITY = null; public static final Key<Long> SENSOR_EXPOSURE_TIME = null; public static final Key COLOR_CORRECTION_GAINS = null, STATISTICS_LENS_SHADING_CORRECTION_MAP = null;
  public static final Key<Boolean> CONTROL_AE_LOCK = null, CONTROL_AWB_LOCK = null;
  public <T> T get(Key<T> k) { return null; } public long getFrameNumber() { return 0; } public int getSequenceId() { return 0; } }
