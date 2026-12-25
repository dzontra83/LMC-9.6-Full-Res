import android.opengl.*;
import java.io.*;
import java.nio.*;
import java.util.*;

/** X96_478: the fastest way to write our GR1 merge kernel that this phone's graphics driver gets right.
 *
 * The kernel (glsl/merge478.glsl) has eight ways to write the same sums. W0 is the text used up to 476, slow and right on this phone; the texts of 474 and 477 were much faster, but the
 * phone's shader compiler makes something else of them (saw tooth along the sensor's rows), which no other driver at hand does. So nothing is taken on trust: once per phone software the
 * phone draws GCam's own merge program with each of these texts on made-up frames, in a small context of its own with low priority while no photo is in work. Every pixel is compared with
 * the same sums done here in double precision, then the texts are timed. The fastest right one of the eight is used from then on. W0 stays until then, when anything goes wrong, and when
 * neither 474 nor 477 comes out wrong: then this test does not see the fault and proves nothing.
 * 483: two of the made-up frames have another light than the rest (1/8 and 4 times the exposure factor), as in the bursts of X96Dark483: there the kernel counts a frame by its light.
 * mode() is called by sq217 before GCam compiles its shaders and turns the choice into the three switches of libx96cfa187.so (64 A, 128 B, 512 C).
 * x96_fastmerge477_off.txt: always W0. x96_merge478_1.txt to _7.txt: always that one, without a test. x96_mergetest478_on.txt: test again at every start. */
public final class X96Merge478 implements Runnable {
    private X96Merge478() {}

    /** GCam's merge program as the phone uses it (quad, RGGB, square root colours): "#version 310 es" and these pieces of its library, file offset and length; its FNV-1a hash */
    private static final int[] PIECE = {0x63af08, 322, 0x5fb4c0, 59, 0x60b41b, 64, 0x60b45c, 64, 0x525766, 75, 0x5fb4fc, 172, 0x51621d, 118, 0x5066d0, 92, 0x4b4435, 94, 0x5257c7, 99,
        0x66aff3, 1845, 0x4f4768, 73, 0x564f36, 547, 0x5b4f6e, 4393, 0x67c5e9, 5296, 0x5c6a5c, 1898};
    private static final int FNV = 0xd31eec43;
    private static final float[] GAIN = {.001968f, .001043f, .001043f, .001749f}, BLACK = {-.125978f, -.066736f, -.066736f, -.111966f}, RG = {.367188f, 24.4477f, .367188f, 25.6845f}, BZ = {-6.97557f, 14.0021f};
    /** two narrow cuts of the 50 MP picture, one with its full width, one with its full height, so that positions get as large as in a photo: texels, and the part that is compared (pixels) */
    private static final int[][] TEX = {{4080, 32}, {32, 3072}}, PART = {{7600, 8, 256, 48}, {8, 5600, 48, 256}};
    private static final int GRID = 9;               // distance of the single bright photosites: every place within the 4 x 4 pattern gets some

    private static int chosen = -1; private static boolean started;

    /** the switches of sq217 with those for the kernel's text */
    static synchronized int mode(int m) {
        m &= ~(64 | 128 | 512);
        try { int w = way(); return m | (w & 1) << 6 | (w >> 1 & 1) << 7 | (w >> 2 & 1) << 9; } catch (Throwable e) { return m; }
    }

    private static int way() {
        if (acquire.flag154("x96_fastmerge477_off.txt")) return say(0, "x96_fastmerge477_off.txt");
        for (int i = 1; i < 8; i++) if (acquire.flag154("x96_merge478_" + i + ".txt")) return say(i, "x96_merge478_" + i + ".txt");
        int w = stored();
        if (!started && (w < 0 || acquire.flag154("x96_mergetest478_on.txt")) && mod.Fix.Pref.MenuValue("quick_save") == 3) { started = true; Thread t = new Thread(new X96Merge478(), "X96Merge478"); t.setDaemon(true); t.start(); }      // 3: GR1
        return say(Math.max(w, 0), w < 0 ? "not tested with this phone software yet" : w == 0 ? "result of the test" : "found by the test");
    }

    private static int say(int w, String why) { if (w != chosen) { chosen = w; acquire.lg("X96_478 GR1 merge: text W" + w + (w == 0 ? " (as in 476), " : ", ") + why); } return w; }

    // ---------------------------------------------------------------- what the test found, kept in the app's own folder
    private static File file() { return new File(android.app.ActivityThread.currentApplication().getFilesDir(), "x96_merge478.txt"); }

    private static String key() { return "478 " + Integer.toHexString(X96Text478.NEW.hashCode()) + " " + android.os.Build.FINGERPRINT; }

