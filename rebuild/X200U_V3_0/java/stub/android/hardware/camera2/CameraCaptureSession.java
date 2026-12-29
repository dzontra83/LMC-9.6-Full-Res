package android.hardware.camera2; import android.os.Handler; import android.view.Surface; import java.util.List;
public abstract class CameraCaptureSession implements AutoCloseable {
  public static abstract class CaptureCallback { }
  public static abstract class StateCallback { public abstract void onConfigured(CameraCaptureSession s); public abstract void onConfigureFailed(CameraCaptureSession s); public void onReady(CameraCaptureSession s) { } public void onActive(CameraCaptureSession s) { }
    public void onCaptureQueueEmpty(CameraCaptureSession s) { } public void onClosed(CameraCaptureSession s) { } public void onSurfacePrepared(CameraCaptureSession s, Surface f) { } }
  public abstract CameraDevice getDevice(); public abstract void prepare(Surface s) throws CameraAccessException;
  public void finalizeOutputConfigurations(List l) throws CameraAccessException { }
  public abstract int capture(CaptureRequest r, CaptureCallback c, Handler h) throws CameraAccessException;
  public abstract int captureBurst(List<CaptureRequest> l, CaptureCallback c, Handler h) throws CameraAccessException;
  public abstract int setRepeatingRequest(CaptureRequest r, CaptureCallback c, Handler h) throws CameraAccessException;
  public abstract int setRepeatingBurst(List<CaptureRequest> l, CaptureCallback c, Handler h) throws CameraAccessException;
  public abstract void stopRepeating() throws CameraAccessException; public abstract void abortCaptures() throws CameraAccessException;
  public abstract boolean isReprocessable(); public abstract Surface getInputSurface(); public abstract void close(); }
