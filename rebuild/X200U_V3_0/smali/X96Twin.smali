.class public final LX96Twin;
.super Landroid/hardware/camera2/CameraCaptureSession$StateCallback;
.source "X96Twin.java"

# interfaces
.implements Ljava/lang/Runnable;
.implements Ljava/util/concurrent/Executor;


# annotations
.annotation system Ldalvik/annotation/MemberClasses;
    value = {
        LX96Twin$Later;,
        LX96Twin$Again;,
        LX96Twin$Given;,
        LX96Twin$Back;,
        LX96Twin$Told;,
        LX96Twin$Part;,
        LX96Twin$Frame;,
        LX96Twin$Rows;
    }
.end annotation


# static fields
.field private static final LOCK:Ljava/lang/Object;

.field static final ROW:I = 0x4000

.field private static volatile careful:Z

.field private static volatile cur:LX96Twin;

.field private static volatile device:Landroid/hardware/camera2/CameraDevice;

.field private static later:Z

.field private static next:Landroid/media/ImageReader;

.field private static final ours:Ljava/util/ArrayList;

.field private static there:I

.field private static volatile view:Landroid/hardware/camera2/params/SessionConfiguration;


# instance fields
.field private final burst:Ljava/util/List;

.field private closing:Z

.field private copied:J

.field private final dev:Landroid/hardware/camera2/CameraDevice;

.field private final gcam:Landroid/hardware/camera2/params/SessionConfiguration;

.field private volatile gone:Landroid/hardware/camera2/CameraCaptureSession;

.field private final h:Landroid/os/Handler;

.field private final hold:LX96Hold;

.field private volatile last:J

.field private volatile left:Z

.field private final meta:LX96C;

.field private n:I

.field private final old:Landroid/hardware/camera2/CameraCaptureSession;

.field private volatile over:Z

.field private volatile photo:Landroid/hardware/camera2/CameraCaptureSession;

.field private final reader:Landroid/media/ImageReader;

.field private refused:Z

.field private volatile sent:Z

.field private stuck:Z

.field private final t0:J


# direct methods
.method static bridge synthetic -$$Nest$mgive(LX96Twin;Landroid/media/Image;)V
    .locals 0

    invoke-direct {p0, p1}, LX96Twin;->give(Landroid/media/Image;)V

    return-void
.end method

.method static bridge synthetic -$$Nest$sfputcur(LX96Twin;)V
    .locals 0

    sput-object p0, LX96Twin;->cur:LX96Twin;

    return-void
.end method

.method static bridge synthetic -$$Nest$sfputlater(Z)V
    .locals 0

    sput-boolean p0, LX96Twin;->later:Z

    return-void
.end method

.method static bridge synthetic -$$Nest$smcopy(JJIIII)V
    .locals 0

    invoke-static/range {p0 .. p7}, LX96Twin;->copy(JJIIII)V

    return-void
.end method

.method static bridge synthetic -$$Nest$smdrop(JJ)V
    .locals 0

    invoke-static {p0, p1, p2, p3}, LX96Twin;->drop(JJ)V

    return-void
.end method

.method static bridge synthetic -$$Nest$smnow()J
    .locals 2

    invoke-static {}, LX96Twin;->now()J

    move-result-wide v0

    return-wide v0
.end method

.method static bridge synthetic -$$Nest$smsay(Ljava/lang/String;)V
    .locals 0

    invoke-static {p0}, LX96Twin;->say(Ljava/lang/String;)V

    return-void
.end method

.method static bridge synthetic -$$Nest$smwake()V
    .locals 0

    invoke-static {}, LX96Twin;->wake()V

    return-void
.end method

.method static bridge synthetic -$$Nest$smwrap(JJ)Ljava/nio/ByteBuffer;
    .locals 0

    invoke-static {p0, p1, p2, p3}, LX96Twin;->wrap(JJ)Ljava/nio/ByteBuffer;

    move-result-object p0

    return-object p0
.end method

.method static constructor <clinit>()V
    .locals 1

    new-instance v0, Ljava/lang/Object;

    invoke-direct {v0}, Ljava/lang/Object;-><init>()V

    sput-object v0, LX96Twin;->LOCK:Ljava/lang/Object;

    new-instance v0, Ljava/util/ArrayList;

    invoke-direct {v0}, Ljava/util/ArrayList;-><init>()V

    sput-object v0, LX96Twin;->ours:Ljava/util/ArrayList;

    return-void
.end method

.method private constructor <init>(Ljava/util/List;LX96C;Landroid/os/Handler;Landroid/media/ImageReader;Landroid/hardware/camera2/CameraCaptureSession;LX96Hold;)V
    .locals 2

    invoke-direct {p0}, Landroid/hardware/camera2/CameraCaptureSession$StateCallback;-><init>()V

    invoke-static {}, LX96Twin;->now()J

    move-result-wide v0

    iput-wide v0, p0, LX96Twin;->t0:J

    iput-wide v0, p0, LX96Twin;->last:J

    iput-object p1, p0, LX96Twin;->burst:Ljava/util/List;

    iput-object p2, p0, LX96Twin;->meta:LX96C;

    iput-object p3, p0, LX96Twin;->h:Landroid/os/Handler;

    iput-object p4, p0, LX96Twin;->reader:Landroid/media/ImageReader;

    sget-object p1, LX96Twin;->device:Landroid/hardware/camera2/CameraDevice;

    iput-object p1, p0, LX96Twin;->dev:Landroid/hardware/camera2/CameraDevice;

    sget-object p1, LX96Twin;->view:Landroid/hardware/camera2/params/SessionConfiguration;

    iput-object p1, p0, LX96Twin;->gcam:Landroid/hardware/camera2/params/SessionConfiguration;

    iput-object p5, p0, LX96Twin;->old:Landroid/hardware/camera2/CameraCaptureSession;

    iput-object p6, p0, LX96Twin;->hold:LX96Hold;

    return-void
.end method

.method private static native at(Ljava/nio/ByteBuffer;)J
.end method

