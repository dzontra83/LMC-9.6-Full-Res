package android.hardware.camera2;
public abstract class CameraCaptureSession {
    public abstract int capture(CaptureRequest r, CaptureCallback c, android.os.Handler h) throws CameraAccessException;
    public static abstract class CaptureCallback { }
}
