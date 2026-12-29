.class public final LX96Corner502;
.super Ljava/lang/Object;
.source "X96Corner502.java"


# static fields
.field static final DUSK:Ljava/lang/String; = "x96_dusk514_off.txt"

.field static final OFF:Ljava/lang/String; = "x96_corner502_off.txt"

.field static final PLAIN:Ljava/lang/String; = "x96_shade503_off.txt"

.field private static told:Z


# direct methods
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

.method static dusk(Ljava/lang/String;JD)F
    .locals 8

    const-wide/16 v0, 0x0

    cmp-long v0, p1, v0

    if-lez v0, :cond_2

    const-string v0, "4"

    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_0

    goto :goto_1

    :cond_0
    long-to-double p1, p1

    const-string v0, "3"

    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result p0

    const-wide/high16 v0, 0x3ff0000000000000L    # 1.0

    if-eqz p0, :cond_1

    move-wide v2, v0

    goto :goto_0

    :cond_1
    const-wide v2, 0x4003333333333333L    # 2.4

    :goto_0
    div-double/2addr p1, v2

    const-wide v2, 0x41e65a0bc0000000L    # 3.0E9

    div-double v2, p1, v2

    sub-double/2addr v2, v0

    invoke-static {v0, v1, v2, v3}, Ljava/lang/Math;->min(DD)D

    move-result-wide v2

    const-wide/16 v4, 0x0

    invoke-static {v4, v5, v2, v3}, Ljava/lang/Math;->max(DD)D

    move-result-wide v2

    const-wide v6, 0x3fa999999999999aL    # 0.05

    mul-double/2addr v2, v6

    const-wide v6, 0x3ff4cccccccccccdL    # 1.3

    sub-double/2addr v6, v2

    const-wide v2, 0x4222a05f20000000L    # 4.0E10

    div-double/2addr p1, v2

    const-wide/high16 v2, 0x4000000000000000L    # 2.0

    sub-double/2addr v2, p1

    invoke-static {v0, v1, v2, v3}, Ljava/lang/Math;->min(DD)D

    move-result-wide p0

    invoke-static {v4, v5, p0, p1}, Ljava/lang/Math;->max(DD)D

    move-result-wide p0

    const-wide/high16 v2, 0x4034000000000000L    # 20.0

    mul-double/2addr p0, v2

    sub-double/2addr p3, v6

    const-wide v2, 0x3faeb851eb851eb8L    # 0.06

    div-double/2addr p3, v2

    invoke-static {v0, v1, p3, p4}, Ljava/lang/Math;->min(DD)D

    move-result-wide p2

    invoke-static {v4, v5, p2, p3}, Ljava/lang/Math;->max(DD)D

    move-result-wide p2

    mul-double/2addr p0, p2

    double-to-float p0, p0

    return p0

    :cond_2
    :goto_1
    const/4 p0, 0x0

    return p0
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

.method static plan(Ljava/lang/Object;)V
    .locals 13

    const-string v0, "x96_dusk514_off.txt"

    const-string v1, "x96_shade503_off.txt"

    :try_start_0
    instance-of v2, p0, Lcom/google/googlex/gcam/AeShotParams;

    if-eqz v2, :cond_7

    invoke-static {}, Lacquire;->on()Z

    move-result v2

    if-eqz v2, :cond_7

    invoke-static {v1}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v2

    if-eqz v2, :cond_0

    goto/16 :goto_3

    :cond_0
    invoke-static {}, LX96Corner502;->lens()Ljava/lang/String;

    move-result-object v2

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v3

    invoke-virtual {v2}, Ljava/lang/String;->isEmpty()Z

    move-result v4

    if-nez v4, :cond_7

    const-string v4, "X96MANUALNS"

    invoke-interface {v3, v4}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v3

    if-eqz v3, :cond_1

    goto/16 :goto_3

    :cond_1
    invoke-static {}, Lacquire;->vt468()J

    move-result-wide v3

    invoke-static {}, LX96Sky505;->fresh()D

    move-result-wide v5

    invoke-static {v2, v3, v4}, LX96Corner502;->bright(Ljava/lang/String;J)F

    move-result v7

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v8

    const/4 v9, 0x0

    if-eqz v8, :cond_2

    move v2, v9

    goto :goto_0

    :cond_2
    invoke-static {v2, v3, v4, v5, v6}, LX96Corner502;->dusk(Ljava/lang/String;JD)F

    move-result v2

    :goto_0
    cmpl-float v8, v2, v7

    if-lez v8, :cond_3

    const/4 v8, 0x1

    goto :goto_1

    :cond_3
    const/4 v8, 0x0

    :goto_1
    if-eqz v8, :cond_4

    move v7, v2

    :cond_4
    cmpg-float v2, v7, v9

    if-gtz v2, :cond_5

    goto :goto_3

    :cond_5
    check-cast p0, Lcom/google/googlex/gcam/AeShotParams;

    iget-wide v9, p0, Lcom/google/googlex/gcam/AeShotParams;->a:J

    const-wide/16 v11, 0x8

    add-long/2addr v9, v11

    invoke-static {v9, v10, p0, v7}, Lcom/google/googlex/gcam/GcamModuleJNI;->AeShotParams_general_brightness_preference_set(JLcom/google/googlex/gcam/AeShotParams;F)V

    if-eqz v8, :cond_6

    sget-object p0, Ljava/util/Locale;->US:Ljava/util/Locale;

    const-string v1, "X96_514 outdoors at dusk (%.2e ns x ISO, red / blue %.2f): shadows and middle tones planned %.1f of 255 brighter (off: %s)"

    long-to-double v2, v3

    invoke-static {v2, v3}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v2

    invoke-static {v5, v6}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v3

    invoke-static {v7}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v4

    filled-new-array {v2, v3, v4, v0}, [Ljava/lang/Object;

    move-result-object v0

    invoke-static {p0, v1, v0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    goto :goto_2

    :cond_6
    sget-object p0, Ljava/util/Locale;->US:Ljava/util/Locale;

    const-string v0, "X96_503 daylight: shadows and middle tones planned %.1f of 255 brighter (off: %s)"

    invoke-static {v7}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v2

    filled-new-array {v2, v1}, [Ljava/lang/Object;

    move-result-object v1

    invoke-static {p0, v0, v1}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    :goto_2
    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "X96_502 brightness as before: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_7
    :goto_3
    return-void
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
