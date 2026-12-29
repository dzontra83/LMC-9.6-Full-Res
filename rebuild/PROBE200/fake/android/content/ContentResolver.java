package android.content; 
public abstract class ContentResolver { public static String dir; static final class U extends android.net.Uri { final String p; U(String p) { this.p = p; } public String toString() { return p; } }
    public final android.net.Uri insert(android.net.Uri u, ContentValues v) { return new U(dir + "/" + v.m.get("_display_name")); } public final java.io.OutputStream openOutputStream(android.net.Uri u) throws java.io.FileNotFoundException { return new java.io.FileOutputStream(u.toString()); } }
