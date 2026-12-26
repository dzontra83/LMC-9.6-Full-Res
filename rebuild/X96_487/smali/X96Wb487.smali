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

.field private static final FIRST:D

.field private static final IDLE:J = 0x1d4c0L

.field private static final LIGHT:D

.field private static final SAME:D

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

    const-wide/high16 v0, 0x4010000000000000L    # 4.0

    invoke-static {v0, v1}, Ljava/lang/Math;->log(D)D

    move-result-wide v0

    sput-wide v0, LX96Wb487;->LIGHT:D

    return-void
.end method

.method private constructor <init>(Lpro;LX96Wb487$Kept;)V
    .locals 5

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput-object p1, p0, LX96Wb487;->p:Lpro;

    new-instance p1, Landroid/hardware/camera2/params/RggbChannelVector;

    iget-object v0, p2, LX96Wb487$Kept;->g:[F

    const/4 v1, 0x0

    aget v0, v0, v1

    iget-object v1, p2, LX96Wb487$Kept;->g:[F

    const/4 v2, 0x1

    aget v1, v1, v2

    iget-object v2, p2, LX96Wb487$Kept;->g:[F

    const/4 v3, 0x2

    aget v2, v2, v3

    iget-object v3, p2, LX96Wb487$Kept;->g:[F

    const/4 v4, 0x3

    aget v3, v3, v4

    invoke-direct {p1, v0, v1, v2, v3}, Landroid/hardware/camera2/params/RggbChannelVector;-><init>(FFFF)V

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
    .locals 26

    move-object/from16 v0, p0

    const/4 v1, 0x0

    if-eqz v0, :cond_14

    const-string v2, "x96_wb487_off.txt"

    invoke-static {v2}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v2

    if-nez v2, :cond_14

    sget v2, Lmod/update_data;->sAwbGains:I

    if-nez v2, :cond_14

    const-string v2, "pref_gcam_awb_key"

    invoke-static {v2}, Lmod/lens/LensValue;->SetLensKeyValue(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v2

    invoke-static {v2}, Lmod/Fix/Pref;->MenuValue(Ljava/lang/String;)I

    move-result v2

    if-eqz v2, :cond_0

    goto/16 :goto_5

    :cond_0
    invoke-interface {v0}, Lpro;->i()Ljava/util/Map;

    move-result-object v2

    if-eqz v2, :cond_1

    invoke-interface {v2}, Ljava/util/Map;->isEmpty()Z

    move-result v2

    if-nez v2, :cond_1

    return-object v1

    :cond_1
    sget-object v2, Landroid/hardware/camera2/CaptureResult;->CONTROL_AWB_MODE:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {v0, v2}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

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

    invoke-interface {v0, v4}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v4

    invoke-virtual {v2, v4}, Ljava/lang/Boolean;->equals(Ljava/lang/Object;)Z

    move-result v2

    if-eqz v2, :cond_4

    :cond_3
    return-object v1

    :cond_4
    sget-object v2, Landroid/hardware/camera2/CaptureResult;->COLOR_CORRECTION_GAINS:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {v0, v2}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v2

    check-cast v2, Landroid/hardware/camera2/params/RggbChannelVector;

    sget-object v4, Landroid/hardware/camera2/CaptureResult;->COLOR_CORRECTION_TRANSFORM:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {v0, v4}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v4

    check-cast v4, Landroid/hardware/camera2/params/ColorSpaceTransform;

    invoke-interface {v0}, Lpro;->b()Ljava/lang/String;

    move-result-object v5

    if-eqz v2, :cond_13

    if-eqz v4, :cond_13

    if-eqz v5, :cond_13

    invoke-virtual {v2}, Landroid/hardware/camera2/params/RggbChannelVector;->getRed()F

    move-result v6

    const/4 v7, 0x0

    cmpl-float v6, v6, v7

    if-lez v6, :cond_13

    invoke-virtual {v2}, Landroid/hardware/camera2/params/RggbChannelVector;->getBlue()F

    move-result v6

    cmpl-float v6, v6, v7

    if-lez v6, :cond_13

    invoke-virtual {v2}, Landroid/hardware/camera2/params/RggbChannelVector;->getGreenEven()F

    move-result v6

    cmpl-float v6, v6, v7

    if-lez v6, :cond_13

    invoke-virtual {v2}, Landroid/hardware/camera2/params/RggbChannelVector;->getGreenOdd()F

    move-result v6

    cmpl-float v6, v6, v7

    if-gtz v6, :cond_5

    goto/16 :goto_4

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

    invoke-virtual {v2}, Landroid/hardware/camera2/params/RggbChannelVector;->getRed()F

    move-result v8

    float-to-double v12, v8

    div-double/2addr v12, v10

    invoke-virtual {v2}, Landroid/hardware/camera2/params/RggbChannelVector;->getBlue()F

    move-result v8

    float-to-double v14, v8

    div-double/2addr v14, v10

    invoke-static {v0}, LX96Wb487;->light(Lpro;)D

    move-result-wide v10

    const/4 v8, 0x3

    move/from16 v16, v9

    new-array v9, v8, [D

    move/from16 v17, v8

    const/4 v8, 0x0

    aput-wide v12, v9, v8

    aput-wide v14, v9, v3

    const/4 v12, 0x2

    aput-wide v10, v9, v12

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v10

    invoke-static {}, Ljava/lang/System;->currentTimeMillis()J

    move-result-wide v13

    invoke-static {v7}, LX96Wb487;->load(Ljava/io/File;)LX96Wb487$Kept;

    move-result-object v15

    if-nez v15, :cond_8

    const-string v16, "nothing kept"

    move-object/from16 v19, v2

    move-object/from16 v22, v4

    move v2, v8

    move/from16 v21, v2

    move-object/from16 v1, v16

    move/from16 v16, v3

    move-object v3, v9

    goto/16 :goto_3

    :cond_8
    move-object/from16 v19, v2

    iget-wide v1, v15, LX96Wb487$Kept;->used:J

    cmp-long v1, v10, v1

    if-ltz v1, :cond_f

    iget-wide v1, v15, LX96Wb487$Kept;->used:J

    sub-long v1, v10, v1

    const-wide/32 v20, 0x1d4c0

    cmp-long v1, v1, v20

    if-gtz v1, :cond_f

    iget-wide v1, v15, LX96Wb487$Kept;->born:J

    sub-long v1, v10, v1

    const-wide/32 v20, 0x493e0

    cmp-long v1, v1, v20

    if-gtz v1, :cond_f

    iget-wide v1, v15, LX96Wb487$Kept;->wall:J

    sub-long v1, v13, v1

    move/from16 v21, v8

    move-object/from16 v20, v9

    iget-wide v8, v15, LX96Wb487$Kept;->used:J

    sub-long v8, v10, v8

    sub-long/2addr v1, v8

    invoke-static {v1, v2}, Ljava/lang/Math;->abs(J)J

    move-result-wide v1

    const-wide/16 v8, 0x7530

    cmp-long v1, v1, v8

    if-lez v1, :cond_9

    move/from16 v16, v3

    move-object/from16 v22, v4

    move-object/from16 v3, v20

    goto/16 :goto_2

    :cond_9
    iget-object v1, v15, LX96Wb487$Kept;->seen:Ljava/util/Map;

    invoke-interface {v1, v6}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    check-cast v1, [D

    iget-object v2, v15, LX96Wb487$Kept;->g:[F

    aget v2, v2, v3

    iget-object v8, v15, LX96Wb487$Kept;->g:[F

    aget v8, v8, v12

    add-float/2addr v2, v8

    div-float v2, v2, v16

    float-to-double v8, v2

    if-eqz v1, :cond_a

    iget-object v2, v15, LX96Wb487$Kept;->seen:Ljava/util/Map;

    invoke-interface {v2}, Ljava/util/Map;->size()I

    move-result v2

    if-ne v2, v3, :cond_a

    move v2, v3

    goto :goto_0

    :cond_a
    move/from16 v2, v21

    :goto_0
    if-eqz v2, :cond_b

    const-string v16, "only this profile"

    move-object/from16 v22, v4

    move-object/from16 v1, v16

    move/from16 v16, v3

    move-object/from16 v3, v20

    goto/16 :goto_3

    :cond_b
    if-nez v1, :cond_c

    iget-object v1, v15, LX96Wb487$Kept;->g:[F

    aget v1, v1, v21

    move/from16 v16, v3

    move-object/from16 v22, v4

    float-to-double v3, v1

    div-double/2addr v3, v8

    iget-object v1, v15, LX96Wb487$Kept;->g:[F

    aget v1, v1, v17

    move/from16 v23, v2

    float-to-double v1, v1

    div-double/2addr v1, v8

    new-array v8, v12, [D

    aput-wide v3, v8, v21

    aput-wide v1, v8, v16

    sget-wide v1, LX96Wb487;->FIRST:D

    move-object/from16 v3, v20

    invoke-static {v3, v8, v1, v2}, LX96Wb487;->far([D[DD)Z

    move-result v1

    if-eqz v1, :cond_d

    goto :goto_1

    :cond_c
    move/from16 v23, v2

    move/from16 v16, v3

    move-object/from16 v22, v4

    move-object/from16 v3, v20

    sget-wide v8, LX96Wb487;->SAME:D

    invoke-static {v3, v1, v8, v9}, LX96Wb487;->far([D[DD)Z

    move-result v2

    if-nez v2, :cond_e

    aget-wide v8, v3, v12

    const-wide/16 v24, 0x0

    cmpl-double v2, v8, v24

    if-lez v2, :cond_d

    aget-wide v1, v1, v12

    cmpl-double v4, v1, v24

    if-lez v4, :cond_d

    div-double/2addr v8, v1

    invoke-static {v8, v9}, Ljava/lang/Math;->log(D)D

    move-result-wide v1

    invoke-static {v1, v2}, Ljava/lang/Math;->abs(D)D

    move-result-wide v1

    sget-wide v8, LX96Wb487;->LIGHT:D

    cmpl-double v1, v1, v8

    if-lez v1, :cond_d

    goto :goto_1

    :cond_d
    move/from16 v2, v23

    const/4 v1, 0x0

    goto :goto_3

    :cond_e
    :goto_1
    const-string v1, "other light"

    move/from16 v2, v23

    goto :goto_3

    :cond_f
    move/from16 v16, v3

    move-object/from16 v22, v4

    move/from16 v21, v8

    move-object v3, v9

    :goto_2
    const-string v1, "kept ones too old"

    move/from16 v2, v21

    :goto_3
    sget-object v4, Ljava/util/Locale;->US:Ljava/util/Locale;

    aget-wide v8, v3, v21

    invoke-static {v8, v9}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v8

    aget-wide v23, v3, v16

    invoke-static/range {v23 .. v24}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v9

    filled-new-array {v5, v6, v8, v9}, [Ljava/lang/Object;

    move-result-object v5

    const-string v8, "lens %s %s: camera red %.3f blue %.3f"

    invoke-static {v4, v8, v5}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v4

    const-string v5, "X96_487 white balance "

    if-nez v1, :cond_11

    iget-object v1, v15, LX96Wb487$Kept;->seen:Ljava/util/Map;

    invoke-interface {v1, v6}, Ljava/util/Map;->containsKey(Ljava/lang/Object;)Z

    move-result v1

    if-nez v1, :cond_10

    iget-object v1, v15, LX96Wb487$Kept;->seen:Ljava/util/Map;

    invoke-interface {v1, v6, v3}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    :cond_10
    iget-wide v1, v15, LX96Wb487$Kept;->born:J

    sub-long v1, v10, v1

    const-wide/16 v8, 0x3e8

    div-long/2addr v1, v8

    iput-wide v10, v15, LX96Wb487$Kept;->used:J

    iput-wide v13, v15, LX96Wb487$Kept;->wall:J

    invoke-static {v7, v15}, LX96Wb487;->save(Ljava/io/File;LX96Wb487$Kept;)V

    new-instance v3, LX96Wb487;

    invoke-direct {v3, v0, v15}, LX96Wb487;-><init>(Lpro;LX96Wb487$Kept;)V

    sget-object v0, Ljava/util/Locale;->US:Ljava/util/Locale;

    iget-object v6, v15, LX96Wb487$Kept;->from:Ljava/lang/String;

    invoke-static {v1, v2}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v1

    iget-object v2, v15, LX96Wb487$Kept;->g:[F

    aget v2, v2, v21

    invoke-static {v2}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v2

    iget-object v7, v15, LX96Wb487$Kept;->g:[F

    aget v7, v7, v17

    invoke-static {v7}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v7

    filled-new-array {v6, v1, v2, v7}, [Ljava/lang/Object;

    move-result-object v1

    const-string v2, ", uses the one of %s from %d s ago: red %.3f blue %.3f"

    invoke-static {v0, v2, v1}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1, v5}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    return-object v3

    :cond_11
    new-instance v0, LX96Wb487$Kept;

    const/4 v8, 0x0

    invoke-direct {v0, v8}, LX96Wb487$Kept;-><init>(LX96Wb487-IA;)V

    iput-wide v10, v0, LX96Wb487$Kept;->used:J

    iput-wide v10, v0, LX96Wb487$Kept;->born:J

    iput-wide v13, v0, LX96Wb487$Kept;->wall:J

    iput-object v6, v0, LX96Wb487$Kept;->from:Ljava/lang/String;

    iget-object v8, v0, LX96Wb487$Kept;->seen:Ljava/util/Map;

    invoke-interface {v8, v6, v3}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    invoke-virtual/range {v19 .. v19}, Landroid/hardware/camera2/params/RggbChannelVector;->getRed()F

    move-result v3

    invoke-virtual/range {v19 .. v19}, Landroid/hardware/camera2/params/RggbChannelVector;->getGreenEven()F

    move-result v6

    invoke-virtual/range {v19 .. v19}, Landroid/hardware/camera2/params/RggbChannelVector;->getGreenOdd()F

    move-result v8

    invoke-virtual/range {v19 .. v19}, Landroid/hardware/camera2/params/RggbChannelVector;->getBlue()F

    move-result v9

    const/4 v10, 0x4

    new-array v10, v10, [F

    aput v3, v10, v21

    aput v6, v10, v16

    aput v8, v10, v12

    aput v9, v10, v17

    iput-object v10, v0, LX96Wb487$Kept;->g:[F

    const/16 v3, 0x12

    new-array v3, v3, [I

    iput-object v3, v0, LX96Wb487$Kept;->m:[I

    iget-object v3, v0, LX96Wb487$Kept;->m:[I

    move/from16 v8, v21

    move-object/from16 v6, v22

    invoke-virtual {v6, v3, v8}, Landroid/hardware/camera2/params/ColorSpaceTransform;->copyElements([II)V

    invoke-static {v7, v0}, LX96Wb487;->save(Ljava/io/File;LX96Wb487$Kept;)V

    if-nez v2, :cond_12

    new-instance v0, Ljava/lang/StringBuilder;

    invoke-direct {v0, v5}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v2, ", kept for the other profile ("

    invoke-virtual {v0, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v1, ")"

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_12
    const/16 v18, 0x0

    return-object v18

    :cond_13
    :goto_4
    move-object/from16 v18, v1

    return-object v18

    :cond_14
    :goto_5
    move-object/from16 v18, v1

    return-object v18
.end method

.method private static read(Ljava/io/File;)LX96Wb487$Kept;
    .locals 16
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/lang/Exception;
        }
    .end annotation

    const/16 v0, 0x1000

    new-array v0, v0, [B

    new-instance v1, Ljava/io/FileInputStream;

    move-object/from16 v2, p0

    invoke-direct {v1, v2}, Ljava/io/FileInputStream;-><init>(Ljava/io/File;)V

    invoke-virtual {v1, v0}, Ljava/io/FileInputStream;->read([B)I

    move-result v2

    invoke-virtual {v1}, Ljava/io/FileInputStream;->close()V

    const/4 v1, 0x0

    if-gtz v2, :cond_0

    return-object v1

    :cond_0
    new-instance v3, Ljava/lang/String;

    const-string v4, "UTF-8"

    const/4 v5, 0x0

    invoke-direct {v3, v0, v5, v2, v4}, Ljava/lang/String;-><init>([BIILjava/lang/String;)V

    const-string v0, " "

    invoke-virtual {v3, v0}, Ljava/lang/String;->split(Ljava/lang/String;)[Ljava/lang/String;

    move-result-object v0

    array-length v2, v0

    add-int/lit8 v3, v2, -0x1

    const/16 v4, 0x1f

    if-lt v3, v4, :cond_6

    aget-object v4, v0, v5

    const-string v6, "487"

    invoke-virtual {v4, v6}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v4

    if-eqz v4, :cond_6

    aget-object v4, v0, v3

    const-string v6, "end"

    invoke-virtual {v4, v6}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v4

    if-eqz v4, :cond_6

    add-int/lit8 v2, v2, -0x1c

    const/4 v4, 0x4

    rem-int/2addr v2, v4

    if-eqz v2, :cond_1

    goto/16 :goto_3

    :cond_1
    new-instance v2, LX96Wb487$Kept;

    invoke-direct {v2, v1}, LX96Wb487$Kept;-><init>(LX96Wb487-IA;)V

    const/4 v6, 0x1

    aget-object v7, v0, v6

    invoke-static {v7}, Ljava/lang/Long;->parseLong(Ljava/lang/String;)J

    move-result-wide v7

    iput-wide v7, v2, LX96Wb487$Kept;->born:J

    const/4 v7, 0x2

    aget-object v8, v0, v7

    invoke-static {v8}, Ljava/lang/Long;->parseLong(Ljava/lang/String;)J

    move-result-wide v8

    iput-wide v8, v2, LX96Wb487$Kept;->used:J

    const/4 v8, 0x3

    aget-object v9, v0, v8

    invoke-static {v9}, Ljava/lang/Long;->parseLong(Ljava/lang/String;)J

    move-result-wide v9

    iput-wide v9, v2, LX96Wb487$Kept;->wall:J

    aget-object v9, v0, v4

    iput-object v9, v2, LX96Wb487$Kept;->from:Ljava/lang/String;

    new-array v9, v4, [F

    iput-object v9, v2, LX96Wb487$Kept;->g:[F

    const/16 v9, 0x12

    new-array v10, v9, [I

    iput-object v10, v2, LX96Wb487$Kept;->m:[I

    move v10, v5

    :goto_0
    if-ge v10, v4, :cond_3

    iget-object v11, v2, LX96Wb487$Kept;->g:[F

    add-int/lit8 v12, v10, 0x5

    aget-object v12, v0, v12

    invoke-static {v12}, Ljava/lang/Float;->parseFloat(Ljava/lang/String;)F

    move-result v12

    aput v12, v11, v10

    iget-object v11, v2, LX96Wb487$Kept;->g:[F

    aget v11, v11, v10

    const/4 v12, 0x0

    cmpl-float v11, v11, v12

    if-gtz v11, :cond_2

    return-object v1

    :cond_2
    add-int/lit8 v10, v10, 0x1

    goto :goto_0

    :cond_3
    move v1, v5

    :goto_1
    if-ge v1, v9, :cond_4

    iget-object v4, v2, LX96Wb487$Kept;->m:[I

    add-int/lit8 v10, v1, 0x9

    aget-object v10, v0, v10

    invoke-static {v10}, Ljava/lang/Integer;->parseInt(Ljava/lang/String;)I

    move-result v10

    aput v10, v4, v1

    add-int/lit8 v1, v1, 0x1

    goto :goto_1

    :cond_4
    const/16 v1, 0x1b

    :goto_2
    if-ge v1, v3, :cond_5

    iget-object v4, v2, LX96Wb487$Kept;->seen:Ljava/util/Map;

    aget-object v9, v0, v1

    add-int/lit8 v10, v1, 0x1

    aget-object v10, v0, v10

    invoke-static {v10}, Ljava/lang/Double;->parseDouble(Ljava/lang/String;)D

    move-result-wide v10

    add-int/lit8 v12, v1, 0x2

    aget-object v12, v0, v12

    invoke-static {v12}, Ljava/lang/Double;->parseDouble(Ljava/lang/String;)D

    move-result-wide v12

    add-int/lit8 v14, v1, 0x3

    aget-object v14, v0, v14

    invoke-static {v14}, Ljava/lang/Double;->parseDouble(Ljava/lang/String;)D

    move-result-wide v14

    move/from16 p0, v5

    new-array v5, v8, [D

    aput-wide v10, v5, p0

    aput-wide v12, v5, v6

    aput-wide v14, v5, v7

    invoke-interface {v4, v9, v5}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    add-int/lit8 v1, v1, 0x4

    move/from16 v5, p0

    goto :goto_2

    :cond_5
    return-object v2

    :cond_6
    :goto_3
    return-object v1
.end method

.method private static save(Ljava/io/File;LX96Wb487$Kept;)V
    .locals 8

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "487 "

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
