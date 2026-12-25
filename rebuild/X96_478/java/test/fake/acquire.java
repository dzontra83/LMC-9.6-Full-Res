public class acquire {
    static sun.misc.Unsafe U; static boolean off, off476; static String log;
    public static void lg(String s) { log = s; }
    public static boolean flag154(String s) { return off && s.equals("x96_clean473_off.txt") || off476 && s.equals("x96_fastinput476_off.txt"); }
    /** as acquire.mem469: writes, or RamPatcher.readRegion(a, 8) = the 8 bytes before the address and the 8 from it on, bytes below 16 with swapped digits (checked against his logs) */
    public static String mem469(long a, byte[] b) {
        if (b != null) { for (int i = 0; i < b.length; i++) U.putByte(a + i, b[i]); return "null"; }
        StringBuilder s = new StringBuilder("region:8 addr:" + a + " found:"); for (int i = -8; i < 8; i++) { int x = U.getByte(a + i) & 255; s.append(String.format(x < 16 ? "%X0" : "%02X", x)); }; return s.toString();
    }
}
