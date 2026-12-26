.class public final LX96Mem489;
.super Ljava/lang/Object;
.source "X96Mem489.java"


# static fields
.field static final FRAME:I = 0x6e

.field static final KEEP:I = 0x2bc

.field static final MOST:I = 0x1a

.field private static before:I

.field private static closed:Z

.field private static gave:I

.field private static volatile gcam:I

.field private static gen:Ljava/lang/Object;

.field private static in:I

.field private static last:J

.field private static miss:Lprw;

.field private static sent:J


# direct methods
.method private constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method private static count(Ljava/lang/Object;)V
    .locals 2

    sget-object v0, LX96Mem489;->gen:Ljava/lang/Object;

    if-eq p0, v0, :cond_0

    sput-object p0, LX96Mem489;->gen:Ljava/lang/Object;

    sget p0, LX96Mem489;->gave:I

    sput p0, LX96Mem489;->before:I

    const/4 p0, 0x0

    sput p0, LX96Mem489;->gave:I

    sput p0, LX96Mem489;->in:I

    const-wide/16 v0, 0x0

    sput-wide v0, LX96Mem489;->sent:J

    sput-boolean p0, LX96Mem489;->closed:Z

    :cond_0
    return-void
.end method

.method private static counts(Ljava/lang/String;)V
    .locals 8

    const-string v0, ", at most 26), room for "

    const-string v1, "X96_489 "

    :try_start_0
    invoke-static {}, LX96Mem489;->off()Z

    move-result v2

    if-eqz v2, :cond_0

    goto/16 :goto_0

    :cond_0
    sget-object v2, Lmod/Fix/base;->object:Lhoh;

    check-cast v2, Lhoh;

    if-nez v2, :cond_1

    goto :goto_0

    :cond_1
    invoke-static {}, Lmod/add;->setZSLFrames()I

    move-result v3

    const/16 v4, 0x1a

    invoke-static {v3, v4}, Ljava/lang/Math;->min(II)I

    move-result v4

    invoke-static {}, LX96Mem489;->ring()I

    move-result v5

    invoke-static {v4, v5}, Ljava/lang/Math;->max(II)I

    move-result v5

    sget-object v6, Lhmu;->e:Lhmo;

    invoke-static {v4}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v7

    invoke-virtual {v2, v6, v7}, Lhoh;->c(Lhmo;Ljava/lang/Integer;)V

    sget-object v6, Lhmu;->q:Lhmo;

    invoke-static {v4}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v7

    invoke-virtual {v2, v6, v7}, Lhoh;->c(Lhmo;Ljava/lang/Integer;)V

    sget-object v6, Lhmu;->d:Lhmo;

    invoke-static {v5}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v7

    invoke-virtual {v2, v6, v7}, Lhoh;->c(Lhmo;Ljava/lang/Integer;)V

    sput v4, LX96Mem489;->gcam:I

    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, ", lens \'"

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-static {}, Lmod/lens/LensValue;->GetCurrentLens()Ljava/lang/String;

    move-result-object p0

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, "\': GCam takes "

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v4}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, " ZSL frames (setting "

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v3}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v5}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p0

    const/4 v0, 0x0

    sput v0, LX96Mem489;->gcam:I

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "X96_489 frame numbers failed: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    :goto_0
    return-void
.end method

