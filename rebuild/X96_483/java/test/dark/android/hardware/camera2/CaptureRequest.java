package android.hardware.camera2; public final class CaptureRequest { public static final class Key<T> {} public static final Key<Long> SENSOR_EXPOSURE_TIME = new Key<>(); public static final Key<Integer> SENSOR_SENSITIVITY = new Key<>();
  public long et; public int iso; public String toString() { return et + "/" + iso; }
  public static final class Builder { public long et; public int iso; public <T> void set(Key<T> k, T v) { if ((Object) k == SENSOR_EXPOSURE_TIME) et = (Long) v; else if ((Object) k == SENSOR_SENSITIVITY) iso = (Integer) v; else throw new IllegalArgumentException(); }
    public CaptureRequest build() { CaptureRequest r = new CaptureRequest(); r.et = et; r.iso = iso; return r; } } }
