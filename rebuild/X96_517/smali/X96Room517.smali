.class final LX96Room517;
.super Ljava/lang/Object;


# X96_517: a lamp made one of our dark frames the reference of the photo (X96Dark483.ask). Its white is dark then, and GCam planned the room up to 20 times brighter: more than its tone mapping lifts (6 times), so it
# pressed everything together, the lamp too. The room is planned at most 6 times over the white, but never taken down by more than 1.7 (rooms up to 400 ms at gain 1) .. 1.3 (dark places, from 1200 ms on: before 484 they came
# out too dark). Not after a tap or a long press and not with faces in the picture (X96Tap500.floor), not outdoors by day (505 has its own limit). native/ae517.c does it.


# direct methods
.method private static bits(ID)V
    .locals 3

    double-to-float p1, p1

    invoke-static {p1}, Ljava/lang/Float;->floatToRawIntBits(F)I

    move-result p1

    int-to-long v0, p0

    const/16 v2, 0x486

    invoke-static {v2, v0, v1, p1}, LX96Cfa187;->d(IJI)I

    return-void
.end method

.method static deep(F)D
    .locals 6

    const/high16 v0, 0x43c80000    # 400.0f

    div-float/2addr p0, v0

    const/high16 v0, 0x3f800000    # 1.0f

    invoke-static {p0, v0}, Ljava/lang/Math;->max(FF)F

    move-result p0

    const/high16 v0, 0x40400000    # 3.0f

    invoke-static {p0, v0}, Ljava/lang/Math;->min(FF)F

    move-result p0

    float-to-double v0, p0

    invoke-static {v0, v1}, Ljava/lang/Math;->log(D)D

    move-result-wide v0

    const-wide v2, 0x3fd74d5802fd6775L    # 0.4 / ln 3

    mul-double/2addr v0, v2

    const-wide v4, 0x3ffb333333333333L    # 1.7

    sub-double/2addr v4, v0

    return-wide v4
.end method

.method static limit(FZ)V
    .locals 4

    const/16 v0, 0x1e

    const-wide/16 v1, 0x0

    invoke-static {v0, v1, v2}, LX96Room517;->bits(ID)V

    const/16 v0, 0x1d

    invoke-static {v0, v1, v2}, LX96Room517;->bits(ID)V

    if-nez p1, :cond_0

    sget v3, LX96Tap500;->floor:F

    const/4 v1, 0x0

    cmpl-float v3, v3, v1

    if-gtz v3, :cond_0

    const-string v3, "x96_lamproom517_off.txt"

    invoke-static {v3}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v3

    if-nez v3, :cond_0

    invoke-static {p0}, LX96Room517;->deep(F)D

    move-result-wide v1

    invoke-static {v0, v1, v2}, LX96Room517;->bits(ID)V

    const/16 v0, 0x1c

    const-wide/high16 v1, 0x4018000000000000L    # 6.0

    invoke-static {v0, v1, v2}, LX96Room517;->bits(ID)V

    :cond_0
    return-void
.end method

.method private static part(I)F
    .locals 3

    int-to-long v0, p0

    const/16 p0, 0x485

    const/4 v2, 0x0

    invoke-static {p0, v0, v1, v2}, LX96Cfa187;->d(IJI)I

    move-result p0

    invoke-static {p0}, Ljava/lang/Float;->intBitsToFloat(I)F

    move-result p0

    return p0
.end method

.method static tell()V
    .locals 6

    const/16 v0, 0x1d

    invoke-static {v0}, LX96Room517;->part(I)F

    move-result v0

    const/4 v1, 0x0

    cmpl-float v0, v0, v1

    if-lez v0, :cond_1

    const/16 v0, 0x1e

    invoke-static {v0}, LX96Room517;->part(I)F

    move-result v0

    cmpl-float v1, v0, v1

    if-lez v1, :cond_0

    const/16 v1, 0x1f

    invoke-static {v1}, LX96Room517;->part(I)F

    move-result v1

    mul-float v2, v0, v1

    sget-object v3, Ljava/util/Locale;->US:Ljava/util/Locale;

    invoke-static {v0}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v0

    invoke-static {v1}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v1

    invoke-static {v2}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v2

    filled-new-array {v0, v1, v2}, [Ljava/lang/Object;

    move-result-object v0

    const-string v4, "X96_517 lamp in the picture: room planned %.2f times darker, %.1f times the white of the photo instead of %.1f (off: x96_lamproom517_off.txt)"

    invoke-static {v3, v4, v0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    goto :goto_0

    :cond_0
    const-string v0, "X96_517 lamp in the picture: the room is not over 6 times the white of the photo, it stays"

    :goto_0
    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_1
    return-void
.end method
