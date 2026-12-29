package android.hardware.camera2;
public class CaptureResult {
    public static class Key<T> { final String n; public Key(String n) { this.n = n; } @Override public boolean equals(Object o) { return o instanceof Key && ((Key) o).n.equals(n); } @Override public int hashCode() { return n.hashCode(); } }
    public static final Key<Integer> CONTROL_AWB_MODE = new Key<>("m"), SENSOR_SENSITIVITY = new Key<>("i"), CONTROL_AF_STATE = new Key<>("a"); public static final Key<Boolean> CONTROL_AWB_LOCK = new Key<>("l"); public static final Key<Long> SENSOR_EXPOSURE_TIME = new Key<>("t"); public static final Key<Float> LENS_FOCUS_DISTANCE = new Key<>("d");
    public static final Key<android.hardware.camera2.params.RggbChannelVector> COLOR_CORRECTION_GAINS = new Key<>("g"); public static final Key<android.hardware.camera2.params.ColorSpaceTransform> COLOR_CORRECTION_TRANSFORM = new Key<>("c");
    public static final Key<android.hardware.camera2.params.MeteringRectangle[]> CONTROL_AE_REGIONS = new Key<>("r"); public static final Key<android.hardware.camera2.params.Face[]> STATISTICS_FACES = new Key<>("f");
}
