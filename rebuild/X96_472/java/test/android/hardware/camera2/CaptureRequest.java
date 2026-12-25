package android.hardware.camera2; public final class CaptureRequest {
  public static final class Key<T> { }
  public static final Key<Integer> CONTROL_CAPTURE_INTENT = new Key<>(), CONTROL_AF_TRIGGER = new Key<>(), CONTROL_AE_PRECAPTURE_TRIGGER = new Key<>(), CONTROL_AE_MODE = new Key<>(), FLASH_MODE = new Key<>(),
      CONTROL_MODE = new Key<>(), CONTROL_AE_EXPOSURE_COMPENSATION = new Key<>(), CONTROL_AWB_MODE = new Key<>(), CONTROL_AF_MODE = new Key<>();
  public static final Key<Boolean> CONTROL_AE_LOCK = new Key<>(), CONTROL_AWB_LOCK = new Key<>();
  public final char kind; final Object tag; final Integer af;
  public CaptureRequest(char kind, Object tag, Integer af) { this.kind = kind; this.tag = tag; this.af = af; }
  @SuppressWarnings("unchecked") public <T> T get(Key<T> k) { return (T) (k == CONTROL_CAPTURE_INTENT ? Integer.valueOf(kind == 'G' ? 2 : 1) : k == CONTROL_AF_TRIGGER ? af
      : k == CONTROL_MODE ? Integer.valueOf(1) : k == CONTROL_AE_MODE ? Integer.valueOf(kind == 'G' ? 0 : 1) : k == CONTROL_AF_MODE ? Integer.valueOf(4) : k == CONTROL_AE_LOCK || k == CONTROL_AWB_LOCK ? Boolean.FALSE : null); }
  public Object getTag() { return tag; } }
