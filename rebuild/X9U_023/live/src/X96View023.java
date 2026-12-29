import android.os.SystemClock;
import java.nio.ByteBuffer;
import java.util.Arrays;

/**
 * X9U_023: the grey viewfinder of 3x and 10x. In the kind of session that keeps these two steady (32777, OPPO's "Professional") the camera hands out viewfinder pictures with a grey veil over them and flat colours; the photos
 * are made from RAW and have neither. DB's recording of 27 Dec (3x, ISO 12750, brown wardrobe) against his photo: darkest places 0.03 in linear light instead of 0.003, colours at 0.4 of their strength.
 * X96Lut492 swaps every picture for a copy anyway when a LUT is on; here the copy is made without the veil: taken off in linear light, the same for red, green and blue, the middle brightness kept, then the colour matrix of a
 * normal session (X96Phone.normal, as in the photos since 021). How thick the veil is comes from the picture itself, five times a second: the darkest 1 % of 48 x 36 places, weakest colour. Never more than the ISO allows
 * (0.04 at ISO 12750, 0.012 in daylight), so that a grey wall or mist stays what it is. The camera, its session and the steadiness are not touched, nor is the photo. Off: x9u_view023_off.txt
 */
final class X96View023 {
    static final int W = 48, H = 36;
    static final String LIGHT = "vec3 L(vec3 c){return mix(c/12.92,pow((c+.055)/1.055,vec3(2.4)),step(.04045,c));}";
    static final String GRADE = LIGHT + "uniform float haze,gain;uniform mat3 mat;const vec3 Y=vec3(.2126,.7152,.0722);vec3 grade(vec3 c){vec3 l=max(L(c)-haze,0.)/(1.-haze),r=max(mat*l,0.);r*=dot(l,Y)/max(dot(r,Y),1e-5);"
        + "r=min(r*gain/(1.+(gain-1.)*max(r.r,max(r.g,r.b))),1.);return mix(r*12.92,1.055*pow(max(r,1e-5),vec3(1./2.4))-.055,step(.0031308,r));}";
    /** the picture as 48 x 36 places, 16 samples each, square root of linear light */
    static final String FS = "#version 300 es\n#extension GL_OES_EGL_image_external_essl3 : require\nprecision highp float;uniform samplerExternalOES cam;in vec2 p;out vec4 o;" + LIGHT
        + "void main(){vec3 s=vec3(0.);for(int i=0;i<16;i++)s+=L(clamp(texture(cam,p+(vec2(float(i&3),float(i>>2))-1.5)/vec2(192.,144.)).rgb,0.,1.));o=vec4(sqrt(s/16.),1.);}";

    /** what a picture is to get: its lens, how thick the veil can be, the matrix */
    static final class Ask { String lens; int iso; float most; float[] mat; }

    private static String lens = ""; private static float haze, gain = 1; private static float[] mat; private static long at, drawn, said; private static int lines;

    /** null: this lens keeps its picture */
    static Ask ask() {
        String c = X96Phone.tele(); if (c == null) return null;
        Ask q = new Ask(); q.lens = c; q.iso = X96Phone.iso(); q.most = .04f * Math.max(.3f, Math.min(1.3f, q.iso / 12750f)); q.mat = X96Phone.normal(c); return q;
    }

    static synchronized boolean due(Ask q, long now) { return !q.lens.equals(lens) || now - at >= 180 || now - drawn > 1500; }

    /** px: r, g, b, 255 of the W x H places */
    static synchronized void learn(ByteBuffer px, Ask q, long now) {
        int n = W * H; float[] l = new float[n * 3], y = new float[n]; double sum = 0;
        for (int i = 0; i < n; i++) { for (int k = 0; k < 3; k++) { float v = (px.get(i * 4 + k) & 255) / 255f; l[i * 3 + k] = v * v; } sum += y[i] = .2126f * l[i * 3] + .7152f * l[i * 3 + 1] + .0722f * l[i * 3 + 2]; }
        float[] s = y.clone(); Arrays.sort(s); float edge = s[n / 100], mean = (float) (sum / n); double r = 0, g = 0, b = 0; int m = 0;
        for (int i = 0; i < n; i++) if (y[i] <= edge) { r += l[i * 3]; g += l[i * 3 + 1]; b += l[i * 3 + 2]; m++; }
        float h = Math.min(q.most, .92f * (float) (Math.min(r, Math.min(g, b)) / m)), a = Math.min(3, mean * (1 - h) / Math.max(mean - h, 1e-6f)); if (!(a >= 1)) a = 1;
        boolean fresh = !q.lens.equals(lens) || now - drawn > 1500; float f = fresh ? 1 : 1 - (float) Math.exp(-(now - at) / 350.);           // a new lens starts right, later changes come slowly
        haze += (h - haze) * f; gain += (a - gain) * f; lens = q.lens; at = now;
        if ((fresh || now - said > 10000) && lines++ < 40) { said = now; acquire.lg("X9U_023 viewfinder of camera " + q.lens + ", ISO " + q.iso + ": darkest places " + d(r / m) + " " + d(g / m) + " " + d(b / m) + ", middle " + d(mean) + "; veil of " + d(haze) + " taken off, x " + d(gain) + " (off: x9u_view023_off.txt)"); }
    }
    private static double d(double x) { return Math.round(x * 10000) / 10000.; }

    /** haze, gain and matrix for the picture that is drawn now */
    static synchronized float[] now(Ask q, long now) { float[] o = new float[11]; o[0] = haze; o[1] = gain; System.arraycopy(q.mat, 0, o, 2, 9); mat = q.mat; drawn = now; return o; }

    static synchronized boolean soon() { return mat != null && SystemClock.elapsedRealtime() - drawn <= 1500; }

    /** the small still while the lens changes is made from the camera's picture of a moment ago */
    static void still(int[] px) {
        float h, g; float[] m; synchronized (X96View023.class) { if (mat == null || SystemClock.elapsedRealtime() - drawn > 1500) return; h = haze; g = gain; m = mat; }
        float[] li = new float[256]; int[] co = new int[4097]; for (int i = 0; i < 256; i++) { double c = i / 255.; li[i] = Math.max(0, (float) (c <= .04045 ? c / 12.92 : Math.pow((c + .055) / 1.055, 2.4)) - h) / (1 - h); }
        for (int i = 0; i <= 4096; i++) { double v = (double) i / 4096 * i / 4096; co[i] = (int) Math.round(255 * (v <= .0031308 ? v * 12.92 : 1.055 * Math.pow(v, 1 / 2.4) - .055)); }
        for (int i = 0; i < px.length; i++) {
            int c = px[i]; float r = li[c >> 16 & 255], a = li[c >> 8 & 255], b = li[c & 255], x = Math.max(0, m[0] * r + m[1] * a + m[2] * b), y = Math.max(0, m[3] * r + m[4] * a + m[5] * b), z = Math.max(0, m[6] * r + m[7] * a + m[8] * b);
            float k = (.2126f * r + .7152f * a + .0722f * b) / Math.max(.2126f * x + .7152f * y + .0722f * z, 1e-5f); k = k * g / (1 + (g - 1) * k * Math.max(x, Math.max(y, z)));
            px[i] = c & 0xff000000 | co[(int) (Math.sqrt(Math.min(1, x * k)) * 4096 + .5)] << 16 | co[(int) (Math.sqrt(Math.min(1, y * k)) * 4096 + .5)] << 8 | co[(int) (Math.sqrt(Math.min(1, z * k)) * 4096 + .5)];
        }
    }
}
