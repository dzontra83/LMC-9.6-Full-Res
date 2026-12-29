package android.widget; 
public class TextView extends android.view.View { public String text = ""; public TextView(android.content.Context c) { super(c); } public void setTextColor(int c) {} public void setTextSize(float s) {} public final void setText(CharSequence s) { text = s.toString(); } public final void append(CharSequence s) { text += s; } }
