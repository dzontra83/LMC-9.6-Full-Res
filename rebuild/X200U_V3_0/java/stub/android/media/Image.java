package android.media; public abstract class Image implements AutoCloseable { protected Image() { }
  public abstract int getFormat(); public abstract int getWidth(); public abstract int getHeight(); public abstract long getTimestamp(); public abstract Plane[] getPlanes(); public abstract void close();
  public void setTimestamp(long t) { } public android.graphics.Rect getCropRect() { return null; } public android.hardware.HardwareBuffer getHardwareBuffer() { return null; }
  public static abstract class Plane { protected Plane() { } public abstract int getRowStride(); public abstract int getPixelStride(); public abstract java.nio.ByteBuffer getBuffer(); } }
