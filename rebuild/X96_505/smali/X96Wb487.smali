.class public final LX96Wb487;
.super Ljava/lang/Object;
.source "X96Wb487.java"

# interfaces
.implements Lpro;


# annotations
.annotation system Ldalvik/annotation/MemberClasses;
    value = {
        LX96Wb487$Kept;
    }
.end annotation


# static fields
.field private static final AGE:J = 0x493e0L

.field private static final BLUE50:D = 0.96

.field private static final BLUE85:D = 0.98

.field private static final DAY:D = 1.5E9

.field private static final FIRST:D

.field private static final IDLE:J = 0x1d4c0L

.field private static final RED50:D = 0.98

.field private static final RED85:D = 1.03

.field private static final SAME:D

.field private static final STEP:D = 4.0

.field private static volatile shot:Landroid/hardware/camera2/params/RggbChannelVector;


# instance fields
.field private final gains:Landroid/hardware/camera2/params/RggbChannelVector;

.field private final matrix:Landroid/hardware/camera2/params/ColorSpaceTransform;

.field private final p:Lpro;


# direct methods
.method static constructor <clinit>()V
    .locals 2

    const-wide v0, 0x3ff2e147ae147ae1L    # 1.18

    invoke-static {v0, v1}, Ljava/lang/Math;->log(D)D

    move-result-wide v0

    sput-wide v0, LX96Wb487;->FIRST:D

    const-wide v0, 0x3ff1eb851eb851ecL    # 1.12

    invoke-static {v0, v1}, Ljava/lang/Math;->log(D)D

    move-result-wide v0

    sput-wide v0, LX96Wb487;->SAME:D

    return-void
.end method

