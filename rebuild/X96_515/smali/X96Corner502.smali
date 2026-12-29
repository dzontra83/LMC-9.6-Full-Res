.class public final LX96Corner502;
.super Ljava/lang/Object;
.source "X96Corner502.java"


# static fields
.field static final DUSK:Ljava/lang/String; = "x96_dusk514_off.txt"

.field static final OFF:Ljava/lang/String; = "x96_corner502_off.txt"

.field static final PLAIN:Ljava/lang/String; = "x96_shade503_off.txt"

.field static volatile late:F = 0.0f

.field private static said:F = -1.0f

.field private static told:Z

.field private static when:J


# direct methods
.method static constructor <clinit>()V
    .locals 0

    return-void
.end method

.method private constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method static bright(Ljava/lang/String;J)F
    .locals 7

    const-string v0, "3"

    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    const/high16 v1, 0x3f800000    # 1.0f

    if-eqz v0, :cond_0

    move p0, v1

    goto :goto_0

    :cond_0
    const-string v0, "4"

    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result p0

    if-eqz p0, :cond_1

    const p0, 0x3fcccccd    # 1.6f

    goto :goto_0

    :cond_1
    const p0, 0x4019999a    # 2.4f

    :goto_0
    const-wide/16 v2, 0x0

    cmp-long v0, p1, v2

    const/4 v2, 0x0

    if-gtz v0, :cond_2

    return v2

    :cond_2
    long-to-double p1, p1

    const-wide v3, 0x41b7d78400000000L    # 4.0E8

    float-to-double v5, p0

    mul-double/2addr v5, v3

    div-double/2addr p1, v5

    double-to-float p0, p1

    const/high16 p1, 0x40000000    # 2.0f

    sub-float/2addr p1, p0

    invoke-static {v1, p1}, Ljava/lang/Math;->min(FF)F

    move-result p0

    invoke-static {v2, p0}, Ljava/lang/Math;->max(FF)F

    move-result p0

    const/high16 p1, 0x41a00000    # 20.0f

    mul-float/2addr p0, p1

    return p0
.end method