.method static enough(Ljava/lang/Object;)Z
    .locals 14

    const-string v0, "X96_489 no 50 MP frame for "

    invoke-static {}, LX96Mem489;->off()Z

    move-result v1

    const/4 v2, 0x0

    if-eqz v1, :cond_0

    return v2

    :cond_0
    :try_start_0
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v1

    const-class v3, LX96Mem489;

    monitor-enter v3
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_1

    if-eqz p0, :cond_8

    :try_start_1
    const-string v4, "X96GEN150"

    invoke-interface {v1, v4}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v4

    if-eq p0, v4, :cond_1

    goto :goto_3

    :cond_1
    invoke-static {p0}, LX96Mem489;->count(Ljava/lang/Object;)V

    sget-boolean p0, LX96Mem489;->closed:Z

    const/4 v4, 0x1

    if-eqz p0, :cond_2

    monitor-exit v3

    return v4

    :cond_2
    invoke-static {v1}, LX96Mem489;->need(Ljava/util/Map;)I

    move-result v6

    sget p0, LX96Mem489;->in:I

    if-eqz p0, :cond_7

    if-ge v6, v4, :cond_3

    goto :goto_2

    :cond_3
    sget-wide v7, LX96Mem489;->sent:J

    const-wide/16 v9, 0x0

    cmp-long p0, v7, v9

    if-gtz p0, :cond_5

    const-string p0, "X96RT272"

    invoke-interface {v1, p0}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object p0

    if-eqz p0, :cond_4

    goto :goto_0

    :cond_4
    move v7, v2

    goto :goto_1

    :cond_5
    :goto_0
    move v7, v4

    :goto_1
    invoke-static {}, LX96Mem489;->now()J

    move-result-wide v8

    sget-wide v10, LX96Mem489;->last:J

    sget-wide v12, LX96Mem489;->sent:J

    invoke-static {v10, v11, v12, v13}, Ljava/lang/Math;->max(JJ)J

    move-result-wide v10

    sub-long/2addr v8, v10

    sget v5, LX96Mem489;->in:I

    invoke-static {v1}, LX96Mem489;->shutter(Ljava/util/Map;)J

    move-result-wide v10

    invoke-static/range {v5 .. v11}, LX96Mem489;->over(IIZJJ)Z

    move-result p0

    if-nez p0, :cond_6

    monitor-exit v3

    return v2

    :cond_6
    sput-boolean v4, LX96Mem489;->closed:Z

    new-instance p0, Ljava/lang/StringBuilder;

    invoke-direct {p0, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p0, v8, v9}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v0, " ms: GCam goes on with "

    invoke-virtual {p0, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    sget v0, LX96Mem489;->in:I

    invoke-virtual {p0, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " of "

    invoke-virtual {p0, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0, v6}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {p0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    monitor-exit v3

    return v4

    :cond_7
    :goto_2
    monitor-exit v3

    return v2

    :cond_8
    :goto_3
    monitor-exit v3

    return v2

    :catchall_0
    move-exception v0

    move-object p0, v0

    monitor-exit v3
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    :try_start_2
    throw p0
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    :catchall_1
    return v2
.end method

.method static frame(Lpng;)V
    .locals 3

    :try_start_0
    const-class v0, LX96Mem489;

    monitor-enter v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_1

    :try_start_1
    invoke-static {}, LX96Mem489;->gen()Ljava/lang/Object;

    move-result-object v1

    invoke-static {v1}, LX96Mem489;->count(Ljava/lang/Object;)V

    sget v1, LX96Mem489;->in:I

    add-int/lit8 v1, v1, 0x1

    sput v1, LX96Mem489;->in:I

    invoke-static {}, LX96Mem489;->now()J

    move-result-wide v1

    sput-wide v1, LX96Mem489;->last:J

    monitor-exit v0

    goto :goto_0

    :catchall_0
    move-exception v1

    monitor-exit v0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    :try_start_2
    throw v1
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    :catchall_1
    :goto_0
    invoke-static {p0}, LX96Dark483;->frame(Lpng;)V

    return-void
.end method

.method public static frames()I
    .locals 2

    sget v0, LX96Mem489;->gcam:I

    if-lez v0, :cond_0

    invoke-static {}, LX96Mem489;->off()Z

    move-result v1

    if-nez v1, :cond_0

    return v0

    :cond_0
    invoke-static {}, Lmod/add;->setZSLFrames()I

    move-result v0

    return v0
.end method

.method private static free()I
    .locals 5

    :try_start_0
    new-instance v0, Ljava/io/BufferedReader;

    new-instance v1, Ljava/io/FileReader;

    const-string v2, "/proc/meminfo"

    invoke-direct {v1, v2}, Ljava/io/FileReader;-><init>(Ljava/lang/String;)V

    invoke-direct {v0, v1}, Ljava/io/BufferedReader;-><init>(Ljava/io/Reader;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_2

    :cond_0
    :try_start_1
    invoke-virtual {v0}, Ljava/io/BufferedReader;->readLine()Ljava/lang/String;

    move-result-object v1

    if-eqz v1, :cond_1

    const-string v2, "MemAvailable:"

    invoke-virtual {v1, v2}, Ljava/lang/String;->startsWith(Ljava/lang/String;)Z

    move-result v2

    if-eqz v2, :cond_0

    const-string v2, "[^0-9]"

    const-string v3, ""

    invoke-virtual {v1, v2, v3}, Ljava/lang/String;->replaceAll(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;

    move-result-object v1

    invoke-static {v1}, Ljava/lang/Long;->parseLong(Ljava/lang/String;)J

    move-result-wide v1

    const-wide/16 v3, 0x400

    div-long/2addr v1, v3
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    long-to-int v1, v1

    :try_start_2
    invoke-virtual {v0}, Ljava/io/BufferedReader;->close()V

    return v1

    :cond_1
    invoke-virtual {v0}, Ljava/io/BufferedReader;->close()V
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_2

    goto :goto_1

    :catchall_0
    move-exception v1

    :try_start_3
    invoke-virtual {v0}, Ljava/io/BufferedReader;->close()V
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_1

    goto :goto_0

    :catchall_1
    move-exception v0

    :try_start_4
    invoke-virtual {v1, v0}, Ljava/lang/Throwable;->addSuppressed(Ljava/lang/Throwable;)V

    :goto_0
    throw v1
    :try_end_4
    .catchall {:try_start_4 .. :try_end_4} :catchall_2

    :catchall_2
    :goto_1
    const/4 v0, -0x1

    return v0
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

.method static leave(Lprw;)Z
    .locals 1

    invoke-static {}, LX96Mem489;->off()Z

    move-result v0

    if-nez v0, :cond_1

    if-eqz p0, :cond_1

    sget-object v0, LX96Mem489;->miss:Lprw;

    if-eq p0, v0, :cond_0

    goto :goto_0

    :cond_0
    const/4 v0, 0x0

    sput-object v0, LX96Mem489;->miss:Lprw;

    invoke-interface {p0}, Lprw;->close()V

    const-string p0, "X96_489 this frame is left out"

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    const/4 p0, 0x1

    return p0

    :cond_1
    :goto_0
    const/4 p0, 0x0

    return p0
.end method

.method public static lens()V
    .locals 3

    invoke-static {}, LX96Mem489;->off()Z

    move-result v0

    if-eqz v0, :cond_0

    return-void

    :cond_0
    :try_start_0
    invoke-static {}, Lmod/Fix/var;->getFrameCount()V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    const-string v0, "lens switch"

    invoke-static {v0}, LX96Mem489;->counts(Ljava/lang/String;)V

    return-void

    :catchall_0
    move-exception v0

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "X96_489 frame numbers of the new lens failed: "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    return-void
.end method

.method static missing(IIII)I
    .locals 0

    sub-int/2addr p1, p2

    invoke-static {p0, p1}, Ljava/lang/Math;->min(II)I

    move-result p0

    if-gez p3, :cond_0

    return p0

    :cond_0
    add-int/lit16 p3, p3, -0x2bc

    div-int/lit8 p3, p3, 0x6e

    const/4 p1, 0x0

    invoke-static {p1, p3}, Ljava/lang/Math;->max(II)I

    move-result p1

    invoke-static {p0, p1}, Ljava/lang/Math;->min(II)I

    move-result p0

    return p0
.end method

.method private static need(Ljava/util/Map;)I
    .locals 1

    const-string v0, "X96M358"

    invoke-interface {p0, v0}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object p0

    instance-of v0, p0, Ljava/lang/Integer;

    if-eqz v0, :cond_0

    check-cast p0, Ljava/lang/Integer;

    invoke-virtual {p0}, Ljava/lang/Integer;->intValue()I

    move-result p0

    return p0

    :cond_0
    const/4 p0, 0x0

    return p0
.end method

.method static next(Lprw;)Lpng;
    .locals 5

    invoke-static {p0}, Lacquire;->next150(Lprw;)Lpng;

    move-result-object v0

    const/4 v1, 0x0

    :try_start_0
    const-class v2, LX96Mem489;

    monitor-enter v2
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_1

    :try_start_1
    invoke-static {}, LX96Mem489;->gen()Ljava/lang/Object;

    move-result-object v3

    invoke-static {v3}, LX96Mem489;->count(Ljava/lang/Object;)V

    invoke-static {p0}, Lacquire;->cls223(Lprw;)Z

    move-result v3

    if-nez v0, :cond_1

    if-eqz v3, :cond_0

    sget v4, LX96Mem489;->before:I

    goto :goto_0

    :cond_0
    sget v4, LX96Mem489;->gave:I

    :goto_0
    if-lez v4, :cond_1

    goto :goto_1

    :cond_1
    move-object p0, v1

    :goto_1
    sput-object p0, LX96Mem489;->miss:Lprw;

    if-eqz v0, :cond_3

    if-eqz v3, :cond_2

    sget p0, LX96Mem489;->before:I

    add-int/lit8 p0, p0, 0x1

    sput p0, LX96Mem489;->before:I

    goto :goto_2

    :cond_2
    sget p0, LX96Mem489;->gave:I

    add-int/lit8 p0, p0, 0x1

    sput p0, LX96Mem489;->gave:I

    :cond_3
    :goto_2
    monitor-exit v2

    return-object v0

    :catchall_0
    move-exception p0

    monitor-exit v2
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    :try_start_2
    throw p0
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    :catchall_1
    sput-object v1, LX96Mem489;->miss:Lprw;

    return-object v0
.end method

.method private static now()J
    .locals 2

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v0

    return-wide v0
.end method

.method private static off()Z
    .locals 1

    const-string v0, "x96_mem489_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    return v0
.end method

.method static over(IIZJJ)Z
    .locals 4

    const/4 v0, 0x0

    const/4 v1, 0x1

    if-lt p0, p1, :cond_1

    const-wide/16 p0, 0x12c

    cmp-long p0, p3, p0

    if-ltz p0, :cond_0

    return v1

    :cond_0
    return v0

    :cond_1
    add-int/lit8 v2, p1, 0x5

    div-int/lit8 v2, v2, 0xa

    invoke-static {v1, v2}, Ljava/lang/Math;->max(II)I

    move-result v2

    sub-int/2addr p1, v2

    const-wide/16 v2, 0x3

    if-lt p0, p1, :cond_3

    const-wide/16 p0, 0x4b0

    mul-long/2addr p5, v2

    add-long/2addr p5, p0

    cmp-long p0, p3, p5

    if-ltz p0, :cond_2

    return v1

    :cond_2
    return v0

    :cond_3
    if-eqz p2, :cond_4

    const-wide/16 p0, 0x7d0

    mul-long/2addr p5, v2

    add-long/2addr p5, p0

    cmp-long p0, p3, p5

    if-ltz p0, :cond_4

    return v1

    :cond_4
    return v0
.end method

.method static retry()Z
    .locals 15

    invoke-static {}, LX96Mem489;->off()Z

    move-result v0

    const/4 v1, 0x0

    if-eqz v0, :cond_0

    return v1

    :cond_0
    const/4 v0, 0x1

    :try_start_0
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v2

    new-instance v3, Ljava/util/ArrayList;

    invoke-direct {v3}, Ljava/util/ArrayList;-><init>()V

    const-class v4, LX96Mem489;

    monitor-enter v4
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_1

    :try_start_1
    const-string v5, "X96GEN150"

    invoke-interface {v2, v5}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v5

    if-eqz v5, :cond_b

    const-string v6, "X96RT272"

    invoke-interface {v2, v6}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v6

    if-eqz v6, :cond_1

    goto/16 :goto_2

    :cond_1
    invoke-static {v5}, LX96Mem489;->count(Ljava/lang/Object;)V

    sget-boolean v5, LX96Mem489;->closed:Z

    if-eqz v5, :cond_2

    monitor-exit v4

    return v0

    :cond_2
    const-string v5, "X96BL272"

    invoke-interface {v2, v5}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v5

    const-string v6, "X96SES272"

    invoke-interface {v2, v6}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v6

    check-cast v6, Landroid/hardware/camera2/CameraCaptureSession;

    const-string v7, "X96CB148"

    invoke-interface {v2, v7}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v7

    check-cast v7, Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;

    const-string v8, "X96H"

    invoke-interface {v2, v8}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v8

    check-cast v8, Landroid/os/Handler;

    instance-of v9, v5, Ljava/util/List;

    if-eqz v9, :cond_a

    if-eqz v6, :cond_a

    if-eqz v7, :cond_a

    if-nez v8, :cond_3

    goto/16 :goto_1

    :cond_3
    check-cast v5, Ljava/util/List;

    invoke-static {v2}, LX96Mem489;->need(Ljava/util/Map;)I

    move-result v9

    if-ge v9, v0, :cond_4

    invoke-interface {v5}, Ljava/util/List;->size()I

    move-result v9

    :cond_4
    sget v10, LX96Mem489;->in:I

    if-lt v10, v9, :cond_5

    monitor-exit v4

    return v0

    :cond_5
    invoke-static {}, LX96Mem489;->free()I

    move-result v11

    invoke-interface {v5}, Ljava/util/List;->size()I

    move-result v12

    invoke-static {v12, v9, v10, v11}, LX96Mem489;->missing(IIII)I

    move-result v12

    invoke-static {}, LX96Mem489;->now()J

    move-result-wide v13

    sput-wide v13, LX96Mem489;->sent:J

    const-string v13, "X96RT272"

    const-string v14, "X96RT272"

    invoke-interface {v2, v13, v14}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    invoke-interface {v5}, Ljava/util/List;->size()I

    move-result v2

    sub-int/2addr v2, v12

    :goto_0
    invoke-interface {v5}, Ljava/util/List;->size()I

    move-result v13

    if-ge v2, v13, :cond_6

    invoke-interface {v5, v2}, Ljava/util/List;->get(I)Ljava/lang/Object;

    move-result-object v13

    invoke-interface {v3, v13}, Ljava/util/List;->add(Ljava/lang/Object;)Z

    add-int/lit8 v2, v2, 0x1

    goto :goto_0

    :cond_6
    if-ge v12, v0, :cond_8

    if-lez v10, :cond_7

    move v1, v0

    :cond_7
    sput-boolean v1, LX96Mem489;->closed:Z

    :cond_8
    monitor-exit v4
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    :try_start_2
    invoke-interface {v3}, Ljava/util/List;->isEmpty()Z

    move-result v1

    if-eqz v1, :cond_9

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1}, Ljava/lang/StringBuilder;-><init>()V

    const-string v2, "X96_489 RETRY not sent: "

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v10}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v2, " of "

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v9}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v2, " frames are in, only "

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v11}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v2, " MB free"

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    invoke-static {v1}, Lacquire;->lg(Ljava/lang/String;)V

    return v0

    :cond_9
    invoke-virtual {v6, v3, v7, v8}, Landroid/hardware/camera2/CameraCaptureSession;->captureBurst(Ljava/util/List;Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;Landroid/os/Handler;)I

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1}, Ljava/lang/StringBuilder;-><init>()V

    const-string v2, "X96_489 RETRY: GCam waits 2 s for a 50 MP frame, "

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v10}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v2, " of "

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v9}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v2, " are in, "

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-interface {v3}, Ljava/util/List;->size()I

    move-result v2

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v2, " more sent, "

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v11}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v2, " MB free"

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    invoke-static {v1}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    goto :goto_3

    :cond_a
    :goto_1
    :try_start_3
    monitor-exit v4

    return v0

    :cond_b
    :goto_2
    monitor-exit v4

    return v0

    :catchall_0
    move-exception v1

    monitor-exit v4
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_0

    :try_start_4
    throw v1
    :try_end_4
    .catchall {:try_start_4 .. :try_end_4} :catchall_1

    :catchall_1
    move-exception v1

    new-instance v2, Ljava/lang/StringBuilder;

    const-string v3, "X96_489 RETRY failed: "

    invoke-direct {v2, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    invoke-static {v1}, Lacquire;->lg(Ljava/lang/String;)V

    :goto_3
    return v0
.end method

.method private static ring()I
    .locals 8

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "pref_zsl_frames_key"

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-static {}, Lmod/lens/LensValue;->getCurrentProfileTag()Ljava/lang/String;

    move-result-object v1

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {}, Lmod/Fix/Pref;->getSafeSharedPreferences()Landroid/content/SharedPreferences;

    move-result-object v1

    invoke-interface {v1}, Landroid/content/SharedPreferences;->getAll()Ljava/util/Map;

    move-result-object v1

    const/4 v2, 0x7

    const/4 v3, 0x1

    move v5, v2

    move v4, v3

    :goto_0
    if-ge v4, v2, :cond_2

    if-le v4, v3, :cond_0

    new-instance v6, Ljava/lang/StringBuilder;

    invoke-direct {v6}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v6, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v7, "_"

    invoke-virtual {v6, v7}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6, v4}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v6}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v6

    goto :goto_1

    :cond_0
    move-object v6, v0

    :goto_1
    invoke-interface {v1, v6}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v6

    if-nez v6, :cond_1

    goto :goto_2

    :cond_1
    :try_start_0
    invoke-static {v6}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v6

    invoke-virtual {v6}, Ljava/lang/String;->trim()Ljava/lang/String;

    move-result-object v6

    invoke-static {v6}, Ljava/lang/Integer;->parseInt(Ljava/lang/String;)I

    move-result v6

    invoke-static {v5, v6}, Ljava/lang/Math;->max(II)I

    move-result v5
    :try_end_0
    .catch Ljava/lang/NumberFormatException; {:try_start_0 .. :try_end_0} :catch_0

    :catch_0
    :goto_2
    add-int/lit8 v4, v4, 0x1

    goto :goto_0

    :cond_2
    const/16 v0, 0x1a

    invoke-static {v5, v0}, Ljava/lang/Math;->min(II)I

    move-result v0

    return v0
.end method

.method private static shutter(Ljava/util/Map;)J
    .locals 4

    const-string v0, "X96ZET"

    invoke-interface {p0, v0}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object p0

    instance-of v0, p0, Ljava/lang/Long;

    if-eqz v0, :cond_0

    check-cast p0, Ljava/lang/Long;

    invoke-virtual {p0}, Ljava/lang/Long;->longValue()J

    move-result-wide v0

    const-wide/32 v2, 0xf4240

    div-long/2addr v0, v2

    return-wide v0

    :cond_0
    const-wide/16 v0, 0x0

    return-wide v0
.end method

.method public static start()V
    .locals 1

    invoke-static {}, Lmod/lens/var;->SetDefaults()V

    const-string v0, "app start"

    invoke-static {v0}, LX96Mem489;->counts(Ljava/lang/String;)V

    return-void
.end method
