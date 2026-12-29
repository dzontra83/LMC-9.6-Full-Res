.class LX96Kind025$Way$1;
.super Ljava/lang/Object;
.source "X96Kind025.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = LX96Kind025$Way;->onConfigureFailed(Landroid/hardware/camera2/CameraCaptureSession;)V
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x0
    name = null
.end annotation


# instance fields
.field final synthetic this$0:LX96Kind025$Way;

.field final synthetic val$s:Landroid/hardware/camera2/CameraCaptureSession;


# direct methods
.method constructor <init>(LX96Kind025$Way;Landroid/hardware/camera2/CameraCaptureSession;)V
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

    iput-object p1, p0, LX96Kind025$Way$1;->this$0:LX96Kind025$Way;

    iput-object p2, p0, LX96Kind025$Way$1;->val$s:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method


# virtual methods
.method public run()V
    .locals 2

    iget-object v0, p0, LX96Kind025$Way$1;->this$0:LX96Kind025$Way;

    const-string v1, "the camera refused it"

    invoke-virtual {v0, v1}, LX96Kind025$Way;->back(Ljava/lang/String;)Z

    move-result v0

    if-nez v0, :cond_0

    iget-object v0, p0, LX96Kind025$Way$1;->this$0:LX96Kind025$Way;

    invoke-static {v0}, LX96Kind025$Way;->-$$Nest$fgetc(LX96Kind025$Way;)Landroid/hardware/camera2/params/SessionConfiguration;

    move-result-object v0

    invoke-virtual {v0}, Landroid/hardware/camera2/params/SessionConfiguration;->getExecutor()Ljava/util/concurrent/Executor;

    move-result-object v0

    new-instance v1, LX96Kind025$Way$1$1;

    invoke-direct {v1, p0}, LX96Kind025$Way$1$1;-><init>(LX96Kind025$Way$1;)V

    invoke-interface {v0, v1}, Ljava/util/concurrent/Executor;->execute(Ljava/lang/Runnable;)V

    :cond_0
    return-void
.end method
