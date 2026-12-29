package android.hardware.camera2; public final class CameraCharacteristics { public static final class Key<T> { } public <T> T get(Key<T> k) { return null; }
    public static final Key<android.util.Range<Integer>> SENSOR_INFO_SENSITIVITY_RANGE = new Key<>(); public static final Key<android.util.Range<Integer>[]> CONTROL_AE_AVAILABLE_TARGET_FPS_RANGES = new Key<>(); }
