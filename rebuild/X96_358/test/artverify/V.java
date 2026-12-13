/** Loads and initialises classes with the phone's ART, so its verifier rejects bad code here and not in the camera. */
public class V {
    public static void main(String[] a) {
        for (String n : a) {
            try { Class<?> c = Class.forName(n, true, V.class.getClassLoader()); c.getDeclaredMethods(); System.out.println("ok        " + n); }
            catch (Throwable t) {
                Throwable r = t; while (r.getCause() != null) r = r.getCause();
                System.out.println((t instanceof VerifyError || r instanceof VerifyError ? "REJECTED  " : "init only ") + n + "  " + r.toString().split("\n")[0]);
            }
        }
    }
}
