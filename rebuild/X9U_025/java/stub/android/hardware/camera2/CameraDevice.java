package android.hardware.camera2;
public abstract class CameraDevice {
    public static final int TEMPLATE_PREVIEW = 1;
    public abstract String getId();
    public abstract CaptureRequest.Builder createCaptureRequest(int t) throws CameraAccessException;
    public void createCaptureSession(android.hardware.camera2.params.SessionConfiguration c) throws CameraAccessException { }
}