    /** 0 to 7: the result. -1 and less: no result with this phone software and this text; the app ended -1 - n times in the middle of the test. After three times W0 */
    static int stored() {
        try (BufferedReader r = new BufferedReader(new FileReader(file()))) {
            if (!key().equals(r.readLine())) return -1;
            String s = r.readLine(); if (s != null && s.matches("[0-7]")) return s.charAt(0) - '0';
            int n = s != null && s.matches("running [1-9]") ? s.charAt(8) - '0' : 3; return n < 3 ? -1 - n : 0;
        } catch (IOException e) { return -1; }
    }

    private static void store(String s) throws IOException { try (FileWriter w = new FileWriter(file())) { w.write(key() + "\n" + s + "\n"); } }

    // ---------------------------------------------------------------- the test
    @Override public void run() {
        try {
            android.os.Process.setThreadPriority(10); Thread.sleep(2500); pause(); long t = System.nanoTime();
            String src = source(); if (src == null) { acquire.lg("X96_478 merge test: GCam's merge program is another one in this library, W0 stays"); return; }
            int n = Math.max(0, -1 - stored()); if (n > 0) acquire.lg("X96_478 merge test: the app ended in the middle of it " + n + " x, again"); store("running " + (n + 1)); int w = test(src); store("" + w); acquire.sq217();
            acquire.lg("X96_478 merge test: done in " + (System.nanoTime() - t) / 1000000 + " ms, W" + w + (w == 0 ? " stays" : X96Cfa187.u(8) == 0 ? " is used from now on" : " is used from the next app start on (a GR1 photo was already merged)"));
        } catch (Throwable e) { acquire.lg("X96_478 merge test: " + e + ", W0 stays"); }
    }

    /** waits while a photo is in work */
    private static void pause() throws InterruptedException { while (X96Timer475.busy()) Thread.sleep(200); }

    static String source() throws IOException {
        String path; try { path = X96Clean473.library()[1]; } catch (IOException e) { path = new File(android.app.ActivityThread.currentApplication().getFilesDir(), "libgcastartup.so").getPath(); }
        StringBuilder s = new StringBuilder("#version 310 es\n");
        try (RandomAccessFile f = new RandomAccessFile(path, "r")) { for (int i = 0; i < PIECE.length; i += 2) { byte[] b = new byte[PIECE[i + 1]]; f.seek(PIECE[i]); f.readFully(b); s.append(new String(b, "ISO-8859-1")); } }
        int h = 0x811c9dc5; for (int i = 0; i < s.length(); i++) h = (h ^ s.charAt(i)) * 16777619;
        return h == FNV ? s.toString() : null;
    }

    /** what x217_rewrite in libx96cfa187.so makes of it */
    static String program(String s, String pre, String text) {
        s = one(s, "void SampleNeighborhoodRBF(", "void X96NatSampleNeighborhoodRBF("); int i = s.indexOf("void main()"); String m = s.substring(i);
        m = one(m, "texture(rejection_texture, zoomed_tc)", "texture(rejection_texture, zoomed_tc + x96_sh)"); m = one(m, "vec2 flow_tc = zoomed_tc *", "vec2 flow_tc = (zoomed_tc + x96_sh) *");
        m = one(m, "texture(kernel_covariance_texture, sampl_uv)", "texture(kernel_covariance_texture, sampl_uv + x96_sh)"); m = one(m, "SampleNeighborhoodRBF(sampl_uv, covariance,", "x96_fw = frame_weight; SampleNeighborhoodRBF(sampl_uv, covariance,");
        return s.substring(0, i) + "float x96_fw = 1.0;\n#define X96_FWMIN 0.95\n#define x96_sh (vec2(0.5) * tex_size.zw)\n" + pre + text + "\n" + m;
    }

    private static String one(String s, String a, String b) { int i = s.indexOf(a); if (i < 0 || s.indexOf(a, i + 1) >= 0) throw new IllegalStateException("program"); return s.substring(0, i) + b + s.substring(i + a.length()); }

    static String pre(int w) { return ((w & 1) != 0 ? "#define X96A 1//G 1.0\n" : "") + ((w & 2) != 0 ? "#define X96B 1// 0.0\n#define X96_CLIN 0.0\n" : "") + ((w & 4) != 0 ? "#define X96C  1\n" : ""); }

