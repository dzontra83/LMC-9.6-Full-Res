.class public final LX96Sky505;
.super Ljava/lang/Object;
.source "X96Sky505.java"


# static fields
.field private static final BRIGHT:D = 1.2E9

.field private static final DAYLIGHT:D = 0.95

.field private static final FRESH:J = 0xbb8L

.field static final OFF:Ljava/lang/String; = "x96_sky505_off.txt"

.field private static volatile colour:[D


# direct methods
.method private constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method static daylight(DD)D
    .locals 0

    div-double/2addr p0, p2

    const-wide p2, 0x3feb333333333333L    # 0.85

    sub-double/2addr p0, p2

    const-wide/high16 p2, 0x3fd0000000000000L    # 0.25

    div-double/2addr p0, p2

    const-wide/high16 p2, 0x3ff0000000000000L    # 1.0

    invoke-static {p2, p3, p0, p1}, Ljava/lang/Math;->min(DD)D

    move-result-wide p0

    const-wide/16 p2, 0x0

    invoke-static {p2, p3, p0, p1}, Ljava/lang/Math;->max(DD)D

    move-result-wide p0

    return-wide p0
.end method

.method static fresh()D
    .locals 7

    sget-object v0, LX96Sky505;->colour:[D

    if-nez v0, :cond_0

    const-wide/high16 v1, -0x4010000000000000L    # -1.0

    goto :goto_0

    :cond_0
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v1

    long-to-double v1, v1

    const/4 v3, 0x1

    aget-wide v3, v0, v3

    sub-double/2addr v1, v3

    :goto_0
    const-wide/16 v3, 0x0

    cmpl-double v5, v1, v3

    if-ltz v5, :cond_1

    const-wide v5, 0x40a7700000000000L    # 3000.0

    cmpg-double v1, v1, v5

    if-gtz v1, :cond_1

    const/4 v1, 0x0

    aget-wide v0, v0, v1

    return-wide v0

    :cond_1
    return-wide v3
.end method

.method private static lens()D
    .locals 2

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v1, "X96CAM"

    invoke-virtual {v0, v1}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    const-string v1, "3"

    invoke-virtual {v1, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v1

    if-eqz v1, :cond_0

    const-wide/high16 v0, 0x3ff0000000000000L    # 1.0

    return-wide v0

    :cond_0
    const-string v1, "4"

    invoke-virtual {v1, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v1

    if-eqz v1, :cond_1

    const-wide v0, 0x3ff999999999999aL    # 1.6

    return-wide v0

    :cond_1
    const-string v1, "5"

    invoke-virtual {v1, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v1

    if-nez v1, :cond_3

    const-string v1, "9"

    invoke-virtual {v1, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_2

    goto :goto_0

    :cond_2
    const-wide/16 v0, 0x0

    return-wide v0

    :cond_3
    :goto_0
    const-wide v0, 0x4003333333333333L    # 2.4

    return-wide v0
.end method

.method static outside(J)Z
    .locals 10

    sget-object v0, LX96Sky505;->colour:[D

    invoke-static {}, LX96Sky505;->lens()D

    move-result-wide v1

    const/4 v3, 0x1

    if-nez v0, :cond_0

    const-wide/high16 v4, -0x4010000000000000L    # -1.0

    goto :goto_0

    :cond_0
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v4

    long-to-double v4, v4

    aget-wide v6, v0, v3

    sub-double/2addr v4, v6

    :goto_0
    const-wide/16 v6, 0x0

    cmp-long v6, p0, v6

    const/4 v7, 0x0

    if-lez v6, :cond_1

    const-wide/16 v8, 0x0

    cmpl-double v6, v1, v8

    if-lez v6, :cond_1

    cmpl-double v6, v4, v8

    if-ltz v6, :cond_1

    const-wide v8, 0x40a7700000000000L    # 3000.0

    cmpg-double v4, v4, v8

    if-gtz v4, :cond_1

    long-to-double p0, p0

    const-wide v4, 0x41d1e1a300000000L    # 1.2E9

    mul-double/2addr v1, v4

    cmpg-double p0, p0, v1

    if-gtz p0, :cond_1

    aget-wide p0, v0, v7

    const-wide v0, 0x3fee666666666666L    # 0.95

    cmpl-double p0, p0, v0

    if-ltz p0, :cond_1

    return v3

    :cond_1
    return v7
.end method

.method static ratio()D
    .locals 2

    sget-object v0, LX96Sky505;->colour:[D

    if-nez v0, :cond_0

    const-wide/16 v0, 0x0

    return-wide v0

    :cond_0
    const/4 v1, 0x0

    aget-wide v0, v0, v1

    return-wide v0
.end method

.method public static seen(Lpro;)V
    .locals 7

    if-nez p0, :cond_0

    goto :goto_2

    :cond_0
    const/4 v0, 0x0

    :try_start_0
    sget-object v1, Landroid/hardware/camera2/CaptureResult;->CONTROL_AWB_MODE:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {p0, v1}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v1

    sget-object v2, Landroid/hardware/camera2/CaptureResult;->COLOR_CORRECTION_GAINS:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {p0, v2}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object p0

    check-cast p0, Landroid/hardware/camera2/params/RggbChannelVector;

    if-eqz p0, :cond_3

    const/4 v2, 0x1

    if-eqz v1, :cond_1

    check-cast v1, Ljava/lang/Integer;

    invoke-virtual {v1}, Ljava/lang/Integer;->intValue()I

    move-result v1

    if-ne v1, v2, :cond_3

    :cond_1
    invoke-virtual {p0}, Landroid/hardware/camera2/params/RggbChannelVector;->getRed()F

    move-result v1

    const/4 v3, 0x0

    cmpl-float v1, v1, v3

    if-lez v1, :cond_3

    invoke-virtual {p0}, Landroid/hardware/camera2/params/RggbChannelVector;->getBlue()F

    move-result v1

    cmpl-float v1, v1, v3

    if-gtz v1, :cond_2

    goto :goto_0

    :cond_2
    invoke-virtual {p0}, Landroid/hardware/camera2/params/RggbChannelVector;->getRed()F

    move-result v1

    invoke-virtual {p0}, Landroid/hardware/camera2/params/RggbChannelVector;->getBlue()F

    move-result p0

    div-float/2addr v1, p0

    float-to-double v3, v1

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v5

    long-to-double v5, v5

    const/4 p0, 0x2

    new-array p0, p0, [D

    const/4 v1, 0x0

    aput-wide v3, p0, v1

    aput-wide v5, p0, v2

    goto :goto_1

    :cond_3
    :goto_0
    move-object p0, v0

    :goto_1
    sput-object p0, LX96Sky505;->colour:[D
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    sput-object v0, LX96Sky505;->colour:[D

    :goto_2
    return-void
.end method

.method static tell(J)Ljava/lang/String;
    .locals 7

    sget-object v0, LX96Sky505;->colour:[D

    invoke-static {}, LX96Sky505;->lens()D

    move-result-wide v1

    sget-object v3, Ljava/util/Locale;->US:Ljava/util/Locale;

    const-wide/16 v4, 0x0

    cmpl-double v6, v1, v4

    long-to-double p0, p0

    if-lez v6, :cond_0

    div-double/2addr p0, v1

    :cond_0
    invoke-static {p0, p1}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object p0

    if-nez v0, :cond_1

    goto :goto_0

    :cond_1
    const/4 p1, 0x0

    aget-wide v4, v0, p1

    :goto_0
    invoke-static {v4, v5}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object p1

    filled-new-array {p0, p1}, [Ljava/lang/Object;

    move-result-object p0

    const-string p1, "%.2e ns x ISO, red / blue %.2f"

    invoke-static {v3, p1, p0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    return-object p0
.end method
