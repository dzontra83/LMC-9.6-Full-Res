package android.content; 
public interface SharedPreferences { boolean contains(String k); int getInt(String k, int d); Editor edit(); interface Editor { Editor putInt(String k, int v); Editor remove(String k); boolean commit(); } }
