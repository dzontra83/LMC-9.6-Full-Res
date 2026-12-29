package android.hardware.camera2.params;
public final class ColorSpaceTransform { final int[] m; public ColorSpaceTransform(int[] m) { if (m.length != 18) throw new IllegalArgumentException(); this.m = m.clone(); } public void copyElements(int[] d, int o) { System.arraycopy(m, 0, d, o, 18); } @Override public String toString() { return java.util.Arrays.toString(m); } }
