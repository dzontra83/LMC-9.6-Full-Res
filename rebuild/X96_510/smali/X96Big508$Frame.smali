.class final LX96Big508$Frame;
.super LX96F;
.source "X96Big508.java"


# annotations
.annotation system Ldalvik/annotation/EnclosingClass;
    value = LX96Big508;
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x18
    name = "Frame"
.end annotation


# instance fields
.field private shut:Z

.field x:LX96Big508$Shot;


# direct methods
.method constructor <init>(Lpng;Ljava/nio/ByteBuffer;)V
    .locals 0

    invoke-direct {p0, p1, p2}, LX96F;-><init>(Lpng;Ljava/nio/ByteBuffer;)V

    return-void
.end method


# virtual methods
.method public close()V
    .locals 3

    monitor-enter p0

    :try_start_0
    iget-boolean v0, p0, LX96Big508$Frame;->shut:Z

    if-eqz v0, :cond_0

    monitor-exit p0

    return-void

    :cond_0
    const/4 v0, 0x1

    iput-boolean v0, p0, LX96Big508$Frame;->shut:Z

    monitor-exit p0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    invoke-super {p0}, LX96F;->close()V

    iget-object v0, p0, LX96Big508$Frame;->x:LX96Big508$Shot;

    if-nez v0, :cond_1

    goto :goto_0

    :cond_1
    invoke-static {}, LX96Big508;->now()J

    move-result-wide v1

    iput-wide v1, v0, LX96Big508$Shot;->last:J

    invoke-virtual {v0}, LX96Big508$Shot;->back()Z

    move-result v1

    if-eqz v1, :cond_2

    invoke-static {}, LX96Big508;->-$$Nest$smhand()Landroid/os/Handler;

    move-result-object v1

    new-instance v2, LX96Big508$Frame$1;

    invoke-direct {v2, p0, v0}, LX96Big508$Frame$1;-><init>(LX96Big508$Frame;LX96Big508$Shot;)V

    invoke-virtual {v1, v2}, Landroid/os/Handler;->post(Ljava/lang/Runnable;)Z

    :cond_2
    :goto_0
    return-void

    :catchall_0
    move-exception v0

    :try_start_1
    monitor-exit p0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    throw v0
.end method