    /** one made-up frame: which cut, shift against the picture in pixels, kernel, trust, and what is on it (grey with noise, or single bright photosites). Trust 0: wild, i.e. another shift
     *  and another trust, sometimes none, for every 2 x 2 pixels, so that neighbours go different ways through the program */
    static final class Frame {
        final int s, W, H; final double fx, fy, cx, cy, cz, trust; final boolean dots; final float light; final double count; final int[] tex = new int[4]; double[] ph, sum; float[] wild;
        Frame(int s, double fx, double fy, double cx, double cy, double cz, double trust, boolean dots) { this(s, fx, fy, cx, cy, cz, trust, dots, 1); }
        Frame(int s, double fx, double fy, double cx, double cy, double cz, double trust, boolean dots, float light) {      // all numbers as the textures' formats hold them
            this.s = s; W = 2 * TEX[s][0]; H = 2 * TEX[s][1]; this.fx = half(fx / W); this.fy = half(fy / H); this.cx = ten((cx - RG[0]) / RG[1]) * RG[1] + RG[0]; this.cy = ten((cy - RG[2]) / RG[3]) * RG[3] + RG[2];
            this.cz = ten((cz - BZ[0]) / BZ[1]) * BZ[1] + BZ[0]; this.trust = half(trust); this.dots = dots; this.light = light;
            double g = GAIN[1] * light; count = g < 7e-4 || g > 2.3e-3 ? 1 / Math.sqrt(g * 959) : 1; if (trust > 0) return;
            Random r = new Random(s); double[] t = {0, .5, .94, .96, 1, 1, 1, 1}; wild = new float[TEX[s][0] * TEX[s][1] * 3];        // never close to a shift where another photosite becomes the middle one
            for (int i = 0; i < wild.length; i += 3) { wild[i] = (float) half((r.nextInt(6) - 2.45 + .9 * r.nextDouble()) / W); wild[i + 1] = (float) half((r.nextInt(6) - 2.45 + .9 * r.nextDouble()) / H); wild[i + 2] = (float) half(t[r.nextInt(8)]); }
        }
        /** shift and trust for pixel x, y: GCam's program reads them half a texel further, the shift two texels before that (flow_scale_offset) */
        double at(int k, int x, int y) { if (wild == null) return k == 0 ? fx : k == 1 ? fy : trust; int o = k < 2 ? 2 : 0; return wild[(((y + 1) / 2 - o) * TEX[s][0] + (x + 1) / 2 - o) * 3 + k]; }
        static double ten(double v) { return Math.max(0, Math.min(1023, Math.rint(v * 1023))) / 1023; }
        static double half(double v) { if (v == 0) return 0; double u = Math.pow(2, Math.max(Math.getExponent(v), -14) - 10); return Math.rint(v / u) * u; }
    }

    static Frame[] frames() {
        return new Frame[] {new Frame(0, 0, 0, .9, .9, 0, 1, false), new Frame(0, 1.6, -2.2, 2.4, .8, .7, 1, false), new Frame(1, 0, 0, .9, .9, 0, 1, false), new Frame(1, .3, .7, .38, .39, .004, 1, false),
            new Frame(1, -1.4, 3.3, .6, 1.4, -.3, 1, false), new Frame(1, 0, 0, .7, .6, .1, 0, false), new Frame(0, 0, 0, .7, .6, .1, 0, false),
            new Frame(1, .3, .7, .45, .5, .02, 1, false, .125f), new Frame(1, 1.2, -.6, .7, .9, .1, .97, false, 4), new Frame(0, .3, .7, .45, .5, 0, .9, true), new Frame(1, 0, 0, .5, .5, 0, .9, true), new Frame(1, .3, .7, .45, .5, 0, .9, true)};
    }