.method private back()Z
    .locals 12
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/lang/Exception;
        }
    .end annotation

    invoke-static {}, LX96Twin;->now()J

    move-result-wide v0

    iget-object v2, p0, LX96Twin;->photo:Landroid/hardware/camera2/CameraCaptureSession;

    const/4 v3, 0x0

    const/4 v4, 0x0

    const/4 v5, 0x1

    if-eqz v2, :cond_4

    iget v6, p0, LX96Twin;->n:I

    iget-object v7, p0, LX96Twin;->burst:Ljava/util/List;

    invoke-interface {v7}, Ljava/util/List;->size()I

    move-result v7

    if-ge v6, v7, :cond_0

    iget-boolean v6, p0, LX96Twin;->left:Z

    if-nez v6, :cond_0

    :try_start_0
    invoke-virtual {v2}, Landroid/hardware/camera2/CameraCaptureSession;->abortCaptures()V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    goto :goto_0

    :catchall_0
    move-exception v6

    invoke-static {v6}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v6

    new-instance v7, Ljava/lang/StringBuilder;

    const-string v8, "abort: "

    invoke-direct {v7, v8}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v7, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v7}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v6

    invoke-static {v6}, LX96Twin;->say(Ljava/lang/String;)V

    :cond_0
    :goto_0
    invoke-virtual {v2}, Landroid/hardware/camera2/CameraCaptureSession;->close()V

    const-wide/16 v6, 0x9c4

    add-long v8, v0, v6

    :goto_1
    iget-object v10, p0, LX96Twin;->gone:Landroid/hardware/camera2/CameraCaptureSession;

    if-eq v10, v2, :cond_2

    iget-boolean v10, p0, LX96Twin;->left:Z

    if-nez v10, :cond_2

    invoke-static {}, LX96Twin;->now()J

    move-result-wide v10

    cmp-long v10, v10, v8

    if-gez v10, :cond_2

    iget-object v10, p0, LX96Twin;->reader:Landroid/media/ImageReader;

    invoke-virtual {v10}, Landroid/media/ImageReader;->acquireNextImage()Landroid/media/Image;

    move-result-object v10

    if-nez v10, :cond_1

    const-wide/16 v10, 0x5

    invoke-static {v10, v11}, LX96Twin;->pause(J)V

    goto :goto_1

    :cond_1
    invoke-virtual {v10}, Landroid/media/Image;->close()V

    invoke-static {}, LX96Twin;->now()J

    move-result-wide v8

    add-long/2addr v8, v6

    goto :goto_1

    :cond_2
    iput-object v4, p0, LX96Twin;->photo:Landroid/hardware/camera2/CameraCaptureSession;

    iget-object v6, p0, LX96Twin;->gone:Landroid/hardware/camera2/CameraCaptureSession;

    if-eq v6, v2, :cond_3

    iget-boolean v2, p0, LX96Twin;->left:Z

    if-nez v2, :cond_3

    move v2, v5

    goto :goto_2

    :cond_3
    move v2, v3

    :goto_2
    iput-boolean v2, p0, LX96Twin;->stuck:Z

    invoke-static {v0, v1}, LX96Twin;->rest(J)V

    :cond_4
    iget-object v0, p0, LX96Twin;->reader:Landroid/media/ImageReader;

    invoke-virtual {v0}, Landroid/media/ImageReader;->close()V

    iget-boolean v0, p0, LX96Twin;->left:Z

    if-eqz v0, :cond_5

    const-string v0, "GCam closed the camera"

    invoke-direct {p0, v4, v0}, LX96Twin;->end(Landroid/hardware/camera2/CameraCaptureSession;Ljava/lang/String;)V

    return v5

    :cond_5
    iget-boolean v0, p0, LX96Twin;->stuck:Z

    if-eqz v0, :cond_6

    sput-boolean v5, LX96Twin;->careful:Z

    const-string p0, "the camera does not end the 50 MP session"

    invoke-static {p0}, LX96Twin;->say(Ljava/lang/String;)V

    return v3

    :cond_6
    iget-boolean v0, p0, LX96Twin;->closing:Z

    if-nez v0, :cond_7

    iget-object v0, p0, LX96Twin;->old:Landroid/hardware/camera2/CameraCaptureSession;

    const-string v1, "nothing was taken"

    invoke-direct {p0, v0, v1}, LX96Twin;->end(Landroid/hardware/camera2/CameraCaptureSession;Ljava/lang/String;)V

    return v5

    :cond_7
    invoke-static {}, LX96Twin;->keys()V

    new-instance v0, LX96Twin$Back;

    iget-object v1, p0, LX96Twin;->gcam:Landroid/hardware/camera2/params/SessionConfiguration;

    invoke-virtual {v1}, Landroid/hardware/camera2/params/SessionConfiguration;->getStateCallback()Landroid/hardware/camera2/CameraCaptureSession$StateCallback;

    move-result-object v1

    invoke-direct {v0, v1}, LX96Twin$Back;-><init>(Landroid/hardware/camera2/CameraCaptureSession$StateCallback;)V

    new-instance v1, Landroid/hardware/camera2/params/SessionConfiguration;

    iget-object v2, p0, LX96Twin;->gcam:Landroid/hardware/camera2/params/SessionConfiguration;

    invoke-virtual {v2}, Landroid/hardware/camera2/params/SessionConfiguration;->getSessionType()I

    move-result v2

    iget-object v6, p0, LX96Twin;->gcam:Landroid/hardware/camera2/params/SessionConfiguration;

    invoke-virtual {v6}, Landroid/hardware/camera2/params/SessionConfiguration;->getOutputConfigurations()Ljava/util/List;

    move-result-object v6

    iget-object v7, p0, LX96Twin;->gcam:Landroid/hardware/camera2/params/SessionConfiguration;

    invoke-virtual {v7}, Landroid/hardware/camera2/params/SessionConfiguration;->getExecutor()Ljava/util/concurrent/Executor;

    move-result-object v7

    invoke-direct {v1, v2, v6, v7, v0}, Landroid/hardware/camera2/params/SessionConfiguration;-><init>(ILjava/util/List;Ljava/util/concurrent/Executor;Landroid/hardware/camera2/CameraCaptureSession$StateCallback;)V

    iget-object v2, p0, LX96Twin;->gcam:Landroid/hardware/camera2/params/SessionConfiguration;

    invoke-virtual {v2}, Landroid/hardware/camera2/params/SessionConfiguration;->getSessionParameters()Landroid/hardware/camera2/CaptureRequest;

    move-result-object v2

    if-eqz v2, :cond_8

    iget-object v2, p0, LX96Twin;->gcam:Landroid/hardware/camera2/params/SessionConfiguration;

    invoke-virtual {v2}, Landroid/hardware/camera2/params/SessionConfiguration;->getSessionParameters()Landroid/hardware/camera2/CaptureRequest;

    move-result-object v2

    invoke-virtual {v1, v2}, Landroid/hardware/camera2/params/SessionConfiguration;->setSessionParameters(Landroid/hardware/camera2/CaptureRequest;)V

    :cond_8
    iget-object v2, p0, LX96Twin;->gcam:Landroid/hardware/camera2/params/SessionConfiguration;

    invoke-virtual {v2}, Landroid/hardware/camera2/params/SessionConfiguration;->getInputConfiguration()Landroid/hardware/camera2/params/InputConfiguration;

    move-result-object v2

    if-eqz v2, :cond_9

    iget-object v2, p0, LX96Twin;->gcam:Landroid/hardware/camera2/params/SessionConfiguration;

    invoke-virtual {v2}, Landroid/hardware/camera2/params/SessionConfiguration;->getInputConfiguration()Landroid/hardware/camera2/params/InputConfiguration;

    move-result-object v2

    invoke-virtual {v1, v2}, Landroid/hardware/camera2/params/SessionConfiguration;->setInputConfiguration(Landroid/hardware/camera2/params/InputConfiguration;)V

    :cond_9
    iget-object v2, p0, LX96Twin;->dev:Landroid/hardware/camera2/CameraDevice;

    invoke-virtual {v2, v1}, Landroid/hardware/camera2/CameraDevice;->createCaptureSession(Landroid/hardware/camera2/params/SessionConfiguration;)V

    sget-object v1, LX96Twin;->LOCK:Ljava/lang/Object;

    monitor-enter v1

    :try_start_1
    invoke-static {}, LX96Twin;->now()J

    move-result-wide v6

    const-wide/16 v8, 0x1f40

    add-long/2addr v6, v8

    :goto_3
    iget-object v2, v0, LX96Twin$Back;->s:Landroid/hardware/camera2/CameraCaptureSession;

    if-nez v2, :cond_a

    iget-boolean v2, v0, LX96Twin$Back;->refused:Z

    if-nez v2, :cond_a

    iget-boolean v2, p0, LX96Twin;->left:Z

    if-nez v2, :cond_a

    invoke-static {}, LX96Twin;->now()J

    move-result-wide v8

    cmp-long v2, v8, v6

    if-gez v2, :cond_a

    sget-object v2, LX96Twin;->LOCK:Ljava/lang/Object;

    const-wide/16 v8, 0x32

    invoke-virtual {v2, v8, v9}, Ljava/lang/Object;->wait(J)V

    goto :goto_3

    :cond_a
    monitor-exit v1
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_1

    iget-boolean v1, p0, LX96Twin;->left:Z

    if-eqz v1, :cond_c

    iget-object v1, v0, LX96Twin$Back;->s:Landroid/hardware/camera2/CameraCaptureSession;

    if-eqz v1, :cond_b

    iget-object v0, v0, LX96Twin$Back;->s:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {v0}, Landroid/hardware/camera2/CameraCaptureSession;->close()V

    :cond_b
    const-string v0, "GCam closed the camera"

    invoke-direct {p0, v4, v0}, LX96Twin;->end(Landroid/hardware/camera2/CameraCaptureSession;Ljava/lang/String;)V

    return v5

    :cond_c
    iget-object v1, v0, LX96Twin$Back;->s:Landroid/hardware/camera2/CameraCaptureSession;

    if-nez v1, :cond_e

    iget-boolean p0, v0, LX96Twin$Back;->refused:Z

    if-eqz p0, :cond_d

    const-string p0, "refused"

    goto :goto_4

    :cond_d
    const-string p0, "does not come"

    :goto_4
    const-string v0, "viewfinder session "

    invoke-virtual {v0, p0}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Twin;->say(Ljava/lang/String;)V

    sput-boolean v5, LX96Twin;->careful:Z

    const-wide/16 v0, 0x190

    invoke-static {v0, v1}, LX96Twin;->pause(J)V

    return v3

    :cond_e
    iput-boolean v5, v0, LX96Twin$Back;->on:Z

    iget-object v0, v0, LX96Twin$Back;->s:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-static {}, LX96Twin;->now()J

    move-result-wide v1

    iget-wide v3, p0, LX96Twin;->t0:J

    sub-long/2addr v1, v3

    new-instance v3, Ljava/lang/StringBuilder;

    const-string v4, "viewfinder session again after "

    invoke-direct {v3, v4}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v3, v1, v2}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v1, " ms"

    invoke-virtual {v3, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    invoke-direct {p0, v0, v1}, LX96Twin;->end(Landroid/hardware/camera2/CameraCaptureSession;Ljava/lang/String;)V

    return v5

    :catchall_1
    move-exception p0

    :try_start_2
    monitor-exit v1
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    throw p0
.end method

.method public static busy()Z
    .locals 1

    sget-object v0, LX96Twin;->cur:LX96Twin;

    if-eqz v0, :cond_0

    const/4 v0, 0x1

    return v0

    :cond_0
    const/4 v0, 0x0

    return v0
.end method

.method private static copy(Landroid/media/Image;)Landroid/media/Image;
    .locals 19
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/lang/Exception;
        }
    .end annotation

    invoke-virtual/range {p0 .. p0}, Landroid/media/Image;->getPlanes()[Landroid/media/Image$Plane;

    move-result-object v0

    const/4 v1, 0x0

    aget-object v0, v0, v1

    invoke-virtual {v0}, Landroid/media/Image$Plane;->getBuffer()Ljava/nio/ByteBuffer;

    move-result-object v2

    invoke-virtual {v0}, Landroid/media/Image$Plane;->getRowStride()I

    move-result v7

    invoke-virtual/range {p0 .. p0}, Landroid/media/Image;->getWidth()I

    move-result v8

    invoke-virtual/range {p0 .. p0}, Landroid/media/Image;->getHeight()I

    move-result v14

    const-wide/16 v3, 0x4000

    int-to-long v5, v14

    mul-long v12, v5, v3

    invoke-static {v2}, LX96Twin;->at(Ljava/nio/ByteBuffer;)J

    move-result-wide v5

    mul-int/lit8 v0, v8, 0x2

    const/4 v3, 0x0

    if-gt v0, v7, :cond_4

    const/16 v4, 0x4000

    if-gt v7, v4, :cond_4

    int-to-long v9, v7

    add-int/lit8 v4, v14, -0x1

    move-object v11, v2

    int-to-long v1, v4

    mul-long/2addr v9, v1

    int-to-long v0, v0

    add-long/2addr v9, v0

    invoke-virtual {v11}, Ljava/nio/ByteBuffer;->capacity()I

    move-result v0

    int-to-long v0, v0

    cmp-long v0, v9, v0

    if-gtz v0, :cond_4

    const-wide/16 v0, 0x0

    cmp-long v2, v5, v0

    if-nez v2, :cond_0

    goto/16 :goto_2

    :cond_0
    invoke-static {v12, v13}, LX96Twin;->make(J)J

    move-result-wide v9

    cmp-long v0, v9, v0

    if-nez v0, :cond_1

    const-string v0, "no memory for a frame"

    invoke-static {v0}, LX96Twin;->say(Ljava/lang/String;)V

    return-object v3

    :cond_1
    const/4 v0, 0x3

    new-array v1, v0, [Ljava/lang/Thread;

    const/4 v2, 0x0

    :goto_0
    if-ge v2, v0, :cond_2

    new-instance v3, Ljava/lang/Thread;

    move-object v4, v3

    new-instance v3, LX96Twin$Part;

    mul-int v11, v14, v2

    div-int/lit8 v11, v11, 0x4

    and-int/lit8 v11, v11, -0x8

    add-int/lit8 v16, v2, 0x1

    mul-int v17, v14, v16

    div-int/lit8 v17, v17, 0x4

    and-int/lit8 v17, v17, -0x8

    move-object v15, v4

    move/from16 v18, v8

    move v8, v7

    move-wide v6, v5

    move-wide v4, v9

    move v10, v11

    move/from16 v11, v17

    move/from16 v9, v18

    invoke-direct/range {v3 .. v11}, LX96Twin$Part;-><init>(JJIIII)V

    move-object v9, v3

    move-wide v3, v4

    move-wide v5, v6

    move v7, v8

    move/from16 v8, v18

    const-string v10, "x96copy"

    invoke-direct {v15, v9, v10}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;Ljava/lang/String;)V

    aput-object v15, v1, v2

    invoke-virtual {v15}, Ljava/lang/Thread;->start()V

    move-wide v9, v3

    move/from16 v2, v16

    goto :goto_0

    :cond_2
    move-wide v3, v9

    mul-int/lit8 v2, v14, 0x3

    div-int/lit8 v2, v2, 0x4

    and-int/lit8 v9, v2, -0x8

    move v10, v14

    invoke-static/range {v3 .. v10}, LX96Twin;->copy(JJIIII)V

    const/4 v2, 0x0

    :goto_1
    if-ge v2, v0, :cond_3

    aget-object v5, v1, v2

    invoke-virtual {v5}, Ljava/lang/Thread;->join()V

    add-int/lit8 v2, v2, 0x1

    goto :goto_1

    :cond_3
    new-instance v0, LX96Twin$Frame;

    invoke-virtual/range {p0 .. p0}, Landroid/media/Image;->getTimestamp()J

    move-result-wide v15

    move v14, v10

    move-wide v11, v12

    move-wide v9, v3

    move v13, v8

    move-object v8, v0

    invoke-direct/range {v8 .. v16}, LX96Twin$Frame;-><init>(JJIIJ)V

    return-object v8

    :cond_4
    :goto_2
    move v10, v14

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "frame "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, v8}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v1, "x"

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v10}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v1, " with rows of "

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v7}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v1, " not taken"

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Twin;->say(Ljava/lang/String;)V

    return-object v3
