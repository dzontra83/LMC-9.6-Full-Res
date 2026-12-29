.class public final LX96Phone;
.super Ljava/lang/Object;
.source "X96Phone.java"


# static fields
.field private static final CORNER:Ljava/lang/String; = "x9u_corner020_off.txt"

.field private static final EVEN:Ljava/lang/String; = "x9u_even020_off.txt"

.field private static final FOCUS:Ljava/lang/String; = "x9u_focus019_off.txt"

.field private static final KEYS:Ljava/lang/String; = "x9u_oplusis012_off.txt"

.field static final LONGEST:J = 0xbebc200L

.field private static final MERGE:Ljava/lang/String; = "x9u_merge020_off.txt"

.field private static final NAMES:[Ljava/lang/CharSequence;

.field private static final NOISE:Ljava/lang/String; = "x9u_3xnoise013_off.txt"

.field private static final OIS:Ljava/lang/String; = "x9u_vfois007_off.txt"

.field private static final REAL:Ljava/lang/String; = "x9u_realiso018_off.txt"

.field private static final SHADE:Ljava/lang/String; = "x9u_shade019_off.txt"

.field private static final STILL:Ljava/lang/String; = "x9u_lensskip005_off.txt"

.field static final TOP:I = 0x3200

.field private static final TYPE:Ljava/lang/String; = "x9u_ses019_off.txt"

.field private static at:J = 0x0L

.field private static volatile cam:Ljava/lang/String; = ""

.field private static dark:Z = false

.field private static volatile even:F = 0.0f

.field private static evened:Z = false

.field private static first:F = 0.0f

.field private static front:I = 0x0

.field private static full:J = 0x0L

.field private static gen:Ljava/lang/Object; = null

.field private static gone:I = 0x0

.field private static noise:Z = false

.field private static ois:Z = false

.field private static final photos:Ljava/util/ArrayDeque;
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "Ljava/util/ArrayDeque<",
            "[J>;"
        }
    .end annotation
.end field

.field private static share:F = 0.0f

.field private static volatile sheet:Ljava/lang/String; = ""

.field private static told:Ljava/lang/String;

.field private static was:J


