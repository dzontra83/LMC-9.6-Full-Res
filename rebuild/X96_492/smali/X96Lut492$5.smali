.class LX96Lut492$5;
.super Ljava/lang/Object;
.source "X96Lut492.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = LX96Lut492;->away(LX96Lut492$Out;)V
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x0
    name = null
.end annotation


# instance fields
.field final synthetic this$0:LX96Lut492;

.field final synthetic val$o:LX96Lut492$Out;


# direct methods
.method constructor <init>(LX96Lut492;LX96Lut492$Out;)V
    .locals 0
    .annotation system Ldalvik/annotation/MethodParameters;
        accessFlags = {
            0x8010,
            0x1010
        }
        names = {
            null,
            null
        }
    .end annotation

    .annotation system Ldalvik/annotation/Signature;
        value = {
            "()V"
        }
    .end annotation

    iput-object p1, p0, LX96Lut492$5;->this$0:LX96Lut492;

    iput-object p2, p0, LX96Lut492$5;->val$o:LX96Lut492$Out;

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method


# virtual methods
.method public run()V
    .locals 3

    iget-object v0, p0, LX96Lut492$5;->this$0:LX96Lut492;

    invoke-static {v0}, LX96Lut492;->-$$Nest$fgetover(LX96Lut492;)Z

    move-result v0

    if-nez v0, :cond_0

    iget-object v0, p0, LX96Lut492$5;->val$o:LX96Lut492$Out;

    iget v0, v0, LX96Lut492$Out;->fbo:I

    if-eqz v0, :cond_0

    iget-object v0, p0, LX96Lut492$5;->val$o:LX96Lut492$Out;

    iget v0, v0, LX96Lut492$Out;->fbo:I

    filled-new-array {v0}, [I

    move-result-object v0

    const/4 v1, 0x1

    const/4 v2, 0x0

    invoke-static {v1, v0, v2}, Landroid/opengl/GLES30;->glDeleteFramebuffers(I[II)V

    iget-object v0, p0, LX96Lut492$5;->val$o:LX96Lut492$Out;

    iget v0, v0, LX96Lut492$Out;->rbo:I

    filled-new-array {v0}, [I

    move-result-object v0

    invoke-static {v1, v0, v2}, Landroid/opengl/GLES30;->glDeleteRenderbuffers(I[II)V

    :cond_0
    iget-object p0, p0, LX96Lut492$5;->val$o:LX96Lut492$Out;

    invoke-virtual {p0}, LX96Lut492$Out;->drop()V

    return-void
.end method
