package android.hardware.camera2; public final class CaptureRequest {
  public static final class Key<T> { }
  public static final Key<Integer> CONTROL_CAPTURE_INTENT = new Key<>(), CONTROL_AF_TRIGGER = new Key<>(), CONTROL_AE_PRECAPTURE_TRIGGER = new Key<>(), CONTROL_AE_MODE = new Key<>(), FLASH_MODE = new Key<>();
  public final char kind; final Object tag; final Integer af;
  public CaptureRequest(char kind, Object tag, Integer af) { this.kind = kind; this.tag = tag; this.af = af; }
  @SuppressWarnings("unchecked") public <T> T get(Key<T> k) { return (T) (k == CONTROL_CAPTURE_INTENT ? Integer.valueOf(kind == 'G' ? 2 : 1) : k == CONTROL_AF_TRIGGER ? af : null); }
  public Object getTag() { return tag; } }