.end method

.method private static native copy(JJIIII)V
.end method

.method private static native drop(JJ)V
.end method

.method private end(Landroid/hardware/camera2/CameraCaptureSession;Ljava/lang/String;)V
    .locals 4

    const-class v0, Lacquire;

    monitor-enter v0

    :try_start_0
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v1

    const-string v2, "X96SES272"

    invoke-interface {v1, v2}, Ljava/util/Map;->remove(Ljava/lang/Object;)Ljava/lang/Object;

    if-eqz p1, :cond_0

    const-string v2, "X96S"

    invoke-interface {v1, v2, p1}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    :cond_0
    iget v2, p0, LX96Twin;->n:I

    iget-object v3, p0, LX96Twin;->burst:Ljava/util/List;

    invoke-interface {v3}, Ljava/util/List;->size()I

    move-result v3

    if-ge v2, v3, :cond_1

    const-string v2, "X96CB148"

    invoke-interface {v1, v2}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    iget-object v3, p0, LX96Twin;->meta:LX96C;

    if-ne v2, v3, :cond_1

    const-string v2, "X96RT272"

    const-string v3, "X96RT272"

    invoke-interface {v1, v2, v3}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    :cond_1
    const/4 v1, 0x0

    sput-object v1, LX96Twin;->cur:LX96Twin;

    iget-object p0, p0, LX96Twin;->hold:LX96Hold;

    invoke-virtual {p0, p1, p2}, LX96Hold;->back(Landroid/hardware/camera2/CameraCaptureSession;Ljava/lang/String;)V

    monitor-exit v0

    return-void

    :catchall_0
    move-exception p0

    monitor-exit v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    throw p0
