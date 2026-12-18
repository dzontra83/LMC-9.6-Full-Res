package android.app; import android.content.*; public class Activity extends ContextWrapper { public int recreated; public boolean focus = true, gone; public Activity() { super(null); }
  public boolean isFinishing() { return gone; } public boolean isDestroyed() { return false; } public boolean hasWindowFocus() { return focus; } public void recreate() { recreated++; }
  @Override public Object getSystemService(String s) { return new android.hardware.camera2.CameraManager(); } }