.method private constructor <init>(Lpro;LX96Wb487$Kept;DD)V
    .locals 3

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput-object p1, p0, LX96Wb487;->p:Lpro;

    new-instance p1, Landroid/hardware/camera2/params/RggbChannelVector;

    iget-object v0, p2, LX96Wb487$Kept;->g:[F

    const/4 v1, 0x0

    aget v0, v0, v1

    float-to-double v0, v0

    mul-double/2addr v0, p3

    double-to-float p3, v0

    iget-object p4, p2, LX96Wb487$Kept;->g:[F

    const/4 v0, 0x1

    aget p4, p4, v0

    iget-object v0, p2, LX96Wb487$Kept;->g:[F

    const/4 v1, 0x2

    aget v0, v0, v1

    iget-object v1, p2, LX96Wb487$Kept;->g:[F

    const/4 v2, 0x3

    aget v1, v1, v2

    float-to-double v1, v1

    mul-double/2addr v1, p5

    double-to-float p5, v1

    invoke-direct {p1, p3, p4, v0, p5}, Landroid/hardware/camera2/params/RggbChannelVector;-><init>(FFFF)V

    iput-object p1, p0, LX96Wb487;->gains:Landroid/hardware/camera2/params/RggbChannelVector;

    new-instance p1, Landroid/hardware/camera2/params/ColorSpaceTransform;

    iget-object p2, p2, LX96Wb487$Kept;->m:[I

    invoke-direct {p1, p2}, Landroid/hardware/camera2/params/ColorSpaceTransform;-><init>([I)V

    iput-object p1, p0, LX96Wb487;->matrix:Landroid/hardware/camera2/params/ColorSpaceTransform;

    return-void
.end method

.method public static clip(Ljava/lang/Object;)Ljava/lang/Object;
    .locals 1

    sget-object v0, LX96Wb487;->shot:Landroid/hardware/camera2/params/RggbChannelVector;

    if-nez v0, :cond_0

    return-object p0

    :cond_0
    return-object v0
.end method

.method private static far([D[DD)Z
    .locals 6

    const/4 v0, 0x0

    aget-wide v1, p0, v0

    aget-wide v3, p1, v0

    div-double/2addr v1, v3

    invoke-static {v1, v2}, Ljava/lang/Math;->log(D)D

    move-result-wide v1

    const/4 v3, 0x1

    aget-wide v4, p0, v3

    aget-wide p0, p1, v3

    div-double/2addr v4, p0

    invoke-static {v4, v5}, Ljava/lang/Math;->log(D)D

    move-result-wide p0

    invoke-static {v1, v2}, Ljava/lang/Math;->abs(D)D

    move-result-wide v4

    cmpg-double v4, v4, p2

    if-gtz v4, :cond_1

    invoke-static {p0, p1}, Ljava/lang/Math;->abs(D)D

    move-result-wide v4

    cmpg-double v4, v4, p2

    if-gtz v4, :cond_1

    sub-double/2addr v1, p0

    invoke-static {v1, v2}, Ljava/lang/Math;->abs(D)D

    move-result-wide p0

    cmpg-double p0, p0, p2

    if-lez p0, :cond_0

    goto :goto_0

    :cond_0
    return v0

    :cond_1
    :goto_0
    return v3
.end method

.method public static k(Lpro;Lpnu;)Lcom/google/googlex/gcam/AwbInfo;
    .locals 3

    const/4 v0, 0x0

    sput-object v0, LX96Wb487;->shot:Landroid/hardware/camera2/params/RggbChannelVector;

    :try_start_0
    invoke-static {p0}, LX96Wb487;->pick(Lpro;)LX96Wb487;

    move-result-object v1

    if-eqz v1, :cond_0

    invoke-static {v1, p1}, Ltbt;->k(Lpro;Lpnu;)Lcom/google/googlex/gcam/AwbInfo;

    move-result-object v2

    iget-object v1, v1, LX96Wb487;->gains:Landroid/hardware/camera2/params/RggbChannelVector;

    sput-object v1, LX96Wb487;->shot:Landroid/hardware/camera2/params/RggbChannelVector;
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-object v2

    :catchall_0
    move-exception v1

    sput-object v0, LX96Wb487;->shot:Landroid/hardware/camera2/params/RggbChannelVector;

    invoke-static {v1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "X96_487 failed, the camera\'s own white balance: "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_0
    invoke-static {p0, p1}, Ltbt;->k(Lpro;Lpnu;)Lcom/google/googlex/gcam/AwbInfo;

    move-result-object p0

    return-object p0
.end method

.method private static light(Lpro;)D
    .locals 4

    sget-object v0, Landroid/hardware/camera2/CaptureResult;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {p0, v0}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v0

    sget-object v1, Landroid/hardware/camera2/CaptureResult;->SENSOR_SENSITIVITY:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {p0, v1}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object p0

    instance-of v1, v0, Ljava/lang/Long;

    if-eqz v1, :cond_0

    instance-of v1, p0, Ljava/lang/Integer;

    if-eqz v1, :cond_0

    check-cast v0, Ljava/lang/Long;

    invoke-virtual {v0}, Ljava/lang/Long;->longValue()J

    move-result-wide v0

    long-to-double v0, v0

    check-cast p0, Ljava/lang/Integer;

    invoke-virtual {p0}, Ljava/lang/Integer;->intValue()I

    move-result p0

    int-to-double v2, p0

    mul-double/2addr v0, v2

    return-wide v0

    :cond_0
    const-wide/16 v0, 0x0

    return-wide v0
.end method

.method private static load(Ljava/io/File;)LX96Wb487$Kept;
    .locals 2

    const/4 v0, 0x0

    :try_start_0
    invoke-virtual {p0}, Ljava/io/File;->isFile()Z

    move-result v1

    if-eqz v1, :cond_0

    invoke-static {p0}, LX96Wb487;->read(Ljava/io/File;)LX96Wb487$Kept;

    move-result-object p0
    :try_end_0
    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_0} :catch_0

    return-object p0

    :catch_0
    :cond_0
    return-object v0
.end method

.method private static pick(Lpro;)LX96Wb487;
    .locals 42

    move-object/from16 v1, p0

    const/4 v0, 0x0

    if-eqz v1, :cond_1f

    const-string v2, "x96_wb487_off.txt"

    invoke-static {v2}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v2

    if-nez v2, :cond_1f

    sget v2, Lmod/update_data;->sAwbGains:I

    if-nez v2, :cond_1f

    const-string v2, "pref_gcam_awb_key"

    invoke-static {v2}, Lmod/lens/LensValue;->SetLensKeyValue(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v2

    invoke-static {v2}, Lmod/Fix/Pref;->MenuValue(Ljava/lang/String;)I

    move-result v2

    if-eqz v2, :cond_0

    goto/16 :goto_c

    :cond_0
    invoke-interface {v1}, Lpro;->i()Ljava/util/Map;

    move-result-object v2

    if-eqz v2, :cond_1

    invoke-interface {v2}, Ljava/util/Map;->isEmpty()Z

    move-result v2

    if-nez v2, :cond_1

    return-object v0

    :cond_1
    sget-object v2, Landroid/hardware/camera2/CaptureResult;->CONTROL_AWB_MODE:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {v1, v2}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v2

    const/4 v3, 0x1

    if-eqz v2, :cond_2

    check-cast v2, Ljava/lang/Integer;

    invoke-virtual {v2}, Ljava/lang/Integer;->intValue()I

    move-result v2

    if-ne v2, v3, :cond_3

    :cond_2
    sget-object v2, Ljava/lang/Boolean;->TRUE:Ljava/lang/Boolean;

    sget-object v4, Landroid/hardware/camera2/CaptureResult;->CONTROL_AWB_LOCK:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {v1, v4}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v4

    invoke-virtual {v2, v4}, Ljava/lang/Boolean;->equals(Ljava/lang/Object;)Z

    move-result v2

    if-eqz v2, :cond_4

    :cond_3
    return-object v0

    :cond_4
    sget-object v2, Landroid/hardware/camera2/CaptureResult;->COLOR_CORRECTION_GAINS:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {v1, v2}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v2

    check-cast v2, Landroid/hardware/camera2/params/RggbChannelVector;

    sget-object v4, Landroid/hardware/camera2/CaptureResult;->COLOR_CORRECTION_TRANSFORM:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {v1, v4}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v4

    check-cast v4, Landroid/hardware/camera2/params/ColorSpaceTransform;

    invoke-interface {v1}, Lpro;->b()Ljava/lang/String;

    move-result-object v5

    if-eqz v2, :cond_1e

    if-eqz v4, :cond_1e

    if-eqz v5, :cond_1e

    invoke-virtual {v2}, Landroid/hardware/camera2/params/RggbChannelVector;->getRed()F

    move-result v6

    const/4 v7, 0x0

    cmpl-float v6, v6, v7

    if-lez v6, :cond_1e

    invoke-virtual {v2}, Landroid/hardware/camera2/params/RggbChannelVector;->getBlue()F

    move-result v6

    cmpl-float v6, v6, v7

    if-lez v6, :cond_1e

    invoke-virtual {v2}, Landroid/hardware/camera2/params/RggbChannelVector;->getGreenEven()F

    move-result v6

    cmpl-float v6, v6, v7

    if-lez v6, :cond_1e

    invoke-virtual {v2}, Landroid/hardware/camera2/params/RggbChannelVector;->getGreenOdd()F

    move-result v6

    cmpl-float v6, v6, v7

    if-gtz v6, :cond_5

    goto/16 :goto_b

    :cond_5
    invoke-static {}, Lmod/lens/LensValue;->getCurrentProfileTag()Ljava/lang/String;

    move-result-object v6

    if-eqz v6, :cond_6

    invoke-virtual {v6}, Ljava/lang/String;->isEmpty()Z

    move-result v7

    if-eqz v7, :cond_7

    :cond_6
    const-string v6, "main"

    :cond_7
    new-instance v7, Ljava/io/File;

    invoke-static {}, Landroid/app/AppGlobals;->getInitialApplication()Landroid/app/Application;

    move-result-object v8

    invoke-virtual {v8}, Landroid/app/Application;->getFilesDir()Ljava/io/File;

    move-result-object v8

    const-string v9, "[^0-9A-Za-z]"

    const-string v10, "_"

    invoke-virtual {v5, v9, v10}, Ljava/lang/String;->replaceAll(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;

    move-result-object v9

    new-instance v10, Ljava/lang/StringBuilder;

    const-string v11, "x96wb487_"

    invoke-direct {v10, v11}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v10, v9}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v10}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v9

    invoke-direct {v7, v8, v9}, Ljava/io/File;-><init>(Ljava/io/File;Ljava/lang/String;)V

    invoke-virtual {v2}, Landroid/hardware/camera2/params/RggbChannelVector;->getGreenEven()F

    move-result v8

    invoke-virtual {v2}, Landroid/hardware/camera2/params/RggbChannelVector;->getGreenOdd()F

    move-result v9

    add-float/2addr v8, v9

    const/high16 v9, 0x40000000    # 2.0f

    div-float/2addr v8, v9

    float-to-double v10, v8

    invoke-static {}, Lacquire;->on()Z

    move-result v8

    invoke-virtual {v2}, Landroid/hardware/camera2/params/RggbChannelVector;->getRed()F

    move-result v12

    float-to-double v12, v12

    div-double/2addr v12, v10

    invoke-virtual {v2}, Landroid/hardware/camera2/params/RggbChannelVector;->getBlue()F

    move-result v14

    float-to-double v14, v14

    div-double/2addr v14, v10

    const/4 v10, 0x2

    new-array v11, v10, [D

    move/from16 v16, v9

    const/4 v9, 0x0

    aput-wide v12, v11, v9

    aput-wide v14, v11, v3

    invoke-static {v1}, LX96Wb487;->light(Lpro;)D

    move-result-wide v12

    if-eqz v8, :cond_8

    move v14, v3

    goto :goto_0

    :cond_8
    const/16 v14, 0x8

    :goto_0
    int-to-double v14, v14

    div-double/2addr v12, v14

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v14

    invoke-static {}, Ljava/lang/System;->currentTimeMillis()J

    move-result-wide v0

    move-object/from16 v18, v2

    invoke-static {v7}, LX96Wb487;->load(Ljava/io/File;)LX96Wb487$Kept;

    move-result-object v2

    move/from16 v19, v9

    const-string v9, "5"

    invoke-virtual {v5, v9}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v9

    if-eqz v9, :cond_9

    const-string v9, "x96_wb488_off.txt"

    invoke-static {v9}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v9

    if-nez v9, :cond_9

    move v9, v3

    goto :goto_1

    :cond_9
    move/from16 v9, v19

    :goto_1
    const-wide/16 v20, 0x0

    if-eqz v9, :cond_a

    const-string v22, "x96_wb505_off.txt"

    invoke-static/range {v22 .. v22}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v22

    if-nez v22, :cond_a

    move/from16 v22, v10

    move-object/from16 v23, v11

    aget-wide v10, v23, v19

    move/from16 v24, v3

    move-object/from16 v25, v4

    aget-wide v3, v23, v24

    invoke-static {v10, v11, v3, v4}, LX96Sky505;->daylight(DD)D

    move-result-wide v3

    goto :goto_2

    :cond_a
    move/from16 v24, v3

    move-object/from16 v25, v4

    move/from16 v22, v10

    move-object/from16 v23, v11

    move-wide/from16 v3, v20

    :goto_2
    const-wide v10, 0x3f947ae147ae1480L    # 0.020000000000000018

    mul-double/2addr v10, v3

    const-wide/high16 v26, 0x3ff0000000000000L    # 1.0

    sub-double v10, v26, v10

    const-wide v28, 0x3fa47ae147ae1480L    # 0.040000000000000036

    mul-double v28, v28, v3

    sub-double v28, v26, v28

    move-wide/from16 v30, v3

    if-eqz v2, :cond_b

    iget-boolean v3, v2, LX96Wb487$Kept;->fifty:Z

    if-eq v3, v8, :cond_b

    if-eqz v9, :cond_b

    const-wide v3, 0x3ff07ae147ae147bL    # 1.03

    div-double/2addr v3, v10

    const-wide v32, 0x3fef5c28f5c28f5cL    # 0.98

    div-double v32, v32, v28

    if-eqz v8, :cond_c

    div-double v3, v26, v3

    div-double v32, v26, v32

    goto :goto_3

    :cond_b
    move-wide/from16 v3, v26

    move-wide/from16 v32, v3

    :cond_c
    :goto_3
    if-nez v2, :cond_d

    const-string v16, "nothing kept"

    move-wide/from16 v38, v3

    move-wide/from16 v34, v10

    move-wide v9, v12

    move-object/from16 v3, v16

    move/from16 v12, v19

    move-object/from16 v11, v23

    const/16 v16, 0x3

    goto/16 :goto_8

    :cond_d
    move-wide/from16 v34, v10

    const/4 v11, 0x3

    iget-wide v9, v2, LX96Wb487$Kept;->used:J

    cmp-long v9, v14, v9

    if-ltz v9, :cond_16

    iget-wide v9, v2, LX96Wb487$Kept;->used:J

    sub-long v9, v14, v9

    const-wide/32 v36, 0x1d4c0

    cmp-long v9, v9, v36

    if-gtz v9, :cond_16

    iget-wide v9, v2, LX96Wb487$Kept;->born:J

    sub-long v9, v14, v9

    const-wide/32 v36, 0x493e0

    cmp-long v9, v9, v36

    if-gtz v9, :cond_16

    iget-wide v9, v2, LX96Wb487$Kept;->wall:J

    sub-long v9, v0, v9

    move-wide/from16 v36, v12

    move v13, v11

    iget-wide v11, v2, LX96Wb487$Kept;->used:J

    sub-long v11, v14, v11

    sub-long/2addr v9, v11

    invoke-static {v9, v10}, Ljava/lang/Math;->abs(J)J

    move-result-wide v9

    const-wide/16 v11, 0x7530

    cmp-long v9, v9, v11

    if-lez v9, :cond_e

    move-wide/from16 v38, v3

    move/from16 v16, v13

    move-object/from16 v11, v23

    move-wide/from16 v9, v36

    goto/16 :goto_7

    :cond_e
    iget-object v9, v2, LX96Wb487$Kept;->seen:Ljava/util/Map;

    invoke-interface {v9, v6}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v9

    check-cast v9, [D

    iget-object v10, v2, LX96Wb487$Kept;->g:[F

    aget v10, v10, v24

    iget-object v11, v2, LX96Wb487$Kept;->g:[F

    aget v11, v11, v22

    add-float/2addr v10, v11

    div-float v10, v10, v16

    float-to-double v10, v10

    if-eqz v9, :cond_f

    iget-object v12, v2, LX96Wb487$Kept;->seen:Ljava/util/Map;

    invoke-interface {v12}, Ljava/util/Map;->size()I

    move-result v12

    move/from16 v16, v13

    move/from16 v13, v24

    if-ne v12, v13, :cond_10

    const/4 v12, 0x1

    goto :goto_4

    :cond_f
    move/from16 v16, v13

    :cond_10
    move/from16 v12, v19

    :goto_4
    if-eqz v12, :cond_11

    const-string v9, "only this profile"

    move-wide/from16 v38, v3

    move-object v3, v9

    move-object/from16 v11, v23

    :goto_5
    move-wide/from16 v9, v36

    goto/16 :goto_8

    :cond_11
    if-nez v9, :cond_12

    iget-object v9, v2, LX96Wb487$Kept;->g:[F

    aget v9, v9, v19

    move-wide/from16 v38, v3

    float-to-double v3, v9

    mul-double v3, v3, v38

    div-double/2addr v3, v10

    iget-object v9, v2, LX96Wb487$Kept;->g:[F

    aget v9, v9, v16

    move-wide/from16 v40, v3

    float-to-double v3, v9

    mul-double v3, v3, v32

    div-double/2addr v3, v10

    move/from16 v9, v22

    new-array v10, v9, [D

    aput-wide v40, v10, v19

    const/16 v24, 0x1

    aput-wide v3, v10, v24

    sget-wide v3, LX96Wb487;->FIRST:D

    move-object/from16 v11, v23

    invoke-static {v11, v10, v3, v4}, LX96Wb487;->far([D[DD)Z

    move-result v3

    if-eqz v3, :cond_13

    goto :goto_6

    :cond_12
    move-wide/from16 v38, v3

    move-object/from16 v11, v23

    sget-wide v3, LX96Wb487;->SAME:D

    invoke-static {v11, v9, v3, v4}, LX96Wb487;->far([D[DD)Z

    move-result v3

    if-eqz v3, :cond_13

    :goto_6
    const-string v3, "other colour of the light"

    goto :goto_5

    :cond_13
    cmpl-double v3, v36, v20

    if-lez v3, :cond_14

    iget-wide v3, v2, LX96Wb487$Kept;->light:D

    cmpl-double v3, v3, v20

    if-lez v3, :cond_14

    iget-wide v3, v2, LX96Wb487$Kept;->light:D

    move-wide/from16 v9, v36

    invoke-static {v9, v10, v3, v4}, Ljava/lang/Math;->min(DD)D

    move-result-wide v3

    const-wide v36, 0x41d65a0bc0000000L    # 1.5E9

    cmpg-double v3, v3, v36

    if-gez v3, :cond_15

    iget-wide v3, v2, LX96Wb487$Kept;->light:D

    invoke-static {v9, v10, v3, v4}, Ljava/lang/Math;->max(DD)D

    move-result-wide v3

    move-wide/from16 v36, v3

    iget-wide v3, v2, LX96Wb487$Kept;->light:D

    invoke-static {v9, v10, v3, v4}, Ljava/lang/Math;->min(DD)D

    move-result-wide v3

    const-wide/high16 v40, 0x4010000000000000L    # 4.0

    mul-double v3, v3, v40

    cmpl-double v3, v36, v3

    if-lez v3, :cond_15

    const-string v3, "into or out of daylight"

    goto :goto_8

    :cond_14
    move-wide/from16 v9, v36

    :cond_15
    const/4 v3, 0x0

    goto :goto_8

    :cond_16
    move-wide/from16 v38, v3

    move/from16 v16, v11

    move-wide v9, v12

    move-object/from16 v11, v23

    :goto_7
    const-string v3, "kept ones too old"

    move/from16 v12, v19

    :goto_8
    sget-object v4, Ljava/util/Locale;->US:Ljava/util/Locale;

    aget-wide v36, v11, v19

    invoke-static/range {v36 .. v37}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v13

    const/16 v24, 0x1

    aget-wide v36, v11, v24

    move/from16 v23, v12

    invoke-static/range {v36 .. v37}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v12

    filled-new-array {v5, v6, v13, v12}, [Ljava/lang/Object;

    move-result-object v5

    const-string v12, "lens %s %s: camera red %.3f blue %.3f"

    invoke-static {v4, v12, v5}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v12

    const-string v13, "X96_487 white balance "

    if-nez v3, :cond_19

    iget-object v3, v2, LX96Wb487$Kept;->seen:Ljava/util/Map;

    invoke-interface {v3, v6}, Ljava/util/Map;->containsKey(Ljava/lang/Object;)Z

    move-result v3

    if-nez v3, :cond_17

    iget-object v3, v2, LX96Wb487$Kept;->seen:Ljava/util/Map;

    invoke-interface {v3, v6, v11}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    :cond_17
    iget-wide v3, v2, LX96Wb487$Kept;->born:J

    sub-long v3, v14, v3

    const-wide/16 v5, 0x3e8

    div-long v16, v3, v5

    iput-wide v14, v2, LX96Wb487$Kept;->used:J

    iput-wide v0, v2, LX96Wb487$Kept;->wall:J

    iput-wide v9, v2, LX96Wb487$Kept;->light:D

    invoke-static {v7, v2}, LX96Wb487;->save(Ljava/io/File;LX96Wb487$Kept;)V

    new-instance v0, LX96Wb487;

    move-object/from16 v1, p0

    move-wide/from16 v5, v32

    move-wide/from16 v3, v38

    invoke-direct/range {v0 .. v6}, LX96Wb487;-><init>(Lpro;LX96Wb487$Kept;DD)V

    sget-object v1, Ljava/util/Locale;->US:Ljava/util/Locale;

    iget-object v2, v2, LX96Wb487$Kept;->from:Ljava/lang/String;

    invoke-static/range {v16 .. v17}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v5

    iget-object v6, v0, LX96Wb487;->gains:Landroid/hardware/camera2/params/RggbChannelVector;

    invoke-virtual {v6}, Landroid/hardware/camera2/params/RggbChannelVector;->getRed()F

    move-result v6

    invoke-static {v6}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v6

    iget-object v7, v0, LX96Wb487;->gains:Landroid/hardware/camera2/params/RggbChannelVector;

    invoke-virtual {v7}, Landroid/hardware/camera2/params/RggbChannelVector;->getBlue()F

    move-result v7

    invoke-static {v7}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v7

    filled-new-array {v2, v5, v6, v7}, [Ljava/lang/Object;

    move-result-object v2

    const-string v5, ", uses the one of %s from %d s ago: red %.3f blue %.3f"

    invoke-static {v1, v5, v2}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v1

    cmpl-double v2, v3, v26

    if-nez v2, :cond_18

    const-string v2, ""

    goto :goto_9

    :cond_18
    const-string v2, " (85 mm, 50 MP and DCG differ)"

    :goto_9
    new-instance v3, Ljava/lang/StringBuilder;

    invoke-direct {v3, v13}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v3, v12}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    invoke-static {v1}, Lacquire;->lg(Ljava/lang/String;)V

    return-object v0

    :cond_19
    if-eqz v8, :cond_1a

    cmpl-double v2, v30, v20

    if-lez v2, :cond_1a

    const/4 v2, 0x1

    goto :goto_a

    :cond_1a
    move/from16 v2, v19

    :goto_a
    new-instance v4, LX96Wb487$Kept;

    const/4 v5, 0x0

    invoke-direct {v4, v5}, LX96Wb487$Kept;-><init>(LX96Wb487-IA;)V

    iput-wide v14, v4, LX96Wb487$Kept;->used:J

    iput-wide v14, v4, LX96Wb487$Kept;->born:J

    iput-wide v0, v4, LX96Wb487$Kept;->wall:J

    iput-boolean v8, v4, LX96Wb487$Kept;->fifty:Z

    iput-wide v9, v4, LX96Wb487$Kept;->light:D

    iput-object v6, v4, LX96Wb487$Kept;->from:Ljava/lang/String;

    iget-object v0, v4, LX96Wb487$Kept;->seen:Ljava/util/Map;

    invoke-interface {v0, v6, v11}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    invoke-virtual/range {v18 .. v18}, Landroid/hardware/camera2/params/RggbChannelVector;->getRed()F

    move-result v0

    invoke-virtual/range {v18 .. v18}, Landroid/hardware/camera2/params/RggbChannelVector;->getGreenEven()F

    move-result v1

    invoke-virtual/range {v18 .. v18}, Landroid/hardware/camera2/params/RggbChannelVector;->getGreenOdd()F

    move-result v5

    invoke-virtual/range {v18 .. v18}, Landroid/hardware/camera2/params/RggbChannelVector;->getBlue()F

    move-result v6

    const/4 v8, 0x4

    new-array v8, v8, [F

    aput v0, v8, v19

    const/16 v24, 0x1

    aput v1, v8, v24

    const/16 v22, 0x2

    aput v5, v8, v22

    aput v6, v8, v16

    iput-object v8, v4, LX96Wb487$Kept;->g:[F

    if-eqz v2, :cond_1b

    iget-object v0, v4, LX96Wb487$Kept;->g:[F

    aget v1, v0, v19

    float-to-double v5, v1

    mul-double v5, v5, v34

    double-to-float v1, v5

    aput v1, v0, v19

    iget-object v0, v4, LX96Wb487$Kept;->g:[F

    aget v1, v0, v16

    float-to-double v5, v1

    mul-double v5, v5, v28

    double-to-float v1, v5

    aput v1, v0, v16

    :cond_1b
    const/16 v0, 0x12

    new-array v0, v0, [I

    iput-object v0, v4, LX96Wb487$Kept;->m:[I

    iget-object v0, v4, LX96Wb487$Kept;->m:[I

    move/from16 v5, v19

    move-object/from16 v1, v25

    invoke-virtual {v1, v0, v5}, Landroid/hardware/camera2/params/ColorSpaceTransform;->copyElements([II)V

    invoke-static {v7, v4}, LX96Wb487;->save(Ljava/io/File;LX96Wb487$Kept;)V

    if-nez v23, :cond_1c

    new-instance v0, Ljava/lang/StringBuilder;

    invoke-direct {v0, v13}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, v12}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v1, ", kept for the other profile ("

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v1, ")"

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_1c
    if-nez v2, :cond_1d

    const/16 v17, 0x0

    return-object v17

    :cond_1d
    sget-object v0, Ljava/util/Locale;->US:Ljava/util/Locale;

    invoke-static/range {v34 .. v35}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v1

    invoke-static/range {v28 .. v29}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v2

    filled-new-array {v1, v2}, [Ljava/lang/Object;

    move-result-object v1

    const-string v2, ", red x %.3f blue x %.3f (off: x96_wb505_off.txt)"

    invoke-static {v0, v2, v1}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "X96_505 85 mm in daylight, 50 MP with the colour of DCG: "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v12}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    new-instance v0, LX96Wb487;

    move-object v2, v4

    const-wide/high16 v3, 0x3ff0000000000000L    # 1.0

    const-wide/high16 v5, 0x3ff0000000000000L    # 1.0

    move-object/from16 v1, p0

    invoke-direct/range {v0 .. v6}, LX96Wb487;-><init>(Lpro;LX96Wb487$Kept;DD)V

    return-object v0

    :cond_1e
    :goto_b
    move-object/from16 v17, v0

    return-object v17

    :cond_1f
    :goto_c
    move-object/from16 v17, v0

    return-object v17
.end method

.method private static read(Ljava/io/File;)LX96Wb487$Kept;
    .locals 13
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/lang/Exception;
        }
    .end annotation

    const/16 v0, 0x1000

    new-array v0, v0, [B

    new-instance v1, Ljava/io/FileInputStream;

    invoke-direct {v1, p0}, Ljava/io/FileInputStream;-><init>(Ljava/io/File;)V

    invoke-virtual {v1, v0}, Ljava/io/FileInputStream;->read([B)I

    move-result p0

    invoke-virtual {v1}, Ljava/io/FileInputStream;->close()V

    const/4 v1, 0x0

    if-gtz p0, :cond_0

    return-object v1

    :cond_0
    new-instance v2, Ljava/lang/String;

    const-string v3, "UTF-8"

    const/4 v4, 0x0

    invoke-direct {v2, v0, v4, p0, v3}, Ljava/lang/String;-><init>([BIILjava/lang/String;)V

    const-string p0, " "

    invoke-virtual {v2, p0}, Ljava/lang/String;->split(Ljava/lang/String;)[Ljava/lang/String;

    move-result-object p0

    array-length v0, p0

    add-int/lit8 v2, v0, -0x1

    const/16 v3, 0x20

    if-lt v2, v3, :cond_6

    aget-object v3, p0, v4

    const-string v5, "488"

    invoke-virtual {v3, v5}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v3

    if-eqz v3, :cond_6

    aget-object v3, p0, v2

    const-string v5, "end"

    invoke-virtual {v3, v5}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v3

    if-eqz v3, :cond_6

    add-int/lit8 v0, v0, -0x1e

    const/4 v3, 0x3

    rem-int/2addr v0, v3

    if-eqz v0, :cond_1

    goto/16 :goto_3

    :cond_1
    new-instance v0, LX96Wb487$Kept;

    invoke-direct {v0, v1}, LX96Wb487$Kept;-><init>(LX96Wb487-IA;)V

    const/4 v5, 0x1

    aget-object v6, p0, v5

    invoke-static {v6}, Ljava/lang/Long;->parseLong(Ljava/lang/String;)J

    move-result-wide v6

    iput-wide v6, v0, LX96Wb487$Kept;->born:J

    const/4 v6, 0x2

    aget-object v7, p0, v6

    invoke-static {v7}, Ljava/lang/Long;->parseLong(Ljava/lang/String;)J

    move-result-wide v7

    iput-wide v7, v0, LX96Wb487$Kept;->used:J

    aget-object v3, p0, v3

    invoke-static {v3}, Ljava/lang/Long;->parseLong(Ljava/lang/String;)J

    move-result-wide v7

    iput-wide v7, v0, LX96Wb487$Kept;->wall:J

    const/4 v3, 0x4

    aget-object v7, p0, v3

    iput-object v7, v0, LX96Wb487$Kept;->from:Ljava/lang/String;

    const/4 v7, 0x5

    aget-object v7, p0, v7

    const-string v8, "1"

    invoke-virtual {v7, v8}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v7

    iput-boolean v7, v0, LX96Wb487$Kept;->fifty:Z

    const/4 v7, 0x6

    aget-object v7, p0, v7

    invoke-static {v7}, Ljava/lang/Double;->parseDouble(Ljava/lang/String;)D

    move-result-wide v7

    iput-wide v7, v0, LX96Wb487$Kept;->light:D

    new-array v7, v3, [F

    iput-object v7, v0, LX96Wb487$Kept;->g:[F

    const/16 v7, 0x12

    new-array v8, v7, [I

    iput-object v8, v0, LX96Wb487$Kept;->m:[I

    move v8, v4

    :goto_0
    if-ge v8, v3, :cond_3

    iget-object v9, v0, LX96Wb487$Kept;->g:[F

    add-int/lit8 v10, v8, 0x7

    aget-object v10, p0, v10

    invoke-static {v10}, Ljava/lang/Float;->parseFloat(Ljava/lang/String;)F

    move-result v10

    aput v10, v9, v8

    iget-object v9, v0, LX96Wb487$Kept;->g:[F

    aget v9, v9, v8

    const/4 v10, 0x0

    cmpl-float v9, v9, v10

    if-gtz v9, :cond_2

    return-object v1

    :cond_2
    add-int/lit8 v8, v8, 0x1

    goto :goto_0

    :cond_3
    move v1, v4

    :goto_1
    if-ge v1, v7, :cond_4

    iget-object v3, v0, LX96Wb487$Kept;->m:[I

    add-int/lit8 v8, v1, 0xb

    aget-object v8, p0, v8

    invoke-static {v8}, Ljava/lang/Integer;->parseInt(Ljava/lang/String;)I

    move-result v8

    aput v8, v3, v1

    add-int/lit8 v1, v1, 0x1

    goto :goto_1

    :cond_4
    const/16 v1, 0x1d

    :goto_2
    if-ge v1, v2, :cond_5

    iget-object v3, v0, LX96Wb487$Kept;->seen:Ljava/util/Map;

    aget-object v7, p0, v1

    add-int/lit8 v8, v1, 0x1

    aget-object v8, p0, v8

    invoke-static {v8}, Ljava/lang/Double;->parseDouble(Ljava/lang/String;)D

    move-result-wide v8

    add-int/lit8 v10, v1, 0x2

    aget-object v10, p0, v10

    invoke-static {v10}, Ljava/lang/Double;->parseDouble(Ljava/lang/String;)D

    move-result-wide v10

    new-array v12, v6, [D

    aput-wide v8, v12, v4

    aput-wide v10, v12, v5

    invoke-interface {v3, v7, v12}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    add-int/lit8 v1, v1, 0x3

    goto :goto_2

    :cond_5
    return-object v0

    :cond_6
    :goto_3
    return-object v1
.end method

.method private static save(Ljava/io/File;LX96Wb487$Kept;)V
    .locals 8

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "488 "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    iget-wide v1, p1, LX96Wb487$Kept;->born:J

    invoke-virtual {v0, v1, v2}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const/16 v1, 0x20

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(C)Ljava/lang/StringBuilder;

    iget-wide v2, p1, LX96Wb487$Kept;->used:J

    invoke-virtual {v0, v2, v3}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(C)Ljava/lang/StringBuilder;

    iget-wide v2, p1, LX96Wb487$Kept;->wall:J

    invoke-virtual {v0, v2, v3}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(C)Ljava/lang/StringBuilder;

    iget-object v2, p1, LX96Wb487$Kept;->from:Ljava/lang/String;

    invoke-virtual {v0, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(C)Ljava/lang/StringBuilder;

    iget-boolean v2, p1, LX96Wb487$Kept;->fifty:Z

    invoke-virtual {v0, v2}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(C)Ljava/lang/StringBuilder;

    iget-wide v2, p1, LX96Wb487$Kept;->light:D

    invoke-virtual {v0, v2, v3}, Ljava/lang/StringBuilder;->append(D)Ljava/lang/StringBuilder;

    iget-object v2, p1, LX96Wb487$Kept;->g:[F

    array-length v3, v2

    const/4 v4, 0x0

    move v5, v4

    :goto_0
    if-ge v5, v3, :cond_0

    aget v6, v2, v5

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(C)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v6}, Ljava/lang/StringBuilder;->append(F)Ljava/lang/StringBuilder;

    add-int/lit8 v5, v5, 0x1

    goto :goto_0

    :cond_0
    iget-object v2, p1, LX96Wb487$Kept;->m:[I

    array-length v3, v2

    move v5, v4

    :goto_1
    if-ge v5, v3, :cond_1

    aget v6, v2, v5

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(C)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v6}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    add-int/lit8 v5, v5, 0x1

    goto :goto_1

    :cond_1
    iget-object p1, p1, LX96Wb487$Kept;->seen:Ljava/util/Map;

    invoke-interface {p1}, Ljava/util/Map;->entrySet()Ljava/util/Set;

    move-result-object p1

    invoke-interface {p1}, Ljava/util/Set;->iterator()Ljava/util/Iterator;

    move-result-object p1

    :cond_2
    invoke-interface {p1}, Ljava/util/Iterator;->hasNext()Z

    move-result v2

    if-eqz v2, :cond_3

    invoke-interface {p1}, Ljava/util/Iterator;->next()Ljava/lang/Object;

    move-result-object v2

    check-cast v2, Ljava/util/Map$Entry;

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(C)Ljava/lang/StringBuilder;

    invoke-interface {v2}, Ljava/util/Map$Entry;->getKey()Ljava/lang/Object;

    move-result-object v3

    check-cast v3, Ljava/lang/String;

    invoke-virtual {v0, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-interface {v2}, Ljava/util/Map$Entry;->getValue()Ljava/lang/Object;

    move-result-object v2

    check-cast v2, [D

    array-length v3, v2

    move v5, v4

    :goto_2
    if-ge v5, v3, :cond_2

    aget-wide v6, v2, v5

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(C)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v6, v7}, Ljava/lang/StringBuilder;->append(D)Ljava/lang/StringBuilder;

    add-int/lit8 v5, v5, 0x1

    goto :goto_2

    :cond_3
    :try_start_0
    new-instance p1, Ljava/io/FileOutputStream;

    invoke-direct {p1, p0}, Ljava/io/FileOutputStream;-><init>(Ljava/io/File;)V
    :try_end_0
    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_0} :catch_0

    :try_start_1
    const-string v1, " end"

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    const-string v1, "UTF-8"

    invoke-virtual {v0, v1}, Ljava/lang/String;->getBytes(Ljava/lang/String;)[B

    move-result-object v0

    invoke-virtual {p1, v0}, Ljava/io/FileOutputStream;->write([B)V
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    :try_start_2
    invoke-virtual {p1}, Ljava/io/FileOutputStream;->close()V
    :try_end_2
    .catch Ljava/lang/Exception; {:try_start_2 .. :try_end_2} :catch_0

    return-void

    :catchall_0
    move-exception v0

    :try_start_3
    invoke-virtual {p1}, Ljava/io/FileOutputStream;->close()V
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_1

    goto :goto_3

    :catchall_1
    move-exception p1

    :try_start_4
    invoke-virtual {v0, p1}, Ljava/lang/Throwable;->addSuppressed(Ljava/lang/Throwable;)V

    :goto_3
    throw v0
    :try_end_4
    .catch Ljava/lang/Exception; {:try_start_4 .. :try_end_4} :catch_0

    :catch_0
    move-exception p1

    invoke-virtual {p0}, Ljava/io/File;->delete()Z

    invoke-static {p1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance p1, Ljava/lang/StringBuilder;

    const-string v0, "X96_487 not kept: "

    invoke-direct {p1, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    return-void
.end method


# virtual methods
.method public a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;
    .locals 1

    sget-object v0, Landroid/hardware/camera2/CaptureResult;->COLOR_CORRECTION_GAINS:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {v0, p1}, Landroid/hardware/camera2/CaptureResult$Key;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_0

    iget-object p0, p0, LX96Wb487;->gains:Landroid/hardware/camera2/params/RggbChannelVector;

    return-object p0

    :cond_0
    sget-object v0, Landroid/hardware/camera2/CaptureResult;->COLOR_CORRECTION_TRANSFORM:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {v0, p1}, Landroid/hardware/camera2/CaptureResult$Key;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_1

    iget-object p0, p0, LX96Wb487;->matrix:Landroid/hardware/camera2/params/ColorSpaceTransform;

    return-object p0

    :cond_1
    iget-object p0, p0, LX96Wb487;->p:Lpro;

    invoke-interface {p0, p1}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object p0

    return-object p0
.end method

.method public b()Ljava/lang/String;
    .locals 0

    iget-object p0, p0, LX96Wb487;->p:Lpro;

    invoke-interface {p0}, Lpro;->b()Ljava/lang/String;

    move-result-object p0

    return-object p0
.end method

.method public d()I
    .locals 0

    iget-object p0, p0, LX96Wb487;->p:Lpro;

    invoke-interface {p0}, Lpro;->d()I

    move-result p0

    return p0
.end method

.method public dy(Ljava/lang/Class;)Ljava/lang/Object;
    .locals 0

    iget-object p0, p0, LX96Wb487;->p:Lpro;

    invoke-interface {p0, p1}, Lpro;->dy(Ljava/lang/Class;)Ljava/lang/Object;

    move-result-object p0

    return-object p0
.end method

.method public e()J
    .locals 2

    iget-object p0, p0, LX96Wb487;->p:Lpro;

    invoke-interface {p0}, Lpro;->e()J

    move-result-wide v0

    return-wide v0
.end method

.method public f()Lprj;
    .locals 0

    iget-object p0, p0, LX96Wb487;->p:Lpro;

    invoke-interface {p0}, Lpro;->f()Lprj;

    move-result-object p0

    return-object p0
.end method

.method public g()Ljava/util/List;
    .locals 0

    iget-object p0, p0, LX96Wb487;->p:Lpro;

    invoke-interface {p0}, Lpro;->g()Ljava/util/List;

    move-result-object p0

    return-object p0
.end method

.method public h()Ljava/util/Map;
    .locals 0

    iget-object p0, p0, LX96Wb487;->p:Lpro;

    invoke-interface {p0}, Lpro;->h()Ljava/util/Map;

    move-result-object p0

    return-object p0
.end method

.method public i()Ljava/util/Map;
    .locals 0

    iget-object p0, p0, LX96Wb487;->p:Lpro;

    invoke-interface {p0}, Lpro;->i()Ljava/util/Map;

    move-result-object p0

    return-object p0
.end method

.method public j()Lpic;
    .locals 0

    iget-object p0, p0, LX96Wb487;->p:Lpro;

    invoke-interface {p0}, Lpro;->j()Lpic;

    move-result-object p0

    return-object p0
.end method
