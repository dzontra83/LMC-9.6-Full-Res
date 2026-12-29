.class public final LX96Uw027;
.super Ljava/lang/Object;
.source "X96Uw027.java"


# static fields
.field private static final AGE:J = 0x2bf20L

.field private static final ALONE:D = 1.12

.field private static final DARK:J = 0x59682f00L

.field private static final FAR:D

.field private static final GAP:J = 0x9c4L

.field private static final NEAR:D

.field private static final NIGHT:J = 0x6fc23ac00L

.field private static final OFF:Ljava/lang/String; = "x9u_uwsky027_off.txt"

.field private static final SAME:D = 1.03

.field private static final SETTLE:J = 0x3e8L

.field private static volatile last:J

.field private static volatile one:[D

.field private static volatile start:J


# direct methods
.method static constructor <clinit>()V
    .locals 2

    const-wide v0, 0x3ff2e147ae147ae1L    # 1.18

    invoke-static {v0, v1}, Ljava/lang/Math;->log(D)D

    move-result-wide v0

    sput-wide v0, LX96Uw027;->FAR:D

    const-wide v0, 0x3ff07ae147ae147bL    # 1.03

    invoke-static {v0, v1}, Ljava/lang/Math;->log(D)D

    move-result-wide v0

    sput-wide v0, LX96Uw027;->NEAR:D

    return-void
.end method

.method private constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method private static gains(Lpro;)[D
    .locals 6

    sget-object v0, Landroid/hardware/camera2/CaptureResult;->COLOR_CORRECTION_GAINS:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {p0, v0}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object p0

    check-cast p0, Landroid/hardware/camera2/params/RggbChannelVector;

    const/4 v0, 0x0

    if-nez p0, :cond_0

    return-object v0

    :cond_0
    invoke-virtual {p0}, Landroid/hardware/camera2/params/RggbChannelVector;->getGreenEven()F

    move-result v1

    invoke-virtual {p0}, Landroid/hardware/camera2/params/RggbChannelVector;->getGreenOdd()F

    move-result v2

    add-float/2addr v1, v2

    const/high16 v2, 0x40000000    # 2.0f

    div-float/2addr v1, v2

    float-to-double v1, v1

    invoke-virtual {p0}, Landroid/hardware/camera2/params/RggbChannelVector;->getRed()F

    move-result v3

    const/4 v4, 0x0

    cmpl-float v3, v3, v4

    if-lez v3, :cond_1

    invoke-virtual {p0}, Landroid/hardware/camera2/params/RggbChannelVector;->getBlue()F

    move-result v3

    cmpl-float v3, v3, v4

    if-lez v3, :cond_1

    invoke-virtual {p0}, Landroid/hardware/camera2/params/RggbChannelVector;->getGreenEven()F

    move-result v3

    cmpl-float v3, v3, v4

    if-lez v3, :cond_1

    invoke-virtual {p0}, Landroid/hardware/camera2/params/RggbChannelVector;->getGreenOdd()F

    move-result v3

    cmpl-float v3, v3, v4

    if-lez v3, :cond_1

    const/4 v0, 0x2

    new-array v0, v0, [D

    invoke-virtual {p0}, Landroid/hardware/camera2/params/RggbChannelVector;->getRed()F

    move-result v3

    float-to-double v3, v3

    div-double/2addr v3, v1

    const/4 v5, 0x0

    aput-wide v3, v0, v5

    invoke-virtual {p0}, Landroid/hardware/camera2/params/RggbChannelVector;->getBlue()F

    move-result p0

    float-to-double v3, p0

    div-double/2addr v3, v1

    const/4 p0, 0x1

    aput-wide v3, v0, p0

    :cond_1
    return-object v0
.end method

.method private static near(DD)Z
    .locals 4

    invoke-static {p0, p1}, Ljava/lang/Math;->log(D)D

    move-result-wide p0

    invoke-static {p2, p3}, Ljava/lang/Math;->log(D)D

    move-result-wide p2

    invoke-static {p0, p1}, Ljava/lang/Math;->abs(D)D

    move-result-wide v0

    sget-wide v2, LX96Uw027;->FAR:D

    cmpg-double v0, v0, v2

    if-gtz v0, :cond_0

    invoke-static {p2, p3}, Ljava/lang/Math;->abs(D)D

    move-result-wide v0

    cmpg-double v0, v0, v2

    if-gtz v0, :cond_0

    sub-double/2addr p0, p2

    invoke-static {p0, p1}, Ljava/lang/Math;->abs(D)D

    move-result-wide p0

    cmpg-double p0, p0, v2

    if-gtz p0, :cond_0

    const/4 p0, 0x1

    return p0

    :cond_0
    const/4 p0, 0x0

    return p0
.end method

.method static pick(Lpro;)LX96Wb487;
    .locals 23

    move-object/from16 v0, p0

    const/4 v1, 0x0

    if-eqz v0, :cond_9

    invoke-interface {v0}, Lpro;->b()Ljava/lang/String;

    move-result-object v2

    invoke-static {v2}, LX96Phone;->lens(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v2

    const-string v3, "4"

    invoke-virtual {v3, v2}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v2

    if-eqz v2, :cond_9

    const-string v2, "x9u_uwsky027_off.txt"

    invoke-static {v2}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v3

    if-nez v3, :cond_9

    sget v3, Lmod/update_data;->sAwbGains:I

    if-nez v3, :cond_9

    const-string v3, "pref_gcam_awb_key"

    invoke-static {v3}, Lmod/lens/LensValue;->SetLensKeyValue(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v3

    invoke-static {v3}, Lmod/Fix/Pref;->MenuValue(Ljava/lang/String;)I

    move-result v3

    if-nez v3, :cond_9

    invoke-static {v0}, LX96Uw027;->plain(Lpro;)Z

    move-result v3

    if-nez v3, :cond_0

    goto/16 :goto_3

    :cond_0
    invoke-static {v0}, LX96Uw027;->gains(Lpro;)[D

    move-result-object v3

    sget-object v4, LX96Uw027;->one:[D

    invoke-static {}, Lacquire;->vt468()J

    move-result-wide v5

    if-eqz v3, :cond_9

    const-wide/32 v7, 0x59682f00

    cmp-long v7, v5, v7

    if-gtz v7, :cond_1

    goto/16 :goto_3

    :cond_1
    if-nez v4, :cond_2

    const-wide/16 v7, -0x1

    goto :goto_0

    :cond_2
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v7

    const/4 v9, 0x3

    aget-wide v9, v4, v9

    double-to-long v9, v9

    sub-long/2addr v7, v9

    :goto_0
    const/4 v11, 0x1

    const/4 v12, 0x0

    if-eqz v4, :cond_3

    const-wide/16 v13, 0x0

    cmp-long v13, v7, v13

    if-ltz v13, :cond_3

    const-wide/32 v13, 0x2bf20

    cmp-long v13, v7, v13

    if-gtz v13, :cond_3

    const/4 v13, 0x2

    aget-wide v13, v4, v13

    const-wide v15, 0x41d65a0bc0000000L    # 1.5E9

    cmpl-double v13, v13, v15

    if-lez v13, :cond_3

    aget-wide v13, v4, v12

    const-wide v15, 0x3ff07ae147ae147bL    # 1.03

    mul-double/2addr v13, v15

    aget-wide v17, v3, v12

    div-double v13, v13, v17

    aget-wide v17, v4, v11

    mul-double v17, v17, v15

    aget-wide v19, v3, v11

    const-wide/16 v21, 0x3e8

    div-double v9, v17, v19

    invoke-static {v13, v14, v9, v10}, LX96Uw027;->near(DD)Z

    move-result v9

    if-eqz v9, :cond_4

    aget-wide v5, v4, v12

    mul-double/2addr v5, v15

    aget-wide v9, v3, v12

    div-double/2addr v5, v9

    aget-wide v9, v4, v11

    mul-double/2addr v9, v15

    aget-wide v11, v3, v11

    div-double/2addr v9, v11

    div-long v7, v7, v21

    new-instance v4, Ljava/lang/StringBuilder;

    const-string v11, "as 1x "

    invoke-direct {v4, v11}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v4, v7, v8}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v7, " s ago"

    invoke-virtual {v4, v7}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v4

    invoke-static {v5, v6}, Ljava/lang/Math;->log(D)D

    move-result-wide v7

    invoke-static {v7, v8}, Ljava/lang/Math;->abs(D)D

    move-result-wide v7

    sget-wide v11, LX96Uw027;->NEAR:D

    cmpg-double v7, v7, v11

    if-gez v7, :cond_6

    invoke-static {v9, v10}, Ljava/lang/Math;->log(D)D

    move-result-wide v7

    invoke-static {v7, v8}, Ljava/lang/Math;->abs(D)D

    move-result-wide v7

    cmpg-double v7, v7, v11

    if-gez v7, :cond_6

    const-string v0, "the same as 1x already"

    invoke-static {v3, v0}, LX96Uw027;->say([DLjava/lang/String;)V

    return-object v1

    :cond_3
    const-wide/16 v21, 0x3e8

    :cond_4
    const-wide v9, 0x6fc23ac00L

    cmp-long v5, v5, v9

    if-ltz v5, :cond_7

    aget-wide v5, v3, v12

    const-wide v9, 0x3fff333333333333L    # 1.95

    cmpg-double v12, v5, v9

    if-ltz v12, :cond_7

    const-wide v12, 0x400199999999999aL    # 2.2

    cmpl-double v5, v5, v12

    if-gtz v5, :cond_7

    aget-wide v5, v3, v11

    const-wide v11, 0x3ffb333333333333L    # 1.7

    cmpg-double v11, v5, v11

    if-ltz v11, :cond_7

    cmpl-double v5, v5, v9

    if-lez v5, :cond_5

    goto :goto_1

    :cond_5
    const-wide v5, 0x3ff1eb851eb851ecL    # 1.12

    const-wide/high16 v9, 0x3ff0000000000000L    # 1.0

    const-string v4, "night, 1x not seen in this light"

    :cond_6
    sget-object v1, Landroid/hardware/camera2/CaptureResult;->COLOR_CORRECTION_GAINS:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {v0, v1}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v1

    check-cast v1, Landroid/hardware/camera2/params/RggbChannelVector;

    sget-object v7, Ljava/util/Locale;->US:Ljava/util/Locale;

    invoke-static {v5, v6}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v8

    invoke-static {v9, v10}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v11

    filled-new-array {v8, v11, v4, v2}, [Ljava/lang/Object;

    move-result-object v2

    const-string v4, "red x %.3f, blue x %.3f, %s (off: %s)"

    invoke-static {v7, v4, v2}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v2

    invoke-static {v3, v2}, LX96Uw027;->say([DLjava/lang/String;)V

    new-instance v2, LX96Wb487;

    new-instance v3, Landroid/hardware/camera2/params/RggbChannelVector;

    invoke-virtual {v1}, Landroid/hardware/camera2/params/RggbChannelVector;->getRed()F

    move-result v4

    float-to-double v7, v4

    mul-double/2addr v7, v5

    double-to-float v4, v7

    invoke-virtual {v1}, Landroid/hardware/camera2/params/RggbChannelVector;->getGreenEven()F

    move-result v5

    invoke-virtual {v1}, Landroid/hardware/camera2/params/RggbChannelVector;->getGreenOdd()F

    move-result v6

    invoke-virtual {v1}, Landroid/hardware/camera2/params/RggbChannelVector;->getBlue()F

    move-result v1

    float-to-double v7, v1

    mul-double/2addr v7, v9

    double-to-float v1, v7

    invoke-direct {v3, v4, v5, v6, v1}, Landroid/hardware/camera2/params/RggbChannelVector;-><init>(FFFF)V

    invoke-direct {v2, v0, v3}, LX96Wb487;-><init>(Lpro;Landroid/hardware/camera2/params/RggbChannelVector;)V

    return-object v2

    :cond_7
    :goto_1
    if-nez v4, :cond_8

    const-string v0, "1x not seen"

    goto :goto_2

    :cond_8
    div-long v7, v7, v21

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v2, "1x "

    invoke-direct {v0, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, v7, v8}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v2, " s ago, other light or too old"

    invoke-virtual {v0, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    :goto_2
    new-instance v2, Ljava/lang/StringBuilder;

    const-string v4, "the camera\'s own ("

    invoke-direct {v2, v4}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, ")"

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v3, v0}, LX96Uw027;->say([DLjava/lang/String;)V

    :cond_9
    :goto_3
    return-object v1
.end method

.method private static plain(Lpro;)Z
    .locals 4

    invoke-interface {p0}, Lpro;->i()Ljava/util/Map;

    move-result-object v0

    const/4 v1, 0x0

    if-eqz v0, :cond_0

    invoke-interface {v0}, Ljava/util/Map;->isEmpty()Z

    move-result v0

    if-nez v0, :cond_0

    return v1

    :cond_0
    sget-object v0, Landroid/hardware/camera2/CaptureResult;->CONTROL_AWB_MODE:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {p0, v0}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v0

    const/4 v2, 0x1

    if-eqz v0, :cond_1

    check-cast v0, Ljava/lang/Integer;

    invoke-virtual {v0}, Ljava/lang/Integer;->intValue()I

    move-result v0

    if-ne v0, v2, :cond_2

    :cond_1
    sget-object v0, Ljava/lang/Boolean;->TRUE:Ljava/lang/Boolean;

    sget-object v3, Landroid/hardware/camera2/CaptureResult;->CONTROL_AWB_LOCK:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {p0, v3}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v3

    invoke-virtual {v0, v3}, Ljava/lang/Boolean;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-nez v0, :cond_2

    sget-object v0, Landroid/hardware/camera2/CaptureResult;->COLOR_CORRECTION_TRANSFORM:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {p0, v0}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object p0

    if-eqz p0, :cond_2

    return v2

    :cond_2
    return v1
.end method

.method private static say([DLjava/lang/String;)V
    .locals 4

    sget-object v0, Ljava/util/Locale;->US:Ljava/util/Locale;

    const/4 v1, 0x0

    aget-wide v1, p0, v1

    invoke-static {v1, v2}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v1

    const/4 v2, 0x1

    aget-wide v2, p0, v2

    invoke-static {v2, v3}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object p0

    filled-new-array {v1, p0}, [Ljava/lang/Object;

    move-result-object p0

    const-string v1, "X9U_027 ultrawide: camera red %.3f blue %.3f: "

    invoke-static {v0, v1, p0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    invoke-direct {v0}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    return-void
.end method

.method public static seen(Lpro;)V
    .locals 10

    if-eqz p0, :cond_4

    :try_start_0
    const-string v0, "3"

    invoke-interface {p0}, Lpro;->b()Ljava/lang/String;

    move-result-object v1

    invoke-static {v1}, LX96Phone;->lens(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v1

    invoke-virtual {v0, v1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-nez v0, :cond_0

    goto :goto_0

    :cond_0
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v0

    sget-wide v2, LX96Uw027;->last:J

    sub-long v2, v0, v2

    const-wide/16 v4, 0x9c4

    cmp-long v2, v2, v4

    if-gtz v2, :cond_1

    sget-wide v2, LX96Uw027;->last:J

    cmp-long v2, v0, v2

    if-gez v2, :cond_2

    :cond_1
    sput-wide v0, LX96Uw027;->start:J

    :cond_2
    sput-wide v0, LX96Uw027;->last:J

    sget-wide v2, LX96Uw027;->start:J

    sub-long v2, v0, v2

    const-wide/16 v4, 0x3e8

    cmp-long v2, v2, v4

    if-ltz v2, :cond_4

    invoke-static {p0}, LX96Uw027;->plain(Lpro;)Z

    move-result v2

    if-nez v2, :cond_3

    goto :goto_0

    :cond_3
    invoke-static {p0}, LX96Uw027;->gains(Lpro;)[D

    move-result-object p0

    if-eqz p0, :cond_4

    const/4 v2, 0x0

    aget-wide v3, p0, v2

    const/4 v5, 0x1

    aget-wide v6, p0, v5

    invoke-static {}, Lacquire;->vt468()J

    move-result-wide v8

    long-to-double v8, v8

    long-to-double v0, v0

    const/4 p0, 0x4

    new-array p0, p0, [D

    aput-wide v3, p0, v2

    aput-wide v6, p0, v5

    const/4 v2, 0x2

    aput-wide v8, p0, v2

    const/4 v2, 0x3

    aput-wide v0, p0, v2

    sput-object p0, LX96Uw027;->one:[D
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    const/4 p0, 0x0

    sput-object p0, LX96Uw027;->one:[D

    :cond_4
    :goto_0
    return-void
.end method
