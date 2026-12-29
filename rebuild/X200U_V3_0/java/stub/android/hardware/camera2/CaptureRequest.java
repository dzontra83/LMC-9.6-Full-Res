package android.hardware.camera2; public final class CaptureRequest {
  public static final class Key<T> { public Key(String n, Class<T> c) { } }
  public static final class Builder { public <T> void set(Key<T> k, T v) { } public <T> T get(Key<T> k) { return null; } public CaptureRequest build() { return null; } }
  public static final Key<Integer> CONTROL_CAPTURE_INTENT = null, CONTROL_AF_TRIGGER = null, CONTROL_AE_PRECAPTURE_TRIGGER = null, CONTROL_AE_MODE = null, FLASH_MODE = null,
      CONTROL_MODE = null, CONTROL_AE_EXPOSURE_COMPENSATION = null, CONTROL_AWB_MODE = null, CONTROL_AF_MODE = null, LENS_OPTICAL_STABILIZATION_MODE = null, SENSOR_SENSITIVITY = null;
  public static final Key<Boolean> CONTROL_AE_LOCK = null, CONTROL_AWB_LOCK = null; public static final Key<Long> SENSOR_EXPOSURE_TIME = null, SENSOR_FRAME_DURATION = null; public static final Key LENS_FOCUS_DISTANCE = null;
  public <T> T get(Key<T> k) { return null; } public Object getTag() { return null; } }
