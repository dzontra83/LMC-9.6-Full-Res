.class LX96Lut492$4;
.super Ljava/lang/Object;
.source "X96Lut492.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = LX96Lut492;->show(Landroid/hardware/HardwareBuffer;Ljava/nio/ByteBuffer;FLX96View023$Ask;J)LX96Lut492$Out;
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x0
    name = null
.end annotation


# instance fields
.field final synthetic this$0:LX96Lut492;

.field final synthetic val$a:F

.field final synthetic val$b:Landroid/hardware/HardwareBuffer;

.field final synthetic val$bad:[Ljava/lang/Throwable;

.field final synthetic val$c:Ljava/util/concurrent/CountDownLatch;

.field final synthetic val$now:J

.field final synthetic val$o:LX96Lut492$Out;

.field final synthetic val$q:LX96View023$Ask;

.field final synthetic val$t:Ljava/nio/ByteBuffer;


# direct methods
.method constructor <init>(LX96Lut492;Landroid/hardware/HardwareBuffer;LX96Lut492$Out;Ljava/nio/ByteBuffer;FLX96View023$Ask;J[Ljava/lang/Throwable;Ljava/util/concurrent/CountDownLatch;)V
    .locals 0
    .annotation system Ldalvik/annotation/MethodParameters;
        accessFlags = {
            0x8010,
            0x1010,
            0x1010,
            0x1010,
            0x1010,
            0x1010,
            0x1010,
            0x1010,
            0x1010
        }
        names = {
            null,
            null,
            null,
            null,
            null,
            null,
            null,
            null,
            null
        }
    .end annotation

    .annotation system Ldalvik/annotation/Signature;
        value = {
            "()V"
        }
    .end annotation

    iput-object p1, p0, LX96Lut492$4;->this$0:LX96Lut492;

    iput-object p2, p0, LX96Lut492$4;->val$b:Landroid/hardware/HardwareBuffer;

    iput-object p3, p0, LX96Lut492$4;->val$o:LX96Lut492$Out;

    iput-object p4, p0, LX96Lut492$4;->val$t:Ljava/nio/ByteBuffer;

    iput p5, p0, LX96Lut492$4;->val$a:F

    iput-object p6, p0, LX96Lut492$4;->val$q:LX96View023$Ask;

    iput-wide p7, p0, LX96Lut492$4;->val$now:J

    iput-object p9, p0, LX96Lut492$4;->val$bad:[Ljava/lang/Throwable;

    iput-object p10, p0, LX96Lut492$4;->val$c:Ljava/util/concurrent/CountDownLatch;

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method


# virtual methods
.method public run()V
    .locals 8

    :try_start_0
    iget-object v0, p0, LX96Lut492$4;->this$0:LX96Lut492;

    iget-object v1, p0, LX96Lut492$4;->val$b:Landroid/hardware/HardwareBuffer;

    iget-object v2, p0, LX96Lut492$4;->val$o:LX96Lut492$Out;

    iget-object v3, p0, LX96Lut492$4;->val$t:Ljava/nio/ByteBuffer;

    iget v4, p0, LX96Lut492$4;->val$a:F

    iget-object v5, p0, LX96Lut492$4;->val$q:LX96View023$Ask;

    iget-wide v6, p0, LX96Lut492$4;->val$now:J

    invoke-static/range {v0 .. v7}, LX96Lut492;->-$$Nest$mdraw(LX96Lut492;Landroid/hardware/HardwareBuffer;LX96Lut492$Out;Ljava/nio/ByteBuffer;FLX96View023$Ask;J)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    goto :goto_0

    :catchall_0
    move-exception v0

    iget-object v1, p0, LX96Lut492$4;->val$bad:[Ljava/lang/Throwable;

    const/4 v2, 0x0

    aput-object v0, v1, v2

    :goto_0
    iget-object v1, p0, LX96Lut492$4;->val$o:LX96Lut492$Out;

    monitor-enter v1

    :try_start_1
    iget-object v0, p0, LX96Lut492$4;->val$o:LX96Lut492$Out;

    iget-boolean v0, v0, LX96Lut492$Out;->lost:Z

    if-eqz v0, :cond_0

    iget-object v0, p0, LX96Lut492$4;->this$0:LX96Lut492;

    iget-object p0, p0, LX96Lut492$4;->val$o:LX96Lut492$Out;

    invoke-static {v0, p0}, LX96Lut492;->-$$Nest$mback(LX96Lut492;LX96Lut492$Out;)V

    goto :goto_1

    :cond_0
    iget-object p0, p0, LX96Lut492$4;->val$c:Ljava/util/concurrent/CountDownLatch;

    invoke-virtual {p0}, Ljava/util/concurrent/CountDownLatch;->countDown()V

    :goto_1
    monitor-exit v1

    return-void

    :catchall_1
    move-exception v0

    move-object p0, v0

    monitor-exit v1
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_1

    throw p0
.end method
