package android.content; public class ContextWrapper extends Context { Context b; public ContextWrapper(Context c) { b = c; } public Context getBaseContext() { return b; } }
