.class public final LX96Corner502;
.super Ljava/lang/Object;
.source "X96Corner502.java"


# static fields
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
    .locals 6

    const-string v0, "x96_shade503_off.txt"

    :try_start_0
    instance-of v1, p0, Lcom/google/googlex/gcam/AeShotParams;

    if-eqz v1, :cond_3

    invoke-static {}, Lacquire;->on()Z

    move-result v1

    if-eqz v1, :cond_3

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v1

    if-eqz v1, :cond_0

    goto :goto_0

    :cond_0
    invoke-static {}, LX96Corner502;->lens()Ljava/lang/String;

    move-result-object v1

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v2

    invoke-virtual {v1}, Ljava/lang/String;->isEmpty()Z

    move-result v3

    if-nez v3, :cond_3

    const-string v3, "X96MANUALNS"

    invoke-interface {v2, v3}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    if-eqz v2, :cond_1

    goto :goto_0

    :cond_1
    invoke-static {}, Lacquire;->vt468()J

    move-result-wide v2

    invoke-static {v1, v2, v3}, LX96Corner502;->bright(Ljava/lang/String;J)F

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

    sget-object p0, Ljava/util/Locale;->US:Ljava/util/Locale;

    const-string v2, "X96_503 daylight: shadows and middle tones planned %.1f of 255 brighter (off: %s)"

    invoke-static {v1}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v1

    filled-new-array {v1, v0}, [Ljava/lang/Object;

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

    const-string v1, "X96_502 brightness as before: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_3
    :goto_0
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
