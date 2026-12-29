.class LX96Lut492$6;
.super Ljava/lang/Object;
.source "X96Lut492.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = LX96Lut492;->end()V
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x0
    name = null
.end annotation


# instance fields
.field final synthetic this$0:LX96Lut492;


# direct methods
.method constructor <init>(LX96Lut492;)V
    .locals 0
    .annotation system Ldalvik/annotation/MethodParameters;
        accessFlags = {
            0x8010
        }
        names = {
            null
        }
    .end annotation

    iput-object p1, p0, LX96Lut492$6;->this$0:LX96Lut492;

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method


# virtual methods
.method public run()V
    .locals 9

    iget-object v0, p0, LX96Lut492$6;->this$0:LX96Lut492;

    monitor-enter v0

    :try_start_0
    iget-object v1, p0, LX96Lut492$6;->this$0:LX96Lut492;

    invoke-static {v1}, LX96Lut492;->-$$Nest$fgetover(LX96Lut492;)Z

    move-result v1

    if-eqz v1, :cond_0

    monitor-exit v0

    return-void

    :cond_0
    iget-object v1, p0, LX96Lut492$6;->this$0:LX96Lut492;

    const/4 v2, 0x1

    invoke-static {v1, v2}, LX96Lut492;->-$$Nest$fputover(LX96Lut492;Z)V

    iget-object v1, p0, LX96Lut492$6;->this$0:LX96Lut492;

    invoke-static {v1}, LX96Lut492;->-$$Nest$fgetfree(LX96Lut492;)Ljava/util/ArrayDeque;

    move-result-object v1

    invoke-virtual {v1}, Ljava/util/ArrayDeque;->iterator()Ljava/util/Iterator;

    move-result-object v1

    :goto_0
    invoke-interface {v1}, Ljava/util/Iterator;->hasNext()Z

    move-result v2

    if-eqz v2, :cond_1

    invoke-interface {v1}, Ljava/util/Iterator;->next()Ljava/lang/Object;

    move-result-object v2

    check-cast v2, LX96Lut492$Out;

    invoke-virtual {v2}, LX96Lut492$Out;->drop()V

    goto :goto_0

    :cond_1
    iget-object v1, p0, LX96Lut492$6;->this$0:LX96Lut492;

    invoke-static {v1}, LX96Lut492;->-$$Nest$fgetfree(LX96Lut492;)Ljava/util/ArrayDeque;

    move-result-object v1

    invoke-virtual {v1}, Ljava/util/ArrayDeque;->clear()V

    monitor-exit v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_1

    iget-object v0, p0, LX96Lut492$6;->this$0:LX96Lut492;

    invoke-static {v0}, LX96Lut492;->-$$Nest$fgetshown(LX96Lut492;)I

    move-result v0

    if-lez v0, :cond_2

    iget-object v0, p0, LX96Lut492$6;->this$0:LX96Lut492;

    invoke-static {v0}, LX96Lut492;->-$$Nest$fgetshown(LX96Lut492;)I

    move-result v0

    iget-object v1, p0, LX96Lut492$6;->this$0:LX96Lut492;

    invoke-static {v1}, LX96Lut492;->-$$Nest$fgetsum(LX96Lut492;)J

    move-result-wide v1

    iget-object v3, p0, LX96Lut492$6;->this$0:LX96Lut492;

    invoke-static {v3}, LX96Lut492;->-$$Nest$fgetshown(LX96Lut492;)I

    move-result v3

    int-to-long v3, v3

    div-long/2addr v1, v3

    const-wide/16 v3, 0x2710

    div-long/2addr v1, v3

    long-to-float v1, v1

    const/high16 v2, 0x42c80000    # 100.0f

    div-float/2addr v1, v2

    iget-object v2, p0, LX96Lut492$6;->this$0:LX96Lut492;

    invoke-static {v2}, LX96Lut492;->-$$Nest$fgetworst(LX96Lut492;)J

    move-result-wide v2

    const-wide/32 v4, 0xf4240

    div-long/2addr v2, v4

    iget-object v4, p0, LX96Lut492$6;->this$0:LX96Lut492;

    invoke-static {v4}, LX96Lut492;->-$$Nest$fgetslow(LX96Lut492;)I

    move-result v4

    iget-object v5, p0, LX96Lut492$6;->this$0:LX96Lut492;

    invoke-static {v5}, LX96Lut492;->-$$Nest$fgetplain(LX96Lut492;)I

    move-result v5

    iget-object v6, p0, LX96Lut492$6;->this$0:LX96Lut492;

    invoke-static {v6}, LX96Lut492;->-$$Nest$fgetmade(LX96Lut492;)I

    move-result v6

    new-instance v7, Ljava/lang/StringBuilder;

    const-string v8, "viewfinder, own pictures: "

    invoke-direct {v7, v8}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v7, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " pictures, "

    invoke-virtual {v7, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v7, v1}, Ljava/lang/StringBuilder;->append(F)Ljava/lang/StringBuilder;

    const-string v0, " ms each, longest "

    invoke-virtual {v7, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v7, v2, v3}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v0, " ms, "

    invoke-virtual {v7, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v7, v4}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " over 40 ms, "

    invoke-virtual {v7, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v7, v5}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " as they came, "

    invoke-virtual {v7, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v7, v6}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " in turn"

    invoke-virtual {v7, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v7}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Lut492;->say(Ljava/lang/String;)V

    :cond_2
    :try_start_1
    iget-object v0, p0, LX96Lut492$6;->this$0:LX96Lut492;

    invoke-static {v0}, LX96Lut492;->-$$Nest$fgetec(LX96Lut492;)Landroid/opengl/EGLContext;

    move-result-object v0

    if-eqz v0, :cond_4

    iget-object v0, p0, LX96Lut492$6;->this$0:LX96Lut492;

    invoke-static {v0}, LX96Lut492;->-$$Nest$fgetd(LX96Lut492;)Landroid/opengl/EGLDisplay;

    move-result-object v0

    sget-object v1, Landroid/opengl/EGL14;->EGL_NO_SURFACE:Landroid/opengl/EGLSurface;

    sget-object v2, Landroid/opengl/EGL14;->EGL_NO_SURFACE:Landroid/opengl/EGLSurface;

    sget-object v3, Landroid/opengl/EGL14;->EGL_NO_CONTEXT:Landroid/opengl/EGLContext;

    invoke-static {v0, v1, v2, v3}, Landroid/opengl/EGL14;->eglMakeCurrent(Landroid/opengl/EGLDisplay;Landroid/opengl/EGLSurface;Landroid/opengl/EGLSurface;Landroid/opengl/EGLContext;)Z

    iget-object v0, p0, LX96Lut492$6;->this$0:LX96Lut492;

    invoke-static {v0}, LX96Lut492;->-$$Nest$fgetpb(LX96Lut492;)Landroid/opengl/EGLSurface;

    move-result-object v0

    if-eqz v0, :cond_3

    iget-object v0, p0, LX96Lut492$6;->this$0:LX96Lut492;

    invoke-static {v0}, LX96Lut492;->-$$Nest$fgetd(LX96Lut492;)Landroid/opengl/EGLDisplay;

    move-result-object v0

    iget-object v1, p0, LX96Lut492$6;->this$0:LX96Lut492;

    invoke-static {v1}, LX96Lut492;->-$$Nest$fgetpb(LX96Lut492;)Landroid/opengl/EGLSurface;

    move-result-object v1

    invoke-static {v0, v1}, Landroid/opengl/EGL14;->eglDestroySurface(Landroid/opengl/EGLDisplay;Landroid/opengl/EGLSurface;)Z

    :cond_3
    iget-object v0, p0, LX96Lut492$6;->this$0:LX96Lut492;

    invoke-static {v0}, LX96Lut492;->-$$Nest$fgetd(LX96Lut492;)Landroid/opengl/EGLDisplay;

    move-result-object v0

    iget-object v1, p0, LX96Lut492$6;->this$0:LX96Lut492;

    invoke-static {v1}, LX96Lut492;->-$$Nest$fgetec(LX96Lut492;)Landroid/opengl/EGLContext;

    move-result-object v1

    invoke-static {v0, v1}, Landroid/opengl/EGL14;->eglDestroyContext(Landroid/opengl/EGLDisplay;Landroid/opengl/EGLContext;)Z

    :cond_4
    invoke-static {}, Landroid/opengl/EGL14;->eglReleaseThread()Z
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    goto :goto_1

    :catchall_0
    move-exception v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "closing: "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Lut492;->say(Ljava/lang/String;)V

    :goto_1
    iget-object p0, p0, LX96Lut492$6;->this$0:LX96Lut492;

    invoke-static {p0}, LX96Lut492;->-$$Nest$fgetth(LX96Lut492;)Landroid/os/HandlerThread;

    move-result-object p0

    invoke-virtual {p0}, Landroid/os/HandlerThread;->quitSafely()Z

    return-void

    :catchall_1
    move-exception p0

    :try_start_2
    monitor-exit v0
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    throw p0
.end method
