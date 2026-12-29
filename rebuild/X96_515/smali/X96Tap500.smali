.class public final LX96Tap500;
.super Ljava/lang/Object;
.source "X96Tap500.java"


# static fields
.field private static final LIT:J = 0x59682f00L

.field private static final MOST:D = 10.0

.field private static final OFF:Ljava/lang/String; = "x96_tap500_off.txt"

.field private static begun:Ljava/lang/Thread;

.field static volatile faces:I

.field static volatile floor:F

.field private static taken:I

.field static volatile tapped:Z

.field private static volatile unit:D

.field private static volatile waits:Z


# direct methods
.method private constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method static frames(Ljava/util/List;)V
    .locals 19

    const/4 v1, 0x0

    :try_start_0
    sget v0, LX96Corner502;->late:F
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_3

    cmpl-float v4, v0, v1

    const/16 v5, 0x485

    const/4 v6, 0x1

    const/4 v7, 0x0

    if-lez v4, :cond_0

    :try_start_1
    invoke-static {}, LX96Dark483;->hook()Z

    move-result v4

    if-eqz v4, :cond_0

    const-wide/16 v8, 0x5

    invoke-static {v5, v8, v9, v7}, LX96Cfa187;->d(IJI)I

    move-result v4
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    sub-int/2addr v4, v6

    and-int/lit8 v4, v4, 0x3

    mul-int/lit8 v4, v4, 0x4

    add-int/lit8 v4, v4, 0x8

    goto :goto_0

    :catchall_0
    move-exception v0

    move/from16 v16, v1

    const-wide/16 v1, 0x0

    const-wide/16 v17, 0x0

    goto/16 :goto_4

    :cond_0
    move v4, v7

    :goto_0
    if-lez v4, :cond_4

    add-int/lit8 v8, v4, 0x1

    :try_start_2
    invoke-static {v8}, LX96Tap500;->state(I)F

    move-result v8

    float-to-double v8, v8

    add-int/lit8 v4, v4, 0x2

    invoke-static {v4}, LX96Tap500;->state(I)F

    move-result v4

    float-to-double v10, v4

    const-wide v12, 0x3feccccccccccccdL    # 0.9

    mul-double/2addr v10, v12

    float-to-double v12, v0

    mul-double/2addr v10, v12

    invoke-interface/range {p0 .. p0}, Ljava/util/List;->iterator()Ljava/util/Iterator;

    move-result-object v0

    const-wide/16 v12, 0x0

    :goto_1
    invoke-interface {v0}, Ljava/util/Iterator;->hasNext()Z

    move-result v4

    if-eqz v4, :cond_2

    invoke-interface {v0}, Ljava/util/Iterator;->next()Ljava/lang/Object;

    move-result-object v4

    move-object v14, v4

    check-cast v14, Landroid/hardware/camera2/CaptureRequest;

    sget-object v15, Landroid/hardware/camera2/CaptureRequest;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-virtual {v14, v15}, Landroid/hardware/camera2/CaptureRequest;->get(Landroid/hardware/camera2/CaptureRequest$Key;)Ljava/lang/Object;

    move-result-object v14

    check-cast v14, Ljava/lang/Long;

    check-cast v4, Landroid/hardware/camera2/CaptureRequest;

    sget-object v15, Landroid/hardware/camera2/CaptureRequest;->SENSOR_SENSITIVITY:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-virtual {v4, v15}, Landroid/hardware/camera2/CaptureRequest;->get(Landroid/hardware/camera2/CaptureRequest$Key;)Ljava/lang/Object;

    move-result-object v4

    check-cast v4, Ljava/lang/Integer;

    if-eqz v14, :cond_1

    if-eqz v4, :cond_1

    invoke-virtual {v14}, Ljava/lang/Long;->longValue()J

    move-result-wide v14

    long-to-double v14, v14

    invoke-virtual {v4}, Ljava/lang/Integer;->intValue()I

    move-result v4
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_3

    move/from16 v16, v1

    const-wide/16 v17, 0x0

    int-to-double v1, v4

    mul-double/2addr v14, v1

    :try_start_3
    invoke-static {v12, v13, v14, v15}, Ljava/lang/Math;->max(DD)D

    move-result-wide v12

    goto :goto_2

    :cond_1
    move/from16 v16, v1

    const-wide/16 v17, 0x0

    :goto_2
    move/from16 v1, v16

    goto :goto_1

    :cond_2
    move/from16 v16, v1

    const-wide/16 v17, 0x0

    const-wide v0, 0x412e848000000000L    # 1000000.0

    div-double/2addr v12, v0

    div-double/2addr v12, v8

    sget v2, LX96Tap500;->floor:F

    float-to-double v2, v2

    cmpl-double v2, v10, v2

    if-lez v2, :cond_5

    const-wide v2, 0x4046800000000000L    # 45.0

    cmpl-double v2, v12, v2

    if-lez v2, :cond_5

    const-wide v2, 0x405b800000000000L    # 110.0

    cmpg-double v2, v12, v2

    if-gez v2, :cond_5

    sget-wide v2, LX96Tap500;->unit:D

    cmpl-double v2, v2, v17

    if-nez v2, :cond_3

    mul-double/2addr v12, v0

    sput-wide v12, LX96Tap500;->unit:D

    :cond_3
    const-wide/16 v0, 0x4

    invoke-static {v5, v0, v1, v7}, LX96Cfa187;->d(IJI)I

    move-result v0

    sput v0, LX96Tap500;->taken:I

    double-to-float v0, v10

    sput v0, LX96Tap500;->floor:F

    sput-boolean v6, LX96Tap500;->waits:Z
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_2

    const-wide/high16 v1, 0x4024000000000000L    # 10.0

    :try_start_4
    sget-object v0, Ljava/util/Locale;->US:Ljava/util/Locale;

    const-string v3, "X96_515 dusk: the ground not under %.1f ms, as planned on the viewfinder, but at most %.0f x the white"

    invoke-static {v10, v11}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v4

    invoke-static {v1, v2}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v5

    filled-new-array {v4, v5}, [Ljava/lang/Object;

    move-result-object v4

    invoke-static {v0, v3, v4}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_4
    .catchall {:try_start_4 .. :try_end_4} :catchall_1

    goto :goto_5

    :catchall_1
    move-exception v0

    goto :goto_4

    :catchall_2
    move-exception v0

    goto :goto_3

    :cond_4
    move/from16 v16, v1

    const-wide/16 v17, 0x0

    :cond_5
    move-wide/from16 v1, v17

    goto :goto_5

    :catchall_3
    move-exception v0

    move/from16 v16, v1

    const-wide/16 v17, 0x0

    :goto_3
    move-wide/from16 v1, v17

    :goto_4
    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v3, Ljava/lang/StringBuilder;

    const-string v4, "X96_515 frames: "

    invoke-direct {v3, v4}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :goto_5
    move-wide v9, v1

    sget v0, LX96Tap500;->floor:F

    cmpg-float v0, v0, v16

    if-gtz v0, :cond_6

    goto/16 :goto_8

    :cond_6
    :try_start_5
    invoke-interface/range {p0 .. p0}, Ljava/util/List;->iterator()Ljava/util/Iterator;

    move-result-object v0

    const-wide v1, 0x43abc16d674ec800L    # 1.0E18

    move-wide/from16 v3, v17

    :cond_7
    :goto_6
    invoke-interface {v0}, Ljava/util/Iterator;->hasNext()Z

    move-result v5

    if-eqz v5, :cond_9

    invoke-interface {v0}, Ljava/util/Iterator;->next()Ljava/lang/Object;

    move-result-object v5

    move-object v6, v5

    check-cast v6, Landroid/hardware/camera2/CaptureRequest;

    sget-object v7, Landroid/hardware/camera2/CaptureRequest;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-virtual {v6, v7}, Landroid/hardware/camera2/CaptureRequest;->get(Landroid/hardware/camera2/CaptureRequest$Key;)Ljava/lang/Object;

    move-result-object v6

    check-cast v6, Ljava/lang/Long;

    check-cast v5, Landroid/hardware/camera2/CaptureRequest;

    sget-object v7, Landroid/hardware/camera2/CaptureRequest;->SENSOR_SENSITIVITY:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-virtual {v5, v7}, Landroid/hardware/camera2/CaptureRequest;->get(Landroid/hardware/camera2/CaptureRequest$Key;)Ljava/lang/Object;

    move-result-object v5

    check-cast v5, Ljava/lang/Integer;

    if-eqz v6, :cond_7

    if-nez v5, :cond_8

    goto :goto_6

    :cond_8
    invoke-virtual {v6}, Ljava/lang/Long;->longValue()J

    move-result-wide v6

    long-to-double v6, v6

    invoke-virtual {v5}, Ljava/lang/Integer;->intValue()I

    move-result v5

    int-to-double v11, v5

    mul-double/2addr v6, v11

    invoke-static {v1, v2, v6, v7}, Ljava/lang/Math;->min(DD)D

    move-result-wide v1

    invoke-static {v3, v4, v6, v7}, Ljava/lang/Math;->max(DD)D

    move-result-wide v3

    goto :goto_6

    :cond_9
    sget v0, LX96Tap500;->floor:F

    float-to-double v5, v0

    cmpl-double v0, v3, v17

    if-lez v0, :cond_a

    sget-wide v7, LX96Tap500;->unit:D

    div-double/2addr v1, v7

    const-wide/high16 v7, 0x3fe8000000000000L    # 0.75

    mul-double/2addr v1, v7

    move-wide/from16 v17, v1

    :cond_a
    if-lez v0, :cond_b

    sget-wide v0, LX96Tap500;->unit:D

    div-double/2addr v3, v0

    const-wide v0, 0x3ff051eb851eb852L    # 1.02

    mul-double/2addr v3, v0

    goto :goto_7

    :cond_b
    const-wide v3, 0x41cdcd6500000000L    # 1.0E9

    :goto_7
    move-wide v7, v3

    move-wide v3, v5

    move-wide/from16 v5, v17

    invoke-static/range {v3 .. v10}, LX96Tap500;->set(DDDD)V
    :try_end_5
    .catchall {:try_start_5 .. :try_end_5} :catchall_4

    goto :goto_8

    :catchall_4
    move-exception v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "X96_500 frames: "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :goto_8
    return-void
.end method

.method static gain(Ljava/lang/Object;Ljava/lang/Object;Ljava/lang/Object;)V
    .locals 5

    if-nez p2, :cond_3

    :try_start_0
    instance-of p2, p0, Lpro;

    if-eqz p2, :cond_3

    instance-of p2, p1, [F

    if-eqz p2, :cond_3

    move-object p2, p1

    check-cast p2, [F

    array-length p2, p2

    const/4 v0, 0x2

    if-ge p2, v0, :cond_0

    goto/16 :goto_1

    :cond_0
    check-cast p0, Lpro;

    sget-object p2, Landroid/hardware/camera2/CaptureResult;->SENSOR_SENSITIVITY:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {p0, p2}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object p0

    move-object p2, p1

    check-cast p2, [F

    const/4 v0, 0x0

    aget p2, p2, v0

    float-to-double v1, p2

    check-cast p1, [F

    const/4 p2, 0x1

    aget p1, p1, p2

    float-to-double p1, p1

    mul-double/2addr v1, p1

    instance-of p1, p0, Ljava/lang/Integer;

    if-eqz p1, :cond_1

    const-wide/high16 p1, 0x3ff0000000000000L    # 1.0

    cmpl-double p1, v1, p1

    if-ltz p1, :cond_1

    check-cast p0, Ljava/lang/Integer;

    invoke-virtual {p0}, Ljava/lang/Integer;->intValue()I

    move-result p0

    int-to-double p0, p0

    const-wide v3, 0x412e848000000000L    # 1000000.0

    mul-double/2addr p0, v3

    div-double/2addr p0, v1

    const-wide v1, 0x416312d000000000L    # 1.0E7

    cmpl-double p2, p0, v1

    if-lez p2, :cond_1

    const-wide v1, 0x41b7d78400000000L    # 4.0E8

    cmpg-double p2, p0, v1

    if-gez p2, :cond_1

    sput-wide p0, LX96Tap500;->unit:D

    :cond_1
    sget-boolean p0, LX96Tap500;->waits:Z

    if-eqz p0, :cond_3

    const-wide/16 p0, 0x4

    const/16 p2, 0x485

    invoke-static {p2, p0, p1, v0}, LX96Cfa187;->d(IJI)I

    move-result p0

    sget p1, LX96Tap500;->taken:I

    if-eq p0, p1, :cond_3

    sput-boolean v0, LX96Tap500;->waits:Z

    const-wide/16 p0, 0x3

    invoke-static {p2, p0, p1, v0}, LX96Cfa187;->d(IJI)I

    move-result p0

    invoke-static {p0}, Ljava/lang/Float;->intBitsToFloat(I)F

    move-result p0

    sget p1, LX96Tap500;->floor:F

    const/4 p2, 0x0

    cmpl-float p2, p1, p2

    if-lez p2, :cond_3

    sget-object p2, Ljava/util/Locale;->US:Ljava/util/Locale;

    cmpg-float v0, p0, p1

    if-gez v0, :cond_2

    const-string v0, "X96_500 GCam wanted the room at %.1f, it got %.1f"

    goto :goto_0

    :cond_2
    const-string v0, "X96_500 GCam wanted the room at %.1f, more than %.1f: as it wants"

    :goto_0
    invoke-static {p0}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object p0

    invoke-static {p1}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object p1

    filled-new-array {p0, p1}, [Ljava/lang/Object;

    move-result-object p0

    invoke-static {p2, v0, p0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance p1, Ljava/lang/StringBuilder;

    const-string p2, "X96_500 gain: "

    invoke-direct {p1, p2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_3
    :goto_1
    return-void
.end method

.method static look(Ljava/lang/Object;)V
    .locals 8

    const/4 v0, 0x0

    :try_start_0
    instance-of v1, p0, Lpro;

    if-eqz v1, :cond_3

    move-object v1, p0

    check-cast v1, Lpro;

    sget-object v2, Landroid/hardware/camera2/CaptureResult;->CONTROL_AE_REGIONS:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {v1, v2}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v1

    check-cast p0, Lpro;

    sget-object v2, Landroid/hardware/camera2/CaptureResult;->STATISTICS_FACES:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {p0, v2}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object p0

    instance-of v2, v1, [Landroid/hardware/camera2/params/MeteringRectangle;

    if-eqz v2, :cond_1

    check-cast v1, [Landroid/hardware/camera2/params/MeteringRectangle;

    array-length v2, v1
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_1

    move v3, v0

    move v4, v3

    :goto_0
    if-ge v3, v2, :cond_2

    :try_start_1
    aget-object v5, v1, v3

    if-eqz v5, :cond_0

    invoke-virtual {v5}, Landroid/hardware/camera2/params/MeteringRectangle;->getMeteringWeight()I

    move-result v6

    if-lez v6, :cond_0

    invoke-virtual {v5}, Landroid/hardware/camera2/params/MeteringRectangle;->getMeteringWeight()I

    move-result v6

    const/16 v7, 0x3e8

    if-ge v6, v7, :cond_0

    invoke-virtual {v5}, Landroid/hardware/camera2/params/MeteringRectangle;->getWidth()I

    move-result v5

    if-lez v5, :cond_0

    const/4 v5, 0x1

    goto :goto_1

    :cond_0
    move v5, v0

    :goto_1
    or-int/2addr v4, v5

    add-int/lit8 v3, v3, 0x1

    goto :goto_0

    :cond_1
    move v4, v0

    :cond_2
    instance-of v1, p0, [Landroid/hardware/camera2/params/Face;

    if-eqz v1, :cond_4

    check-cast p0, [Landroid/hardware/camera2/params/Face;

    array-length v0, p0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    goto :goto_3

    :catchall_0
    move-exception p0

    goto :goto_2

    :cond_3
    move p0, v0

    goto :goto_4

    :catchall_1
    move-exception p0

    move v4, v0

    :goto_2
    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "X96_500 tap not read: "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_4
    :goto_3
    move p0, v0

    move v0, v4

    :goto_4
    sput-boolean v0, LX96Tap500;->tapped:Z

    sput p0, LX96Tap500;->faces:I

    return-void
.end method

.method private static mode()Z
    .locals 3

    sget v0, Lmod/what_now;->GetMode:I

    const/4 v1, 0x1

    if-eqz v0, :cond_1

    if-eq v0, v1, :cond_1

    const/4 v2, 0x7

    if-ne v0, v2, :cond_0

    goto :goto_0

    :cond_0
    const/4 v0, 0x0

    return v0

    :cond_1
    :goto_0
    return v1
.end method

.method static plan(Ljava/lang/Object;)V
    .locals 9

    sget-object v0, LX96Tap500;->begun:Ljava/lang/Thread;

    invoke-static {}, Ljava/lang/Thread;->currentThread()Ljava/lang/Thread;

    move-result-object v1

    if-eq v0, v1, :cond_0

    goto/16 :goto_2

    :cond_0
    const/4 v0, 0x0

    sput-object v0, LX96Tap500;->begun:Ljava/lang/Thread;

    :try_start_0
    invoke-static {}, Lacquire;->vt468()J

    move-result-wide v0

    sget-boolean v2, LX96Tap500;->tapped:Z

    const/4 v3, 0x0

    if-eqz v2, :cond_1

    const/high16 v2, 0x3f800000    # 1.0f

    goto :goto_0

    :cond_1
    sget v2, LX96Tap500;->faces:I

    if-lez v2, :cond_2

    const v2, 0x3f59999a    # 0.85f

    goto :goto_0

    :cond_2
    move v2, v3

    :goto_0
    cmpl-float v3, v2, v3

    if-eqz v3, :cond_6

    const-wide/32 v3, 0x59682f00

    cmp-long v3, v0, v3

    if-lez v3, :cond_6

    sget-wide v3, LX96Tap500;->unit:D

    const-wide/16 v5, 0x0

    cmpl-double v3, v3, v5

    if-eqz v3, :cond_6

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v3

    const-string v4, "X96MANUALNS"

    invoke-virtual {v3, v4}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v3

    if-nez v3, :cond_6

    invoke-static {}, LX96Dark483;->hook()Z

    move-result v3

    if-nez v3, :cond_3

    goto :goto_2

    :cond_3
    long-to-double v0, v0

    sget-wide v3, LX96Tap500;->unit:D

    div-double v3, v0, v3

    float-to-double v5, v2

    mul-double/2addr v3, v5

    instance-of v2, p0, Ljava/lang/Float;

    if-eqz v2, :cond_4

    check-cast p0, Ljava/lang/Float;

    invoke-virtual {p0}, Ljava/lang/Float;->floatValue()F

    move-result p0

    float-to-double v5, p0

    const-wide/high16 v7, 0x4000000000000000L    # 2.0

    invoke-static {v7, v8, v5, v6}, Ljava/lang/Math;->pow(DD)D

    move-result-wide v5

    div-double/2addr v3, v5

    :cond_4
    const-wide/16 v5, 0x4

    const/4 p0, 0x0

    const/16 v2, 0x485

    invoke-static {v2, v5, v6, p0}, LX96Cfa187;->d(IJI)I

    move-result p0

    sput p0, LX96Tap500;->taken:I

    double-to-float p0, v3

    sput p0, LX96Tap500;->floor:F

    const/4 p0, 0x1

    sput-boolean p0, LX96Tap500;->waits:Z

    sget-object p0, Ljava/util/Locale;->US:Ljava/util/Locale;

    const-string v2, "X96_500 %s, %d faces: the room not under %.1f ms (viewfinder %.1f; off: %s)"

    sget-boolean v5, LX96Tap500;->tapped:Z

    if-eqz v5, :cond_5

    const-string v5, "tapped"

    goto :goto_1

    :cond_5
    const-string v5, "not tapped"

    :goto_1
    sget v6, LX96Tap500;->faces:I

    invoke-static {v6}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v6

    invoke-static {v3, v4}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v3

    sget-wide v7, LX96Tap500;->unit:D

    div-double/2addr v0, v7

    invoke-static {v0, v1}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v0

    const-string v1, "x96_tap500_off.txt"

    filled-new-array {v5, v6, v3, v0, v1}, [Ljava/lang/Object;

    move-result-object v0

    invoke-static {p0, v2, v0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "X96_500 photo as before: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_6
    :goto_2
    return-void
.end method

.method private static put(ID)V
    .locals 2

    int-to-long v0, p0

    double-to-float p0, p1

    invoke-static {p0}, Ljava/lang/Float;->floatToRawIntBits(F)I

    move-result p0

    const/16 p1, 0x486

    invoke-static {p1, v0, v1, p0}, LX96Cfa187;->d(IJI)I

    return-void
.end method

.method private static set(DDDD)V
    .locals 4

    const-class v0, LX96Dark483;

    monitor-enter v0

    const-wide/16 v1, 0x0

    const/4 v3, 0x1

    :try_start_0
    invoke-static {v3, v1, v2}, LX96Tap500;->put(ID)V

    const/4 v1, 0x2

    invoke-static {v1, p0, p1}, LX96Tap500;->put(ID)V

    const/16 p0, 0x1c

    invoke-static {p0, p6, p7}, LX96Tap500;->put(ID)V

    const/4 p0, 0x0

    invoke-static {p0, p2, p3}, LX96Tap500;->put(ID)V

    invoke-static {v3, p4, p5}, LX96Tap500;->put(ID)V

    monitor-exit v0

    return-void

    :catchall_0
    move-exception p0

    monitor-exit v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    throw p0
.end method

.method static shot()V
    .locals 9

    const/4 v0, 0x0

    sput-object v0, LX96Tap500;->begun:Ljava/lang/Thread;

    :try_start_0
    sget v0, LX96Tap500;->floor:F

    const/4 v1, 0x0

    cmpl-float v0, v0, v1

    if-lez v0, :cond_0

    sput v1, LX96Tap500;->floor:F

    const/4 v0, 0x0

    sput-boolean v0, LX96Tap500;->waits:Z

    const-wide/16 v5, 0x0

    const-wide/16 v7, 0x0

    const-wide/16 v1, 0x0

    const-wide/16 v3, 0x0

    invoke-static/range {v1 .. v8}, LX96Tap500;->set(DDDD)V

    :cond_0
    invoke-static {}, Lacquire;->on()Z

    move-result v0

    if-eqz v0, :cond_1

    invoke-static {}, LX96Tap500;->mode()Z

    move-result v0

    if-eqz v0, :cond_1

    const-string v0, "x96_tap500_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    if-nez v0, :cond_1

    invoke-static {}, Ljava/lang/Thread;->currentThread()Ljava/lang/Thread;

    move-result-object v0

    sput-object v0, LX96Tap500;->begun:Ljava/lang/Thread;
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "X96_500 photo as before: "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_1
    return-void
.end method

.method private static state(I)F
    .locals 3

    int-to-long v0, p0

    const/4 p0, 0x0

    const/16 v2, 0x485

    invoke-static {v2, v0, v1, p0}, LX96Cfa187;->d(IJI)I

    move-result p0

    invoke-static {p0}, Ljava/lang/Float;->intBitsToFloat(I)F

    move-result p0

    return p0
.end method
