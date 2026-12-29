package android.view; 
public class TextureView extends View { public TextureView(android.content.Context c) { super(c); } public android.graphics.SurfaceTexture getSurfaceTexture() { return new android.graphics.SurfaceTexture(); } }
