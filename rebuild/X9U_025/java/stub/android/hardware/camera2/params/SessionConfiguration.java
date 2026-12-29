package android.hardware.camera2.params;
import android.hardware.camera2.*; import java.util.List; import java.util.concurrent.Executor;
public final class SessionConfiguration {
    public SessionConfiguration(int type, List<OutputConfiguration> outputs, Executor e, CameraCaptureSession.StateCallback cb) { }
    public int getSessionType() { return 0; }
    public List<OutputConfiguration> getOutputConfigurations() { return null; }
    public Executor getExecutor() { return null; }
    public CameraCaptureSession.StateCallback getStateCallback() { return null; }
    public CaptureRequest getSessionParameters() { return null; }
    public void setSessionParameters(CaptureRequest r) { }
    public InputConfiguration getInputConfiguration() { return null; }
    public void setInputConfiguration(InputConfiguration i) { }
}
