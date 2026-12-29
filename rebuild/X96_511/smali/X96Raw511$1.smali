.class LX96Raw511$1;
.super Ljava/lang/Object;
.source "X96Raw511.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = LX96Raw511;->came(Landroid/media/Image;)V
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x0
    name = null
.end annotation


# instance fields
.field final synthetic this$0:LX96Raw511;

.field final synthetic val$i:Landroid/media/Image;


# direct methods
.method constructor <init>(LX96Raw511;Landroid/media/Image;)V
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

    iput-object p1, p0, LX96Raw511$1;->this$0:LX96Raw511;

    iput-object p2, p0, LX96Raw511$1;->val$i:Landroid/media/Image;

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method


# virtual methods
.method public run()V
    .locals 4

    iget-object v0, p0, LX96Raw511$1;->this$0:LX96Raw511;

    invoke-static {v0}, LX96Raw511;->-$$Nest$fgetsent(LX96Raw511;)J

    move-result-wide v0

    const-wide/16 v2, 0x0

    cmp-long v0, v0, v2

    if-eqz v0, :cond_2

    iget-object v0, p0, LX96Raw511$1;->this$0:LX96Raw511;

    invoke-static {v0}, LX96Raw511;->-$$Nest$fgetpic(LX96Raw511;)Landroid/media/Image;

    move-result-object v0

    if-nez v0, :cond_2

    iget-object v0, p0, LX96Raw511$1;->this$0:LX96Raw511;

    invoke-static {v0}, LX96Raw511;->-$$Nest$fgetzip(LX96Raw511;)Ljava/util/zip/ZipOutputStream;

    move-result-object v0

    if-nez v0, :cond_0

    iget-object v0, p0, LX96Raw511$1;->this$0:LX96Raw511;

    invoke-static {v0}, LX96Raw511;->-$$Nest$fgetfile(LX96Raw511;)Ljava/io/File;

    move-result-object v0

    if-eqz v0, :cond_0

    goto :goto_0

    :cond_0
    iget-object v0, p0, LX96Raw511$1;->this$0:LX96Raw511;

    iget-object v1, p0, LX96Raw511$1;->val$i:Landroid/media/Image;

    invoke-static {v0, v1}, LX96Raw511;->-$$Nest$fputpic(LX96Raw511;Landroid/media/Image;)V

    iget-object v0, p0, LX96Raw511$1;->this$0:LX96Raw511;

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v1

    invoke-static {v0, v1, v2}, LX96Raw511;->-$$Nest$fputgot(LX96Raw511;J)V

    iget-object v0, p0, LX96Raw511$1;->this$0:LX96Raw511;

    invoke-static {v0}, LX96Raw511;->-$$Nest$fgetresult(LX96Raw511;)Landroid/hardware/camera2/TotalCaptureResult;

    move-result-object v0

    if-eqz v0, :cond_1

    iget-object p0, p0, LX96Raw511$1;->this$0:LX96Raw511;

    invoke-static {p0}, LX96Raw511;->-$$Nest$mstore(LX96Raw511;)V

    :cond_1
    return-void

    :cond_2
    :goto_0
    iget-object p0, p0, LX96Raw511$1;->val$i:Landroid/media/Image;

    invoke-virtual {p0}, Landroid/media/Image;->close()V

    return-void
.end method
