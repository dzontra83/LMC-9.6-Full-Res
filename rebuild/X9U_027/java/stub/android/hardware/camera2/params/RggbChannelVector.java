package android.hardware.camera2.params;
public final class RggbChannelVector { final float r, e, o, b; public RggbChannelVector(float r, float e, float o, float b) { this.r = r; this.e = e; this.o = o; this.b = b; } public float getRed() { return r; } public float getGreenEven() { return e; } public float getGreenOdd() { return o; } public float getBlue() { return b; }
    @Override public String toString() { return r + " " + e + " " + o + " " + b; } }