# direct methods
.method static constructor <clinit>()V
    .locals 3

    const/4 v0, 0x4

    new-array v0, v0, [Ljava/lang/CharSequence;

    const/4 v1, 0x0

    const-string v2, "ER (Ed remosaic, merge 1)"

    aput-object v2, v0, v1

    const/4 v1, 0x1

    const-string v2, "SR (OPPO remosaic, merge 1; 3x: GR1)"

    aput-object v2, v0, v1

    const/4 v1, 0x2

    const-string v2, "GR3 (quad RAW, merge 3)"

    aput-object v2, v0, v1

    const/4 v1, 0x3

    const-string v2, "GR1 (quad RAW, Sabre merge 1)"

    aput-object v2, v0, v1

    sput-object v0, LX96Phone;->NAMES:[Ljava/lang/CharSequence;

    new-instance v0, Ljava/util/ArrayDeque;

    invoke-direct {v0}, Ljava/util/ArrayDeque;-><init>()V

    sput-object v0, LX96Phone;->photos:Ljava/util/ArrayDeque;

    const-string v0, ""

    sput-object v0, LX96Phone;->told:Ljava/lang/String;

    const/high16 v0, 0x3f800000    # 1.0f

    sput v0, LX96Phone;->share:F

    const/4 v0, -0x1

    sput v0, LX96Phone;->front:I

    return-void
.end method

.method private constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method private static back(Ljava/lang/Object;Ljava/lang/Object;)[Ljava/lang/Object;
    .locals 13

    sget-wide v0, LX96Phone;->was:J

    const-wide/16 v2, 0x0

    cmp-long v0, v0, v2

    if-lez v0, :cond_0

    instance-of v0, p0, Ljava/lang/Long;

    if-eqz v0, :cond_0

    instance-of v0, p1, Ljava/lang/Integer;

    if-eqz v0, :cond_0

    move-object v0, p0

    check-cast v0, Ljava/lang/Long;

    invoke-virtual {v0}, Ljava/lang/Long;->longValue()J

    move-result-wide v1

    sget-wide v3, LX96Phone;->was:J

    cmp-long v1, v1, v3

    if-lez v1, :cond_0

    invoke-virtual {v0}, Ljava/lang/Long;->longValue()J

    move-result-wide v1

    move-object v3, p1

    check-cast v3, Ljava/lang/Integer;

    invoke-virtual {v3}, Ljava/lang/Integer;->intValue()I

    move-result v3

    int-to-long v3, v3

    mul-long/2addr v1, v3

    sget-wide v3, LX96Phone;->was:J

    const-wide/16 v5, 0x640

    div-long v7, v1, v5

    invoke-static {v3, v4, v7, v8}, Ljava/lang/Math;->max(JJ)J

    move-result-wide v3

    long-to-double v7, v1

    sget-wide v9, LX96Phone;->full:J

    long-to-double v9, v9

    const-wide v11, 0x3fef0a3d70a3d70aL    # 0.97

    mul-double/2addr v9, v11

    cmpg-double v7, v7, v9

    if-gez v7, :cond_0

    invoke-virtual {v0}, Ljava/lang/Long;->longValue()J

    move-result-wide v7

    cmp-long v0, v3, v7

    if-gez v0, :cond_0

    invoke-static {v3, v4}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object p0

    div-long/2addr v1, v3

    invoke-static {v5, v6, v1, v2}, Ljava/lang/Math;->min(JJ)J

    move-result-wide v0

    long-to-int p1, v0

    invoke-static {p1}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object p1

    filled-new-array {p0, p1}, [Ljava/lang/Object;

    move-result-object p0

    return-object p0

    :cond_0
    filled-new-array {p0, p1}, [Ljava/lang/Object;

    move-result-object p0

    return-object p0
.end method

.method static backEt(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;
    .locals 0

    invoke-static {p0, p1}, LX96Phone;->back(Ljava/lang/Object;Ljava/lang/Object;)[Ljava/lang/Object;

    move-result-object p0

    const/4 p1, 0x0

    aget-object p0, p0, p1

    return-object p0
.end method

.method static backIso(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;
    .locals 0

    invoke-static {p0, p1}, LX96Phone;->back(Ljava/lang/Object;Ljava/lang/Object;)[Ljava/lang/Object;

    move-result-object p0

    const/4 p1, 0x1

    aget-object p0, p0, p1

    return-object p0
.end method

.method private static boost(Lpro;Ljava/lang/String;Z)I
    .locals 4

    sget-object v0, Landroid/hardware/camera2/CaptureResult;->CONTROL_POST_RAW_SENSITIVITY_BOOST:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {p0, v0}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v0

    sget-object v1, Landroid/hardware/camera2/CaptureResult;->SENSOR_SENSITIVITY:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {p0, v1}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object p0

    instance-of v1, v0, Ljava/lang/Integer;

    const/16 v2, 0x64

    if-eqz v1, :cond_0

    check-cast v0, Ljava/lang/Integer;

    invoke-virtual {v0}, Ljava/lang/Integer;->intValue()I

    move-result v1

    const/16 v3, 0x1900

    if-gt v1, v3, :cond_0

    invoke-virtual {v0}, Ljava/lang/Integer;->intValue()I

    move-result v0

    invoke-static {v2, v0}, Ljava/lang/Math;->max(II)I

    move-result v2

    :cond_0
    if-nez p2, :cond_3

    invoke-static {p1}, LX96Phone;->ends(Ljava/lang/String;)Z

    move-result p2

    if-eqz p2, :cond_3

    instance-of p2, p0, Ljava/lang/Integer;

    if-nez p2, :cond_1

    goto :goto_1

    :cond_1
    check-cast p0, Ljava/lang/Integer;

    invoke-virtual {p0}, Ljava/lang/Integer;->intValue()I

    move-result p0

    const-string p2, "3"

    invoke-virtual {p2, p1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result p1

    if-eqz p1, :cond_2

    const/16 p1, 0x20

    goto :goto_0

    :cond_2
    const/16 p1, 0x58

    :goto_0
    div-int/2addr p0, p1

    invoke-static {v2, p0}, Ljava/lang/Math;->max(II)I

    move-result p0

    return p0

    :cond_3
    :goto_1
    return v2
.end method

.method static bright(D)F
    .locals 8

    const-string v0, "2"

    sget-object v1, LX96Phone;->cam:Ljava/lang/String;

    invoke-virtual {v0, v1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    const/high16 v1, 0x3f800000    # 1.0f

    if-eqz v0, :cond_0

    move v0, v1

    goto :goto_0

    :cond_0
    const-string v0, "5"

    sget-object v2, LX96Phone;->cam:Ljava/lang/String;

    invoke-virtual {v0, v2}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_1

    const/high16 v0, 0x40400000    # 3.0f

    goto :goto_0

    :cond_1
    const/high16 v0, 0x3fc00000    # 1.5f

    :goto_0
    const-wide/16 v2, 0x0

    cmpg-double v2, p0, v2

    const/4 v3, 0x0

    if-gtz v2, :cond_2

    move p0, v3

    goto :goto_1

    :cond_2
    const-wide v4, 0x41b7d78400000000L    # 4.0E8

    float-to-double v6, v0

    mul-double/2addr v6, v4

    div-double/2addr p0, v6

    const-wide/high16 v4, 0x4000000000000000L    # 2.0

    sub-double/2addr v4, p0

    double-to-float p0, v4

    :goto_1
    invoke-static {v1, p0}, Ljava/lang/Math;->min(FF)F

    move-result p0

    invoke-static {v3, p0}, Ljava/lang/Math;->max(FF)F

    move-result p0

    const/high16 p1, 0x41a00000    # 20.0f

    mul-float/2addr p0, p1

    return p0
.end method

.method static burst(Landroid/hardware/camera2/CameraDevice;Landroid/hardware/camera2/CaptureRequest$Builder;)V
    .locals 4

    invoke-virtual {p0}, Landroid/hardware/camera2/CameraDevice;->getId()Ljava/lang/String;

    move-result-object p0

    const-string v0, "quick_save"

    invoke-static {v0}, LX96Phone;->mode(Ljava/lang/String;)I

    move-result v0

    const/4 v1, 0x1

    if-ne v0, v1, :cond_0

    goto :goto_0

    :cond_0
    const/4 v1, 0x0

    :goto_0
    invoke-static {p0, v1}, LX96Phone;->sensor(Ljava/lang/String;Z)I

    move-result v0

    invoke-static {p0}, LX96Phone;->note(Ljava/lang/String;)V

    if-gez v0, :cond_1

    new-instance p1, Ljava/lang/StringBuilder;

    const-string v0, "X9U_016 camera "

    invoke-direct {p1, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, " has no 50 MP mode"

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    return-void

    :cond_1
    new-instance v1, Landroid/hardware/camera2/CaptureRequest$Key;

    const-string v2, "com.oplus.engineercamera.agingtest.mode.select"

    const-class v3, [I

    invoke-direct {v1, v2, v3}, Landroid/hardware/camera2/CaptureRequest$Key;-><init>(Ljava/lang/String;Ljava/lang/Class;)V

    filled-new-array {v0}, [I

    move-result-object v2

    invoke-virtual {p1, v1, v2}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    new-instance v1, Landroid/hardware/camera2/CaptureRequest$Key;

    const-string v2, "com.qti.sensorbps.mode_index"

    const-class v3, Ljava/lang/Integer;

    invoke-direct {v1, v2, v3}, Landroid/hardware/camera2/CaptureRequest$Key;-><init>(Ljava/lang/String;Ljava/lang/Class;)V

    invoke-static {v0}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v2

    invoke-virtual {p1, v1, v2}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    new-instance p1, Ljava/lang/StringBuilder;

    const-string v1, "X9U_016 50 MP burst: camera "

    invoke-direct {p1, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, ", sensor mode "

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p1, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {p1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    return-void
.end method

.method static chosen(I)I
    .locals 0

    return p0
.end method

.method static corner(Ljava/lang/Object;)V
    .locals 3

    :try_start_0
    instance-of v0, p0, Lcom/google/googlex/gcam/ShotParams;

    if-eqz v0, :cond_0

    sget-object v0, LX96Phone;->cam:Ljava/lang/String;

    invoke-static {v0}, LX96Phone;->rear(Ljava/lang/String;)Z

    move-result v0

    if-eqz v0, :cond_0

    const-string v0, "x9u_corner020_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    if-nez v0, :cond_0

    check-cast p0, Lcom/google/googlex/gcam/ShotParams;

    iget-wide v0, p0, Lcom/google/googlex/gcam/ShotParams;->a:J

    const/4 v2, 0x0

    invoke-static {v0, v1, p0, v2}, Lcom/google/googlex/gcam/GcamModuleJNI;->ShotParams_extra_finish_vignetting_enabled_set(JLcom/google/googlex/gcam/ShotParams;Z)V

    sget-boolean p0, LX96Phone;->dark:Z

    if-nez p0, :cond_0

    const/4 p0, 0x1

    sput-boolean p0, LX96Phone;->dark:Z

    const-string p0, "X9U_020 GCam\'s own vignette is off (off: x9u_corner020_off.txt)"

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "X9U_020 corners as before: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_0
    return-void
.end method

.method private static ends(Ljava/lang/String;)Z
    .locals 1

    const-string v0, "3"

    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-nez v0, :cond_1

    const-string v0, "5"

    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result p0

    if-eqz p0, :cond_0

    goto :goto_0

    :cond_0
    const/4 p0, 0x0

    return p0

    :cond_1
    :goto_0
    const/4 p0, 0x1

    return p0
.end method

.method static et(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;
    .locals 1

    const/4 v0, 0x0

    invoke-static {p0, p1, v0}, LX96Phone;->plan(Ljava/lang/Object;Ljava/lang/Object;Z)[Ljava/lang/Object;

    move-result-object p0

    aget-object p0, p0, v0

    return-object p0
.end method

.method public static even(IIIIF)F
    .locals 2

    or-int v0, p0, p1

    if-nez v0, :cond_0

    :try_start_0
    invoke-static {}, LX96Phone;->stops()F

    move-result v0

    sput v0, LX96Phone;->even:F

    :cond_0
    sget v0, LX96Phone;->even:F

    const/4 v1, 0x0

    cmpl-float v0, v0, v1

    if-lez v0, :cond_2

    const/4 v0, 0x2

    if-lt p2, v0, :cond_2

    if-ge p3, v0, :cond_1

    goto :goto_0

    :cond_1
    int-to-float p0, p0

    const/high16 v0, 0x40000000    # 2.0f

    mul-float/2addr p0, v0

    add-int/lit8 p2, p2, -0x1

    int-to-float p2, p2

    div-float/2addr p0, p2

    const/high16 p2, 0x3f800000    # 1.0f

    sub-float/2addr p0, p2

    int-to-float p1, p1

    mul-float/2addr p1, v0

    add-int/lit8 p3, p3, -0x1

    int-to-float p3, p3

    div-float/2addr p1, p3

    sub-float/2addr p1, p2

    sget p2, LX96Phone;->even:F

    float-to-double p2, p2

    const/high16 v0, 0x41800000    # 16.0f

    mul-float/2addr v0, p0

    mul-float/2addr v0, p0

    const/high16 p0, 0x41100000    # 9.0f

    mul-float/2addr p0, p1

    mul-float/2addr p0, p1

    add-float/2addr v0, p0

    const/high16 p0, 0x41c80000    # 25.0f

    div-float/2addr v0, p0

    float-to-double p0, v0

    const-wide/high16 v0, 0x3ff4000000000000L    # 1.25

    invoke-static {p0, p1, v0, v1}, Ljava/lang/Math;->pow(DD)D

    move-result-wide p0

    mul-double/2addr p2, p0

    const-wide/high16 p0, 0x4000000000000000L    # 2.0

    invoke-static {p0, p1, p2, p3}, Ljava/lang/Math;->pow(DD)D

    move-result-wide p0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    double-to-float p0, p0

    mul-float/2addr p4, p0

    :catchall_0
    :cond_2
    :goto_0
    return p4
.end method

.method private static fit(Ljava/lang/Object;Ljava/lang/Object;Z)[Ljava/lang/Object;
    .locals 12

    invoke-static {}, LX96Phone;->top()I

    move-result v0

    instance-of v1, p0, Ljava/lang/Long;

    if-eqz v1, :cond_6

    instance-of v1, p1, Ljava/lang/Integer;

    if-eqz v1, :cond_6

    move-object v1, p1

    check-cast v1, Ljava/lang/Integer;

    invoke-virtual {v1}, Ljava/lang/Integer;->intValue()I

    move-result v2

    if-gt v2, v0, :cond_0

    goto/16 :goto_2

    :cond_0
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v2

    const-string v3, "X96MANUALNS"

    invoke-interface {v2, v3}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v3

    if-nez v3, :cond_5

    const-string v3, "x96_manualiso238_off.txt"

    invoke-interface {v2, v3}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    if-eqz v2, :cond_1

    goto/16 :goto_1

    :cond_1
    move-object v2, p0

    check-cast v2, Ljava/lang/Long;

    invoke-virtual {v2}, Ljava/lang/Long;->longValue()J

    move-result-wide v2

    invoke-virtual {v1}, Ljava/lang/Integer;->intValue()I

    move-result v1

    int-to-long v4, v1

    mul-long/2addr v4, v2

    int-to-long v6, v0

    div-long v8, v4, v6

    invoke-static {}, Lacquire;->he()Z

    move-result v1

    if-eqz v1, :cond_2

    const-wide/32 v10, 0xbebc200

    goto :goto_0

    :cond_2
    const-string v1, "5"

    sget-object v10, LX96Phone;->cam:Ljava/lang/String;

    invoke-virtual {v1, v10}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v1

    if-eqz v1, :cond_3

    const-wide/32 v10, 0x3f940ab

    goto :goto_0

    :cond_3
    const-wide/32 v10, 0x5f5e100

    :goto_0
    invoke-static {v8, v9, v10, v11}, Ljava/lang/Math;->min(JJ)J

    move-result-wide v8

    invoke-static {v2, v3, v8, v9}, Ljava/lang/Math;->max(JJ)J

    move-result-wide v1

    div-long/2addr v4, v1

    invoke-static {v6, v7, v4, v5}, Ljava/lang/Math;->min(JJ)J

    move-result-wide v3

    long-to-int v3, v3

    if-eqz p2, :cond_4

    sget-object p2, LX96Phone;->cam:Ljava/lang/String;

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    invoke-static {p1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p1

    new-instance v4, Ljava/lang/StringBuilder;

    const-string v5, "X9U_018 the frames of camera "

    invoke-direct {v4, v5}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v4, p2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p2, " end at ISO "

    invoke-virtual {v4, p2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p2, ": "

    invoke-virtual {v4, p2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, " ns ISO "

    invoke-virtual {v4, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p1, " -> "

    invoke-virtual {v4, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v1, v2}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    invoke-virtual {v4, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v3}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, " (off: x9u_realiso018_off.txt)"

    invoke-virtual {v4, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_4
    invoke-static {v1, v2}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object p0

    invoke-static {v3}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object p1

    filled-new-array {p0, p1}, [Ljava/lang/Object;

    move-result-object p0

    return-object p0

    :cond_5
    :goto_1
    filled-new-array {p0, p1}, [Ljava/lang/Object;

    move-result-object p0

    return-object p0

    :cond_6
    :goto_2
    filled-new-array {p0, p1}, [Ljava/lang/Object;

    move-result-object p0

    return-object p0
.end method

.method static focus(Landroid/hardware/camera2/CaptureRequest$Builder;)V
    .locals 5

    const-string v0, "X9U_019 camera "

    :try_start_0
    const-string v1, "4"

    sget-object v2, LX96Phone;->cam:Ljava/lang/String;

    invoke-virtual {v1, v2}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v1

    if-nez v1, :cond_0

    const-string v1, "5"

    sget-object v2, LX96Phone;->cam:Ljava/lang/String;

    invoke-virtual {v1, v2}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v1

    if-eqz v1, :cond_4

    :cond_0
    const-string v1, "x9u_focus019_off.txt"

    invoke-static {v1}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v1

    if-eqz v1, :cond_1

    goto :goto_0

    :cond_1
    sget-object v1, Landroid/hardware/camera2/CaptureRequest;->CONTROL_AF_MODE:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-virtual {p0, v1}, Landroid/hardware/camera2/CaptureRequest$Builder;->get(Landroid/hardware/camera2/CaptureRequest$Key;)Ljava/lang/Object;

    move-result-object v1

    sget-object v2, Landroid/hardware/camera2/CaptureRequest;->CONTROL_AF_TRIGGER:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-virtual {p0, v2}, Landroid/hardware/camera2/CaptureRequest$Builder;->get(Landroid/hardware/camera2/CaptureRequest$Key;)Ljava/lang/Object;

    move-result-object v2

    instance-of v3, v1, Ljava/lang/Integer;

    if-eqz v3, :cond_4

    move-object v3, v1

    check-cast v3, Ljava/lang/Integer;

    invoke-virtual {v3}, Ljava/lang/Integer;->intValue()I

    move-result v3

    const/4 v4, 0x3

    if-eq v3, v4, :cond_2

    check-cast v1, Ljava/lang/Integer;

    invoke-virtual {v1}, Ljava/lang/Integer;->intValue()I

    move-result v1

    const/4 v3, 0x4

    if-ne v1, v3, :cond_4

    :cond_2
    instance-of v1, v2, Ljava/lang/Integer;

    if-eqz v1, :cond_3

    check-cast v2, Ljava/lang/Integer;

    invoke-virtual {v2}, Ljava/lang/Integer;->intValue()I

    move-result v1

    if-eqz v1, :cond_3

    goto :goto_0

    :cond_3
    sget-object v1, Landroid/hardware/camera2/CaptureRequest;->CONTROL_AF_MODE:Landroid/hardware/camera2/CaptureRequest$Key;

    const/4 v2, 0x1

    invoke-static {v2}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v2

    invoke-virtual {p0, v1, v2}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    sget-object p0, LX96Phone;->cam:Ljava/lang/String;

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, ": the lens stays still during the burst (off: x9u_focus019_off.txt)"

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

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

    const-string v1, "X9U_019 focus as before: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_4
    :goto_0
    return-void
.end method

.method static front()Z
    .locals 5

    sget v0, LX96Phone;->front:I

    const/4 v1, 0x0

    const/4 v2, 0x1

    if-gez v0, :cond_1

    :try_start_0
    invoke-static {}, Landroid/app/ActivityThread;->currentApplication()Landroid/app/Application;

    move-result-object v0

    const-string v3, "camera"

    invoke-virtual {v0, v3}, Landroid/app/Application;->getSystemService(Ljava/lang/String;)Ljava/lang/Object;

    move-result-object v0

    check-cast v0, Landroid/hardware/camera2/CameraManager;

    const-string v3, "1"

    invoke-virtual {v0, v3}, Landroid/hardware/camera2/CameraManager;->getCameraCharacteristics(Ljava/lang/String;)Landroid/hardware/camera2/CameraCharacteristics;

    move-result-object v0

    sget-object v3, Landroid/hardware/camera2/CameraCharacteristics;->SENSOR_INFO_ACTIVE_ARRAY_SIZE:Landroid/hardware/camera2/CameraCharacteristics$Key;

    invoke-virtual {v0, v3}, Landroid/hardware/camera2/CameraCharacteristics;->get(Landroid/hardware/camera2/CameraCharacteristics$Key;)Ljava/lang/Object;

    move-result-object v0

    check-cast v0, Landroid/graphics/Rect;

    invoke-virtual {v0}, Landroid/graphics/Rect;->width()I

    move-result v3

    const/16 v4, 0xff0

    if-ne v3, v4, :cond_0

    invoke-virtual {v0}, Landroid/graphics/Rect;->height()I

    move-result v0

    const/16 v3, 0xbf8

    if-ne v0, v3, :cond_0

    move v0, v2

    goto :goto_0

    :cond_0
    move v0, v1

    :goto_0
    sput v0, LX96Phone;->front:I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    goto :goto_1

    :catchall_0
    sput v1, LX96Phone;->front:I

    :cond_1
    :goto_1
    sget v0, LX96Phone;->front:I

    if-ne v0, v2, :cond_2

    move v1, v2

    :cond_2
    return v1
.end method

.method static gain(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;
    .locals 18

    move-object/from16 v0, p0

    move-object/from16 v1, p1

    const-string v2, "X9U_018 "

    :try_start_0
    instance-of v3, v0, Lpro;

    if-eqz v3, :cond_d

    instance-of v3, v1, [F

    if-eqz v3, :cond_d

    move-object v3, v1

    check-cast v3, [F

    array-length v3, v3

    const/4 v4, 0x2

    if-ge v3, v4, :cond_0

    goto/16 :goto_6

    :cond_0
    move-object v3, v0

    check-cast v3, Lpro;

    invoke-interface {v3}, Lpro;->b()Ljava/lang/String;

    move-result-object v4

    invoke-static {v4}, LX96Phone;->rear(Ljava/lang/String;)Z

    move-result v5

    if-nez v5, :cond_1

    sget-object v4, LX96Phone;->cam:Ljava/lang/String;

    :cond_1
    invoke-static {v4}, LX96Phone;->rear(Ljava/lang/String;)Z

    move-result v5

    if-eqz v5, :cond_d

    invoke-static {}, Lacquire;->on()Z

    move-result v5

    if-eqz v5, :cond_d

    const-string v5, "x9u_realiso018_off.txt"

    invoke-static {v5}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v5

    if-eqz v5, :cond_2

    goto/16 :goto_6

    :cond_2
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v5

    const-string v6, "X96CB148"

    invoke-virtual {v5, v6}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v5

    sget-object v6, Landroid/hardware/camera2/CaptureResult;->SENSOR_TIMESTAMP:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {v3, v6}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v6

    instance-of v0, v0, LX96Meta153;

    const/4 v7, 0x1

    const/4 v8, 0x0

    if-nez v0, :cond_4

    instance-of v0, v5, LX96C;

    if-eqz v0, :cond_3

    if-eqz v6, :cond_3

    check-cast v5, LX96C;

    iget-object v0, v5, LX96C;->meta:Ljava/util/concurrent/ConcurrentHashMap;

    invoke-virtual {v0, v6}, Ljava/util/concurrent/ConcurrentHashMap;->containsKey(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_3

    goto :goto_0

    :cond_3
    move v0, v8

    goto :goto_1

    :cond_4
    :goto_0
    move v0, v7

    :goto_1
    if-nez v0, :cond_6

    invoke-static {v4}, LX96Phone;->ends(Ljava/lang/String;)Z

    move-result v5

    if-eqz v5, :cond_5

    goto :goto_2

    :cond_5
    move v5, v8

    goto :goto_3

    :cond_6
    :goto_2
    move v5, v7

    :goto_3
    invoke-static {v3, v4, v0}, LX96Phone;->boost(Lpro;Ljava/lang/String;Z)I

    move-result v6

    const/16 v9, 0x68

    if-ge v6, v9, :cond_7

    goto/16 :goto_6

    :cond_7
    const/high16 v9, 0x42c80000    # 100.0f

    int-to-float v10, v6

    div-float/2addr v9, v10

    sget v10, Lmod/deeznutz/NoiseMODELer;->ISO_RESULT:I

    int-to-float v11, v10

    mul-float/2addr v11, v9

    invoke-static {v11}, Ljava/lang/Math;->round(F)I

    move-result v11

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v12

    div-int/lit8 v6, v6, 0x19

    new-instance v14, Ljava/lang/StringBuilder;

    invoke-direct {v14}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v14, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v14, v0}, Ljava/lang/StringBuilder;->append(Z)Ljava/lang/StringBuilder;

    invoke-virtual {v14, v6}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v14}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v6

    sget-object v14, LX96Phone;->told:Ljava/lang/String;

    invoke-virtual {v6, v14}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v14

    if-nez v14, :cond_a

    sget-wide v14, LX96Phone;->at:J

    sub-long v14, v12, v14

    const-wide/16 v16, 0x7d0

    cmp-long v14, v14, v16

    if-lez v14, :cond_a

    sput-object v6, LX96Phone;->told:Ljava/lang/String;

    sput-wide v12, LX96Phone;->at:J

    if-eqz v0, :cond_8

    const-string v0, "50 MP frame"

    goto :goto_4

    :cond_8
    const-string v0, "viewfinder"

    :goto_4
    sget-object v6, Landroid/hardware/camera2/CaptureResult;->CONTROL_POST_RAW_SENSITIVITY_BOOST:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {v3, v6}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v3

    invoke-static {v3}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v3

    if-eqz v5, :cond_9

    const-string v6, ""

    goto :goto_5

    :cond_9
    const-string v6, ", GCam keeps the one shown"

    :goto_5
    new-instance v12, Ljava/lang/StringBuilder;

    invoke-direct {v12, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v12, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, " of camera "

    invoke-virtual {v12, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v12, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, ": ISO "

    invoke-virtual {v12, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v12, v10}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " shown, "

    invoke-virtual {v12, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v12, v11}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " in its RAW (x "

    invoke-virtual {v12, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v12, v9}, Ljava/lang/StringBuilder;->append(F)Ljava/lang/StringBuilder;

    const-string v0, ", the phone says "

    invoke-virtual {v12, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v12, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, ")"

    invoke-virtual {v12, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v12, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v12}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_a
    if-nez v5, :cond_b

    goto :goto_6

    :cond_b
    move-object v0, v1

    check-cast v0, [F

    invoke-virtual {v0}, [F->clone()Ljava/lang/Object;

    move-result-object v0

    check-cast v0, [F

    aget v2, v0, v8

    mul-float/2addr v2, v9

    const/high16 v3, 0x3f800000    # 1.0f

    cmpg-float v4, v2, v3

    if-gez v4, :cond_c

    aget v4, v0, v7

    mul-float/2addr v4, v2

    aput v4, v0, v7

    move v2, v3

    :cond_c
    aput v2, v0, v8

    sput v11, Lmod/deeznutz/NoiseMODELer;->ISO_RESULT:I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-object v0

    :cond_d
    :goto_6
    return-object v1

    :catchall_0
    move-exception v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v2, Ljava/lang/StringBuilder;

    const-string v3, "X9U_018 gain as shown: "

    invoke-direct {v2, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    return-object v1
.end method

.method static high(Ljava/lang/String;)I
    .locals 1

    const-string v0, "3"

    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result p0

    if-eqz p0, :cond_0

    const/16 p0, 0x17f0

    return p0

    :cond_0
    const/16 p0, 0x1800

    return p0
.end method

.method static iso(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;
    .locals 7

    const/4 v0, 0x1

    invoke-static {p0, p1, v0}, LX96Phone;->plan(Ljava/lang/Object;Ljava/lang/Object;Z)[Ljava/lang/Object;

    move-result-object v1

    const-wide/16 v2, 0x0

    sput-wide v2, LX96Phone;->was:J

    const/4 v2, 0x0

    aget-object v3, v1, v2

    instance-of v4, v3, Ljava/lang/Long;

    if-eqz v4, :cond_0

    instance-of v4, p0, Ljava/lang/Long;

    if-eqz v4, :cond_0

    check-cast v3, Ljava/lang/Long;

    invoke-virtual {v3}, Ljava/lang/Long;->longValue()J

    move-result-wide v3

    check-cast p0, Ljava/lang/Long;

    invoke-virtual {p0}, Ljava/lang/Long;->longValue()J

    move-result-wide v5

    cmp-long v3, v3, v5

    if-lez v3, :cond_0

    instance-of v3, p1, Ljava/lang/Integer;

    if-eqz v3, :cond_0

    check-cast p1, Ljava/lang/Integer;

    invoke-virtual {p1}, Ljava/lang/Integer;->intValue()I

    move-result p1

    invoke-static {}, LX96Phone;->top()I

    move-result v3

    if-le p1, v3, :cond_0

    invoke-virtual {p0}, Ljava/lang/Long;->longValue()J

    move-result-wide p0

    sput-wide p0, LX96Phone;->was:J

    aget-object p0, v1, v2

    check-cast p0, Ljava/lang/Long;

    invoke-virtual {p0}, Ljava/lang/Long;->longValue()J

    move-result-wide p0

    aget-object v2, v1, v0

    check-cast v2, Ljava/lang/Integer;

    invoke-virtual {v2}, Ljava/lang/Integer;->intValue()I

    move-result v2

    int-to-long v2, v2

    mul-long/2addr p0, v2

    sput-wide p0, LX96Phone;->full:J

    :cond_0
    aget-object p0, v1, v0

    return-object p0
.end method

.method static lastEt(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;
    .locals 1

    const/4 v0, 0x0

    invoke-static {p0, p1, v0}, LX96Phone;->fit(Ljava/lang/Object;Ljava/lang/Object;Z)[Ljava/lang/Object;

    move-result-object p0

    aget-object p0, p0, v0

    return-object p0
.end method

.method static lastIso(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;
    .locals 1

    const/4 v0, 0x1

    invoke-static {p0, p1, v0}, LX96Phone;->fit(Ljava/lang/Object;Ljava/lang/Object;Z)[Ljava/lang/Object;

    move-result-object p0

    aget-object p0, p0, v0

    return-object p0
.end method

.method static lens(Ljava/lang/String;)Ljava/lang/String;
    .locals 2

    if-eqz p0, :cond_4

    invoke-virtual {p0}, Ljava/lang/String;->length()I

    move-result v0

    const/4 v1, 0x1

    if-eq v0, v1, :cond_0

    goto :goto_0

    :cond_0
    const-string v0, "2"

    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    const-string v1, "3"

    if-eqz v0, :cond_1

    return-object v1

    :cond_1
    invoke-virtual {v1, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    const-string v1, "4"

    if-eqz v0, :cond_2

    return-object v1

    :cond_2
    invoke-virtual {v1, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    const-string v1, "5"

    if-eqz v0, :cond_3

    return-object v1

    :cond_3
    invoke-virtual {v1, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_4

    const-string p0, "9"

    :cond_4
    :goto_0
    return-object p0
.end method

.method private static like(Ljava/lang/Object;Ljava/lang/Object;)Z
    .locals 6

    instance-of v0, p0, Ljava/lang/Number;

    const/4 v1, 0x0

    if-eqz v0, :cond_1

    instance-of v0, p1, Ljava/lang/Number;

    if-nez v0, :cond_0

    goto :goto_0

    :cond_0
    check-cast p0, Ljava/lang/Number;

    invoke-virtual {p0}, Ljava/lang/Number;->doubleValue()D

    move-result-wide v2

    check-cast p1, Ljava/lang/Number;

    invoke-virtual {p1}, Ljava/lang/Number;->doubleValue()D

    move-result-wide p0

    sub-double p0, v2, p0

    invoke-static {p0, p1}, Ljava/lang/Math;->abs(D)D

    move-result-wide p0

    const-wide v4, 0x3fb999999999999aL    # 0.1

    mul-double/2addr v2, v4

    cmpg-double p0, p0, v2

    if-gtz p0, :cond_1

    const/4 p0, 0x1

    return p0

    :cond_1
    :goto_0
    return v1
.end method

.method static line(I)I
    .locals 0

    return p0
.end method

.method static longest()J
    .locals 2

    const-string v0, "5"

    sget-object v1, LX96Phone;->cam:Ljava/lang/String;

    invoke-virtual {v0, v1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_0

    const-wide/32 v0, 0x7a1200

    return-wide v0

    :cond_0
    const-wide/32 v0, 0x1312d00

    return-wide v0
.end method

.method static longest(J)J
    .locals 2

    const-string v0, "5"

    sget-object v1, LX96Phone;->cam:Ljava/lang/String;

    invoke-virtual {v0, v1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_0

    const-wide/32 v0, 0x7a1200

    invoke-static {p0, p1, v0, v1}, Ljava/lang/Math;->min(JJ)J

    move-result-wide p0

    return-wide p0

    :cond_0
    invoke-static {p0, p1}, Lacquire;->uw469(J)J

    move-result-wide p0

    return-wide p0
.end method

.method static look(Ljava/lang/Object;)V
    .locals 3

    const/high16 v0, 0x3f800000    # 1.0f

    :try_start_0
    sget-object v1, LX96Phone;->cam:Ljava/lang/String;

    invoke-static {v1}, LX96Phone;->ends(Ljava/lang/String;)Z

    move-result v1

    if-eqz v1, :cond_0

    instance-of v1, p0, Lpro;

    if-eqz v1, :cond_0

    const-string v1, "x9u_realiso018_off.txt"

    invoke-static {v1}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v1

    if-nez v1, :cond_0

    check-cast p0, Lpro;

    sget-object v1, LX96Phone;->cam:Ljava/lang/String;

    const/4 v2, 0x0

    invoke-static {p0, v1, v2}, LX96Phone;->boost(Lpro;Ljava/lang/String;Z)I

    move-result p0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    int-to-float p0, p0

    const/high16 v0, 0x42c80000    # 100.0f

    div-float/2addr v0, p0

    goto :goto_0

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "X9U_018 viewfinder as shown: "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_0
    :goto_0
    sput v0, LX96Phone;->share:F

    return-void
.end method

.method static mode(Ljava/lang/String;)I
    .locals 1

    sget-object v0, LX96Phone;->cam:Ljava/lang/String;

    invoke-static {p0}, Lmod/Fix/Pref;->MenuValue(Ljava/lang/String;)I

    move-result p0

    invoke-static {v0, p0}, LX96Phone;->of(Ljava/lang/String;I)I

    move-result p0

    return p0
.end method

.method static moving(Lpng;)Z
    .locals 11

    const-string v0, "X96S"

    const-string v1, "X9U_016 lens on its way: this 50 MP frame stays out, another one is asked for ("

    const/4 v2, 0x0

    :try_start_0
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v3

    const-string v4, "X96GEN150"

    invoke-interface {v3, v4}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v4

    const-string v5, "X96CB148"

    invoke-interface {v3, v5}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v5

    if-eqz v4, :cond_9

    instance-of v6, v5, LX96C;

    if-nez v6, :cond_0

    goto/16 :goto_2

    :cond_0
    sget-object v6, LX96Phone;->gen:Ljava/lang/Object;

    if-eq v4, v6, :cond_1

    sput-object v4, LX96Phone;->gen:Ljava/lang/Object;

    sput v2, LX96Phone;->gone:I

    const/high16 v4, -0x40800000    # -1.0f

    sput v4, LX96Phone;->first:F

    :cond_1
    move-object v4, v5

    check-cast v4, LX96C;

    iget-object v4, v4, LX96C;->full153:Ljava/util/concurrent/ConcurrentHashMap;

    invoke-virtual {p0}, Lpng;->d()J

    move-result-wide v6

    invoke-static {v6, v7}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v6

    invoke-virtual {v4, v6}, Ljava/util/concurrent/ConcurrentHashMap;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v4

    instance-of v6, v4, Landroid/hardware/camera2/TotalCaptureResult;

    if-eqz v6, :cond_9

    sget v6, LX96Phone;->gone:I

    const/16 v7, 0x8

    if-lt v6, v7, :cond_2

    goto/16 :goto_2

    :cond_2
    check-cast v4, Landroid/hardware/camera2/CaptureResult;

    sget-object v6, Landroid/hardware/camera2/CaptureResult;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {v4, v6}, Landroid/hardware/camera2/CaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v6

    sget-object v7, Landroid/hardware/camera2/CaptureResult;->SENSOR_SENSITIVITY:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {v4, v7}, Landroid/hardware/camera2/CaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v7

    sget-object v8, Landroid/hardware/camera2/CaptureResult;->LENS_STATE:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {v4, v8}, Landroid/hardware/camera2/CaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v8

    sget-object v9, Landroid/hardware/camera2/CaptureResult;->LENS_FOCUS_DISTANCE:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {v4, v9}, Landroid/hardware/camera2/CaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v4

    const-string v9, "X96REQ"

    invoke-interface {v3, v9}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v9

    check-cast v9, Landroid/hardware/camera2/CaptureRequest;

    if-eqz v9, :cond_9

    if-eqz v6, :cond_9

    if-eqz v7, :cond_9

    sget-object v10, Landroid/hardware/camera2/CaptureRequest;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-virtual {v9, v10}, Landroid/hardware/camera2/CaptureRequest;->get(Landroid/hardware/camera2/CaptureRequest$Key;)Ljava/lang/Object;

    move-result-object v10

    invoke-static {v10, v6}, LX96Phone;->like(Ljava/lang/Object;Ljava/lang/Object;)Z

    move-result v6

    if-eqz v6, :cond_9

    sget-object v6, Landroid/hardware/camera2/CaptureRequest;->SENSOR_SENSITIVITY:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-virtual {v9, v6}, Landroid/hardware/camera2/CaptureRequest;->get(Landroid/hardware/camera2/CaptureRequest$Key;)Ljava/lang/Object;

    move-result-object v6

    invoke-static {v6, v7}, LX96Phone;->like(Ljava/lang/Object;Ljava/lang/Object;)Z

    move-result v6

    if-nez v6, :cond_3

    goto/16 :goto_2

    :cond_3
    instance-of v6, v8, Ljava/lang/Integer;

    const/4 v7, 0x1

    if-eqz v6, :cond_4

    check-cast v8, Ljava/lang/Integer;

    invoke-virtual {v8}, Ljava/lang/Integer;->intValue()I

    move-result v6

    if-eqz v6, :cond_4

    move v6, v7

    goto :goto_0

    :cond_4
    move v6, v2

    :goto_0
    if-nez v6, :cond_7

    instance-of v8, v4, Ljava/lang/Float;

    if-eqz v8, :cond_7

    sget v8, LX96Phone;->first:F

    const/4 v10, 0x0

    cmpg-float v8, v8, v10

    if-gez v8, :cond_5

    check-cast v4, Ljava/lang/Float;

    invoke-virtual {v4}, Ljava/lang/Float;->floatValue()F

    move-result v4

    sput v4, LX96Phone;->first:F

    goto :goto_1

    :cond_5
    check-cast v4, Ljava/lang/Float;

    invoke-virtual {v4}, Ljava/lang/Float;->floatValue()F

    move-result v4

    sget v6, LX96Phone;->first:F

    sub-float/2addr v4, v6

    invoke-static {v4}, Ljava/lang/Math;->abs(F)F

    move-result v4

    const v6, 0x3d4ccccd    # 0.05f

    cmpl-float v4, v4, v6

    if-lez v4, :cond_6

    move v6, v7

    goto :goto_1

    :cond_6
    move v6, v2

    :cond_7
    :goto_1
    if-eqz v6, :cond_9

    invoke-interface {v3, v0}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v4

    if-eqz v4, :cond_9

    const-string v4, "x9u_lensskip005_off.txt"

    invoke-static {v4}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v4

    if-eqz v4, :cond_8

    goto :goto_2

    :cond_8
    invoke-interface {v3, v0}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    check-cast v0, Landroid/hardware/camera2/CameraCaptureSession;

    check-cast v5, LX96C;

    const-string v4, "X96H"

    invoke-interface {v3, v4}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v3

    check-cast v3, Landroid/os/Handler;

    invoke-virtual {v0, v9, v5, v3}, Landroid/hardware/camera2/CameraCaptureSession;->capture(Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;Landroid/os/Handler;)I

    sget v0, LX96Phone;->gone:I

    add-int/2addr v0, v7

    sput v0, LX96Phone;->gone:I

    invoke-virtual {p0}, Lpng;->close()V

    sget p0, LX96Phone;->gone:I

    new-instance v0, Ljava/lang/StringBuilder;

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, ")"

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return v7

    :cond_9
    :goto_2
    return v2

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "X9U_016 lens: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    return v2
.end method

.method static names()[Ljava/lang/CharSequence;
    .locals 1

    sget-object v0, LX96Phone;->NAMES:[Ljava/lang/CharSequence;

    invoke-virtual {v0}, [Ljava/lang/CharSequence;->clone()Ljava/lang/Object;

    move-result-object v0

    check-cast v0, [Ljava/lang/CharSequence;

    return-object v0
.end method

.method static noise(Ljava/lang/Object;)Ljava/lang/Object;
    .locals 17

    move-object/from16 v0, p0

    instance-of v1, v0, [Landroid/util/Pair;

    if-nez v1, :cond_0

    goto/16 :goto_7

    :cond_0
    const-string v1, "4"

    sget-object v2, LX96Phone;->cam:Ljava/lang/String;

    invoke-virtual {v1, v2}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v1

    if-eqz v1, :cond_1

    const-string v2, "x9u_3xnoise013_off.txt"

    invoke-static {v2}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v2

    if-eqz v2, :cond_2

    goto/16 :goto_7

    :cond_1
    sget-object v2, LX96Phone;->cam:Ljava/lang/String;

    invoke-static {v2}, LX96Phone;->ends(Ljava/lang/String;)Z

    move-result v2

    if-eqz v2, :cond_b

    const-string v2, "x9u_merge020_off.txt"

    invoke-static {v2}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v2

    if-eqz v2, :cond_2

    goto/16 :goto_7

    :cond_2
    check-cast v0, [Landroid/util/Pair;

    array-length v2, v0

    new-array v2, v2, [Landroid/util/Pair;

    const-string v3, "5"

    sget-object v4, LX96Phone;->cam:Ljava/lang/String;

    invoke-virtual {v3, v4}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v3

    const-wide/16 v4, 0x0

    const/4 v6, 0x0

    move-wide v7, v4

    move-wide v9, v7

    :goto_0
    array-length v11, v0

    if-ge v6, v11, :cond_8

    aget-object v11, v0, v6

    if-nez v11, :cond_3

    goto :goto_5

    :cond_3
    iget-object v7, v11, Landroid/util/Pair;->first:Ljava/lang/Object;

    check-cast v7, Ljava/lang/Double;

    invoke-virtual {v7}, Ljava/lang/Double;->doubleValue()D

    move-result-wide v7

    aget-object v9, v0, v6

    iget-object v9, v9, Landroid/util/Pair;->second:Ljava/lang/Object;

    check-cast v9, Ljava/lang/Double;

    invoke-virtual {v9}, Ljava/lang/Double;->doubleValue()D

    move-result-wide v9

    const-wide v11, 0x3f689374bc6a7efaL    # 0.003

    sub-double/2addr v11, v7

    const-wide v13, 0x3f647ae147ae147bL    # 0.0025

    div-double/2addr v11, v13

    const-wide/high16 v13, 0x3ff0000000000000L    # 1.0

    invoke-static {v13, v14, v11, v12}, Ljava/lang/Math;->min(DD)D

    move-result-wide v11

    invoke-static {v4, v5, v11, v12}, Ljava/lang/Math;->max(DD)D

    move-result-wide v11

    if-eqz v1, :cond_4

    const-wide/high16 v13, 0x4020000000000000L    # 8.0

    mul-double/2addr v13, v7

    goto :goto_2

    :cond_4
    if-eqz v3, :cond_5

    const-wide v13, 0x3f70624dd2f1a9fcL    # 0.004

    goto :goto_1

    :cond_5
    const-wide v13, 0x3f3a36e2eb1c432dL    # 4.0E-4

    :goto_1
    mul-double/2addr v13, v11

    add-double/2addr v13, v7

    :goto_2
    if-eqz v1, :cond_6

    const-wide/high16 v11, 0x4044000000000000L    # 40.0

    mul-double/2addr v9, v11

    goto :goto_4

    :cond_6
    if-eqz v3, :cond_7

    const-wide v15, 0x3f0a36e2eb1c432dL    # 5.0E-5

    goto :goto_3

    :cond_7
    const-wide v15, 0x3ed4f8b588e368f1L    # 5.0E-6

    :goto_3
    mul-double/2addr v11, v15

    add-double/2addr v9, v11

    :goto_4
    new-instance v11, Landroid/util/Pair;

    invoke-static {v13, v14}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v12

    invoke-static {v9, v10}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v9

    invoke-direct {v11, v12, v9}, Landroid/util/Pair;-><init>(Ljava/lang/Object;Ljava/lang/Object;)V

    aput-object v11, v2, v6

    move-wide v9, v13

    :goto_5
    add-int/lit8 v6, v6, 0x1

    goto :goto_0

    :cond_8
    sget-boolean v0, LX96Phone;->noise:Z

    if-nez v0, :cond_a

    const/4 v0, 0x1

    sput-boolean v0, LX96Phone;->noise:Z

    if-eqz v1, :cond_9

    const-string v0, "X9U_016 70 mm: noise S x 8, O x 40"

    goto :goto_6

    :cond_9
    sget-object v0, LX96Phone;->cam:Ljava/lang/String;

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v3, "X9U_020 camera "

    invoke-direct {v1, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, ": noise "

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v7, v8}, Ljava/lang/StringBuilder;->append(D)Ljava/lang/StringBuilder;

    const-string v0, " told as "

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v9, v10}, Ljava/lang/StringBuilder;->append(D)Ljava/lang/StringBuilder;

    const-string v0, " (off: x9u_merge020_off.txt)"

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    :goto_6
    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_a
    return-object v2

    :cond_b
    :goto_7
    return-object v0
.end method

.method private static note(Ljava/lang/String;)V
    .locals 8

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v0

    sget-object v2, LX96Phone;->photos:Ljava/util/ArrayDeque;

    monitor-enter v2

    :try_start_0
    invoke-static {p0}, LX96Phone;->rear(Ljava/lang/String;)Z

    move-result v3

    if-eqz v3, :cond_0

    invoke-static {p0}, Ljava/lang/Integer;->parseInt(Ljava/lang/String;)I

    move-result p0

    int-to-long v3, p0

    goto :goto_0

    :cond_0
    const-wide/16 v3, 0x0

    :goto_0
    invoke-static {}, Lacquire;->vt468()J

    move-result-wide v5

    const/4 p0, 0x3

    new-array p0, p0, [J

    const/4 v7, 0x0

    aput-wide v3, p0, v7

    const/4 v3, 0x1

    aput-wide v5, p0, v3

    const/4 v3, 0x2

    aput-wide v0, p0, v3

    invoke-virtual {v2, p0}, Ljava/util/ArrayDeque;->addLast(Ljava/lang/Object;)V

    :goto_1
    sget-object p0, LX96Phone;->photos:Ljava/util/ArrayDeque;

    invoke-virtual {p0}, Ljava/util/ArrayDeque;->size()I

    move-result v0

    const/16 v1, 0xc

    if-le v0, v1, :cond_1

    invoke-virtual {p0}, Ljava/util/ArrayDeque;->removeFirst()Ljava/lang/Object;

    goto :goto_1

    :cond_1
    monitor-exit v2

    return-void

    :goto_2
    monitor-exit v2
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    throw p0

    :catchall_0
    move-exception p0

    goto :goto_2
.end method

.method private static of(Ljava/lang/String;I)I
    .locals 1

    const/4 v0, 0x1

    if-ne p1, v0, :cond_0

    const-string v0, "4"

    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result p0

    if-eqz p0, :cond_0

    const/4 p0, 0x3

    return p0

    :cond_0
    return p1
.end method

.method static photo()[J
    .locals 12

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v0

    sget-object v2, LX96Phone;->photos:Ljava/util/ArrayDeque;

    monitor-enter v2

    :goto_0
    :try_start_0
    sget-object v3, LX96Phone;->photos:Ljava/util/ArrayDeque;

    invoke-virtual {v3}, Ljava/util/ArrayDeque;->isEmpty()Z

    move-result v4

    const/4 v5, 0x2

    if-nez v4, :cond_0

    invoke-virtual {v3}, Ljava/util/ArrayDeque;->getFirst()Ljava/lang/Object;

    move-result-object v4

    check-cast v4, [J

    aget-wide v6, v4, v5

    sub-long v6, v0, v6

    const-wide/32 v8, 0x15f90

    cmp-long v4, v6, v8

    if-lez v4, :cond_0

    invoke-virtual {v3}, Ljava/util/ArrayDeque;->removeFirst()Ljava/lang/Object;

    goto :goto_0

    :cond_0
    invoke-virtual {v3}, Ljava/util/ArrayDeque;->isEmpty()Z

    move-result v0

    if-eqz v0, :cond_1

    new-array v0, v5, [J

    monitor-exit v2

    return-object v0

    :cond_1
    invoke-virtual {v3}, Ljava/util/ArrayDeque;->getFirst()Ljava/lang/Object;

    move-result-object v0

    check-cast v0, [J

    invoke-virtual {v3}, Ljava/util/ArrayDeque;->iterator()Ljava/util/Iterator;

    move-result-object v1

    const/4 v3, 0x1

    move v4, v3

    :goto_1
    invoke-interface {v1}, Ljava/util/Iterator;->hasNext()Z

    move-result v6

    const/4 v7, 0x0

    if-eqz v6, :cond_3

    invoke-interface {v1}, Ljava/util/Iterator;->next()Ljava/lang/Object;

    move-result-object v6

    check-cast v6, [J

    aget-wide v8, v6, v7

    aget-wide v10, v0, v7

    cmp-long v6, v8, v10

    if-nez v6, :cond_2

    move v7, v3

    :cond_2
    and-int/2addr v4, v7

    goto :goto_1

    :cond_3
    sget-object v1, LX96Phone;->photos:Ljava/util/ArrayDeque;

    invoke-virtual {v1}, Ljava/util/ArrayDeque;->removeFirst()Ljava/lang/Object;

    if-eqz v4, :cond_4

    aget-wide v8, v0, v7

    goto :goto_2

    :cond_4
    const-wide/16 v8, 0x0

    :goto_2
    aget-wide v0, v0, v3

    new-array v4, v5, [J

    aput-wide v8, v4, v7

    aput-wide v0, v4, v3

    monitor-exit v2

    return-object v4

    :catchall_0
    move-exception v0

    monitor-exit v2
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    throw v0
.end method

.method private static plan(Ljava/lang/Object;Ljava/lang/Object;Z)[Ljava/lang/Object;
    .locals 2

    invoke-static {p0, p1, p2}, LX96Phone;->fit(Ljava/lang/Object;Ljava/lang/Object;Z)[Ljava/lang/Object;

    move-result-object p0

    const/4 p1, 0x0

    aget-object p2, p0, p1

    const/4 v0, 0x1

    aget-object v1, p0, v0

    invoke-static {p2, v1}, LX96Move490;->et(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object p2

    aget-object v1, p0, p1

    aget-object p0, p0, v0

    invoke-static {v1, p0}, LX96Move490;->iso(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object p0

    invoke-static {p2, p0, p1}, LX96Phone;->fit(Ljava/lang/Object;Ljava/lang/Object;Z)[Ljava/lang/Object;

    move-result-object p0

    return-object p0
.end method

.method static planEt(Ljava/lang/Object;)Ljava/lang/Object;
    .locals 4

    instance-of v0, p0, Ljava/lang/Long;

    if-eqz v0, :cond_0

    move-object v0, p0

    check-cast v0, Ljava/lang/Long;

    invoke-virtual {v0}, Ljava/lang/Long;->longValue()J

    move-result-wide v0

    const-wide/32 v2, 0xbebc200

    cmp-long v0, v0, v2

    if-lez v0, :cond_0

    invoke-static {v2, v3}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object p0

    :cond_0
    return-object p0
.end method

.method static planIso(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;
    .locals 8

    instance-of v0, p0, Ljava/lang/Long;

    if-eqz v0, :cond_1

    instance-of v0, p1, Ljava/lang/Integer;

    if-eqz v0, :cond_1

    move-object v0, p0

    check-cast v0, Ljava/lang/Long;

    invoke-virtual {v0}, Ljava/lang/Long;->longValue()J

    move-result-wide v1

    const-wide/32 v3, 0xbebc200

    cmp-long v1, v1, v3

    if-gtz v1, :cond_0

    goto :goto_0

    :cond_0
    invoke-virtual {v0}, Ljava/lang/Long;->longValue()J

    move-result-wide v0

    move-object v2, p1

    check-cast v2, Ljava/lang/Integer;

    invoke-virtual {v2}, Ljava/lang/Integer;->intValue()I

    move-result v2

    int-to-long v5, v2

    mul-long/2addr v0, v5

    div-long/2addr v0, v3

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    invoke-static {p1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p1

    const-wide/16 v2, 0x3200

    invoke-static {v0, v1, v2, v3}, Ljava/lang/Math;->min(JJ)J

    move-result-wide v4

    new-instance v6, Ljava/lang/StringBuilder;

    const-string v7, "X9U_016 HDR+E plans "

    invoke-direct {v6, v7}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v6, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, " ns ISO "

    invoke-virtual {v6, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, ": 200 ms, ISO "

    invoke-virtual {v6, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6, v4, v5}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    invoke-virtual {v6}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    invoke-static {v0, v1, v2, v3}, Ljava/lang/Math;->min(JJ)J

    move-result-wide p0

    long-to-int p0, p0

    invoke-static {p0}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object p0

    return-object p0

    :cond_1
    :goto_0
    return-object p1
.end method

.method static put(Ljava/util/Map;Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;
    .locals 1

    const-string v0, "X96CAM"

    invoke-virtual {v0, p1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_0

    invoke-static {p2}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    sput-object v0, LX96Phone;->cam:Ljava/lang/String;

    const/4 v0, 0x0

    sput-boolean v0, LX96Phone;->noise:Z

    sput-boolean v0, LX96Phone;->ois:Z

    goto :goto_0

    :cond_0
    invoke-static {p2}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    sput-object v0, LX96Phone;->sheet:Ljava/lang/String;

    :goto_0
    instance-of v0, p2, Ljava/lang/String;

    if-eqz v0, :cond_1

    check-cast p2, Ljava/lang/String;

    invoke-static {p2}, LX96Phone;->lens(Ljava/lang/String;)Ljava/lang/String;

    move-result-object p2

    :cond_1
    invoke-interface {p0, p1, p2}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object p0

    return-object p0
.end method

.method private static rear(Ljava/lang/String;)Z
    .locals 2

    if-eqz p0, :cond_0

    invoke-virtual {p0}, Ljava/lang/String;->length()I

    move-result v0

    const/4 v1, 0x1

    if-ne v0, v1, :cond_0

    const-string v0, "2345"

    invoke-virtual {v0, p0}, Ljava/lang/String;->contains(Ljava/lang/CharSequence;)Z

    move-result p0

    if-eqz p0, :cond_0

    return v1

    :cond_0
    const/4 p0, 0x0

    return p0
.end method

.method static role(Ljava/lang/String;)Ljava/lang/String;
    .locals 1

    invoke-static {p0}, LX96Phone;->lens(Ljava/lang/String;)Ljava/lang/String;

    move-result-object p0

    const-string v0, "9"

    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_0

    const-string p0, "5"

    :cond_0
    return-object p0
.end method

.method static room(FJ)F
    .locals 0

    long-to-float p1, p1

    const p2, 0x49742400    # 1000000.0f

    div-float/2addr p1, p2

    const/high16 p2, 0x42cc0000    # 102.0f

    mul-float/2addr p1, p2

    sget-object p2, LX96Phone;->cam:Ljava/lang/String;

    invoke-static {p2}, LX96Phone;->ends(Ljava/lang/String;)Z

    move-result p2

    if-eqz p2, :cond_0

    cmpg-float p2, p1, p0

    if-gez p2, :cond_0

    const-string p2, "x9u_realiso018_off.txt"

    invoke-static {p2}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result p2

    if-nez p2, :cond_0

    return p1

    :cond_0
    return p0
.end method

.method static sensor(Ljava/lang/String;Z)I
    .locals 3

    const-string v0, "2"

    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    const/4 v1, 0x5

    if-eqz v0, :cond_1

    if-eqz p1, :cond_0

    return v1

    :cond_0
    const/16 p0, 0xd

    return p0

    :cond_1
    const-string v0, "3"

    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    const/4 v2, 0x0

    if-eqz v0, :cond_3

    if-eqz p1, :cond_2

    return v2

    :cond_2
    return v1

    :cond_3
    const-string v0, "4"

    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_4

    const/16 p0, 0x8

    return p0

    :cond_4
    const-string v0, "5"

    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result p0

    if-eqz p0, :cond_6

    if-eqz p1, :cond_5

    return v2

    :cond_5
    const/16 p0, 0x19

    return p0

    :cond_6
    const/4 p0, -0x1

    return p0
.end method

.method public static session(Landroid/hardware/camera2/params/SessionConfiguration;Landroid/hardware/camera2/CameraDevice;)V
    .locals 7

    :try_start_0
    invoke-virtual {p1}, Landroid/hardware/camera2/CameraDevice;->getId()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Phone;->rear(Ljava/lang/String;)Z

    move-result v1

    if-eqz v1, :cond_3

    const-string v1, "x9u_oplusis012_off.txt"

    invoke-static {v1}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v1

    if-eqz v1, :cond_0

    goto/16 :goto_1

    :cond_0
    invoke-virtual {p0}, Landroid/hardware/camera2/params/SessionConfiguration;->getSessionParameters()Landroid/hardware/camera2/CaptureRequest;

    move-result-object v1

    const/4 v2, 0x1

    invoke-virtual {p1, v2}, Landroid/hardware/camera2/CameraDevice;->createCaptureRequest(I)Landroid/hardware/camera2/CaptureRequest$Builder;

    move-result-object p1

    const/4 v3, 0x0

    if-eqz v1, :cond_2

    invoke-virtual {v1}, Landroid/hardware/camera2/CaptureRequest;->getKeys()Ljava/util/List;

    move-result-object v4

    invoke-interface {v4}, Ljava/util/List;->iterator()Ljava/util/Iterator;

    move-result-object v4

    :cond_1
    :goto_0
    invoke-interface {v4}, Ljava/util/Iterator;->hasNext()Z

    move-result v5

    if-eqz v5, :cond_2

    invoke-interface {v4}, Ljava/util/Iterator;->next()Ljava/lang/Object;

    move-result-object v5

    move-object v6, v5

    check-cast v6, Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-virtual {v1, v6}, Landroid/hardware/camera2/CaptureRequest;->get(Landroid/hardware/camera2/CaptureRequest$Key;)Ljava/lang/Object;

    move-result-object v6

    if-eqz v6, :cond_1

    check-cast v5, Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-virtual {p1, v5, v6}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    add-int/lit8 v3, v3, 0x1

    goto :goto_0

    :cond_2
    new-instance v1, Landroid/hardware/camera2/CaptureRequest$Key;

    const-string v4, "com.oplus.is.sdk.camera.package"

    const-class v5, Ljava/lang/Byte;

    invoke-direct {v1, v4, v5}, Landroid/hardware/camera2/CaptureRequest$Key;-><init>(Ljava/lang/String;Ljava/lang/Class;)V

    invoke-static {v2}, Ljava/lang/Byte;->valueOf(B)Ljava/lang/Byte;

    move-result-object v4

    invoke-virtual {p1, v1, v4}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    new-instance v1, Landroid/hardware/camera2/CaptureRequest$Key;

    const-string v4, "com.oplus.is.from.extension"

    const-class v5, [I

    invoke-direct {v1, v4, v5}, Landroid/hardware/camera2/CaptureRequest$Key;-><init>(Ljava/lang/String;Ljava/lang/Class;)V

    filled-new-array {v2}, [I

    move-result-object v2

    invoke-virtual {p1, v1, v2}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    invoke-virtual {p1}, Landroid/hardware/camera2/CaptureRequest$Builder;->build()Landroid/hardware/camera2/CaptureRequest;

    move-result-object p1

    invoke-virtual {p0, p1}, Landroid/hardware/camera2/params/SessionConfiguration;->setSessionParameters(Landroid/hardware/camera2/CaptureRequest;)V

    invoke-virtual {p0}, Landroid/hardware/camera2/params/SessionConfiguration;->getSessionType()I

    move-result p0

    new-instance p1, Ljava/lang/StringBuilder;

    invoke-direct {p1}, Ljava/lang/StringBuilder;-><init>()V

    const-string v1, "X9U_016 session of camera "

    invoke-virtual {p1, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, ", kind "

    invoke-virtual {p1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, ": "

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p1, v3}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, " keys of GCam and OPPO\'s two"

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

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

    const-string v0, "X9U_016 session as GCam wants it: "

    invoke-direct {p1, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_3
    :goto_1
    return-void
.end method

.method static shade(Ljava/lang/Object;)V
    .locals 6

    const-string v0, "X9U_019 daylight: shadows and middle tones planned "

    :try_start_0
    instance-of v1, p0, Lcom/google/googlex/gcam/AeShotParams;

    if-eqz v1, :cond_3

    sget-object v1, LX96Phone;->cam:Ljava/lang/String;

    invoke-static {v1}, LX96Phone;->rear(Ljava/lang/String;)Z

    move-result v1

    if-eqz v1, :cond_3

    invoke-static {}, Lacquire;->on()Z

    move-result v1

    if-nez v1, :cond_0

    goto/16 :goto_0

    :cond_0
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v1

    const-string v2, "X96VET"

    invoke-interface {v1, v2}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    const-string v3, "X96VISO"

    invoke-interface {v1, v3}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v3

    instance-of v4, v2, Ljava/lang/Long;

    if-eqz v4, :cond_3

    instance-of v4, v3, Ljava/lang/Integer;

    if-eqz v4, :cond_3

    const-string v4, "X96MANUALNS"

    invoke-interface {v1, v4}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    if-nez v1, :cond_3

    const-string v1, "x9u_shade019_off.txt"

    invoke-static {v1}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v1

    if-eqz v1, :cond_1

    goto :goto_0

    :cond_1
    check-cast v2, Ljava/lang/Long;

    invoke-virtual {v2}, Ljava/lang/Long;->longValue()J

    move-result-wide v1

    long-to-double v1, v1

    check-cast v3, Ljava/lang/Integer;

    invoke-virtual {v3}, Ljava/lang/Integer;->intValue()I

    move-result v3

    int-to-double v3, v3

    mul-double/2addr v1, v3

    invoke-static {v1, v2}, LX96Phone;->bright(D)F

    move-result v1

    const/4 v2, 0x0

    cmpg-float v2, v1, v2

    if-gtz v2, :cond_2

    goto :goto_0

    :cond_2
    check-cast p0, Lcom/google/googlex/gcam/AeShotParams;

    iget-wide v2, p0, Lcom/google/googlex/gcam/AeShotParams;->a:J

    const-wide/16 v4, 0x8

    add-long/2addr v2, v4

    invoke-static {v2, v3, p0, v1}, Lcom/google/googlex/gcam/GcamModuleJNI;->AeShotParams_general_brightness_preference_set(JLcom/google/googlex/gcam/AeShotParams;F)V

    new-instance p0, Ljava/lang/StringBuilder;

    invoke-direct {p0, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p0, v1}, Ljava/lang/StringBuilder;->append(F)Ljava/lang/StringBuilder;

    const-string v0, " of 255 brighter (off: x9u_shade019_off.txt)"

    invoke-virtual {p0, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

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

    const-string v1, "X9U_019 brightness as before: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_3
    :goto_0
    return-void
.end method

.method static sheet(Ljava/lang/String;)I
    .locals 1

    sget-object v0, LX96Phone;->sheet:Ljava/lang/String;

    invoke-static {p0}, Lmod/Fix/Pref;->MenuValue(Ljava/lang/String;)I

    move-result p0

    invoke-static {v0, p0}, LX96Phone;->of(Ljava/lang/String;I)I

    move-result p0

    return p0
.end method

.method private static stops()F
    .locals 5

    sget-object v0, LX96Phone;->cam:Ljava/lang/String;

    invoke-static {v0}, LX96Phone;->rear(Ljava/lang/String;)Z

    move-result v0

    if-eqz v0, :cond_5

    const-string v0, "x9u_even020_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    if-eqz v0, :cond_0

    goto :goto_2

    :cond_0
    invoke-static {}, Lacquire;->vt468()J

    move-result-wide v0

    const-string v2, "5"

    sget-object v3, LX96Phone;->cam:Ljava/lang/String;

    invoke-virtual {v2, v3}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v2

    if-eqz v2, :cond_1

    const v2, 0x3e99999a    # 0.3f

    goto :goto_0

    :cond_1
    const v2, 0x3f266666    # 0.65f

    :goto_0
    const-wide v3, 0xb2d05e00L

    cmp-long v3, v0, v3

    if-gez v3, :cond_2

    const/high16 v0, 0x3f800000    # 1.0f

    goto :goto_1

    :cond_2
    const-wide v3, 0x37e11d600L

    cmp-long v0, v0, v3

    if-gez v0, :cond_3

    const v0, 0x3f333333    # 0.7f

    goto :goto_1

    :cond_3
    const v0, 0x3ecccccd    # 0.4f

    :goto_1
    mul-float/2addr v2, v0

    sget-boolean v0, LX96Phone;->evened:Z

    if-nez v0, :cond_4

    const/4 v0, 0x1

    sput-boolean v0, LX96Phone;->evened:Z

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "X9U_020 lens correction "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, v2}, Ljava/lang/StringBuilder;->append(F)Ljava/lang/StringBuilder;

    const-string v1, " stops more in the corners (off: x9u_even020_off.txt)"

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_4
    return v2

    :cond_5
    :goto_2
    const/4 v0, 0x0

    return v0
.end method

.method static suffix(Ljava/lang/String;)Ljava/lang/String;
    .locals 2

    const/4 v0, 0x0

    :try_start_0
    invoke-static {p0}, Ljava/lang/Integer;->parseInt(Ljava/lang/String;)I

    move-result p0
    :try_end_0
    .catch Ljava/lang/NumberFormatException; {:try_start_0 .. :try_end_0} :catch_0

    sget v1, Lmod/lens/IdentifyIds;->GetBackId_Main:I

    if-ne p0, v1, :cond_0

    const-string p0, ""

    return-object p0

    :cond_0
    sget v1, Lmod/lens/IdentifyIds;->GetBackId_2:I

    if-ne p0, v1, :cond_1

    const-string p0, "_2"

    return-object p0

    :cond_1
    sget v1, Lmod/lens/IdentifyIds;->GetBackId_3:I

    if-ne p0, v1, :cond_2

    const-string p0, "_3"

    return-object p0

    :cond_2
    sget v1, Lmod/lens/IdentifyIds;->GetBackId_4:I

    if-ne p0, v1, :cond_3

    const-string p0, "_4"

    return-object p0

    :cond_3
    sget v1, Lmod/lens/IdentifyIds;->GetBackId_5:I

    if-ne p0, v1, :cond_4

    const-string p0, "_5"

    return-object p0

    :catch_0
    :cond_4
    return-object v0
.end method

.method static tele(JFLjava/lang/Object;)F
    .locals 2

    const-string v0, "5"

    sget-object v1, LX96Phone;->cam:Ljava/lang/String;

    invoke-virtual {v0, v1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_0

    invoke-static {}, Lacquire;->on()Z

    move-result v0

    if-eqz v0, :cond_0

    const-string v0, "x9u_realiso018_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    if-nez v0, :cond_0

    return p2

    :cond_0
    invoke-static {p0, p1, p2, p3}, LX96Tele477;->ev(JFLjava/lang/Object;)F

    move-result p0

    return p0
.end method

.method private static top()I
    .locals 1

    sget-object v0, LX96Phone;->cam:Ljava/lang/String;

    invoke-static {v0}, LX96Phone;->ends(Ljava/lang/String;)Z

    move-result v0

    if-eqz v0, :cond_0

    const-string v0, "x9u_realiso018_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    if-nez v0, :cond_0

    const/16 v0, 0x640

    return v0

    :cond_0
    const/16 v0, 0x3200

    return v0
.end method

.method static top490()I
    .locals 2

    const/16 v0, 0xc80

    invoke-static {}, LX96Phone;->top()I

    move-result v1

    invoke-static {v0, v1}, Ljava/lang/Math;->min(II)I

    move-result v0

    return v0
.end method

.method public static type(I)I
    .locals 1

    if-nez p0, :cond_0

    sget-object v0, LX96Phone;->cam:Ljava/lang/String;

    invoke-static {v0}, LX96Phone;->rear(Ljava/lang/String;)Z

    move-result v0

    if-eqz v0, :cond_0

    const-string v0, "x9u_ses019_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    if-nez v0, :cond_0

    const p0, 0x8009

    :cond_0
    return p0
.end method

.method static uw(FLjava/lang/Object;)F
    .locals 4

    const-string v0, "3"

    sget-object v1, LX96Phone;->cam:Ljava/lang/String;

    invoke-virtual {v0, v1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_1

    invoke-static {}, Lacquire;->on()Z

    move-result v0

    if-eqz v0, :cond_1

    const-string v0, "x9u_realiso018_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    if-eqz v0, :cond_0

    goto :goto_0

    :cond_0
    invoke-static {}, Lacquire;->vt468()J

    move-result-wide v0

    long-to-double v0, v0

    const-wide v2, 0x3fe3020c49ba5e35L    # 0.594

    mul-double/2addr v0, v2

    double-to-long v0, v0

    const/4 v2, 0x0

    invoke-static {v0, v1, v2, p1}, Lacquire;->dark468(JFLjava/lang/Object;)F

    move-result p1

    cmpg-float v0, p1, v2

    if-gez v0, :cond_1

    const v0, 0x3e99999a    # 0.3f

    add-float/2addr p1, v0

    const v0, 0x3ecccccd    # 0.4f

    mul-float/2addr p1, v0

    add-float/2addr p0, p1

    :cond_1
    :goto_0
    return p0
.end method

.method static vf(Ljava/lang/Object;Ljava/lang/Object;)J
    .locals 2

    invoke-static {p0, p1}, Lacquire;->vf158(Ljava/lang/Object;Ljava/lang/Object;)J

    move-result-wide p0

    long-to-double p0, p0

    sget v0, LX96Phone;->share:F

    float-to-double v0, v0

    mul-double/2addr p0, v0

    double-to-long p0, p0

    return-wide p0
.end method

.method static view(Landroid/hardware/camera2/CaptureRequest$Builder;)V
    .locals 4

    sget-object v0, LX96Phone;->cam:Ljava/lang/String;

    const-string v1, "2"

    invoke-virtual {v1, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v1

    if-nez v1, :cond_0

    const-string v1, "4"

    invoke-virtual {v1, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v1

    if-nez v1, :cond_0

    const-string v1, "5"

    invoke-virtual {v1, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v1

    if-eqz v1, :cond_2

    :cond_0
    const-string v1, "x9u_vfois007_off.txt"

    invoke-static {v1}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v1

    if-eqz v1, :cond_1

    goto :goto_0

    :cond_1
    sget-object v1, Landroid/hardware/camera2/CaptureRequest;->LENS_OPTICAL_STABILIZATION_MODE:Landroid/hardware/camera2/CaptureRequest$Key;

    const/4 v2, 0x1

    invoke-static {v2}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v3

    invoke-virtual {p0, v1, v3}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    sget-boolean p0, LX96Phone;->ois:Z

    if-nez p0, :cond_2

    sput-boolean v2, LX96Phone;->ois:Z

    new-instance p0, Ljava/lang/StringBuilder;

    const-string v1, "X9U_016 viewfinder: OIS on, camera "

    invoke-direct {p0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p0, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_2
    :goto_0
    return-void
.end method

.method static white(FJI)F
    .locals 2

    long-to-double p1, p1

    int-to-double v0, p3

    mul-double/2addr p1, v0

    const-wide v0, 0x4197d78400000000L    # 1.0E8

    div-double/2addr p1, v0

    double-to-float p1, p1

    sget-object p2, LX96Phone;->cam:Ljava/lang/String;

    invoke-static {p2}, LX96Phone;->ends(Ljava/lang/String;)Z

    move-result p2

    if-eqz p2, :cond_0

    cmpg-float p2, p1, p0

    if-gez p2, :cond_0

    const-string p2, "x9u_realiso018_off.txt"

    invoke-static {p2}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result p2

    if-nez p2, :cond_0

    return p1

    :cond_0
    return p0
.end method

.method static whole()Z
    .locals 4

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v1, "x96_burst467_off.txt"

    invoke-static {v1}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v1

    if-nez v1, :cond_0

    const-string v1, "X96CAM"

    invoke-interface {v0, v1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    invoke-static {v1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v1

    new-instance v2, Ljava/lang/StringBuilder;

    const-string v3, "X96LOSS467_"

    invoke-direct {v2, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    invoke-interface {v0, v1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    if-nez v0, :cond_0

    const/4 v0, 0x1

    return v0

    :cond_0
    const/4 v0, 0x0

    return v0
.end method

.method static wide(Ljava/lang/String;)I
    .locals 1

    const-string v0, "3"

    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result p0

    if-eqz p0, :cond_0

    const/16 p0, 0x1fe0

    return p0

    :cond_0
    const/16 p0, 0x2000

    return p0
.end method
