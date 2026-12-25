.class public final LX96Hold;
.super Landroid/hardware/camera2/CameraCaptureSession;
.source "X96Hold.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/MemberClasses;
    value = {
        LX96Hold$Still;,
        LX96Hold$Fail;
    }
.end annotation


# static fields
.field private static final FIELDS:Ljava/util/HashMap;

.field private static volatile cur:LX96Hold;

.field private static volatile quick:Ljava/lang/Thread;

.field private static volatile seen:Ljava/lang/Object;


# instance fields
.field private beat:J

.field private clock:Landroid/os/Handler;

.field private come:I

.field private final frames:Ljava/util/ArrayList;

.field private got:I

.field private final held:Ljava/util/ArrayList;

.field private hold:Z

.field private last:[Ljava/lang/Object;

.field private mine:Ljava/lang/Object;

.field private nat:Z

.field private need:I

.field private ready:J

.field private final s:Landroid/hardware/camera2/CameraCaptureSession;

.field private seq:I

.field private shot:Ljava/lang/Object;

.field private skip:I

.field private slow:J

.field private final stills:Ljava/util/ArrayList;

.field private stopped:Z

.field private t0:J

.field private ticking:Z

.field private view:[Ljava/lang/Object;


# direct methods
.method static constructor <clinit>()V
    .locals 1

    new-instance v0, Ljava/util/HashMap;

    invoke-direct {v0}, Ljava/util/HashMap;-><init>()V

    sput-object v0, LX96Hold;->FIELDS:Ljava/util/HashMap;

    return-void
.end method

.method private constructor <init>(Landroid/hardware/camera2/CameraCaptureSession;)V
    .locals 1

    invoke-direct {p0}, Landroid/hardware/camera2/CameraCaptureSession;-><init>()V

    new-instance v0, Ljava/util/ArrayList;

    invoke-direct {v0}, Ljava/util/ArrayList;-><init>()V

    iput-object v0, p0, LX96Hold;->held:Ljava/util/ArrayList;

    new-instance v0, Ljava/util/ArrayList;

    invoke-direct {v0}, Ljava/util/ArrayList;-><init>()V

    iput-object v0, p0, LX96Hold;->stills:Ljava/util/ArrayList;

    new-instance v0, Ljava/util/ArrayList;

    invoke-direct {v0}, Ljava/util/ArrayList;-><init>()V

    iput-object v0, p0, LX96Hold;->frames:Ljava/util/ArrayList;

    const/high16 v0, 0x500000

    iput v0, p0, LX96Hold;->seq:I

    iput-object p1, p0, LX96Hold;->s:Landroid/hardware/camera2/CameraCaptureSession;

    return-void
.end method

.method private declared-synchronized add(Lpng;)V
    .locals 5

    const-string v0, "all "

    monitor-enter p0

    :try_start_0
    invoke-direct {p0}, LX96Hold;->open()Z

    move-result v1
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    if-nez v1, :cond_0

    monitor-exit p0

    return-void

    :cond_0
    :try_start_1
    invoke-static {}, LX96Hold;->now()J

    move-result-wide v1

    iput-wide v1, p0, LX96Hold;->beat:J

    iget v1, p0, LX96Hold;->got:I

    add-int/lit8 v1, v1, 0x1

    iput v1, p0, LX96Hold;->got:I

    iget-boolean v1, p0, LX96Hold;->nat:Z

    if-eqz v1, :cond_3

    iget v1, p0, LX96Hold;->skip:I

    if-ltz v1, :cond_1

    iget-object v1, p0, LX96Hold;->stills:Ljava/util/ArrayList;

    invoke-virtual {v1}, Ljava/util/ArrayList;->isEmpty()Z

    move-result v1

    if-nez v1, :cond_3

    :cond_1
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v1

    const-string v2, "X96CB148"

    invoke-virtual {v1, v2}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    instance-of v2, v1, LX96C;

    if-eqz v2, :cond_2

    check-cast v1, LX96C;

    iget-object v1, v1, LX96C;->full153:Ljava/util/concurrent/ConcurrentHashMap;

    invoke-virtual {p1}, Lpng;->d()J

    move-result-wide v2

    invoke-static {v2, v3}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v2

    invoke-virtual {v1, v2}, Ljava/util/concurrent/ConcurrentHashMap;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    goto :goto_0

    :cond_2
    const/4 v1, 0x0

    :goto_0
    if-eqz v1, :cond_3

    iget-object v2, p0, LX96Hold;->frames:Ljava/util/ArrayList;

    filled-new-array {p1, v1}, [Ljava/lang/Object;

    move-result-object p1

    invoke-virtual {v2, p1}, Ljava/util/ArrayList;->add(Ljava/lang/Object;)Z

    invoke-direct {p0}, LX96Hold;->pair()V

    :cond_3
    iget-boolean p1, p0, LX96Hold;->hold:Z

    if-eqz p1, :cond_4

    iget p1, p0, LX96Hold;->got:I

    iget v1, p0, LX96Hold;->come:I

    if-lt p1, v1, :cond_4

    iget-wide v1, p0, LX96Hold;->beat:J

    iget-wide v3, p0, LX96Hold;->t0:J

    sub-long/2addr v1, v3

    new-instance v3, Ljava/lang/StringBuilder;

    invoke-direct {v3, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v3, p1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p1, " frames are in after "

    invoke-virtual {v3, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v1, v2}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string p1, " ms"

    invoke-virtual {v3, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-direct {p0, p1}, LX96Hold;->free(Ljava/lang/String;)V

    :cond_4
    const-wide/16 v0, 0x0

    invoke-direct {p0, v0, v1}, LX96Hold;->done(J)V
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    monitor-exit p0

    return-void

    :catchall_0
    move-exception p1

    :try_start_2
    monitor-exit p0
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_0

    throw p1
.end method

.method static arm(Ljava/lang/Object;Ljava/util/List;)V
    .locals 2

    sget-object v0, LX96Hold;->cur:LX96Hold;

    if-eqz v0, :cond_0

    iget-object v1, v0, LX96Hold;->s:Landroid/hardware/camera2/CameraCaptureSession;

    if-ne v1, p0, :cond_0

    invoke-interface {p1}, Ljava/util/List;->size()I

    move-result p0

    invoke-direct {v0, p0}, LX96Hold;->begin(I)V

    :cond_0
    return-void
.end method

.method private declared-synchronized begin(I)V
    .locals 13

    const-string v0, "X96_471 50 MP burst alone with the camera: "

    const-string v1, "X96_471 burst goes the old way: "

    monitor-enter p0

    :try_start_0
    iget-object v2, p0, LX96Hold;->shot:Ljava/lang/Object;

    if-eqz v2, :cond_0

    const-string v2, "next photo"

    invoke-direct {p0, v2}, LX96Hold;->end(Ljava/lang/String;)V

    :cond_0
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v2

    const-string v3, "X96GEN150"

    invoke-interface {v2, v3}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v3

    const-string v4, "X96M358"

    invoke-interface {v2, v4}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v4

    const-string v5, "X96N"

    invoke-interface {v2, v5}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v5

    const-string v6, "X96ZET"

    invoke-interface {v2, v6}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v6

    const-string v7, "X96H"

    invoke-interface {v2, v7}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v7

    if-eqz v3, :cond_9

    instance-of v8, v4, Ljava/lang/Integer;

    if-eqz v8, :cond_9

    instance-of v8, v5, Ljava/lang/Integer;

    if-eqz v8, :cond_9

    instance-of v8, v7, Landroid/os/Handler;

    if-eqz v8, :cond_9

    const-string v8, "order"

    invoke-static {v8}, LX96Hold;->off(Ljava/lang/String;)Z

    move-result v8

    if-eqz v8, :cond_1

    goto/16 :goto_5

    :cond_1
    instance-of v8, v6, Ljava/lang/Long;

    if-eqz v8, :cond_2

    check-cast v6, Ljava/lang/Long;

    invoke-virtual {v6}, Ljava/lang/Long;->longValue()J

    move-result-wide v8

    const-wide/32 v10, 0xf4240

    div-long/2addr v8, v10

    goto :goto_0

    :cond_2
    const-wide/16 v8, 0x0

    :goto_0
    sget v6, Lmod/what_now;->GetMode:I

    const-wide/16 v10, 0x1f4

    cmp-long v10, v8, v10

    if-gtz v10, :cond_8

    const/4 v10, 0x1

    if-eqz v6, :cond_3

    if-eq v6, v10, :cond_3

    const/4 v11, 0x7

    if-eq v6, v11, :cond_3

    goto/16 :goto_4

    :cond_3
    check-cast v4, Ljava/lang/Integer;

    invoke-virtual {v4}, Ljava/lang/Integer;->intValue()I

    move-result v4

    iput v4, p0, LX96Hold;->need:I

    check-cast v7, Landroid/os/Handler;

    iput-object v7, p0, LX96Hold;->clock:Landroid/os/Handler;

    const-string v4, "X96UREQ189"

    invoke-interface {v2, v4}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v4

    const/4 v6, 0x0

    if-nez v4, :cond_4

    const-string v4, "native"

    invoke-static {v4}, LX96Hold;->off(Ljava/lang/String;)Z

    move-result v4

    if-nez v4, :cond_4

    move v4, v10

    goto :goto_1

    :cond_4
    move v4, v6

    :goto_1
    iput-boolean v4, p0, LX96Hold;->nat:Z

    iget-object v4, p0, LX96Hold;->last:[Ljava/lang/Object;

    if-nez v4, :cond_5

    move v4, v10

    goto :goto_2

    :cond_5
    move v4, v6

    :goto_2
    iput-boolean v4, p0, LX96Hold;->stopped:Z

    const/4 v4, 0x0

    iput-object v4, p0, LX96Hold;->view:[Ljava/lang/Object;

    iput v6, p0, LX96Hold;->got:I

    const/4 v4, -0x1

    iput v4, p0, LX96Hold;->skip:I

    iget-object v4, p0, LX96Hold;->held:Ljava/util/ArrayList;

    invoke-virtual {v4}, Ljava/util/ArrayList;->clear()V

    iget-object v4, p0, LX96Hold;->stills:Ljava/util/ArrayList;

    invoke-virtual {v4}, Ljava/util/ArrayList;->clear()V

    iget-object v4, p0, LX96Hold;->frames:Ljava/util/ArrayList;

    invoke-virtual {v4}, Ljava/util/ArrayList;->clear()V

    invoke-static {}, LX96Hold;->now()J

    move-result-wide v11

    iput-wide v11, p0, LX96Hold;->beat:J

    iput-wide v11, p0, LX96Hold;->t0:J

    const-wide/16 v11, 0x3

    mul-long/2addr v8, v11

    iput-wide v8, p0, LX96Hold;->slow:J

    iget-boolean v4, p0, LX96Hold;->ticking:Z

    if-nez v4, :cond_6

    iget-object v4, p0, LX96Hold;->clock:Landroid/os/Handler;

    const-wide/16 v7, 0x64

    invoke-virtual {v4, p0, v7, v8}, Landroid/os/Handler;->postDelayed(Ljava/lang/Runnable;J)Z

    move-result v4

    iput-boolean v4, p0, LX96Hold;->ticking:Z
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    if-nez v4, :cond_6

    monitor-exit p0

    return-void

    :cond_6
    :try_start_1
    iget-object v4, p0, LX96Hold;->s:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {v4}, Landroid/hardware/camera2/CameraCaptureSession;->stopRepeating()V

    iput-boolean v10, p0, LX96Hold;->hold:Z

    iput-object v3, p0, LX96Hold;->mine:Ljava/lang/Object;

    iput-object v3, p0, LX96Hold;->shot:Ljava/lang/Object;

    check-cast v5, Ljava/lang/Integer;

    invoke-virtual {v5}, Ljava/lang/Integer;->intValue()I

    move-result v3

    iget v4, p0, LX96Hold;->need:I

    sub-int/2addr v4, p1

    invoke-static {v6, v4}, Ljava/lang/Math;->max(II)I

    move-result v4

    invoke-static {v3, v4}, Ljava/lang/Math;->min(II)I

    move-result v3

    const-string v4, "X96N"

    invoke-static {v3}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v5

    invoke-interface {v2, v4, v5}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    iget v2, p0, LX96Hold;->need:I

    add-int/2addr v3, p1

    invoke-static {v2, v3}, Ljava/lang/Math;->min(II)I

    move-result v2

    iput v2, p0, LX96Hold;->come:I

    iget v2, p0, LX96Hold;->need:I

    iget-boolean v3, p0, LX96Hold;->nat:Z

    if-eqz v3, :cond_7

    const-string v3, ", its stills get our frames"

    goto :goto_3

    :cond_7
    const-string v3, ""

    :goto_3
    new-instance v4, Ljava/lang/StringBuilder;

    invoke-direct {v4, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v4, v2}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " frames, "

    invoke-virtual {v4, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, p1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p1, " at once; viewfinder stopped, GCam\'s requests wait"

    invoke-virtual {v4, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-static {p1}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    goto :goto_6

    :cond_8
    :goto_4
    monitor-exit p0

    return-void

    :cond_9
    :goto_5
    monitor-exit p0

    return-void

    :catchall_0
    move-exception p1

    :try_start_2
    invoke-static {p1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p1

    new-instance v0, Ljava/lang/StringBuilder;

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-static {p1}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    :goto_6
    monitor-exit p0

    return-void

    :catchall_1
    move-exception p1

    :try_start_3
    monitor-exit p0
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_1

    throw p1
.end method

.method private done(J)V
    .locals 4

    iget-boolean v0, p0, LX96Hold;->hold:Z

    if-nez v0, :cond_1

    iget-object v0, p0, LX96Hold;->stills:Ljava/util/ArrayList;

    invoke-virtual {v0}, Ljava/util/ArrayList;->isEmpty()Z

    move-result v0

    if-eqz v0, :cond_1

    iget v0, p0, LX96Hold;->skip:I

    if-gez v0, :cond_0

    iget-boolean v0, p0, LX96Hold;->nat:Z

    if-eqz v0, :cond_0

    const-wide/16 v0, 0xbb8

    iget-wide v2, p0, LX96Hold;->slow:J

    add-long/2addr v2, v0

    cmp-long p1, p1, v2

    if-lez p1, :cond_1

    :cond_0
    iget-object p1, p0, LX96Hold;->frames:Ljava/util/ArrayList;

    invoke-virtual {p1}, Ljava/util/ArrayList;->clear()V

    const/4 p1, 0x0

    iput-object p1, p0, LX96Hold;->shot:Ljava/lang/Object;

    :cond_1
    return-void
.end method

.method private drop()V
    .locals 1

    const/4 v0, 0x0

    iput-boolean v0, p0, LX96Hold;->hold:Z

    const/4 v0, 0x0

    iput-object v0, p0, LX96Hold;->last:[Ljava/lang/Object;

    iput-object v0, p0, LX96Hold;->view:[Ljava/lang/Object;

    iput-object v0, p0, LX96Hold;->shot:Ljava/lang/Object;

    iget-object v0, p0, LX96Hold;->held:Ljava/util/ArrayList;

    invoke-virtual {v0}, Ljava/util/ArrayList;->clear()V

    iget-object v0, p0, LX96Hold;->stills:Ljava/util/ArrayList;

    invoke-virtual {v0}, Ljava/util/ArrayList;->clear()V

    iget-object p0, p0, LX96Hold;->frames:Ljava/util/ArrayList;

    invoke-virtual {p0}, Ljava/util/ArrayList;->clear()V

    return-void
.end method

.method private end(Ljava/lang/String;)V
    .locals 1

    iget-boolean v0, p0, LX96Hold;->hold:Z

    if-eqz v0, :cond_0

    invoke-direct {p0, p1}, LX96Hold;->free(Ljava/lang/String;)V

    :cond_0
    iget-object v0, p0, LX96Hold;->stills:Ljava/util/ArrayList;

    invoke-virtual {v0}, Ljava/util/ArrayList;->isEmpty()Z

    move-result v0

    if-nez v0, :cond_1

    invoke-direct {p0, p1}, LX96Hold;->rest(Ljava/lang/String;)V

    :cond_1
    iget-object p1, p0, LX96Hold;->frames:Ljava/util/ArrayList;

    invoke-virtual {p1}, Ljava/util/ArrayList;->clear()V

    const/4 p1, 0x0

    iput-object p1, p0, LX96Hold;->shot:Ljava/lang/Object;

    return-void
.end method

.method static fast(Z)V
    .locals 0

    if-eqz p0, :cond_0

    invoke-static {}, Ljava/lang/Thread;->currentThread()Ljava/lang/Thread;

    move-result-object p0

    goto :goto_0

    :cond_0
    const/4 p0, 0x0

    :goto_0
    sput-object p0, LX96Hold;->quick:Ljava/lang/Thread;

    return-void
.end method

.method static field(Ljava/lang/Class;Ljava/lang/String;)Ljava/lang/reflect/Field;
    .locals 3
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/lang/Exception;
        }
    .end annotation

    sget-object v0, LX96Hold;->FIELDS:Ljava/util/HashMap;

    monitor-enter v0

    :try_start_0
    invoke-virtual {p0}, Ljava/lang/Class;->getName()Ljava/lang/String;

    move-result-object v1

    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v2, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v1, "."

    invoke-virtual {v2, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    invoke-virtual {v0, v1}, Ljava/util/HashMap;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    check-cast v2, Ljava/lang/reflect/Field;

    if-nez v2, :cond_0

    invoke-virtual {p0, p1}, Ljava/lang/Class;->getDeclaredField(Ljava/lang/String;)Ljava/lang/reflect/Field;

    move-result-object v2

    const/4 p0, 0x1

    invoke-virtual {v2, p0}, Ljava/lang/reflect/Field;->setAccessible(Z)V

    invoke-virtual {v0, v1, v2}, Ljava/util/HashMap;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    :cond_0
    monitor-exit v0

    return-object v2

    :catchall_0
    move-exception p0

    monitor-exit v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    throw p0
.end method

.method static frame(Lpng;)V
    .locals 1

    sget-object v0, LX96Hold;->cur:LX96Hold;

    if-eqz v0, :cond_0

    invoke-direct {v0, p0}, LX96Hold;->add(Lpng;)V

    :cond_0
    return-void
.end method

.method private free(Ljava/lang/String;)V
    .locals 6

    const/4 v0, 0x0

    iput-boolean v0, p0, LX96Hold;->hold:Z

    iget-object v1, p0, LX96Hold;->view:[Ljava/lang/Object;

    const/4 v2, 0x0

    if-eqz v1, :cond_0

    goto :goto_0

    :cond_0
    iget-boolean v1, p0, LX96Hold;->stopped:Z

    if-eqz v1, :cond_1

    move-object v1, v2

    goto :goto_0

    :cond_1
    iget-object v1, p0, LX96Hold;->last:[Ljava/lang/Object;

    :goto_0
    iput-object v2, p0, LX96Hold;->view:[Ljava/lang/Object;

    iput-object v1, p0, LX96Hold;->last:[Ljava/lang/Object;

    iget-object v2, p0, LX96Hold;->held:Ljava/util/ArrayList;

    invoke-virtual {v2}, Ljava/util/ArrayList;->toArray()[Ljava/lang/Object;

    move-result-object v2

    iget-object v3, p0, LX96Hold;->held:Ljava/util/ArrayList;

    invoke-virtual {v3}, Ljava/util/ArrayList;->clear()V

    move v3, v0

    :goto_1
    array-length v4, v2

    if-ge v3, v4, :cond_2

    aget-object v4, v2, v3

    check-cast v4, [Ljava/lang/Object;

    invoke-direct {p0, v4}, LX96Hold;->send([Ljava/lang/Object;)V

    add-int/lit8 v3, v3, 0x1

    goto :goto_1

    :cond_2
    if-eqz v1, :cond_3

    :try_start_0
    iget-object v3, p0, LX96Hold;->s:Landroid/hardware/camera2/CameraCaptureSession;

    aget-object v0, v1, v0

    check-cast v0, Landroid/hardware/camera2/CaptureRequest;

    const/4 v4, 0x1

    aget-object v4, v1, v4

    check-cast v4, Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;

    const/4 v5, 0x2

    aget-object v5, v1, v5

    check-cast v5, Landroid/os/Handler;

    invoke-virtual {v3, v0, v4, v5}, Landroid/hardware/camera2/CameraCaptureSession;->setRepeatingRequest(Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;Landroid/os/Handler;)I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    goto :goto_2

    :catchall_0
    move-exception v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v3, Ljava/lang/StringBuilder;

    const-string v4, "X96_471 viewfinder: "

    invoke-direct {v3, v4}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_3
    :goto_2
    if-eqz v1, :cond_4

    const-string v0, ": viewfinder back"

    goto :goto_3

    :cond_4
    const-string v0, ": no viewfinder wanted"

    :goto_3
    array-length v1, v2

    const-string v3, ", "

    const-string v4, ""

    if-lez v1, :cond_5

    array-length v1, v2

    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, v1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v1, " request(s) of GCam sent"

    invoke-virtual {v2, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    goto :goto_4

    :cond_5
    move-object v1, v4

    :goto_4
    iget-object v2, p0, LX96Hold;->stills:Ljava/util/ArrayList;

    invoke-virtual {v2}, Ljava/util/ArrayList;->isEmpty()Z

    move-result v2

    if-eqz v2, :cond_6

    goto :goto_5

    :cond_6
    iget-object p0, p0, LX96Hold;->stills:Ljava/util/ArrayList;

    invoke-virtual {p0}, Ljava/util/ArrayList;->size()I

    move-result p0

    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, " still(s) of GCam open"

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v4

    :goto_5
    new-instance p0, Ljava/lang/StringBuilder;

    const-string v2, "X96_471 "

    invoke-direct {p0, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    return-void
.end method

.method private static gen()Ljava/lang/Object;
    .locals 2

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v1, "X96GEN150"

    invoke-virtual {v0, v1}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    return-object v0
.end method

.method static in(Ljava/lang/Object;)V
    .locals 3

    :try_start_0
    move-object v0, p0

    check-cast v0, Lpmw;

    iget-object v0, v0, Lpmw;->a:Landroid/hardware/camera2/CameraCaptureSession;

    instance-of v1, v0, LX96Hold;

    if-nez v1, :cond_1

    invoke-static {}, Lacquire;->on()Z

    move-result v1

    if-eqz v1, :cond_1

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v1

    const-string v2, "X96S"

    invoke-virtual {v1, v2}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    if-ne v0, v1, :cond_1

    const-string v1, "order"

    invoke-static {v1}, LX96Hold;->off(Ljava/lang/String;)Z

    move-result v1

    if-eqz v1, :cond_0

    goto :goto_0

    :cond_0
    new-instance v1, LX96Hold;

    invoke-direct {v1, v0}, LX96Hold;-><init>(Landroid/hardware/camera2/CameraCaptureSession;)V

    const-class v0, Lpmw;

    const-string v2, "a"

    invoke-static {v0, v2}, LX96Hold;->field(Ljava/lang/Class;Ljava/lang/String;)Ljava/lang/reflect/Field;

    move-result-object v0

    invoke-virtual {v0, p0, v1}, Ljava/lang/reflect/Field;->set(Ljava/lang/Object;Ljava/lang/Object;)V

    sput-object v1, LX96Hold;->cur:LX96Hold;

    const-string p0, "X96_471 GCam\'s requests go through our stand-in for this session"

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "X96_471 stand-in not possible: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_1
    :goto_0
    return-void
.end method

.method private static now()J
    .locals 2

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v0

    return-wide v0
.end method

.method private static off(Ljava/lang/String;)Z
    .locals 2

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "x96_"

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, "471_off.txt"

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result p0

    return p0
.end method

.method private static on(Ljava/lang/Object;)Z
    .locals 1

    instance-of v0, p0, Ljava/lang/Integer;

    if-eqz v0, :cond_0

    check-cast p0, Ljava/lang/Integer;

    invoke-virtual {p0}, Ljava/lang/Integer;->intValue()I

    move-result p0

    if-eqz p0, :cond_0

    const/4 p0, 0x1

    return p0

    :cond_0
    const/4 p0, 0x0

    return p0
.end method

.method private open()Z
    .locals 2

    iget-object v0, p0, LX96Hold;->shot:Ljava/lang/Object;

    if-eqz v0, :cond_0

    invoke-static {}, LX96Hold;->gen()Ljava/lang/Object;

    move-result-object v1

    if-eq v0, v1, :cond_0

    const-string v0, "photo over"

    invoke-direct {p0, v0}, LX96Hold;->end(Ljava/lang/String;)V

    :cond_0
    iget-object p0, p0, LX96Hold;->shot:Ljava/lang/Object;

    if-eqz p0, :cond_1

    const/4 p0, 0x1

    return p0

    :cond_1
    const/4 p0, 0x0

    return p0
.end method

.method private pair()V
    .locals 7

    :goto_0
    iget v0, p0, LX96Hold;->skip:I

    if-ltz v0, :cond_1

    iget-object v0, p0, LX96Hold;->stills:Ljava/util/ArrayList;

    invoke-virtual {v0}, Ljava/util/ArrayList;->isEmpty()Z

    move-result v0

    if-nez v0, :cond_1

    iget-object v0, p0, LX96Hold;->frames:Ljava/util/ArrayList;

    invoke-virtual {v0}, Ljava/util/ArrayList;->isEmpty()Z

    move-result v0

    if-nez v0, :cond_1

    iget-object v0, p0, LX96Hold;->frames:Ljava/util/ArrayList;

    const/4 v1, 0x0

    invoke-virtual {v0, v1}, Ljava/util/ArrayList;->remove(I)Ljava/lang/Object;

    move-result-object v0

    check-cast v0, [Ljava/lang/Object;

    iget v2, p0, LX96Hold;->skip:I

    if-lez v2, :cond_0

    add-int/lit8 v2, v2, -0x1

    iput v2, p0, LX96Hold;->skip:I

    goto :goto_0

    :cond_0
    iget-object v2, p0, LX96Hold;->stills:Ljava/util/ArrayList;

    invoke-virtual {v2, v1}, Ljava/util/ArrayList;->remove(I)Ljava/lang/Object;

    move-result-object v2

    check-cast v2, LX96Hold$Still;

    aget-object v1, v0, v1

    check-cast v1, Lpng;

    iput-object v1, v2, LX96Hold$Still;->p:Lpng;

    const/4 v1, 0x1

    aget-object v0, v0, v1

    check-cast v0, Landroid/hardware/camera2/TotalCaptureResult;

    iput-object v0, v2, LX96Hold$Still;->r:Landroid/hardware/camera2/TotalCaptureResult;

    sget-object v0, LX96Hold;->seen:Ljava/lang/Object;

    iput-object v0, v2, LX96Hold$Still;->v:Ljava/lang/Object;

    iget-object v0, v2, LX96Hold$Still;->h:Landroid/os/Handler;

    iget-wide v3, p0, LX96Hold;->ready:J

    invoke-static {}, LX96Hold;->now()J

    move-result-wide v5

    sub-long/2addr v3, v5

    const-wide/16 v5, 0x0

    invoke-static {v5, v6, v3, v4}, Ljava/lang/Math;->max(JJ)J

    move-result-wide v3

    invoke-virtual {v0, v2, v3, v4}, Landroid/os/Handler;->postDelayed(Ljava/lang/Runnable;J)Z

    goto :goto_0

    :cond_1
    return-void
.end method

.method static polls()I
    .locals 2

    sget-object v0, LX96Hold;->quick:Ljava/lang/Thread;

    invoke-static {}, Ljava/lang/Thread;->currentThread()Ljava/lang/Thread;

    move-result-object v1

    if-ne v0, v1, :cond_0

    const-string v0, "fast"

    invoke-static {v0}, LX96Hold;->off(Ljava/lang/String;)Z

    move-result v0

    if-nez v0, :cond_0

    const/4 v0, 0x0

    return v0

    :cond_0
    const/16 v0, 0xa

    return v0
.end method

.method private rest(Ljava/lang/String;)V
    .locals 6

    iget-object v0, p0, LX96Hold;->stills:Ljava/util/ArrayList;

    invoke-virtual {v0}, Ljava/util/ArrayList;->toArray()[Ljava/lang/Object;

    move-result-object v0

    iget-object v1, p0, LX96Hold;->stills:Ljava/util/ArrayList;

    invoke-virtual {v1}, Ljava/util/ArrayList;->clear()V

    new-instance v1, Ljava/util/ArrayList;

    invoke-direct {v1}, Ljava/util/ArrayList;-><init>()V

    const/4 v2, 0x0

    move v3, v2

    :goto_0
    array-length v4, v0

    if-ge v3, v4, :cond_0

    aget-object v4, v0, v3

    check-cast v4, LX96Hold$Still;

    iget-object v4, v4, LX96Hold$Still;->q:Landroid/hardware/camera2/CaptureRequest;

    invoke-virtual {v1, v4}, Ljava/util/ArrayList;->add(Ljava/lang/Object;)Z

    add-int/lit8 v3, v3, 0x1

    goto :goto_0

    :cond_0
    array-length v3, v0

    new-instance v4, Ljava/lang/StringBuilder;

    const-string v5, "X96_471 "

    invoke-direct {v4, v5}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v4, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p1, ": "

    invoke-virtual {v4, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v3}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p1, " still(s) of GCam go to the camera"

    invoke-virtual {v4, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-static {p1}, Lacquire;->lg(Ljava/lang/String;)V

    aget-object p1, v0, v2

    check-cast p1, LX96Hold$Still;

    iget-object p1, p1, LX96Hold$Still;->c:Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;

    aget-object v0, v0, v2

    check-cast v0, LX96Hold$Still;

    iget-object v0, v0, LX96Hold$Still;->h:Landroid/os/Handler;

    filled-new-array {v1, p1, v0}, [Ljava/lang/Object;

    move-result-object p1

    invoke-direct {p0, p1}, LX96Hold;->send([Ljava/lang/Object;)V

    return-void
.end method

.method private send([Ljava/lang/Object;)V
    .locals 6

    const/4 v0, 0x0

    const/4 v1, 0x1

    const/4 v2, 0x2

    :try_start_0
    aget-object v3, p1, v0

    instance-of v4, v3, Ljava/util/List;

    if-eqz v4, :cond_0

    iget-object p0, p0, LX96Hold;->s:Landroid/hardware/camera2/CameraCaptureSession;

    check-cast v3, Ljava/util/List;

    aget-object v4, p1, v1

    check-cast v4, Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;

    aget-object v5, p1, v2

    check-cast v5, Landroid/os/Handler;

    invoke-virtual {p0, v3, v4, v5}, Landroid/hardware/camera2/CameraCaptureSession;->captureBurst(Ljava/util/List;Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;Landroid/os/Handler;)I

    return-void

    :cond_0
    iget-object p0, p0, LX96Hold;->s:Landroid/hardware/camera2/CameraCaptureSession;

    check-cast v3, Landroid/hardware/camera2/CaptureRequest;

    aget-object v4, p1, v1

    check-cast v4, Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;

    aget-object v5, p1, v2

    check-cast v5, Landroid/os/Handler;

    invoke-virtual {p0, v3, v4, v5}, Landroid/hardware/camera2/CameraCaptureSession;->capture(Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;Landroid/os/Handler;)I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v3, Ljava/lang/StringBuilder;

    const-string v4, "X96_471 GCam\'s request not taken: "

    invoke-direct {v3, v4}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v3, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    new-instance p0, Ljava/util/ArrayList;

    invoke-direct {p0}, Ljava/util/ArrayList;-><init>()V

    aget-object v0, p1, v0

    instance-of v3, v0, Ljava/util/List;

    if-eqz v3, :cond_1

    check-cast v0, Ljava/util/List;

    invoke-virtual {p0, v0}, Ljava/util/ArrayList;->addAll(Ljava/util/Collection;)Z

    goto :goto_0

    :cond_1
    invoke-virtual {p0, v0}, Ljava/util/ArrayList;->add(Ljava/lang/Object;)Z

    :goto_0
    aget-object v0, p1, v2

    check-cast v0, Landroid/os/Handler;

    new-instance v2, LX96Hold$Fail;

    aget-object p1, p1, v1

    invoke-direct {v2, p1, p0}, LX96Hold$Fail;-><init>(Ljava/lang/Object;Ljava/util/List;)V

    invoke-virtual {v0, v2}, Landroid/os/Handler;->post(Ljava/lang/Runnable;)Z

    return-void
.end method

.method static slow()Z
    .locals 2

    sget-object v0, LX96Hold;->cur:LX96Hold;

    invoke-static {}, Lacquire;->he()Z

    move-result v1

    if-eqz v1, :cond_1

    if-eqz v0, :cond_0

    iget-object v0, v0, LX96Hold;->mine:Ljava/lang/Object;

    if-eqz v0, :cond_0

    invoke-static {}, LX96Hold;->gen()Ljava/lang/Object;

    move-result-object v1

    if-eq v0, v1, :cond_1

    :cond_0
    const/4 v0, 0x1

    return v0

    :cond_1
    const/4 v0, 0x0

    return v0
.end method

.method private split(Ljava/util/List;Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;Landroid/os/Handler;)Z
    .locals 9

    const/4 v0, 0x0

    if-eqz p3, :cond_5

    :try_start_0
    invoke-interface {p1}, Ljava/util/List;->isEmpty()Z

    move-result v1

    if-nez v1, :cond_5

    invoke-interface {p1}, Ljava/util/List;->size()I

    move-result v1

    iget v2, p0, LX96Hold;->need:I

    if-gt v1, v2, :cond_5

    instance-of v1, p2, Lpmv;

    if-nez v1, :cond_0

    goto/16 :goto_2

    :cond_0
    const-class v1, Lpmv;

    const-string v2, "a"

    invoke-static {v1, v2}, LX96Hold;->field(Ljava/lang/Class;Ljava/lang/String;)Ljava/lang/reflect/Field;

    move-result-object v1

    invoke-virtual {v1, p2}, Ljava/lang/reflect/Field;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    check-cast v1, Lpll;

    new-instance v2, Ljava/util/ArrayList;

    invoke-direct {v2}, Ljava/util/ArrayList;-><init>()V

    move v3, v0

    :goto_0
    invoke-interface {p1}, Ljava/util/List;->size()I

    move-result v4

    const/4 v5, 0x1

    if-ge v3, v4, :cond_4

    invoke-interface {p1, v3}, Ljava/util/List;->get(I)Ljava/lang/Object;

    move-result-object v4

    check-cast v4, Landroid/hardware/camera2/CaptureRequest;

    sget-object v6, Landroid/hardware/camera2/CaptureRequest;->CONTROL_CAPTURE_INTENT:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-virtual {v4, v6}, Landroid/hardware/camera2/CaptureRequest;->get(Landroid/hardware/camera2/CaptureRequest$Key;)Ljava/lang/Object;

    move-result-object v6

    sget-object v7, Landroid/hardware/camera2/CaptureRequest;->CONTROL_AE_MODE:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-virtual {v4, v7}, Landroid/hardware/camera2/CaptureRequest;->get(Landroid/hardware/camera2/CaptureRequest$Key;)Ljava/lang/Object;

    move-result-object v7

    instance-of v8, v6, Ljava/lang/Integer;

    if-eqz v8, :cond_3

    check-cast v6, Ljava/lang/Integer;

    invoke-virtual {v6}, Ljava/lang/Integer;->intValue()I

    move-result v6

    const/4 v8, 0x2

    or-int/2addr v6, v8

    if-ne v6, v8, :cond_3

    sget-object v6, Landroid/hardware/camera2/CaptureRequest;->CONTROL_AF_TRIGGER:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-virtual {v4, v6}, Landroid/hardware/camera2/CaptureRequest;->get(Landroid/hardware/camera2/CaptureRequest$Key;)Ljava/lang/Object;

    move-result-object v6

    invoke-static {v6}, LX96Hold;->on(Ljava/lang/Object;)Z

    move-result v6

    if-nez v6, :cond_3

    sget-object v6, Landroid/hardware/camera2/CaptureRequest;->CONTROL_AE_PRECAPTURE_TRIGGER:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-virtual {v4, v6}, Landroid/hardware/camera2/CaptureRequest;->get(Landroid/hardware/camera2/CaptureRequest$Key;)Ljava/lang/Object;

    move-result-object v6

    invoke-static {v6}, LX96Hold;->on(Ljava/lang/Object;)Z

    move-result v6

    if-nez v6, :cond_3

    sget-object v6, Landroid/hardware/camera2/CaptureRequest;->FLASH_MODE:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-virtual {v4, v6}, Landroid/hardware/camera2/CaptureRequest;->get(Landroid/hardware/camera2/CaptureRequest$Key;)Ljava/lang/Object;

    move-result-object v6

    invoke-static {v6}, LX96Hold;->on(Ljava/lang/Object;)Z

    move-result v6

    if-nez v6, :cond_3

    instance-of v6, v7, Ljava/lang/Integer;

    if-eqz v6, :cond_1

    check-cast v7, Ljava/lang/Integer;

    invoke-virtual {v7}, Ljava/lang/Integer;->intValue()I

    move-result v6

    if-le v6, v5, :cond_1

    goto :goto_1

    :cond_1
    new-instance v5, LX96Hold$Still;

    invoke-direct {v5, v1, v4, p2, p3}, LX96Hold$Still;-><init>(Lpll;Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;Landroid/os/Handler;)V

    invoke-virtual {v5}, LX96Hold$Still;->find()Ljava/lang/String;

    move-result-object v4

    if-eqz v4, :cond_2

    new-instance p0, Ljava/lang/StringBuilder;

    invoke-direct {p0}, Ljava/lang/StringBuilder;-><init>()V

    const-string p1, "X96_471 GCam\'s stills look different ("

    invoke-virtual {p0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p1, "), they go to the camera after the burst"

    invoke-virtual {p0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    return v0

    :cond_2
    invoke-virtual {v2, v5}, Ljava/util/ArrayList;->add(Ljava/lang/Object;)Z

    add-int/lit8 v3, v3, 0x1

    goto/16 :goto_0

    :cond_3
    :goto_1
    const-string p0, "X96_471 GCam\'s stills also do something else (focus, exposure or flash), they go to the camera after the burst"

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    return v0

    :cond_4
    iget-object p1, p0, LX96Hold;->stills:Ljava/util/ArrayList;

    invoke-virtual {p1, v2}, Ljava/util/ArrayList;->addAll(Ljava/util/Collection;)Z

    iget p1, p0, LX96Hold;->need:I

    invoke-virtual {v2}, Ljava/util/ArrayList;->size()I

    move-result p2

    sub-int/2addr p1, p2

    iput p1, p0, LX96Hold;->skip:I

    invoke-virtual {v2}, Ljava/util/ArrayList;->size()I

    move-result p1

    iget p0, p0, LX96Hold;->skip:I

    new-instance p2, Ljava/lang/StringBuilder;

    invoke-direct {p2}, Ljava/lang/StringBuilder;-><init>()V

    const-string p3, "X96_471 "

    invoke-virtual {p2, p3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p2, p1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p1, " still(s) of GCam wait for 50 MP frames, "

    invoke-virtual {p2, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p2, p0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, " frame(s) before them"

    invoke-virtual {p2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return v5

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance p1, Ljava/lang/StringBuilder;

    const-string p2, "X96_471 GCam\'s stills go to the camera after the burst: "

    invoke-direct {p1, p2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_5
    :goto_2
    return v0
.end method

.method private declared-synchronized tick()V
    .locals 9

    const-string v0, "no 50 MP frame for "

    const-string v1, "no 50 MP frame for "

    monitor-enter p0

    const/4 v2, 0x0

    :try_start_0
    iput-boolean v2, p0, LX96Hold;->ticking:Z

    invoke-direct {p0}, LX96Hold;->open()Z

    move-result v2
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    if-nez v2, :cond_0

    monitor-exit p0

    return-void

    :cond_0
    :try_start_1
    invoke-static {}, LX96Hold;->now()J

    move-result-wide v2

    iget-wide v4, p0, LX96Hold;->beat:J

    sub-long/2addr v2, v4

    iget-boolean v4, p0, LX96Hold;->hold:Z

    if-eqz v4, :cond_2

    iget v4, p0, LX96Hold;->got:I

    if-nez v4, :cond_1

    const/16 v5, 0xbb8

    goto :goto_0

    :cond_1
    const/16 v5, 0x320

    :goto_0
    int-to-long v5, v5

    iget-wide v7, p0, LX96Hold;->slow:J

    add-long/2addr v5, v7

    cmp-long v5, v2, v5

    if-lez v5, :cond_2

    iget v5, p0, LX96Hold;->need:I

    new-instance v6, Ljava/lang/StringBuilder;

    invoke-direct {v6, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v6, v2, v3}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v0, " ms, "

    invoke-virtual {v6, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6, v4}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " of "

    invoke-virtual {v6, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6, v5}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " in"

    invoke-virtual {v6, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-direct {p0, v0}, LX96Hold;->free(Ljava/lang/String;)V

    :cond_2
    iget-boolean v0, p0, LX96Hold;->hold:Z

    if-nez v0, :cond_3

    iget-object v0, p0, LX96Hold;->stills:Ljava/util/ArrayList;

    invoke-virtual {v0}, Ljava/util/ArrayList;->isEmpty()Z

    move-result v0

    if-nez v0, :cond_3

    iget-wide v4, p0, LX96Hold;->slow:J

    const-wide/16 v6, 0x3e8

    add-long/2addr v4, v6

    cmp-long v0, v2, v4

    if-lez v0, :cond_3

    new-instance v0, Ljava/lang/StringBuilder;

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, v2, v3}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v1, " ms"

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-direct {p0, v0}, LX96Hold;->rest(Ljava/lang/String;)V

    :cond_3
    invoke-direct {p0, v2, v3}, LX96Hold;->done(J)V

    iget-object v0, p0, LX96Hold;->shot:Ljava/lang/Object;

    if-eqz v0, :cond_4

    iget-object v0, p0, LX96Hold;->clock:Landroid/os/Handler;

    const-wide/16 v1, 0x64

    invoke-virtual {v0, p0, v1, v2}, Landroid/os/Handler;->postDelayed(Ljava/lang/Runnable;J)Z

    move-result v0

    iput-boolean v0, p0, LX96Hold;->ticking:Z
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    :cond_4
    monitor-exit p0

    return-void

    :catchall_0
    move-exception v0

    :try_start_2
    monitor-exit p0
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_0

    throw v0
.end method

.method static vf(Ljava/lang/Object;)V
    .locals 0

    sput-object p0, LX96Hold;->seen:Ljava/lang/Object;

    return-void
.end method


# virtual methods
.method public declared-synchronized abortCaptures()V
    .locals 1
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Landroid/hardware/camera2/CameraAccessException;
        }
    .end annotation

    monitor-enter p0

    :try_start_0
    invoke-direct {p0}, LX96Hold;->drop()V

    iget-object v0, p0, LX96Hold;->s:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {v0}, Landroid/hardware/camera2/CameraCaptureSession;->abortCaptures()V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    monitor-exit p0

    return-void

    :catchall_0
    move-exception v0

    :try_start_1
    monitor-exit p0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    throw v0
.end method

.method public declared-synchronized capture(Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;Landroid/os/Handler;)I
    .locals 1
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Landroid/hardware/camera2/CameraAccessException;
        }
    .end annotation

    monitor-enter p0

    :try_start_0
    invoke-direct {p0}, LX96Hold;->open()Z

    move-result v0

    if-eqz v0, :cond_0

    iget-boolean v0, p0, LX96Hold;->hold:Z

    if-eqz v0, :cond_0

    iget-object v0, p0, LX96Hold;->held:Ljava/util/ArrayList;

    filled-new-array {p1, p2, p3}, [Ljava/lang/Object;

    move-result-object p1

    invoke-virtual {v0, p1}, Ljava/util/ArrayList;->add(Ljava/lang/Object;)Z

    iget p1, p0, LX96Hold;->seq:I

    add-int/lit8 p1, p1, 0x1

    iput p1, p0, LX96Hold;->seq:I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    monitor-exit p0

    return p1

    :cond_0
    :try_start_1
    iget-object v0, p0, LX96Hold;->s:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {v0, p1, p2, p3}, Landroid/hardware/camera2/CameraCaptureSession;->capture(Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;Landroid/os/Handler;)I

    move-result p1
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    monitor-exit p0

    return p1

    :catchall_0
    move-exception p1

    :try_start_2
    monitor-exit p0
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_0

    throw p1
.end method

.method public declared-synchronized captureBurst(Ljava/util/List;Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;Landroid/os/Handler;)I
    .locals 2
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Landroid/hardware/camera2/CameraAccessException;
        }
    .end annotation

    monitor-enter p0

    :try_start_0
    invoke-direct {p0}, LX96Hold;->open()Z

    move-result v0

    if-eqz v0, :cond_1

    iget-boolean v0, p0, LX96Hold;->nat:Z

    if-eqz v0, :cond_0

    iget v0, p0, LX96Hold;->skip:I

    if-gez v0, :cond_0

    invoke-direct {p0, p1, p2, p3}, LX96Hold;->split(Ljava/util/List;Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;Landroid/os/Handler;)Z

    move-result v0

    if-eqz v0, :cond_0

    invoke-static {}, LX96Hold;->now()J

    move-result-wide p1

    const-wide/16 v0, 0xa

    add-long/2addr p1, v0

    iput-wide p1, p0, LX96Hold;->ready:J

    invoke-direct {p0}, LX96Hold;->pair()V

    const-wide/16 p1, 0x0

    invoke-direct {p0, p1, p2}, LX96Hold;->done(J)V

    iget p1, p0, LX96Hold;->seq:I

    add-int/lit8 p1, p1, 0x1

    iput p1, p0, LX96Hold;->seq:I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    monitor-exit p0

    return p1

    :cond_0
    :try_start_1
    iget-boolean v0, p0, LX96Hold;->hold:Z

    if-eqz v0, :cond_1

    iget-object v0, p0, LX96Hold;->held:Ljava/util/ArrayList;

    filled-new-array {p1, p2, p3}, [Ljava/lang/Object;

    move-result-object p1

    invoke-virtual {v0, p1}, Ljava/util/ArrayList;->add(Ljava/lang/Object;)Z

    iget p1, p0, LX96Hold;->seq:I

    add-int/lit8 p1, p1, 0x1

    iput p1, p0, LX96Hold;->seq:I
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    monitor-exit p0

    return p1

    :cond_1
    :try_start_2
    iget-object v0, p0, LX96Hold;->s:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {v0, p1, p2, p3}, Landroid/hardware/camera2/CameraCaptureSession;->captureBurst(Ljava/util/List;Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;Landroid/os/Handler;)I

    move-result p1
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_0

    monitor-exit p0

    return p1

    :catchall_0
    move-exception p1

    :try_start_3
    monitor-exit p0
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_0

    throw p1
.end method

.method public declared-synchronized close()V
    .locals 1

    monitor-enter p0

    :try_start_0
    invoke-direct {p0}, LX96Hold;->drop()V

    iget-object v0, p0, LX96Hold;->s:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {v0}, Landroid/hardware/camera2/CameraCaptureSession;->close()V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    monitor-exit p0

    return-void

    :catchall_0
    move-exception v0

    :try_start_1
    monitor-exit p0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    throw v0
.end method

.method public finalizeOutputConfigurations(Ljava/util/List;)V
    .locals 0
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Landroid/hardware/camera2/CameraAccessException;
        }
    .end annotation

    iget-object p0, p0, LX96Hold;->s:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {p0, p1}, Landroid/hardware/camera2/CameraCaptureSession;->finalizeOutputConfigurations(Ljava/util/List;)V

    return-void
.end method

.method public getDevice()Landroid/hardware/camera2/CameraDevice;
    .locals 0

    iget-object p0, p0, LX96Hold;->s:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {p0}, Landroid/hardware/camera2/CameraCaptureSession;->getDevice()Landroid/hardware/camera2/CameraDevice;

    move-result-object p0

    return-object p0
.end method

.method public getInputSurface()Landroid/view/Surface;
    .locals 0

    iget-object p0, p0, LX96Hold;->s:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {p0}, Landroid/hardware/camera2/CameraCaptureSession;->getInputSurface()Landroid/view/Surface;

    move-result-object p0

    return-object p0
.end method

.method public isReprocessable()Z
    .locals 0

    iget-object p0, p0, LX96Hold;->s:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {p0}, Landroid/hardware/camera2/CameraCaptureSession;->isReprocessable()Z

    move-result p0

    return p0
.end method

.method public prepare(Landroid/view/Surface;)V
    .locals 0
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Landroid/hardware/camera2/CameraAccessException;
        }
    .end annotation

    iget-object p0, p0, LX96Hold;->s:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {p0, p1}, Landroid/hardware/camera2/CameraCaptureSession;->prepare(Landroid/view/Surface;)V

    return-void
.end method

.method public run()V
    .locals 1

    const-class v0, Lacquire;

    monitor-enter v0

    :try_start_0
    invoke-direct {p0}, LX96Hold;->tick()V

    monitor-exit v0

    return-void

    :catchall_0
    move-exception p0

    monitor-exit v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    throw p0
.end method

.method public declared-synchronized setRepeatingBurst(Ljava/util/List;Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;Landroid/os/Handler;)I
    .locals 1
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Landroid/hardware/camera2/CameraAccessException;
        }
    .end annotation

    monitor-enter p0

    :try_start_0
    iget-object v0, p0, LX96Hold;->shot:Ljava/lang/Object;

    if-eqz v0, :cond_0

    const-string v0, "other viewfinder"

    invoke-direct {p0, v0}, LX96Hold;->end(Ljava/lang/String;)V

    :cond_0
    const/4 v0, 0x0

    iput-object v0, p0, LX96Hold;->last:[Ljava/lang/Object;

    iget-object v0, p0, LX96Hold;->s:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {v0, p1, p2, p3}, Landroid/hardware/camera2/CameraCaptureSession;->setRepeatingBurst(Ljava/util/List;Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;Landroid/os/Handler;)I

    move-result p1
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    monitor-exit p0

    return p1

    :catchall_0
    move-exception p1

    :try_start_1
    monitor-exit p0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    throw p1
.end method

.method public declared-synchronized setRepeatingRequest(Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;Landroid/os/Handler;)I
    .locals 1
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Landroid/hardware/camera2/CameraAccessException;
        }
    .end annotation

    monitor-enter p0

    :try_start_0
    invoke-direct {p0}, LX96Hold;->open()Z

    move-result v0

    if-eqz v0, :cond_0

    iget-boolean v0, p0, LX96Hold;->hold:Z

    if-eqz v0, :cond_0

    filled-new-array {p1, p2, p3}, [Ljava/lang/Object;

    move-result-object p1

    iput-object p1, p0, LX96Hold;->view:[Ljava/lang/Object;

    const/4 p1, 0x0

    iput-boolean p1, p0, LX96Hold;->stopped:Z

    iget p1, p0, LX96Hold;->seq:I

    add-int/lit8 p1, p1, 0x1

    iput p1, p0, LX96Hold;->seq:I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    monitor-exit p0

    return p1

    :cond_0
    :try_start_1
    filled-new-array {p1, p2, p3}, [Ljava/lang/Object;

    move-result-object v0

    iput-object v0, p0, LX96Hold;->last:[Ljava/lang/Object;

    iget-object v0, p0, LX96Hold;->s:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {v0, p1, p2, p3}, Landroid/hardware/camera2/CameraCaptureSession;->setRepeatingRequest(Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;Landroid/os/Handler;)I

    move-result p1
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    monitor-exit p0

    return p1

    :catchall_0
    move-exception p1

    :try_start_2
    monitor-exit p0
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_0

    throw p1
.end method

.method public declared-synchronized stopRepeating()V
    .locals 2
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Landroid/hardware/camera2/CameraAccessException;
        }
    .end annotation

    monitor-enter p0

    :try_start_0
    invoke-direct {p0}, LX96Hold;->open()Z

    move-result v0

    const/4 v1, 0x0

    if-eqz v0, :cond_0

    iget-boolean v0, p0, LX96Hold;->hold:Z

    if-eqz v0, :cond_0

    iput-object v1, p0, LX96Hold;->view:[Ljava/lang/Object;

    const/4 v0, 0x1

    iput-boolean v0, p0, LX96Hold;->stopped:Z
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    monitor-exit p0

    return-void

    :cond_0
    :try_start_1
    iput-object v1, p0, LX96Hold;->last:[Ljava/lang/Object;

    iget-object v0, p0, LX96Hold;->s:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {v0}, Landroid/hardware/camera2/CameraCaptureSession;->stopRepeating()V
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    monitor-exit p0

    return-void

    :catchall_0
    move-exception v0

    :try_start_2
    monitor-exit p0
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_0

    throw v0
.end method
