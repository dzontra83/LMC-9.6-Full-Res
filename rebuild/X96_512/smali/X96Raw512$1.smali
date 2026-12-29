.class LX96Raw512$1;
.super Landroid/hardware/camera2/CameraCaptureSession$StateCallback;
.source "X96Raw512.java"


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = LX96Raw512;->open()V
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x0
    name = null
.end annotation


# instance fields
.field final synthetic this$0:LX96Raw512;

.field final synthetic val$way:I


# direct methods
.method constructor <init>(LX96Raw512;I)V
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

    iput-object p1, p0, LX96Raw512$1;->this$0:LX96Raw512;

    iput p2, p0, LX96Raw512$1;->val$way:I

    invoke-direct {p0}, Landroid/hardware/camera2/CameraCaptureSession$StateCallback;-><init>()V

    return-void
.end method


# virtual methods
.method public onConfigureFailed(Landroid/hardware/camera2/CameraCaptureSession;)V
    .locals 2

    iget p1, p0, LX96Raw512$1;->val$way:I

    iget-object v0, p0, LX96Raw512$1;->this$0:LX96Raw512;

    invoke-static {v0}, LX96Raw512;->-$$Nest$fgetn(LX96Raw512;)I

    move-result v0

    if-ne p1, v0, :cond_1

    iget-object p1, p0, LX96Raw512$1;->this$0:LX96Raw512;

    iget-boolean p1, p1, LX96Raw512;->alone:Z

    if-nez p1, :cond_0

    goto :goto_0

    :cond_0
    iget-object p1, p0, LX96Raw512$1;->this$0:LX96Raw512;

    sget-object v0, LX96Raw512;->WAYS:[Ljava/lang/String;

    iget-object v1, p0, LX96Raw512$1;->this$0:LX96Raw512;

    invoke-static {v1}, LX96Raw512;->-$$Nest$fgetn(LX96Raw512;)I

    move-result v1

    aget-object v0, v0, v1

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, ": the camera did not take the session"

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {p1, v0}, LX96Raw512;->-$$Nest$mnote(LX96Raw512;Ljava/lang/String;)V

    iget-object p0, p0, LX96Raw512$1;->this$0:LX96Raw512;

    invoke-static {p0}, LX96Raw512;->-$$Nest$mnext(LX96Raw512;)V

    :cond_1
    :goto_0
    return-void
.end method

.method public onConfigured(Landroid/hardware/camera2/CameraCaptureSession;)V
    .locals 3

    iget v0, p0, LX96Raw512$1;->val$way:I

    iget-object v1, p0, LX96Raw512$1;->this$0:LX96Raw512;

    invoke-static {v1}, LX96Raw512;->-$$Nest$fgetn(LX96Raw512;)I

    move-result v1

    if-ne v0, v1, :cond_1

    iget-object v0, p0, LX96Raw512$1;->this$0:LX96Raw512;

    iget-boolean v0, v0, LX96Raw512;->alone:Z

    if-nez v0, :cond_0

    goto :goto_0

    :cond_0
    iget-object v0, p0, LX96Raw512$1;->this$0:LX96Raw512;

    invoke-static {v0, p1}, LX96Raw512;->-$$Nest$fputmine(LX96Raw512;Landroid/hardware/camera2/CameraCaptureSession;)V

    :try_start_0
    iget-object p1, p0, LX96Raw512$1;->this$0:LX96Raw512;

    invoke-static {p1}, LX96Raw512;->-$$Nest$mstills(LX96Raw512;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p1

    iget-object v0, p0, LX96Raw512$1;->this$0:LX96Raw512;

    sget-object v1, LX96Raw512;->WAYS:[Ljava/lang/String;

    iget-object v2, p0, LX96Raw512$1;->this$0:LX96Raw512;

    invoke-static {v2}, LX96Raw512;->-$$Nest$fgetn(LX96Raw512;)I

    move-result v2

    aget-object v1, v1, v2

    invoke-static {p1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p1

    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v2, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v1, ": "

    invoke-virtual {v2, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-static {v0, p1}, LX96Raw512;->-$$Nest$mnote(LX96Raw512;Ljava/lang/String;)V

    iget-object p0, p0, LX96Raw512$1;->this$0:LX96Raw512;

    invoke-static {p0}, LX96Raw512;->-$$Nest$mnext(LX96Raw512;)V

    :cond_1
    :goto_0
    return-void
.end method
