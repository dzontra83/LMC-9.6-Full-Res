package android.hardware.camera2; public final class CaptureRequest {
    public static final class Key<T> { public Key(String n, Class<T> c) {} }
    private static <T> Key<T> k() { return new Key<>("", null); }
    public static final Key<Integer> CONTROL_AE_MODE = k(), SENSOR_SENSITIVITY = k(), CONTROL_AF_MODE = k(), LENS_OPTICAL_STABILIZATION_MODE = k(); public static final Key<Long> SENSOR_EXPOSURE_TIME = k(), SENSOR_FRAME_DURATION = k(); public static final Key<Float> LENS_FOCUS_DISTANCE = k(); public static final Key<android.util.Range<Integer>> CONTROL_AE_TARGET_FPS_RANGE = k();
    public <T> T get(Key<T> k) { return null; }
    public static final class Builder { public void addTarget(android.view.Surface s) {} public void removeTarget(android.view.Surface s) {} public <T> void set(Key<T> k, T v) {} public <T> T get(Key<T> k) { return null; } public CaptureRequest build() { return null; } } }