.end method

.method static enough(Ljava/lang/String;)V
    .locals 2

    sget-object v0, LX96Twin;->cur:LX96Twin;

    if-eqz v0, :cond_1

    iget-boolean v1, v0, LX96Twin;->over:Z

    if-eqz v1, :cond_0

    goto :goto_0

    :cond_0
    invoke-static {p0}, LX96Twin;->say(Ljava/lang/String;)V

    const/4 p0, 0x1

    iput-boolean p0, v0, LX96Twin;->over:Z

    invoke-static {}, LX96Twin;->wake()V

    :cond_1
    :goto_0
    return-void
.end method

.method private give(Landroid/media/Image;)V
    .locals 4

    const-class v0, Lacquire;

    monitor-enter v0

    :try_start_0
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v1

    const-string v2, "X96PENDING150"

    invoke-interface {v1, v2}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    iget-boolean v3, p0, LX96Twin;->left:Z

    if-nez v3, :cond_1

    const-string v3, "X96CB148"

    invoke-interface {v1, v3}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    iget-object p0, p0, LX96Twin;->meta:LX96C;

    if-ne v1, p0, :cond_1

    instance-of p0, v2, Ljava/util/concurrent/ConcurrentLinkedQueue;

    if-nez p0, :cond_0

    goto :goto_0

    :cond_0
    check-cast v2, Ljava/util/concurrent/ConcurrentLinkedQueue;

    invoke-virtual {v2, p1}, Ljava/util/concurrent/ConcurrentLinkedQueue;->offer(Ljava/lang/Object;)Z

    invoke-static {}, Lacquire;->drain150()V

    monitor-exit v0

    return-void

    :cond_1
    :goto_0
    invoke-virtual {p1}, Landroid/media/Image;->close()V

    monitor-exit v0

    return-void

    :catchall_0
    move-exception p0

    monitor-exit v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    throw p0
.end method

