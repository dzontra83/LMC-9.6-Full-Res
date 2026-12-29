.class LX96Lut492$3;
.super Ljava/lang/Object;
.source "X96Lut492.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = LX96Lut492;-><init>()V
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

    iput-object p1, p0, LX96Lut492$3;->this$0:LX96Lut492;

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method


# virtual methods
.method public run()V
    .locals 4

    iget-object v0, p0, LX96Lut492$3;->this$0:LX96Lut492;

    invoke-static {v0}, LX96Lut492;->-$$Nest$fgetover(LX96Lut492;)Z

    move-result v0

    if-eqz v0, :cond_0

    return-void

    :cond_0
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v0

    iget-object v2, p0, LX96Lut492$3;->this$0:LX96Lut492;

    invoke-static {v2}, LX96Lut492;->-$$Nest$fgetlast(LX96Lut492;)J

    move-result-wide v2

    sub-long/2addr v0, v2

    const-wide/16 v2, 0xbb8

    cmp-long v0, v0, v2

    if-gez v0, :cond_1

    iget-object v0, p0, LX96Lut492$3;->this$0:LX96Lut492;

    invoke-static {v0}, LX96Lut492;->-$$Nest$fgeth(LX96Lut492;)Landroid/os/Handler;

    move-result-object v0

    const-wide/16 v1, 0x5dc

    invoke-virtual {v0, p0, v1, v2}, Landroid/os/Handler;->postDelayed(Ljava/lang/Runnable;J)Z

    return-void

    :cond_1
    const-class v0, LX96Lut492;

    monitor-enter v0

    :try_start_0
    invoke-static {}, LX96Lut492;->-$$Nest$sfgetlive()LX96Lut492;

    move-result-object v1

    iget-object v2, p0, LX96Lut492$3;->this$0:LX96Lut492;

    if-ne v1, v2, :cond_2

    const/4 v1, 0x0

    invoke-static {v1}, LX96Lut492;->-$$Nest$sfputlive(LX96Lut492;)V

    :cond_2
    monitor-exit v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    iget-object p0, p0, LX96Lut492$3;->this$0:LX96Lut492;

    invoke-static {p0}, LX96Lut492;->-$$Nest$mend(LX96Lut492;)V

    return-void

    :catchall_0
    move-exception p0

    :try_start_1
    monitor-exit v0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    throw p0
.end method
