package android.opengl;
public class GLES30 {
    public static volatile float amount; public static volatile boolean badShader; public static volatile int slow, error, uploads; public static int ids, rboNow, fboNow; public static java.util.List<Integer> fbos = new java.util.concurrent.CopyOnWriteArrayList<>(); public static java.util.Map<Integer, android.hardware.HardwareBuffer> rbos = new java.util.HashMap<>(), of = new java.util.HashMap<>();
    public static void glGenTextures(int n, int[] t, int o) {}
    public static void glBindTexture(int a, int b) {}
    public static void glTexStorage2D(int a, int b, int c, int d, int e) {}
    public static void glPixelStorei(int a, int b) {}
    public static void glTexSubImage2D(int a, int b, int c, int d, int e, int f, int g, int h, java.nio.Buffer p) {}
    public static void glTexParameteri(int a, int b, int c) {}
    public static void glGenFramebuffers(int n, int[] r, int o) { r[o] = ++ids; fbos.add(ids); }
    public static void glBindFramebuffer(int a, int b) { fboNow = b; }
    public static void glFramebufferTexture2D(int a, int b, int c, int d, int e) {}
    public static void glDrawBuffers(int n, int[] t, int o) {}
    public static int glCheckFramebufferStatus(int a) { return 0x8CD5; }
    public static void glUseProgram(int a) {}
    public static void glActiveTexture(int a) {}
    public static void glUniform1i(int a, int b) {}
    public static int glGetUniformLocation(int a, String s) { return 0; }
    public static void glViewport(int a, int b, int c, int d) {}
    public static void glDrawArrays(int a, int b, int c) {}
    public static void glDeleteFramebuffers(int n, int[] r, int o) { if (!fbos.remove((Integer) r[o])) throw new IllegalStateException("no such fbo"); of.remove(r[o]); }
    public static void glDeleteTextures(int n, int[] t, int o) {}
    public static void glDeleteProgram(int a) {}
    public static int glCreateProgram() { return 0; }
    public static int glCreateShader(int a) { return 0; }
    public static void glShaderSource(int a, String s) {}
    public static void glCompileShader(int a) {}
    public static void glGetShaderiv(int a, int b, int[] t, int o) { t[o] = badShader ? 0 : 1; }
    public static String glGetShaderInfoLog(int a) { return null; }
    public static void glDeleteShader(int a) {}
    public static void glAttachShader(int a, int b) {}
    public static void glLinkProgram(int a) {}
    public static void glGetProgramiv(int a, int b, int[] t, int o) { t[o] = 1; }
    public static String glGetProgramInfoLog(int a) { return null; }
    public static void glUniform4f(int l, float a, float b, float c, float d) {}
    public static void glUniform2f(int l, float a, float b) {}
    public static void glDisable(int a) {}
    public static void glEnable(int a) {}
    public static void glGenVertexArrays(int n, int[] t, int o) {}
    public static void glBindVertexArray(int a) {}
    public static int glGetError() { int e = error; error = 0; return e; }
    public static String glGetString(int a) { return null; }
    public static void glClearColor(float a, float b, float c, float d) {}
    public static void glClear(int a) {}
    public static void glBlendEquation(int a) {}
    public static void glBlendFunc(int a, int b) {}
    public static void glScissor(int a, int b, int c, int d) {}
    public static void glFlush() {}
    public static void glFinish() { if (slow > 0) try { Thread.sleep(slow); } catch (InterruptedException e) { } android.hardware.HardwareBuffer q = of.get(fboNow), i = com.google.android.libraries.oliveoil.gl.EGLImage.in; if (q == null || q.closed) throw new IllegalStateException("target gone"); if (i.closed) throw new IllegalStateException("source gone"); if (q.screen) throw new IllegalStateException("drawn into a picture that is on the screen"); q.content = i.content; q.amount = amount; }
    public static void glReadBuffer(int a) {}
    public static void glReadPixels(int a, int b, int c, int d, int e, int f, java.nio.Buffer p) {}
    public static void glTexImage3D(int a, int b, int c, int d, int e, int f, int g, int h, int i, java.nio.Buffer p) { if (p.remaining() != 64 * 64 * 64 * 4) throw new IllegalStateException(); uploads++; }
    public static void glUniform1f(int l, float a) { amount = a; }
    public static void glUniformMatrix4fv(int l, int n, boolean t, float[] m, int o) {}
    public static void glBindRenderbuffer(int a, int b) { rboNow = b; }
    public static void glDeleteRenderbuffers(int n, int[] r, int o) {}
    public static void glFramebufferRenderbuffer(int a, int b, int c, int d) { of.put(fboNow, rbos.get(d)); }
    public static void glGenRenderbuffers(int n, int[] r, int o) { r[o] = ++ids; }
}