.method private static byDay(Ljava/lang/String;)F
    .locals 1

    const-string v0, "3"

    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result p0

    if-eqz p0, :cond_0

    invoke-static {}, Lacquire;->he()Z

    move-result p0

    if-eqz p0, :cond_0

    const-string p0, "x96_mainev381_off.txt"

    invoke-static {p0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result p0

    if-nez p0, :cond_0

    const p0, -0x41666666    # -0.3f

    return p0

    :cond_0
    const/4 p0, 0x0

    return p0
.end method

.method static deep(Ljava/lang/String;J)F
    .locals 2

    invoke-static {p0, p1, p2}, LX96Corner502;->seen(Ljava/lang/String;J)D

    move-result-wide p0

    const-wide v0, 0x41c7d78400000000L    # 8.0E8

    sub-double/2addr p0, v0

    const-wide v0, 0x41c4dc9380000000L    # 7.0E8

    div-double/2addr p0, v0

    invoke-static {p0, p1}, LX96Corner502;->part(D)D

    move-result-wide p0

    double-to-float p0, p0

    return p0
.end method

.method static dusk(Ljava/lang/String;JDD)F
    .locals 6

    const-wide/16 v0, 0x0

    cmp-long v0, p1, v0

    if-lez v0, :cond_2

    const-wide/16 v0, 0x0

    cmpg-double v2, p3, v0

    if-lez v2, :cond_2

    const-string v2, "4"

    invoke-virtual {v2, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v2

    if-eqz v2, :cond_0

    goto :goto_1

    :cond_0
    invoke-static {p0, p1, p2}, LX96Corner502;->seen(Ljava/lang/String;J)D

    move-result-wide p0

    const-wide v2, 0x41e65a0bc0000000L    # 3.0E9

    div-double v2, p0, v2

    const-wide/high16 v4, 0x3ff0000000000000L    # 1.0

    sub-double/2addr v2, v4

    invoke-static {v2, v3}, LX96Corner502;->part(D)D

    move-result-wide v2

    const-wide v4, 0x3fa999999999999aL    # 0.05

    mul-double/2addr v2, v4

    const-wide v4, 0x3ff4cccccccccccdL    # 1.3

    sub-double/2addr v4, v2

    const-wide v2, 0x42574876e8000000L    # 4.0E11

    sub-double/2addr v2, p0

    const-wide p0, 0x425176592e000000L    # 3.0E11

    div-double/2addr v2, p0

    invoke-static {v2, v3}, LX96Corner502;->part(D)D

    move-result-wide p0

    sub-double v2, p3, v4

    const-wide v4, 0x3faeb851eb851eb8L    # 0.06

    div-double/2addr v2, v4

    invoke-static {v2, v3}, LX96Corner502;->part(D)D

    move-result-wide v2

    cmpg-double p2, p5, v0

    if-gez p2, :cond_1

    goto :goto_0

    :cond_1
    const-wide v0, 0x3fc70a3d70a3d70aL    # 0.18

    sub-double/2addr v0, p5

    const-wide p5, 0x3fac28f5c28f5c29L    # 0.055

    div-double/2addr v0, p5

    invoke-static {v0, v1}, LX96Corner502;->part(D)D

    move-result-wide p5

    const-wide/high16 v0, 0x3fe8000000000000L    # 0.75

    sub-double/2addr p3, v0

    const-wide v0, 0x3fc3333333333333L    # 0.15

    div-double/2addr p3, v0

    invoke-static {p3, p4}, LX96Corner502;->part(D)D

    move-result-wide p2

    mul-double v0, p5, p2

    :goto_0
    invoke-static {v2, v3, v0, v1}, Ljava/lang/Math;->max(DD)D

    move-result-wide p2

    mul-double/2addr p0, p2

    double-to-float p0, p0

    return p0

    :cond_2
    :goto_1
    const/4 p0, 0x0

    return p0
.end method

.method static ev(F)F
    .locals 3

    sget v0, LX96Corner502;->late:F

    const/4 v1, 0x0

    cmpl-float v2, v0, v1

    if-lez v2, :cond_0

    invoke-static {}, LX96Corner502;->lens()Ljava/lang/String;

    move-result-object v1

    invoke-static {v1}, LX96Corner502;->byDay(Ljava/lang/String;)F

    move-result v1

    :cond_0
    if-lez v2, :cond_1

    cmpg-float v2, p0, v1

    if-gez v2, :cond_1

    sub-float/2addr v1, p0

    mul-float/2addr v1, v0

    add-float/2addr p0, v1

    :cond_1
    return p0
.end method

.method private static far(D)Ljava/lang/String;
    .locals 3

    const-wide/16 v0, 0x0

    cmpg-double v0, p0, v0

    if-gez v0, :cond_0

    const-string p0, "not known"

    return-object p0

    :cond_0
    const-wide v0, 0x3f947ae147ae147bL    # 0.02

    cmpg-double v0, p0, v0

    if-gez v0, :cond_1

    const-string p0, "over 50 m"

    return-object p0

    :cond_1
    sget-object v0, Ljava/util/Locale;->US:Ljava/util/Locale;

    const-wide/high16 v1, 0x3ff0000000000000L    # 1.0

    div-double/2addr v1, p0

    invoke-static {v1, v2}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object p0

    filled-new-array {p0}, [Ljava/lang/Object;

    move-result-object p0

    const-string p1, "%.1f m"

    invoke-static {v0, p1, p0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    return-object p0
.end method

.method private static lens()Ljava/lang/String;
    .locals 3

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v1, "X96CAM"

    invoke-virtual {v0, v1}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    instance-of v1, v0, Ljava/lang/String;

    if-eqz v1, :cond_0

    check-cast v0, Ljava/lang/String;

    invoke-virtual {v0}, Ljava/lang/String;->length()I

    move-result v1

    const/4 v2, 0x1

    if-ne v1, v2, :cond_0

    const-string v1, "3459"

    invoke-virtual {v1, v0}, Ljava/lang/String;->contains(Ljava/lang/CharSequence;)Z

    move-result v1

    if-eqz v1, :cond_0

    return-object v0

    :cond_0
    const-string v0, ""

    return-object v0
.end method

.method private static part(D)D
    .locals 2

    const-wide/high16 v0, 0x3ff0000000000000L    # 1.0

    invoke-static {v0, v1, p0, p1}, Ljava/lang/Math;->min(DD)D

    move-result-wide p0

    const-wide/16 v0, 0x0

    invoke-static {v0, v1, p0, p1}, Ljava/lang/Math;->max(DD)D

    move-result-wide p0

    return-wide p0
.end method

.method static plan(Ljava/lang/Object;)V
    .locals 22

    move-object/from16 v0, p0

    const-string v1, "x96_shade503_off.txt"

    const/4 v2, 0x0

    sput v2, LX96Corner502;->late:F

    :try_start_0
    instance-of v3, v0, Lcom/google/googlex/gcam/AeShotParams;

    if-eqz v3, :cond_b

    invoke-static {}, Lacquire;->on()Z

    move-result v3

    if-eqz v3, :cond_b

    invoke-static {v1}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v3

    if-eqz v3, :cond_0

    goto/16 :goto_5

    :cond_0
    invoke-static {}, LX96Corner502;->lens()Ljava/lang/String;

    move-result-object v4

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v3

    invoke-virtual {v4}, Ljava/lang/String;->isEmpty()Z

    move-result v5

    if-nez v5, :cond_b

    const-string v5, "X96MANUALNS"

    invoke-interface {v3, v5}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v3

    if-eqz v3, :cond_1

    goto/16 :goto_5

    :cond_1
    invoke-static {}, Lacquire;->vt468()J

    move-result-wide v5

    invoke-static {}, LX96Sky505;->fresh()D

    move-result-wide v7

    invoke-static {v4}, LX96Sky505;->focus(Ljava/lang/String;)D

    move-result-wide v9

    invoke-static {v4, v5, v6}, LX96Corner502;->bright(Ljava/lang/String;J)F

    move-result v3

    const-string v11, "x96_dusk514_off.txt"

    invoke-static {v11}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v11

    if-eqz v11, :cond_2

    move v11, v2

    goto :goto_0

    :cond_2
    invoke-static/range {v4 .. v10}, LX96Corner502;->dusk(Ljava/lang/String;JDD)F

    move-result v11

    :goto_0
    invoke-static {v4, v5, v6}, LX96Corner502;->deep(Ljava/lang/String;J)F

    move-result v12

    invoke-static {v4}, LX96Corner502;->byDay(Ljava/lang/String;)F

    move-result v4

    cmpg-float v4, v4, v2

    if-gez v4, :cond_3

    const/16 v4, 0xf

    goto :goto_1

    :cond_3
    const/16 v4, 0xa

    :goto_1
    int-to-float v4, v4

    mul-float/2addr v4, v12

    const/high16 v13, 0x41a00000    # 20.0f

    add-float/2addr v13, v4

    mul-float/2addr v13, v11

    invoke-static {v3, v13}, Ljava/lang/Math;->max(FF)F

    move-result v4

    mul-float/2addr v11, v12

    sput v11, LX96Corner502;->late:F

    cmpl-float v11, v4, v2

    if-lez v11, :cond_4

    check-cast v0, Lcom/google/googlex/gcam/AeShotParams;

    iget-wide v13, v0, Lcom/google/googlex/gcam/AeShotParams;->a:J

    const-wide/16 v15, 0x8

    add-long/2addr v13, v15

    invoke-static {v13, v14, v0, v4}, Lcom/google/googlex/gcam/GcamModuleJNI;->AeShotParams_general_brightness_preference_set(JLcom/google/googlex/gcam/AeShotParams;F)V

    :cond_4
    sget v0, LX96Corner502;->late:F

    cmpl-float v0, v0, v2

    const/high16 v13, 0x42c80000    # 100.0f

    if-lez v0, :cond_5

    add-float v0, v4, v13

    goto :goto_2

    :cond_5
    move v0, v4

    :goto_2
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v14

    sget v16, LX96Corner502;->said:F

    sub-float v16, v0, v16

    invoke-static/range {v16 .. v16}, Ljava/lang/Math;->abs(F)F

    move-result v16

    const/high16 v17, 0x40000000    # 2.0f

    cmpg-float v16, v16, v17

    if-gez v16, :cond_6

    sget-wide v16, LX96Corner502;->when:J

    sub-long v18, v14, v16

    const-wide/16 v20, 0x7d0

    cmp-long v18, v18, v20

    if-gez v18, :cond_6

    cmp-long v16, v14, v16

    if-ltz v16, :cond_6

    goto/16 :goto_5

    :cond_6
    if-nez v11, :cond_7

    cmpl-float v12, v12, v2

    if-nez v12, :cond_7

    goto/16 :goto_5

    :cond_7
    sput v0, LX96Corner502;->said:F

    sput-wide v14, LX96Corner502;->when:J

    sget v0, LX96Corner502;->late:F

    cmpl-float v0, v0, v2

    if-gtz v0, :cond_a

    cmpl-float v0, v4, v3

    if-lez v0, :cond_8

    goto :goto_3

    :cond_8
    if-lez v11, :cond_9

    sget-object v0, Ljava/util/Locale;->US:Ljava/util/Locale;

    const-string v2, "X96_503 daylight: shadows and middle tones planned %.1f of 255 brighter (off: %s)"

    invoke-static {v4}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v3

    filled-new-array {v3, v1}, [Ljava/lang/Object;

    move-result-object v1

    invoke-static {v0, v2, v1}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    goto :goto_4

    :cond_9
    sget-object v0, Ljava/util/Locale;->US:Ljava/util/Locale;

    const-string v1, "X96_515 a room, lamps or night (%.2e ns x ISO, red / blue %.2f, focus %s): as before"

    long-to-double v2, v5

    invoke-static {v2, v3}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v2

    invoke-static {v7, v8}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v3

    invoke-static {v9, v10}, LX96Corner502;->far(D)Ljava/lang/String;

    move-result-object v4

    filled-new-array {v2, v3, v4}, [Ljava/lang/Object;

    move-result-object v2

    invoke-static {v0, v1, v2}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    goto :goto_4

    :cond_a
    :goto_3
    sget-object v0, Ljava/util/Locale;->US:Ljava/util/Locale;

    const-string v1, "X96_515 outdoors at dusk (%.2e ns x ISO, red / blue %.2f, focus %s): ground planned %.1f of 255 brighter, EV offset as by day to %.0f %% (off: %s)"

    long-to-double v2, v5

    invoke-static {v2, v3}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v14

    invoke-static {v7, v8}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v15

    invoke-static {v9, v10}, LX96Corner502;->far(D)Ljava/lang/String;

    move-result-object v16

    invoke-static {v4}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v17

    sget v2, LX96Corner502;->late:F

    mul-float/2addr v2, v13

    invoke-static {v2}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v18

    const-string v19, "x96_dusk514_off.txt"

    filled-new-array/range {v14 .. v19}, [Ljava/lang/Object;

    move-result-object v2

    invoke-static {v0, v1, v2}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    :goto_4
    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "X96_502 brightness as before: "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_b
    :goto_5
    return-void
.end method

.method private static seen(Ljava/lang/String;J)D
    .locals 2

    long-to-double p1, p1

    const-string v0, "3"

    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_0

    const-wide/high16 v0, 0x3ff0000000000000L    # 1.0

    goto :goto_0

    :cond_0
    const-string v0, "4"

    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result p0

    if-eqz p0, :cond_1

    const-wide v0, 0x3ff999999999999aL    # 1.6

    goto :goto_0

    :cond_1
    const-wide v0, 0x4003333333333333L    # 2.4

    :goto_0
    div-double/2addr p1, v0

    return-wide p1
.end method

.method static shot(Ljava/lang/Object;)V
    .locals 4

    :try_start_0
    instance-of v0, p0, Lcom/google/googlex/gcam/ShotParams;

    if-eqz v0, :cond_4

    invoke-static {}, LX96Corner502;->lens()Ljava/lang/String;

    move-result-object v0

    invoke-virtual {v0}, Ljava/lang/String;->isEmpty()Z

    move-result v0

    if-eqz v0, :cond_0

    goto :goto_1

    :cond_0
    const-string v0, "x96_corner502_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    const/4 v1, 0x0

    if-nez v0, :cond_1

    check-cast p0, Lcom/google/googlex/gcam/ShotParams;

    iget-wide v2, p0, Lcom/google/googlex/gcam/ShotParams;->a:J

    invoke-static {v2, v3, p0, v1}, Lcom/google/googlex/gcam/GcamModuleJNI;->ShotParams_extra_finish_vignetting_enabled_set(JLcom/google/googlex/gcam/ShotParams;Z)V

    :cond_1
    sget-boolean p0, LX96Corner502;->told:Z

    if-eqz p0, :cond_2

    if-eqz v0, :cond_4

    :cond_2
    xor-int/lit8 p0, v0, 0x1

    sput-boolean p0, LX96Corner502;->told:Z

    if-eqz v0, :cond_3

    const-string p0, "X96_502 GCam darkens the corners in little light, as before"

    goto :goto_0

    :cond_3
    const-string p0, "X96_502 GCam\'s own vignette is off (off: x96_corner502_off.txt)"

    :goto_0
    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "X96_502 corners as before: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_4
    :goto_1
    return-void
.end method