    /** photosites as raw values */
    static double[] photosites(int s, boolean d) {
        int w = 2 * TEX[s][0], h = 2 * TEX[s][1]; double[] p = new double[w * h], g = {.55, 1, 1, .5}; Random r = new Random(478);
        for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) { int c = (y >> 1 & 1) * 2 + (x >> 1 & 1); p[y * w + x] = d ? x % GRID == 5 && y % GRID == 5 ? 1000 : 64 : Math.rint(64 + 260 * g[c] + 18 * r.nextGaussian() + (x / 20 + y / 15) % 2 * 90 * g[c]); }
        return p;
    }

    /** the kernel of 219 / 236 for one picture pixel in double precision: r, g, b times weight, then the three weights */
    static void exact(Frame f, int x, int y, double[] o) {
        double tx = x + .5 + f.at(0, x, y) * f.W - 1, ty = y + .5 + f.at(1, x, y) * f.H - 1, trust = f.at(2, x, y); int cx = (int) Math.floor(tx), cy = (int) Math.floor(ty);
        double h = .5 * (f.cx + f.cy), q = Math.sqrt(.25 * (f.cx - f.cy) * (f.cx - f.cy) + f.cz * f.cz), l1 = h + q, l2 = Math.max(h - q, 0), ux, uy;
        if (Math.abs(f.cz) > 1e-6) { ux = l1 - f.cy; uy = f.cz; double n = Math.hypot(ux, uy); ux /= n; uy /= n; } else { ux = f.cx >= f.cy ? 1 : 0; uy = 1 - ux; }
        double b = l2 * (1 - .5 * (l1 - l2) / Math.max(l1 + l2, 1e-6)), kx = l1 * ux * ux + b * uy * uy, ky = l1 * uy * uy + b * ux * ux, kz = (l1 - b) * ux * uy;
        double[] w = new double[3], s = new double[3], X = new double[3], Y = new double[3], lo = {1e30, 1e30, 1e30}, hi = {-1e30, -1e30, -1e30}; double xx = 0, yy = 0, xy = 0, xv = 0, yv = 0, vv = 0;
        for (int j = -2; j <= 2; j++) for (int i = -2; i <= 2; i++) {
            int px = cx + i, py = cy + j, c = (py >> 1 & 1) * 2 + (px >> 1 & 1), k = (c + 1) / 2; double dx = px + .5 - tx, dy = py + .5 - ty, g = Math.pow(2, -.5 * (dx * dx * kx + dy * dy * ky + 2 * dx * dy * kz)) + .00005, a = (f.ph[py * f.W + px] * GAIN[c] + BLACK[c]) * f.light;
            w[k] += g; s[k] += g * a; X[k] += g * dx; Y[k] += g * dy; lo[k] = Math.min(lo[k], a); hi[k] = Math.max(hi[k], a);
            if (k == 1) { xx += g * dx * dx; yy += g * dy * dy; xy += g * dx * dy; xv += g * dx * a; yv += g * dy * a; vv += g * a * a; }
        }
        double m = s[1] / w[1], mx = X[1] / w[1], my = Y[1] / w[1], A = xx - w[1] * mx * mx, B = yy - w[1] * my * my, C = xy - w[1] * mx * my, D = xv - w[1] * mx * m, E = yv - w[1] * my * m, det = A * B - C * C, gx = 0, gy = 0;
        if (det > 1e-4 * w[1] * w[1] && trust >= .95) { gx = (B * D - C * E) / det; gy = (A * E - C * D) / det; double t = Math.max(0, Math.min(1, (gx * D + gy * E) / Math.max(vv - w[1] * m * m, 1e-12))); gx *= t; gy *= t; }
        for (int k = 0; k < 3; k++) { o[k] = Math.min(hi[k], Math.max(lo[k], (s[k] - gx * X[k] - gy * Y[k]) / w[k])) * w[k] * trust * f.count; o[3 + k] = w[k] * trust * f.count; }
    }

    static double[] picture(Frame f) {
        int[] p = PART[f.s]; double[] r = new double[p[2] * p[3] * 6], o = new double[6];
        for (int y = 0; y < p[3]; y++) for (int x = 0; x < p[2]; x++) { exact(f, p[0] + x, p[1] + y, o); System.arraycopy(o, 0, r, (y * p[2] + x) * 6, 6); }
        return r;
    }

    static int test(String src) throws Exception {
        EGLDisplay d = EGL14.eglGetDisplay(0); int[] v = new int[2]; if (!EGL14.eglInitialize(d, v, 0, v, 1)) throw new IOException("eglInitialize");
        String ext = String.valueOf(EGL14.eglQueryString(d, 0x3055)); EGLConfig[] cf = new EGLConfig[1]; int[] n = new int[1];
        if (!EGL14.eglChooseConfig(d, new int[] {0x3040, 0x40, 0x3033, 1, 0x3038}, 0, cf, 0, 1, n, 0) || n[0] < 1) throw new IOException("eglChooseConfig");
        int[] at = ext.contains("EGL_IMG_context_priority") ? new int[] {0x3098, 3, 0x3100, 0x3103, 0x3038} : new int[] {0x3098, 3, 0x3038};
        EGLContext c = EGL14.eglCreateContext(d, cf[0], EGL14.EGL_NO_CONTEXT, at, 0); if (c == null || c.equals(EGL14.EGL_NO_CONTEXT)) throw new IOException("eglCreateContext");
        EGLSurface s = EGL14.eglCreatePbufferSurface(d, cf[0], new int[] {0x3057, 1, 0x3056, 1, 0x3038}, 0);
        try { if (!EGL14.eglMakeCurrent(d, s, s, c)) throw new IOException("eglMakeCurrent"); return drawn(src); }
        finally { EGL14.eglMakeCurrent(d, EGL14.EGL_NO_SURFACE, EGL14.EGL_NO_SURFACE, EGL14.EGL_NO_CONTEXT); EGL14.eglDestroySurface(d, s); EGL14.eglDestroyContext(d, c); EGL14.eglReleaseThread(); }
    }

    private static int texture(int w, int h, int inner, int fmt, int type, Buffer b, int filter) {
        int[] t = new int[1]; GLES30.glGenTextures(1, t, 0); GLES30.glBindTexture(0xde1, t[0]); GLES30.glTexStorage2D(0xde1, 1, inner, w, h); GLES30.glPixelStorei(0xcf5, 1);
        if (b != null) { b.position(0); GLES30.glTexSubImage2D(0xde1, 0, 0, 0, w, h, fmt, type, b); }
        GLES30.glTexParameteri(0xde1, 0x2801, filter); GLES30.glTexParameteri(0xde1, 0x2800, filter); GLES30.glTexParameteri(0xde1, 0x2802, 0x812f); GLES30.glTexParameteri(0xde1, 0x2803, 0x812f); return t[0];
    }

    private static FloatBuffer floats(int n) { return ByteBuffer.allocateDirect(4 * n).order(ByteOrder.nativeOrder()).asFloatBuffer(); }

    private static int target(int... t) throws IOException {
        int[] f = new int[1], a = new int[t.length]; GLES30.glGenFramebuffers(1, f, 0); GLES30.glBindFramebuffer(0x8d40, f[0]);
        for (int i = 0; i < t.length; i++) { a[i] = 0x8ce0 + i; GLES30.glFramebufferTexture2D(0x8d40, a[i], 0xde1, t[i], 0); }
        GLES30.glDrawBuffers(t.length, a, 0); int s = GLES30.glCheckFramebufferStatus(0x8d40); if (s != 0x8cd5) throw new IOException("framebuffer 0x" + Integer.toHexString(s)); return f[0];
    }

    /** the frame as GCam has it: drawn, not loaded, into RGBA16F, four photosites per texel in the order of its quad extraction */
    private static int bayer(int s, double[] ph) throws IOException {
        int w = TEX[s][0], h = TEX[s][1]; FloatBuffer b = floats(w * h * 4);
        for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) for (int k = 0; k < 4; k++) {
            int px = 2 * x - ((k & 1) == 0 ? x & 1 : 1 - (x & 1)), py = 2 * y - (k >> 1 == 0 ? y & 1 : 1 - (y & 1)); b.put((float) ph[Math.max(py, 0) * 2 * w + Math.max(px, 0)]);
        }
        int raw = texture(w, h, 0x881a, 0x1908, 0x1406, b, 0x2600), t = texture(w, h, 0x881a, 0x1908, 0x1406, null, 0x2600), f = target(t);
        int p = link("#version 310 es\nprecision highp float;\nuniform highp sampler2D s;\nout vec4 o;\nvoid main() { o = texelFetch(s, ivec2(gl_FragCoord.xy), 0); }\n"); if (p == 0) throw new IOException("copy: " + log);
        GLES30.glUseProgram(p); GLES30.glActiveTexture(0x84c0); GLES30.glBindTexture(0xde1, raw); GLES30.glUniform1i(GLES30.glGetUniformLocation(p, "s"), 0); GLES30.glViewport(0, 0, w, h); GLES30.glDrawArrays(4, 0, 3);
        GLES30.glDeleteFramebuffers(1, new int[] {f}, 0); GLES30.glDeleteTextures(1, new int[] {raw}, 0); GLES30.glDeleteProgram(p); return t;
    }

    private static String log = "";

    private static int link(String frag) {
        int p = GLES30.glCreateProgram(); int[] ok = new int[1];
        String[] t = {"#version 310 es\nout highp vec2 tex_coord;\nvoid main() { vec2 p = vec2(float(gl_VertexID & 1), float(gl_VertexID >> 1)) * 2.0; tex_coord = p; gl_Position = vec4(p * 2.0 - 1.0, 0.0, 1.0); }\n", frag};
        for (int i = 0; i < 2; i++) {
            int s = GLES30.glCreateShader(i == 0 ? 0x8b31 : 0x8b30); GLES30.glShaderSource(s, t[i]); GLES30.glCompileShader(s); GLES30.glGetShaderiv(s, 0x8b81, ok, 0);
            if (ok[0] == 0) { log = String.valueOf(GLES30.glGetShaderInfoLog(s)); GLES30.glDeleteShader(s); GLES30.glDeleteProgram(p); return 0; }
            GLES30.glAttachShader(p, s); GLES30.glDeleteShader(s);
        }
        GLES30.glLinkProgram(p); GLES30.glGetProgramiv(p, 0x8b82, ok, 0); if (ok[0] == 0) { log = String.valueOf(GLES30.glGetProgramInfoLog(p)); GLES30.glDeleteProgram(p); return 0; }
        return p;
    }

    /** frame f on its cut: textures, and constants as the phone logged them (X96_240) */
    private static void use(int p, Frame f) {
        int w = TEX[f.s][0], h = TEX[f.s][1]; GLES30.glUseProgram(p); String[] t = {"bayer_texture", "flow_texture", "kernel_covariance_texture", "rejection_texture"};
        for (int i = 0; i < 4; i++) { GLES30.glUniform1i(GLES30.glGetUniformLocation(p, t[i]), i); GLES30.glActiveTexture(0x84c0 + i); GLES30.glBindTexture(0xde1, f.tex[i]); }
        four(p, "tex_size", w, h, 1f / w, 1f / h); four(p, "frame_info", 16, 0, 17, 1); four(p, "flow_scale_offset", 1, 1, -2f / w, -2f / h); four(p, "cov_range_rg", RG); GLES30.glUniform2f(GLES30.glGetUniformLocation(p, "cov_range_b"), BZ[0], BZ[1]);
        four(p, "frame_border_padded", .75f / w, .75f / h, 1 - .75f / w, 1 - .75f / h); four(p, "gains", times(GAIN, f.light)); four(p, "black_levels_times_gains", times(BLACK, f.light)); GLES30.glViewport(0, 0, 2 * w, 2 * h);
    }

    private static float[] times(float[] v, float f) { return new float[] {v[0] * f, v[1] * f, v[2] * f, v[3] * f}; }

    private static void four(int p, String n, float... v) { GLES30.glUniform4f(GLES30.glGetUniformLocation(p, n), v[0], v[1], v[2], v[3]); }

    private static int drawn(String src) throws Exception {
        GLES30.glDisable(0xbd0); int[] va = new int[1], fb = new int[2]; GLES30.glGenVertexArrays(1, va, 0); GLES30.glBindVertexArray(va[0]); Frame[] f = frames(); double[][] ph = new double[4][]; int[] by = new int[4];
        for (int s = 0; s < 2; s++) { int w = 2 * TEX[s][0], h = 2 * TEX[s][1]; fb[s] = target(texture(w, h, 0x881a, 0x1908, 0x1406, null, 0x2600), texture(w, h, 0x822f, 0x8227, 0x1406, null, 0x2600)); }
        for (Frame a : f) {
            int n = a.s * 2 + (a.dots ? 1 : 0), w = TEX[a.s][0], h = TEX[a.s][1]; if (ph[n] == null) { ph[n] = photosites(a.s, a.dots); by[n] = bayer(a.s, ph[n]); }
            int m = a.wild == null ? 1 : w * h; a.ph = ph[n]; a.tex[0] = by[n]; FloatBuffer b = floats(4 * m), c = floats(4 * m);        // shift; trust
            for (int i = 0; i < m; i++) { b.put(m == 1 ? (float) a.fx : a.wild[3 * i]).put(m == 1 ? (float) a.fy : a.wild[3 * i + 1]).put(0).put(0); for (int j = 0; j < 4; j++) c.put(m == 1 ? (float) a.trust : a.wild[3 * i + 2]); }
            a.tex[1] = texture(m == 1 ? 1 : w, m == 1 ? 1 : h, 0x881a, 0x1908, 0x1406, b, 0x2600); a.tex[3] = texture(m == 1 ? 1 : w, m == 1 ? 1 : h, 0x881a, 0x1908, 0x1406, c, 0x2600);
            IntBuffer q = ByteBuffer.allocateDirect(4 * w * h).order(ByteOrder.nativeOrder()).asIntBuffer(); int k = (int) Math.rint((a.cx - RG[0]) / RG[1] * 1023) | (int) Math.rint((a.cy - RG[2]) / RG[3] * 1023) << 10 | (int) Math.rint((a.cz - BZ[0]) / BZ[1] * 1023) << 20;
            for (int i = 0; i < w * h; i++) q.put(k); a.tex[2] = texture(w, h, 0x8059, 0x1908, 0x8368, q, 0x2601); a.sum = picture(a);
        }
        int e = GLES30.glGetError(), last = 8 + X96Text478.OLD.length; if (e != 0) throw new IOException("GL 0x" + Integer.toHexString(e));
        String[] name = new String[last]; int[] p = new int[last]; double[] ms = new double[last]; boolean[] right = new boolean[last]; boolean seen = false;
        acquire.lg("X96_478 merge test: " + GLES30.glGetString(0x1f01) + ", " + GLES30.glGetString(0x1f02) + "; each text against the exact sums: largest error of a frame's weights, error of its colours in 1/1023 (rms, largest)");
        for (int i = 0; i < last; i++) {
            pause(); long t = System.nanoTime(); name[i] = i < 8 ? "W" + i : X96Text478.OLD[i - 8][0]; p[i] = link(program(src, i < 8 ? pre(i) : "", i < 8 ? X96Text478.NEW : X96Text478.OLD[i - 8][1])); t = System.nanoTime() - t;
            if (p[i] == 0) { acquire.lg("X96_478 merge test: " + name[i] + " refused by the driver: " + (log.length() > 300 ? log.substring(0, 300) : log).replace('\n', ' ')); continue; }
            StringBuilder s = new StringBuilder(); right[i] = true; double[][] got = new double[f.length][];
            for (int k = 0; k <= f.length; k++) {
                if (i > 7 && k < f.length && f[k].light != 1) continue;                          // 474 and 477 know nothing of frames of another light: only the driver's fault counts there
                int cut = k < f.length ? f[k].s : 1; double[] want; GLES30.glBindFramebuffer(0x8d40, fb[cut]); GLES30.glDisable(0xc11); GLES30.glClearColor(0, 0, 0, 0); GLES30.glClear(0x4000);
                if (k < f.length) { GLES30.glDisable(0xbe2); use(p[i], f[k]); GLES30.glDrawArrays(4, 0, 3); want = f[k].sum; }
                else {                                    // four frames on top of each other in strips, as in a photo (239)
                    GLES30.glEnable(0xbe2); GLES30.glBlendEquation(0x8006); GLES30.glBlendFunc(1, 1); GLES30.glEnable(0xc11); want = new double[f[2].sum.length];
                    for (int a : i < 8 ? new int[] {2, 7, 8, 5} : new int[] {2, 3, 4, 5}) { use(p[i], f[a]); for (int y = 0; y < f[a].H; y += 256) { GLES30.glScissor(0, y, f[a].W, 256); GLES30.glDrawArrays(4, 0, 3); GLES30.glFlush(); } for (int j = 0; j < want.length; j++) want[j] += f[a].sum[j]; }
                    GLES30.glDisable(0xc11); GLES30.glDisable(0xbe2);
                }
                double[] g = read(PART[cut]), r = compare(want, g, k < f.length ? Math.max(1, f[k].light) : 1); boolean dot = k < f.length && f[k].dots, ok = r[0] < .02 && r[1] < (dot ? 6 : 2) && r[2] < (dot ? 60 : 20); if (k < f.length) got[k] = g;
                right[i] &= ok; s.append(k == 0 ? "" : ", ").append(k == f.length ? "four in strips " : "").append(String.format(Locale.US, "%.1f%% %.2f/%.1f", r[0] * 100, r[1], r[2])).append(ok ? "" : " WRONG");
            }
            e = GLES30.glGetError(); if (e != 0) { right[i] = false; s.append(" GL 0x").append(Integer.toHexString(e)); }
            acquire.lg("X96_478 merge test: " + name[i] + (right[i] ? " right" : " WRONG") + " | " + s + " | compiled in " + t / 1000000 + " ms"); if (i >= 8) seen |= !right[i];
            if (!right[i]) for (int k = 9; k < f.length; k++) acquire.lg("X96_478 merge test: " + name[i] + " share of its weight that a photosite gets, " + (f[k].s == 0 ? "full width" : "full height") + (f[k].fx == 0 ? ", not shifted" : ", shifted") + ": " + shares(f[k], got[k]));
        }
        time(p, ms, f, fb); int best = 0; StringBuilder s = new StringBuilder();
        for (int i = 0; i < last; i++) if (ms[i] > 0) { s.append(s.length() == 0 ? "" : ", ").append(name[i]).append(String.format(Locale.US, " %.0f", ms[i])).append(right[i] ? "" : " (wrong)"); if (i < 8 && right[i] && ms[i] < (best == 0 ? .92 * ms[0] : ms[best])) best = i; }
        acquire.lg("X96_478 merge test: ms for a 50 MP frame: " + s + (right[0] ? "" : "; W0 itself is not right") + (seen ? "" : "; the texts of 474 and 477 look right here, so this test does not see their fault")); return right[0] && seen ? best : 0;
    }

    /** the compared part as r, g, b times weight and the three weights */
    private static double[] read(int[] q) {
        int n = q[2] * q[3]; double[] g = new double[n * 6]; FloatBuffer b = floats(n * 4);
        for (int a = 0; a < 2; a++) { GLES30.glReadBuffer(0x8ce0 + a); b.position(0); GLES30.glReadPixels(q[0], q[1], q[2], q[3], 0x1908, 0x1406, b); for (int i = 0; i < n; i++) for (int k = 0; k < (a == 0 ? 4 : 2); k++) g[i * 6 + a * 4 + k] = b.get(i * 4 + k); }
        return g;
    }

    /** largest relative error of a weight, rms and largest error of a colour (1/1023) */
    static double[] compare(double[] want, double[] got, double light) {
        double w = 0, s = 0, m = 0;
        for (int i = 0; i < want.length; i += 6) for (int k = 0; k < 3; k++) {
            double a = want[i + 3 + k], b = got[i + 3 + k]; if (a == 0 && b == 0) continue; if (!(a > 0 && b > 0)) { w = 9.99; continue; }
            w = Math.max(w, Math.abs(b / a - 1)); double c = Math.abs(got[i + k] / b - want[i + k] / a) * 1023 / light; if (!(c < 1e6)) c = 1e6; s += c * c; m = Math.max(m, c);
        }
        return new double[] {Math.min(w, 9.99), Math.sqrt(s / (want.length / 2)), m};
    }

    /** from a frame with single bright photosites: how much of its weight each one gets, by its distance from the pixel and its place in the 4 x 4 pattern, rows and columns apart */
    static String shares(Frame f, double[] got) {
        double[][][] a = new double[2][4][7], b = new double[2][4][7]; int[] q = PART[f.s];
        for (int Y = 5; Y < f.H; Y += GRID) for (int X = 5; X < f.W; X += GRID) for (int j = -3; j <= 3; j++) for (int i = -3; i <= 3; i++) {
            int x = X - i - (int) Math.floor(f.fx * f.W - .5) - q[0], y = Y - j - (int) Math.floor(f.fy * f.H - .5) - q[1]; if (x < 0 || y < 0 || x >= q[2] || y >= q[3]) continue;        // photosite at c + (i, j) of pixel x, y
            int c = (Y >> 1 & 1) * 2 + (X >> 1 & 1), k = (c + 1) / 2, n = (y * q[2] + x) * 6 + k; double bl = BLACK[c] + 64 * GAIN[c], w = f.sum[n] - bl * f.sum[n + 3], g = got[n] - bl * got[n + 3];
            a[0][Y & 3][j + 3] += w; b[0][Y & 3][j + 3] += g; a[1][X & 3][i + 3] += w; b[1][X & 3][i + 3] += g;
        }
        StringBuilder s = new StringBuilder("(distance -3 to 3)"); double top = 0; for (double[][] m : a) for (double[] r : m) for (double v : r) top = Math.max(top, v);
        for (int k = 0; k < 2; k++) for (int r = 0; r < 4; r++) { s.append(k == 0 ? " row " : " column ").append(r).append(':'); for (int i = 0; i < 7; i++) s.append(' ').append(a[k][r][i] > .002 * top ? Math.round(100 * b[k][r][i] / a[k][r][i]) + "%" : Math.abs(b[k][r][i]) > .01 * top ? "extra" : "-"); s.append(k == 1 && r == 3 ? "" : ","); }
        return s.toString();
    }

    /** milliseconds for 8160 x 6144 pixels: the shortest of four rounds on each cut, all texts in turn so that heat and clocks hit all of them */
    private static void time(int[] p, double[] ms, Frame[] f, int[] fb) throws InterruptedException {
        double[][] t = new double[2][p.length]; GLES30.glDisable(0xc11); GLES30.glEnable(0xbe2); GLES30.glBlendEquation(0x8006); GLES30.glBlendFunc(1, 1);
        for (int r = 0; r < 5; r++) for (int i = 0; i < p.length; i++) for (int s = 0; s < 2 && p[i] != 0; s++) {
            pause(); Frame a = f[s == 0 ? 0 : 3]; GLES30.glBindFramebuffer(0x8d40, fb[s]); use(p[i], a); GLES30.glDrawArrays(4, 0, 3); GLES30.glFinish(); long n = System.nanoTime(); for (int k = 0; k < 4; k++) GLES30.glDrawArrays(4, 0, 3); GLES30.glFinish();
            double m = (System.nanoTime() - n) / 1e6 / 4 * 8160 * 6144 / a.W / a.H; if (r > 0 && (t[s][i] == 0 || m < t[s][i])) t[s][i] = m;
        }
        for (int i = 0; i < p.length; i++) ms[i] = (t[0][i] + t[1][i]) / 2;
    }
}