.method static go(Ljava/util/List;Ljava/lang/Object;Ljava/lang/Object;)V
    .locals 7

    sget-object v4, LX96Twin;->next:Landroid/media/ImageReader;

    const/4 v0, 0x0

    sput-object v0, LX96Twin;->next:Landroid/media/ImageReader;

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v1

    const-string v2, "X96S"

    invoke-interface {v1, v2}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    invoke-static {v2}, LX96Hold;->away(Ljava/lang/Object;)LX96Hold;

    move-result-object v6

    sget-object v3, LX96Twin;->cur:LX96Twin;

    if-eqz v3, :cond_0

    const-string v3, "another one has the camera"

    goto :goto_2

    :cond_0
    if-nez v6, :cond_1

    const-string v3, "GCam\'s requests do not wait"

    goto :goto_2

    :cond_1
    sget-object v3, LX96Twin;->view:Landroid/hardware/camera2/params/SessionConfiguration;

    if-eqz v3, :cond_6

    sget-object v3, LX96Twin;->device:Landroid/hardware/camera2/CameraDevice;

    if-nez v3, :cond_2

    goto :goto_1

    :cond_2
    if-eqz v4, :cond_5

    instance-of v3, p2, Landroid/os/Handler;

    if-nez v3, :cond_3

    goto :goto_0

    :cond_3
    invoke-static {}, LX96Twin;->lib()Z

    move-result v3

    if-eqz v3, :cond_4

    move-object v3, v0

    goto :goto_2

    :cond_4
    const-string v3, "our library is not there"

    goto :goto_2

    :cond_5
    :goto_0
    const-string v3, "not ready"

    goto :goto_2

    :cond_6
    :goto_1
    const-string v3, "GCam\'s session is not known"

    :goto_2
    if-nez v3, :cond_7

    new-instance v0, LX96Twin;

    check-cast p1, LX96C;

    move-object v3, p2

    check-cast v3, Landroid/os/Handler;

    move-object v5, v2

    check-cast v5, Landroid/hardware/camera2/CameraCaptureSession;

    move-object v1, p0

    move-object v2, p1

    invoke-direct/range {v0 .. v6}, LX96Twin;-><init>(Ljava/util/List;LX96C;Landroid/os/Handler;Landroid/media/ImageReader;Landroid/hardware/camera2/CameraCaptureSession;LX96Hold;)V

    sput-object v0, LX96Twin;->cur:LX96Twin;

    new-instance p0, Ljava/lang/Thread;

    sget-object p1, LX96Twin;->cur:LX96Twin;

    const-string p2, "x96twin"

    invoke-direct {p0, p1, p2}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;Ljava/lang/String;)V

    invoke-virtual {p0}, Ljava/lang/Thread;->start()V

    return-void

    :cond_7
    new-instance p0, Ljava/lang/StringBuilder;

    const-string p1, "no 50 MP photo: "

    invoke-direct {p0, p1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p0, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Twin;->say(Ljava/lang/String;)V

    if-eqz v4, :cond_8

    invoke-virtual {v4}, Landroid/media/ImageReader;->close()V

    :cond_8
    const-string p0, "X96SB273"

    invoke-interface {v1, p0, p0}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    if-eqz v6, :cond_9

    sget-object p0, LX96Twin;->cur:LX96Twin;

    if-nez p0, :cond_9

    const-string p0, "no 50 MP photo"

    invoke-virtual {v6, v0, p0}, LX96Hold;->back(Landroid/hardware/camera2/CameraCaptureSession;Ljava/lang/String;)V

    :cond_9
    return-void
.end method

.method private gone()V
    .locals 4

    sget-object v0, LX96Twin;->LOCK:Ljava/lang/Object;

    monitor-enter v0

    :try_start_0
    iget-boolean v1, p0, LX96Twin;->left:Z

    if-eqz v1, :cond_0

    monitor-exit v0

    return-void

    :cond_0
    const/4 v1, 0x1

    iput-boolean v1, p0, LX96Twin;->over:Z

    iput-boolean v1, p0, LX96Twin;->left:Z

    iget-boolean v2, p0, LX96Twin;->closing:Z

    if-eqz v2, :cond_1

    sget-object v2, LX96Twin;->ours:Ljava/util/ArrayList;

    iget-object v3, p0, LX96Twin;->old:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {v2, v3}, Ljava/util/ArrayList;->remove(Ljava/lang/Object;)Z

    move-result v2

    if-nez v2, :cond_1

    goto :goto_0

    :cond_1
    const/4 v1, 0x0

    :goto_0
    invoke-virtual {v0}, Ljava/lang/Object;->notifyAll()V

    monitor-exit v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    if-eqz v1, :cond_2

    iget-object v0, p0, LX96Twin;->gcam:Landroid/hardware/camera2/params/SessionConfiguration;

    invoke-virtual {v0}, Landroid/hardware/camera2/params/SessionConfiguration;->getExecutor()Ljava/util/concurrent/Executor;

    move-result-object v0

    new-instance v1, LX96Twin$Told;

    iget-object v2, p0, LX96Twin;->gcam:Landroid/hardware/camera2/params/SessionConfiguration;

    invoke-virtual {v2}, Landroid/hardware/camera2/params/SessionConfiguration;->getStateCallback()Landroid/hardware/camera2/CameraCaptureSession$StateCallback;

    move-result-object v2

    iget-object p0, p0, LX96Twin;->old:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-direct {v1, v2, p0}, LX96Twin$Told;-><init>(Landroid/hardware/camera2/CameraCaptureSession$StateCallback;Landroid/hardware/camera2/CameraCaptureSession;)V

    invoke-interface {v0, v1}, Ljava/util/concurrent/Executor;->execute(Ljava/lang/Runnable;)V

    :cond_2
    return-void

    :catchall_0
    move-exception p0

    :try_start_1
    monitor-exit v0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    throw p0
.end method

.method private static keys()V
    .locals 5

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v1, "X96STOP282"

    invoke-virtual {v0, v1}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    if-eqz v0, :cond_0

    goto :goto_0

    :cond_0
    :try_start_0
    const-string v0, "android.hardware.vivocamera.VivoCameraManager"

    invoke-static {v0}, Ljava/lang/Class;->forName(Ljava/lang/String;)Ljava/lang/Class;

    move-result-object v0

    const-string v1, "getInstance"

    const/4 v2, 0x0

    new-array v3, v2, [Ljava/lang/Class;

    invoke-virtual {v0, v1, v3}, Ljava/lang/Class;->getMethod(Ljava/lang/String;[Ljava/lang/Class;)Ljava/lang/reflect/Method;

    move-result-object v1

    new-array v2, v2, [Ljava/lang/Object;

    const/4 v3, 0x0

    invoke-virtual {v1, v3, v2}, Ljava/lang/reflect/Method;->invoke(Ljava/lang/Object;[Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    const-string v2, "setValue"

    sget-object v3, Ljava/lang/Integer;->TYPE:Ljava/lang/Class;

    sget-object v4, Ljava/lang/Integer;->TYPE:Ljava/lang/Class;

    filled-new-array {v3, v4}, [Ljava/lang/Class;

    move-result-object v3

    invoke-virtual {v0, v2, v3}, Ljava/lang/Class;->getMethod(Ljava/lang/String;[Ljava/lang/Class;)Ljava/lang/reflect/Method;

    move-result-object v0

    const/4 v2, 0x1

    invoke-static {v2}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v3

    invoke-static {v2}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v4

    filled-new-array {v3, v4}, [Ljava/lang/Object;

    move-result-object v3

    invoke-virtual {v0, v1, v3}, Ljava/lang/reflect/Method;->invoke(Ljava/lang/Object;[Ljava/lang/Object;)Ljava/lang/Object;

    const/16 v3, 0x21

    invoke-static {v3}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v3

    const/4 v4, 0x2

    invoke-static {v4}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v4

    filled-new-array {v3, v4}, [Ljava/lang/Object;

    move-result-object v3

    invoke-virtual {v0, v1, v3}, Ljava/lang/reflect/Method;->invoke(Ljava/lang/Object;[Ljava/lang/Object;)Ljava/lang/Object;

    const/16 v3, 0x28

    invoke-static {v3}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v3

    invoke-static {v2}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v2

    filled-new-array {v3, v2}, [Ljava/lang/Object;

    move-result-object v2

    invoke-virtual {v0, v1, v2}, Ljava/lang/reflect/Method;->invoke(Ljava/lang/Object;[Ljava/lang/Object;)Ljava/lang/Object;
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "vivo keys: "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Twin;->say(Ljava/lang/String;)V

    :goto_0
    return-void
.end method

.method public static later()Z
    .locals 5

    sget-object v0, LX96Twin;->cur:LX96Twin;

    if-nez v0, :cond_0

    const/4 v0, 0x0

    return v0

    :cond_0
    sget-boolean v0, LX96Twin;->later:Z

    const/4 v1, 0x1

    if-nez v0, :cond_1

    sput-boolean v1, LX96Twin;->later:Z

    const-string v0, "other lens: after this photo"

    invoke-static {v0}, LX96Twin;->say(Ljava/lang/String;)V

    new-instance v0, Landroid/os/Handler;

    invoke-static {}, Landroid/os/Looper;->getMainLooper()Landroid/os/Looper;

    move-result-object v2

    invoke-direct {v0, v2}, Landroid/os/Handler;-><init>(Landroid/os/Looper;)V

    new-instance v2, LX96Twin$Later;

    const/4 v3, 0x0

    invoke-direct {v2, v3}, LX96Twin$Later;-><init>(LX96Twin-IA;)V

    const-wide/16 v3, 0x32

    invoke-virtual {v0, v2, v3, v4}, Landroid/os/Handler;->postDelayed(Ljava/lang/Runnable;J)Z

    :cond_1
    return v1
.end method

.method static leave()V
    .locals 1

    sget-object v0, LX96Twin;->cur:LX96Twin;

    if-eqz v0, :cond_0

    invoke-direct {v0}, LX96Twin;->gone()V

    :cond_0
    return-void
.end method

.method private static declared-synchronized lib()Z
    .locals 5

    const-string v0, "library: "

    const-class v1, LX96Twin;

    monitor-enter v1

    :try_start_0
    sget v2, LX96Twin;->there:I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_1

    const/4 v3, 0x1

    if-nez v2, :cond_0

    const/4 v2, -0x1

    :try_start_1
    sput v2, LX96Twin;->there:I

    const-string v2, "x96twin"

    invoke-static {v2}, Ljava/lang/System;->loadLibrary(Ljava/lang/String;)V

    sput v3, LX96Twin;->there:I
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    goto :goto_0

    :catchall_0
    move-exception v2

    :try_start_2
    invoke-static {v2}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v2

    new-instance v4, Ljava/lang/StringBuilder;

    invoke-direct {v4, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v4, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Twin;->say(Ljava/lang/String;)V

    :cond_0
    :goto_0
    sget v0, LX96Twin;->there:I
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    if-lez v0, :cond_1

    goto :goto_1

    :cond_1
    const/4 v3, 0x0

    :goto_1
    monitor-exit v1

    return v3

    :catchall_1
    move-exception v0

    :try_start_3
    monitor-exit v1
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_1

    throw v0
.end method

.method private static native make(J)J
.end method

.method private static now()J
    .locals 2

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v0

    return-wide v0
.end method

.method public static own(Landroid/hardware/camera2/CameraCaptureSession;)Z
    .locals 2

    sget-object v0, LX96Twin;->LOCK:Ljava/lang/Object;

    monitor-enter v0

    :try_start_0
    sget-object v1, LX96Twin;->ours:Ljava/util/ArrayList;

    invoke-virtual {v1, p0}, Ljava/util/ArrayList;->remove(Ljava/lang/Object;)Z

    move-result p0

    invoke-virtual {v0}, Ljava/lang/Object;->notifyAll()V

    monitor-exit v0

    return p0

    :catchall_0
    move-exception p0

    monitor-exit v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    throw p0
.end method

.method private static pause(J)V
    .locals 1

    sget-object v0, LX96Twin;->LOCK:Ljava/lang/Object;

    monitor-enter v0

    :try_start_0
    invoke-virtual {v0, p0, p1}, Ljava/lang/Object;->wait(J)V
    :try_end_0
    .catch Ljava/lang/InterruptedException; {:try_start_0 .. :try_end_0} :catch_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    goto :goto_0

    :catchall_0
    move-exception p0

    goto :goto_1

    :catch_0
    :goto_0
    :try_start_1
    monitor-exit v0

    return-void

    :goto_1
    monitor-exit v0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    throw p0
.end method

.method static plan(Landroid/hardware/camera2/params/SessionConfiguration;Landroid/hardware/camera2/CameraDevice;)V
    .locals 0

    sput-object p0, LX96Twin;->view:Landroid/hardware/camera2/params/SessionConfiguration;

    sput-object p1, LX96Twin;->device:Landroid/hardware/camera2/CameraDevice;

    if-eqz p0, :cond_0

    invoke-static {}, LX96Twin;->keys()V

    :cond_0
    return-void
.end method

.method static preparing()Z
    .locals 1

    sget-object v0, LX96Twin;->cur:LX96Twin;

    if-eqz v0, :cond_0

    iget-boolean v0, v0, LX96Twin;->sent:Z

    if-nez v0, :cond_0

    const/4 v0, 0x1

    return v0

    :cond_0
    const/4 v0, 0x0

    return v0
.end method

.method static quiet()J
    .locals 5

    sget-object v0, LX96Twin;->cur:LX96Twin;

    if-nez v0, :cond_0

    const-wide v0, 0x7fffffffffffffffL

    return-wide v0

    :cond_0
    invoke-static {}, LX96Twin;->now()J

    move-result-wide v1

    iget-wide v3, v0, LX96Twin;->last:J

    sub-long/2addr v1, v3

    return-wide v1
.end method

.method private static rest(J)V
    .locals 2

    const-wide/16 v0, 0x12c

    add-long/2addr p0, v0

    invoke-static {}, LX96Twin;->now()J

    move-result-wide v0

    sub-long/2addr p0, v0

    const-wide/16 v0, 0x0

    cmp-long v0, p0, v0

    if-lez v0, :cond_1

    sget-boolean v0, LX96Twin;->careful:Z

    if-nez v0, :cond_0

    const-string v0, "x2_wait300_on.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    if-eqz v0, :cond_1

    :cond_0
    invoke-static {p0, p1}, Landroid/os/SystemClock;->sleep(J)V

    :cond_1
    return-void
.end method

.method private static say(Ljava/lang/String;)V
    .locals 2

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "X200U_V3_0 "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    return-void
.end method

.method static surface()Landroid/view/Surface;
    .locals 7

    sget-object v0, LX96Twin;->next:Landroid/media/ImageReader;

    if-eqz v0, :cond_0

    invoke-virtual {v0}, Landroid/media/ImageReader;->close()V

    :cond_0
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v1, "X96ID"

    invoke-virtual {v0, v1}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Phone;->wide(Ljava/lang/String;)I

    move-result v1

    invoke-static {v0}, LX96Phone;->high(Ljava/lang/String;)I

    move-result v2

    const/4 v4, 0x4

    const-wide/32 v5, 0x1000000

    const/16 v3, 0x20

    invoke-static/range {v1 .. v6}, Landroid/media/ImageReader;->newInstance(IIIIJ)Landroid/media/ImageReader;

    move-result-object v0

    sput-object v0, LX96Twin;->next:Landroid/media/ImageReader;

    invoke-virtual {v0}, Landroid/media/ImageReader;->getSurface()Landroid/view/Surface;

    move-result-object v0

    return-object v0
.end method

.method private take()V
    .locals 20
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/lang/Exception;
        }
    .end annotation

    move-object/from16 v0, p0

    invoke-static {}, LX96Twin;->now()J

    move-result-wide v1

    sget-object v3, LX96Twin;->LOCK:Ljava/lang/Object;

    monitor-enter v3

    :try_start_0
    iget-boolean v4, v0, LX96Twin;->left:Z

    if-eqz v4, :cond_0

    monitor-exit v3

    return-void

    :cond_0
    const/4 v4, 0x1

    iput-boolean v4, v0, LX96Twin;->closing:Z

    sget-object v5, LX96Twin;->ours:Ljava/util/ArrayList;

    iget-object v6, v0, LX96Twin;->old:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {v5, v6}, Ljava/util/ArrayList;->add(Ljava/lang/Object;)Z

    monitor-exit v3
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_4

    iget-object v5, v0, LX96Twin;->old:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {v5}, Landroid/hardware/camera2/CameraCaptureSession;->close()V

    monitor-enter v3

    const-wide/16 v5, 0x9c4

    add-long/2addr v5, v1

    :goto_0
    :try_start_1
    sget-object v7, LX96Twin;->ours:Ljava/util/ArrayList;

    iget-object v8, v0, LX96Twin;->old:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {v7, v8}, Ljava/util/ArrayList;->contains(Ljava/lang/Object;)Z

    move-result v7

    const-wide/16 v8, 0x32

    if-eqz v7, :cond_1

    iget-boolean v7, v0, LX96Twin;->left:Z

    if-nez v7, :cond_1

    invoke-static {}, LX96Twin;->now()J

    move-result-wide v10

    cmp-long v7, v10, v5

    if-gez v7, :cond_1

    sget-object v7, LX96Twin;->LOCK:Ljava/lang/Object;

    invoke-virtual {v7, v8, v9}, Ljava/lang/Object;->wait(J)V

    goto :goto_0

    :cond_1
    monitor-exit v3
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_3

    invoke-static {v1, v2}, LX96Twin;->rest(J)V

    invoke-static {}, LX96Twin;->now()J

    move-result-wide v1

    iget-boolean v3, v0, LX96Twin;->left:Z

    if-eqz v3, :cond_2

    goto/16 :goto_a

    :cond_2
    invoke-static {}, LX96Twin;->keys()V

    new-instance v3, Landroid/hardware/camera2/params/SessionConfiguration;

    new-instance v5, Landroid/hardware/camera2/params/OutputConfiguration;

    iget-object v6, v0, LX96Twin;->reader:Landroid/media/ImageReader;

    invoke-virtual {v6}, Landroid/media/ImageReader;->getSurface()Landroid/view/Surface;

    move-result-object v6

    invoke-direct {v5, v6}, Landroid/hardware/camera2/params/OutputConfiguration;-><init>(Landroid/view/Surface;)V

    invoke-static {v5}, Ljava/util/Collections;->singletonList(Ljava/lang/Object;)Ljava/util/List;

    move-result-object v5

    const/4 v6, 0x0

    invoke-direct {v3, v6, v5, v0, v0}, Landroid/hardware/camera2/params/SessionConfiguration;-><init>(ILjava/util/List;Ljava/util/concurrent/Executor;Landroid/hardware/camera2/CameraCaptureSession$StateCallback;)V

    iget-object v5, v0, LX96Twin;->dev:Landroid/hardware/camera2/CameraDevice;

    invoke-virtual {v5, v4}, Landroid/hardware/camera2/CameraDevice;->createCaptureRequest(I)Landroid/hardware/camera2/CaptureRequest$Builder;

    move-result-object v5

    iget-object v6, v0, LX96Twin;->dev:Landroid/hardware/camera2/CameraDevice;

    invoke-static {v6, v5}, LX96Phone;->sensor(Landroid/hardware/camera2/CameraDevice;Landroid/hardware/camera2/CaptureRequest$Builder;)I

    invoke-virtual {v5}, Landroid/hardware/camera2/CaptureRequest$Builder;->build()Landroid/hardware/camera2/CaptureRequest;

    move-result-object v5

    invoke-virtual {v3, v5}, Landroid/hardware/camera2/params/SessionConfiguration;->setSessionParameters(Landroid/hardware/camera2/CaptureRequest;)V

    iget-object v5, v0, LX96Twin;->dev:Landroid/hardware/camera2/CameraDevice;

    invoke-virtual {v5, v3}, Landroid/hardware/camera2/CameraDevice;->createCaptureSession(Landroid/hardware/camera2/params/SessionConfiguration;)V

    sget-object v5, LX96Twin;->LOCK:Ljava/lang/Object;

    monitor-enter v5

    :try_start_2
    invoke-static {}, LX96Twin;->now()J

    move-result-wide v6

    const-wide/16 v10, 0x1f40

    add-long/2addr v6, v10

    :goto_1
    iget-object v3, v0, LX96Twin;->photo:Landroid/hardware/camera2/CameraCaptureSession;

    if-nez v3, :cond_3

    iget-boolean v3, v0, LX96Twin;->refused:Z

    if-nez v3, :cond_3

    iget-boolean v3, v0, LX96Twin;->left:Z

    if-nez v3, :cond_3

    invoke-static {}, LX96Twin;->now()J

    move-result-wide v10

    cmp-long v3, v10, v6

    if-gez v3, :cond_3

    sget-object v3, LX96Twin;->LOCK:Ljava/lang/Object;

    invoke-virtual {v3, v8, v9}, Ljava/lang/Object;->wait(J)V

    goto :goto_1

    :cond_3
    monitor-exit v5
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_2

    invoke-static {}, LX96Twin;->now()J

    move-result-wide v5

    iget-boolean v3, v0, LX96Twin;->left:Z

    if-eqz v3, :cond_4

    goto/16 :goto_a

    :cond_4
    iget-object v3, v0, LX96Twin;->photo:Landroid/hardware/camera2/CameraCaptureSession;

    if-nez v3, :cond_6

    new-instance v1, Ljava/lang/IllegalStateException;

    iget-boolean v0, v0, LX96Twin;->refused:Z

    if-eqz v0, :cond_5

    const-string v0, "refused"

    goto :goto_2

    :cond_5
    const-string v0, "no answer for 8 s"

    :goto_2
    invoke-direct {v1, v0}, Ljava/lang/IllegalStateException;-><init>(Ljava/lang/String;)V

    throw v1

    :cond_6
    const-class v3, Lacquire;

    monitor-enter v3

    :try_start_3
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v7

    iget-boolean v8, v0, LX96Twin;->over:Z

    if-nez v8, :cond_12

    const-string v8, "X96CB148"

    invoke-interface {v7, v8}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v8

    iget-object v9, v0, LX96Twin;->meta:LX96C;

    if-eq v8, v9, :cond_7

    goto/16 :goto_b

    :cond_7
    const-string v8, "X96S"

    iget-object v9, v0, LX96Twin;->photo:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-interface {v7, v8, v9}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    const-string v8, "X96SES272"

    iget-object v9, v0, LX96Twin;->photo:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-interface {v7, v8, v9}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    iget-object v7, v0, LX96Twin;->photo:Landroid/hardware/camera2/CameraCaptureSession;

    iget-object v8, v0, LX96Twin;->burst:Ljava/util/List;

    iget-object v9, v0, LX96Twin;->meta:LX96C;

    iget-object v10, v0, LX96Twin;->h:Landroid/os/Handler;

    invoke-virtual {v7, v8, v9, v10}, Landroid/hardware/camera2/CameraCaptureSession;->captureBurst(Ljava/util/List;Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;Landroid/os/Handler;)I

    monitor-exit v3
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_1

    invoke-static {}, LX96Twin;->now()J

    move-result-wide v7

    iput-wide v7, v0, LX96Twin;->last:J

    iput-boolean v4, v0, LX96Twin;->sent:Z

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v3

    const-string v7, "X96ZET"

    invoke-virtual {v3, v7}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v3

    instance-of v7, v3, Ljava/lang/Long;

    const-wide/16 v8, 0x0

    if-eqz v7, :cond_8

    check-cast v3, Ljava/lang/Long;

    invoke-virtual {v3}, Ljava/lang/Long;->longValue()J

    move-result-wide v10

    const-wide/32 v12, 0x3d090

    div-long/2addr v10, v12

    goto :goto_3

    :cond_8
    move-wide v10, v8

    :goto_3
    const-wide/16 v12, 0x3a98

    add-long/2addr v10, v12

    move-wide v12, v8

    :goto_4
    iget-boolean v3, v0, LX96Twin;->over:Z

    if-nez v3, :cond_d

    iget-boolean v3, v0, LX96Twin;->left:Z

    if-nez v3, :cond_d

    iget-object v3, v0, LX96Twin;->reader:Landroid/media/ImageReader;

    invoke-virtual {v3}, Landroid/media/ImageReader;->acquireNextImage()Landroid/media/Image;

    move-result-object v3

    if-nez v3, :cond_b

    invoke-static {}, LX96Twin;->now()J

    move-result-wide v14

    move v7, v4

    move-wide/from16 v16, v5

    iget-wide v4, v0, LX96Twin;->last:J

    sub-long/2addr v14, v4

    cmp-long v3, v14, v10

    if-lez v3, :cond_9

    new-instance v3, Ljava/lang/StringBuilder;

    const-string v4, "no frame for "

    invoke-direct {v3, v4}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v3, v10, v11}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v4, " ms"

    invoke-virtual {v3, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v3

    invoke-static {v3}, LX96Twin;->say(Ljava/lang/String;)V

    goto :goto_6

    :cond_9
    const-wide/16 v3, 0x3

    invoke-static {v3, v4}, LX96Twin;->pause(J)V

    :cond_a
    :goto_5
    move v4, v7

    move-wide/from16 v5, v16

    goto :goto_4

    :cond_b
    move v7, v4

    move-wide/from16 v16, v5

    invoke-static {}, LX96Twin;->now()J

    move-result-wide v4

    iput-wide v4, v0, LX96Twin;->last:J

    iget v4, v0, LX96Twin;->n:I

    add-int/lit8 v5, v4, 0x1

    iput v5, v0, LX96Twin;->n:I

    if-nez v4, :cond_c

    iget-wide v4, v0, LX96Twin;->last:J

    move-wide v12, v4

    :cond_c
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtimeNanos()J

    move-result-wide v4

    :try_start_4
    invoke-static {v3}, LX96Twin;->copy(Landroid/media/Image;)Landroid/media/Image;

    move-result-object v6
    :try_end_4
    .catchall {:try_start_4 .. :try_end_4} :catchall_0

    invoke-virtual {v3}, Landroid/media/Image;->close()V

    iget-wide v14, v0, LX96Twin;->copied:J

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtimeNanos()J

    move-result-wide v18

    sub-long v18, v18, v4

    add-long v14, v14, v18

    iput-wide v14, v0, LX96Twin;->copied:J

    if-eqz v6, :cond_a

    iget-object v3, v0, LX96Twin;->h:Landroid/os/Handler;

    new-instance v4, LX96Twin$Given;

    invoke-direct {v4, v0, v6}, LX96Twin$Given;-><init>(LX96Twin;Landroid/media/Image;)V

    invoke-virtual {v3, v4}, Landroid/os/Handler;->post(Ljava/lang/Runnable;)Z

    goto :goto_5

    :catchall_0
    move-exception v0

    invoke-virtual {v3}, Landroid/media/Image;->close()V

    throw v0

    :cond_d
    move v7, v4

    move-wide/from16 v16, v5

    :goto_6
    iget-wide v3, v0, LX96Twin;->t0:J

    sub-long/2addr v1, v3

    sub-long v5, v16, v3

    cmp-long v10, v12, v8

    if-nez v10, :cond_e

    const-string v3, "never"

    goto :goto_7

    :cond_e
    sub-long/2addr v12, v3

    new-instance v3, Ljava/lang/StringBuilder;

    invoke-direct {v3}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v3, v12, v13}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v3

    :goto_7
    iget v4, v0, LX96Twin;->n:I

    iget-object v10, v0, LX96Twin;->burst:Ljava/util/List;

    invoke-interface {v10}, Ljava/util/List;->size()I

    move-result v10

    iget-wide v11, v0, LX96Twin;->last:J

    iget-wide v13, v0, LX96Twin;->t0:J

    sub-long/2addr v11, v13

    iget v13, v0, LX96Twin;->n:I

    if-nez v13, :cond_f

    goto :goto_8

    :cond_f
    iget-wide v8, v0, LX96Twin;->copied:J

    int-to-long v13, v13

    div-long/2addr v8, v13

    const-wide/16 v13, 0x3e8

    div-long/2addr v8, v13

    :goto_8
    new-instance v13, Ljava/lang/StringBuilder;

    const-string v14, "50 MP photo: viewfinder closed after "

    invoke-direct {v13, v14}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v13, v1, v2}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v1, " ms, 50 MP session after "

    invoke-virtual {v13, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v13, v5, v6}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v1, ", first frame "

    invoke-virtual {v13, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v13, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v1, ", "

    invoke-virtual {v13, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v13, v4}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v1, " of "

    invoke-virtual {v13, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v13, v10}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v1, " frames after "

    invoke-virtual {v13, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v13, v11, v12}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v1, ", copied in "

    invoke-virtual {v13, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v13, v8, v9}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v1, " us each"

    invoke-virtual {v13, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v13}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    invoke-static {v1}, LX96Twin;->say(Ljava/lang/String;)V

    :goto_9
    iget-object v1, v0, LX96Twin;->reader:Landroid/media/ImageReader;

    invoke-virtual {v1}, Landroid/media/ImageReader;->acquireNextImage()Landroid/media/Image;

    move-result-object v1

    if-eqz v1, :cond_10

    invoke-virtual {v1}, Landroid/media/Image;->close()V

    goto :goto_9

    :cond_10
    iget v0, v0, LX96Twin;->n:I

    if-nez v0, :cond_11

    sput-boolean v7, LX96Twin;->careful:Z

    :cond_11
    :goto_a
    return-void

    :cond_12
    :goto_b
    :try_start_5
    monitor-exit v3

    return-void

    :catchall_1
    move-exception v0

    monitor-exit v3
    :try_end_5
    .catchall {:try_start_5 .. :try_end_5} :catchall_1

    throw v0

    :catchall_2
    move-exception v0

    :try_start_6
    monitor-exit v5
    :try_end_6
    .catchall {:try_start_6 .. :try_end_6} :catchall_2

    throw v0

    :catchall_3
    move-exception v0

    :try_start_7
    monitor-exit v3
    :try_end_7
    .catchall {:try_start_7 .. :try_end_7} :catchall_3

    throw v0

    :catchall_4
    move-exception v0

    :try_start_8
    monitor-exit v3
    :try_end_8
    .catchall {:try_start_8 .. :try_end_8} :catchall_4

    throw v0
.end method

.method static waited(J)J
    .locals 2

    sget-object v0, LX96Twin;->cur:LX96Twin;

    if-nez v0, :cond_0

    return-wide p0

    :cond_0
    const-wide/16 v0, 0x96

    invoke-static {p0, p1, v0, v1}, Ljava/lang/Math;->min(JJ)J

    move-result-wide p0

    return-wide p0
.end method

.method private static wake()V
    .locals 2

    sget-object v0, LX96Twin;->LOCK:Ljava/lang/Object;

    monitor-enter v0

    :try_start_0
    invoke-virtual {v0}, Ljava/lang/Object;->notifyAll()V

    monitor-exit v0

    return-void

    :catchall_0
    move-exception v1

    monitor-exit v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    throw v1
.end method

.method private static native wrap(JJ)Ljava/nio/ByteBuffer;
.end method


# virtual methods
.method public execute(Ljava/lang/Runnable;)V
    .locals 0

    iget-object p0, p0, LX96Twin;->h:Landroid/os/Handler;

    invoke-virtual {p0, p1}, Landroid/os/Handler;->post(Ljava/lang/Runnable;)Z

    return-void
.end method

.method public onClosed(Landroid/hardware/camera2/CameraCaptureSession;)V
    .locals 1

    sget-object v0, LX96Twin;->LOCK:Ljava/lang/Object;

    monitor-enter v0

    :try_start_0
    iput-object p1, p0, LX96Twin;->gone:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {v0}, Ljava/lang/Object;->notifyAll()V

    monitor-exit v0

    return-void

    :catchall_0
    move-exception p0

    monitor-exit v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    throw p0
.end method

.method public onConfigureFailed(Landroid/hardware/camera2/CameraCaptureSession;)V
    .locals 1

    sget-object p1, LX96Twin;->LOCK:Ljava/lang/Object;

    monitor-enter p1

    const/4 v0, 0x1

    :try_start_0
    iput-boolean v0, p0, LX96Twin;->refused:Z

    invoke-virtual {p1}, Ljava/lang/Object;->notifyAll()V

    monitor-exit p1

    return-void

    :catchall_0
    move-exception p0

    monitor-exit p1
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    throw p0
.end method

.method public onConfigured(Landroid/hardware/camera2/CameraCaptureSession;)V
    .locals 1

    sget-object v0, LX96Twin;->LOCK:Ljava/lang/Object;

    monitor-enter v0

    :try_start_0
    iput-object p1, p0, LX96Twin;->photo:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {v0}, Ljava/lang/Object;->notifyAll()V

    monitor-exit v0

    return-void

    :catchall_0
    move-exception p0

    monitor-exit v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    throw p0
.end method

.method public run()V
    .locals 7

    const/4 v0, -0x4

    invoke-static {v0}, Landroid/os/Process;->setThreadPriority(I)V

    const/4 v0, 0x1

    :try_start_0
    invoke-direct {p0}, LX96Twin;->take()V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    goto :goto_0

    :catchall_0
    move-exception v1

    sput-boolean v0, LX96Twin;->careful:Z

    invoke-static {v1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v1

    new-instance v2, Ljava/lang/StringBuilder;

    const-string v3, "50 MP session: "

    invoke-direct {v2, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    invoke-static {v1}, LX96Twin;->say(Ljava/lang/String;)V

    :goto_0
    invoke-static {}, LX96Twin;->now()J

    move-result-wide v1

    const-wide/16 v3, 0x2328

    add-long/2addr v1, v3

    const/4 v3, 0x0

    :goto_1
    if-nez v3, :cond_0

    iget-boolean v4, p0, LX96Twin;->stuck:Z

    if-nez v4, :cond_0

    invoke-static {}, LX96Twin;->now()J

    move-result-wide v4

    cmp-long v4, v4, v1

    if-gez v4, :cond_0

    :try_start_1
    invoke-direct {p0}, LX96Twin;->back()Z

    move-result v3
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_1

    goto :goto_1

    :catchall_1
    move-exception v4

    sput-boolean v0, LX96Twin;->careful:Z

    invoke-static {v4}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v4

    new-instance v5, Ljava/lang/StringBuilder;

    const-string v6, "viewfinder session: "

    invoke-direct {v5, v6}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v5, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v4

    invoke-static {v4}, LX96Twin;->say(Ljava/lang/String;)V

    const-wide/16 v4, 0x190

    invoke-static {v4, v5}, LX96Twin;->pause(J)V

    goto :goto_1

    :cond_0
    if-nez v3, :cond_2

    const-string v0, "the viewfinder did not come back"

    const/4 v1, 0x0

    invoke-direct {p0, v1, v0}, LX96Twin;->end(Landroid/hardware/camera2/CameraCaptureSession;Ljava/lang/String;)V

    new-instance v0, Landroid/os/Handler;

    invoke-static {}, Landroid/os/Looper;->getMainLooper()Landroid/os/Looper;

    move-result-object v2

    invoke-direct {v0, v2}, Landroid/os/Handler;-><init>(Landroid/os/Looper;)V

    new-instance v2, LX96Twin$Again;

    invoke-direct {v2, v1}, LX96Twin$Again;-><init>(LX96Twin-IA;)V

    iget-boolean p0, p0, LX96Twin;->stuck:Z

    if-eqz p0, :cond_1

    const-wide/16 v3, 0x64

    goto :goto_2

    :cond_1
    const-wide/16 v3, 0x5dc

    :goto_2
    invoke-virtual {v0, v2, v3, v4}, Landroid/os/Handler;->postDelayed(Ljava/lang/Runnable;J)Z

    :cond_2
    return-void
.end method
