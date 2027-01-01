.class public final LX96Tint526;
.super Ljava/lang/Object;


# X96_526: the 35 mm gets greenish towards the corners and pinkish in the middle, in every photo with 50 MP, all modes, by day and in the evening: vivo's table of the lens shading, which GCam takes over (Ltbt;->q in classes2), gives red and blue
# too little out there. Measured in 42 of his photos in two ways: 6 % for red in the corners, 4 % (day) to 9 % (lamps) for blue. The table gets what is missing before GCam sees it, so everything behind it, exposure, tone, colours, has it right.
# As much is taken from the middle as is given to the corners, so the white balance of the whole photo stays. GCam throws away a table with a value under 1, so green goes up a little instead of red and blue going down in the middle; and
# one whose smallest value in the middle is over 1.05: a table that would come out like that is left alone.
# 85 mm: nothing to correct (0 to 1 %). 14 mm, 12 MP: not measured, left alone.
# Off: x96_tint526_off.txt


# static fields
.field private static volatile said:Ljava/lang/String;


# direct methods
.method private constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

# GCam asks for the table of a frame (50 MP mode only). null: as it is; or, as powers of two: red and blue from the middle to the corner, red, blue and green everywhere, and the table's last column and row
.method public static how(Lpro;)[F
    .locals 10

    const/4 v8, 0x0

    :try_start_0
    invoke-static {}, Lacquire;->on()Z

    move-result v0

    if-eqz v0, :cond_2

    sget-object v0, Landroid/hardware/camera2/CaptureResult;->LENS_FOCAL_LENGTH:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {p0, v0}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v0

    check-cast v0, Ljava/lang/Float;

    if-eqz v0, :cond_2

    invoke-virtual {v0}, Ljava/lang/Float;->floatValue()F

    move-result v0

    const v1, 0x4138f5c3

    sub-float/2addr v0, v1

    invoke-static {v0}, Ljava/lang/Math;->abs(F)F

    move-result v0

    const v1, 0x3e99999a

    cmpg-float v0, v0, v1

    if-gtz v0, :cond_2

    const-string v0, "x96_tint526_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    if-nez v0, :cond_2

    sget-object v0, Landroid/hardware/camera2/CaptureResult;->STATISTICS_LENS_SHADING_CORRECTION_MAP:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {p0, v0}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v0

    check-cast v0, Landroid/hardware/camera2/params/LensShadingMap;

    if-eqz v0, :cond_2

    move-object v9, v0

    invoke-virtual {v0}, Landroid/hardware/camera2/params/LensShadingMap;->getColumnCount()I

    move-result v6

    invoke-virtual {v0}, Landroid/hardware/camera2/params/LensShadingMap;->getRowCount()I

    move-result v7

    add-int/lit8 v6, v6, -0x1

    add-int/lit8 v7, v7, -0x1

    if-lez v6, :cond_2

    if-lez v7, :cond_2

    sget-object v0, Landroid/hardware/camera2/CaptureResult;->COLOR_CORRECTION_GAINS:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {p0, v0}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v0

    check-cast v0, Landroid/hardware/camera2/params/RggbChannelVector;

    if-eqz v0, :cond_2

    invoke-virtual {v0}, Landroid/hardware/camera2/params/RggbChannelVector;->getRed()F

    move-result v1

    invoke-virtual {v0}, Landroid/hardware/camera2/params/RggbChannelVector;->getBlue()F

    move-result v2

    div-float/2addr v1, v2

    invoke-static {v1}, LX96Tint526;->blue(F)F

    move-result v2

    const v0, 0x3dae147b

    invoke-static {v0, v2}, Ljava/lang/Math;->max(FF)F

    move-result v3

    const/high16 v4, 0x40400000

    div-float/2addr v3, v4

    const/4 v5, 0x7

    new-array v5, v5, [F

    const/4 v1, 0x0

    aput v0, v5, v1

    const/4 v1, 0x1

    aput v2, v5, v1

    div-float/2addr v0, v4

    sub-float v0, v3, v0

    const/4 v1, 0x2

    aput v0, v5, v1

    div-float/2addr v2, v4

    sub-float v2, v3, v2

    const/4 v1, 0x3

    aput v2, v5, v1

    const/4 v1, 0x4

    aput v3, v5, v1

    int-to-float v0, v6

    const/4 v1, 0x5

    aput v0, v5, v1

    int-to-float v0, v7

    const/4 v1, 0x6

    aput v0, v5, v1

    const/high16 v1, 0x40000000

    const/4 v0, 0x0

    :goto_0
    const/4 v2, 0x4

    if-ge v0, v2, :cond_5

    add-int/lit8 v3, v6, 0x1

    div-int/lit8 v3, v3, 0x2

    add-int/lit8 v4, v7, 0x1

    div-int/lit8 v4, v4, 0x2

    invoke-virtual {v9, v0, v3, v4}, Landroid/hardware/camera2/params/LensShadingMap;->getGainFactor(III)F

    move-result v3

    if-eqz v0, :cond_3

    const/4 v4, 0x3

    if-ne v0, v4, :cond_4

    const/4 v2, 0x3

    goto :cond_4

    :cond_3
    const/4 v2, 0x2

    :cond_4
    aget v2, v5, v2

    const v4, 0x3f35c28f

    mul-float/2addr v2, v4

    const/high16 v4, 0x3f800000

    add-float/2addr v2, v4

    mul-float/2addr v3, v2

    invoke-static {v1, v3}, Ljava/lang/Math;->min(FF)F

    move-result v1

    add-int/lit8 v0, v0, 0x1

    goto :goto_0

    :cond_5
    const v0, 0x3f866666

    cmpl-float v0, v1, v0

    if-gtz v0, :cond_2

    const/4 v0, 0x0

    aget v1, v5, v0

    const/4 v0, 0x1

    aget v2, v5, v0

    invoke-static {v1, v2}, LX96Tint526;->tell(FF)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-object v5

    :catchall_0
    move-exception v0

    :cond_2
    return-object v8
.end method

# what blue lacks in the corners, as a power of two, by red / blue of the light: 0.12 under lamps (0.65 and less), 0.055 by day (1.25 and more)
.method private static blue(F)F
    .locals 2

    const v0, 0x3f266666

    sub-float/2addr p0, v0

    const v0, 0x3f19999a

    div-float/2addr p0, v0

    const/4 v0, 0x0

    invoke-static {p0, v0}, Ljava/lang/Math;->max(FF)F

    move-result p0

    const/high16 v0, 0x3f800000

    invoke-static {p0, v0}, Ljava/lang/Math;->min(FF)F

    move-result p0

    const v0, 0x3d851eb8

    mul-float/2addr p0, v0

    const v1, 0x3df5c28f

    sub-float/2addr v1, p0

    return v1
.end method

# when it changes. What red (p0) and blue (p1) lack in the corners
.method private static tell(FF)V
    .locals 3

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "X96_526 35 mm: colour of the corners put right in the lens table, red +"

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    const v2, 0x428aa120

    mul-float/2addr p0, v2

    invoke-static {p0}, Ljava/lang/Math;->round(F)I

    move-result p0

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v1, " %, blue +"

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    mul-float/2addr p1, v2

    invoke-static {p1}, Ljava/lang/Math;->round(F)I

    move-result p1

    invoke-virtual {v0, p1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v1, " % against the middle (off: x96_tint526_off.txt)"

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    sget-object v1, LX96Tint526;->said:Ljava/lang/String;

    invoke-virtual {v0, v1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v1

    if-nez v1, :cond_0

    sput-object v0, LX96Tint526;->said:Ljava/lang/String;

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_0
    return-void
.end method

# one value of the table on its way to GCam. p0: 0 red, 1 and 2 green, 3 blue; p1: where vivo's table had it; p2: row; p3: the value; p4: column; p5: what how() said
.method public static at(IIIFI[F)F
    .locals 6

    if-nez p5, :cond_0

    return p3

    :cond_0
    const/4 v0, 0x4

    aget v0, p5, v0

    if-eqz p0, :cond_1

    const/4 v1, 0x3

    if-ne p0, v1, :cond_2

    const/4 p0, 0x1

    :cond_1
    const/4 v0, 0x5

    aget v0, p5, v0

    mul-int/lit8 p4, p4, 0x2

    int-to-float v1, p4

    div-float/2addr v1, v0

    const/high16 v0, 0x3f800000

    sub-float/2addr v1, v0

    mul-float/2addr v1, v1

    const v2, 0x3f23d70a

    mul-float/2addr v1, v2

    const/4 v2, 0x6

    aget v2, p5, v2

    mul-int/lit8 p2, p2, 0x2

    int-to-float v3, p2

    div-float/2addr v3, v2

    sub-float/2addr v3, v0

    mul-float/2addr v3, v3

    const v2, 0x3eb851ec

    mul-float/2addr v3, v2

    add-float/2addr v1, v3

    aget v0, p5, p0

    mul-float/2addr v0, v1

    add-int/lit8 p0, p0, 0x2

    aget v1, p5, p0

    add-float/2addr v0, v1

    :cond_2
    float-to-double v2, v0

    const-wide/high16 v4, 0x4000000000000000L

    invoke-static {v4, v5, v2, v3}, Ljava/lang/Math;->pow(DD)D

    move-result-wide v0

    double-to-float v0, v0

    mul-float/2addr v0, p3

    return v0
.end method
