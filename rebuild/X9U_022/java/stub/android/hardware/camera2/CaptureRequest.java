package android.hardware.camera2;
public final class CaptureRequest {
    public static final class Key<T> { public Key(String n, Class<T> c) { } }
    public static final class Builder { public <T> void set(Key<T> k, T v) { } public <T> T get(Key<T> k) { return null; } public CaptureRequest build() { return null; } }
    public static final Key LENS_OPTICAL_STABILIZATION_MODE = null, SENSOR_EXPOSURE_TIME = null, SENSOR_SENSITIVITY = null, CONTROL_AF_MODE = null, CONTROL_AF_TRIGGER = null;
    public <T> T get(Key<T> k) { return null; }
    public java.util.List<Key<?>> getKeys() { return null; }
}
