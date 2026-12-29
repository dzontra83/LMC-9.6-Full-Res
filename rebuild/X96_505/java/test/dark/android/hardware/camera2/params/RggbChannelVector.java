package android.hardware.camera2.params;
public class RggbChannelVector { final float r, b; public RggbChannelVector(float r, float g, float h, float b) { this.r = r; this.b = b; } public float getRed() { return r; } public float getBlue() { return b; } public float getGreenEven() { return 1; } public float getGreenOdd() { return 1; } }
