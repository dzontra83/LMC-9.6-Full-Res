.class public final LX96Top523;
.super Ljava/lang/Object;


# X96_523: "I really want to find root cause of those burnt sun and light sources" (30 Dec 15:00). LMC writes the 17 points of the settings' tone curve over GCam's (RamPatcher.setToneCurve), but only 16 arrive: the last one, white,
# is a number in GCam's code (0x5a9f790: 1.0). The owner's curve ends with 0.825, 0.86 and 0.89, so GCam goes from 0.86 straight up to 1, five times as steep as before, and its spline makes a shelf in front of that step: everything bright
# at one flat grey (206 to 218 of 255), the least bit more burnt to white, with a hard border around the sun, lamps, clouds.
# top: the curve's points, before LMC writes them -> the same with a top that runs up to 1 without a step. GCam draws with 1.25 x these points - 0.25 x those of a second curve (NIGHT, 0x1966f30); that is what has to be smooth:
# from the highest point on that allows it, steps that change with the square, the last one 0.3 to 2.2 times the last one that stays. A curve whose last step is no more than 1.6 times the one before is left as it is (GCam's own, for one),
# and one where no point from 8 on allows it.
# Off (then start the app again): x96_top523_off.txt
# X96_524: the line in the log only when the curve is another one (LMC writes it six times at every start and change of lens)


# static fields
.field private static final NIGHT:[D

.field private static said:Ljava/lang/String;


# direct methods
.method static constructor <clinit>()V
    .locals 1

    const/16 v0, 0x11

    new-array v0, v0, [D

    fill-array-data v0, :array_0

    sput-object v0, LX96Top523;->NIGHT:[D

    return-void

    :array_0
    .array-data 8
        0x0L
        0x3f826e978d4fdf3bL    # 0.009
        0x3fa916872b020c4aL    # 0.049
        0x3fbdd2f1a9fbe76dL    # 0.1165
        0x3fc916872b020c4aL    # 0.196
        0x3fd20c49ba5e353fL    # 0.282
        0x3fd7be76c8b43958L    # 0.371
        0x3fdd604189374bc7L    # 0.459
        0x3fe16872b020c49cL    # 0.544
        0x3fe3f7ced916872bL    # 0.624
        0x3fe65e353f7ced91L    # 0.699
        0x3fe88b4395810625L    # 0.767
        0x3fea83126e978d50L    # 0.8285
        0x3fec3d70a3d70a3dL    # 0.8825
        0x3fedb22d0e560419L    # 0.928
        0x3feef9db22d0e560L    # 0.968
        0x3ff0000000000000L    # 1
    .end array-data
.end method

.method private static of(D)I
    .locals 2

    const-wide v0, 0x408f400000000000L    # 1000.0

    mul-double/2addr p0, v0

    const-wide/high16 v0, 0x3fe0000000000000L    # 0.5

    add-double/2addr p0, v0

    double-to-int p0, p0

    return p0
.end method

.method public static top([D)[D
    .locals 24

    move-object/from16 v7, p0

    if-eqz v7, :cond_7

    :try_start_0
    array-length v0, v7

    const/16 v1, 0x11

    if-ne v0, v1, :cond_7

    const-string v0, "x96_top523_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    if-nez v0, :cond_7

    const-wide/high16 v16, 0x3ff4000000000000L    # 1.25

    const-wide/high16 v18, 0x3fd0000000000000L    # 0.25

    const-wide/high16 v20, 0x3ff0000000000000L    # 1.0

    new-array v4, v1, [D

    new-array v6, v1, [D

    sget-object v5, LX96Top523;->NIGHT:[D

    const/4 v0, 0x0

    const/16 v3, 0x10

    :goto_0
    if-ge v0, v3, :cond_0

    aget-wide v8, v7, v0

    aput-wide v8, v6, v0

    mul-double v8, v8, v16

    aget-wide v10, v5, v0

    mul-double v10, v10, v18

    sub-double v8, v8, v10

    aput-wide v8, v4, v0

    add-int/lit8 v0, v0, 0x1

    goto :goto_0

    :cond_0
    aput-wide v20, v4, v3

    const/16 v0, 0xf

    aget-wide v8, v4, v0

    sub-double v10, v20, v8

    const/16 v1, 0xe

    aget-wide v12, v4, v1

    sub-double v8, v8, v12

    const-wide v22, 0x3ff999999999999aL    # 1.6

    mul-double v8, v8, v22

    cmpl-double v0, v10, v8

    if-lez v0, :cond_7

    const/16 v0, 0xe

    :goto_1
    sub-int v2, v3, v0

    aget-wide v8, v4, v0

    add-int/lit8 v1, v0, -0x1

    aget-wide v10, v4, v1

    sub-double v12, v8, v10

    sub-double v8, v20, v8

    int-to-double v10, v2

    mul-double v22, v10, v12

    sub-double v8, v8, v22

    add-int/lit8 v1, v2, 0x1

    mul-int v1, v1, v2

    mul-int/lit8 v22, v2, 0x2

    add-int/lit8 v22, v22, 0x1

    mul-int v1, v1, v22

    div-int/lit8 v1, v1, 0x6

    int-to-double v14, v1

    div-double v14, v8, v14

    mul-double v8, v10, v10

    mul-double v8, v8, v14

    add-double v8, v8, v12

    const-wide v22, 0x400199999999999aL    # 2.2

    mul-double v22, v22, v12

    cmpg-double v1, v8, v22

    if-gtz v1, :cond_1

    const-wide v22, 0x3fd3333333333333L    # 0.3

    mul-double v22, v22, v12

    cmpl-double v1, v8, v22

    if-ltz v1, :cond_1

    const-wide/16 v22, 0x0

    cmpl-double v1, v12, v22

    if-gtz v1, :cond_2

    :cond_1
    const/16 v1, 0x8

    if-le v0, v1, :cond_7

    add-int/lit8 v0, v0, -0x1

    goto :goto_1

    :cond_2
    const/4 v1, 0x1

    :goto_2
    if-ge v1, v2, :cond_3

    int-to-double v8, v1

    mul-double v8, v8, v8

    mul-double v8, v8, v14

    add-double v8, v8, v12

    add-int v22, v0, v1

    add-int/lit8 v23, v22, -0x1

    aget-wide v10, v4, v23

    add-double v8, v8, v10

    aput-wide v8, v4, v22

    aget-wide v10, v5, v22

    mul-double v10, v10, v18

    add-double v8, v8, v10

    div-double v8, v8, v16

    aput-wide v8, v6, v22

    add-int/lit8 v1, v1, 0x1

    goto :goto_2

    :cond_3
    aput-wide v20, v6, v3

    new-instance v8, Ljava/lang/StringBuilder;

    const-string v9, "X96_523 tone curve of the settings: its last point never gets into GCam, white is always 1000. The points before it, now without a jump:"

    invoke-direct {v8, v9}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    const/16 v1, 0x9

    :goto_3
    if-ge v1, v3, :cond_5

    const-string v9, " "

    invoke-virtual {v8, v9}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    aget-wide v10, v7, v1

    aget-wide v12, v6, v1

    invoke-static {v10, v11}, LX96Top523;->of(D)I

    move-result v9

    invoke-virtual {v8, v9}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    cmpl-double v9, v10, v12

    if-eqz v9, :cond_4

    const-string v9, ">"

    invoke-virtual {v8, v9}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-static {v12, v13}, LX96Top523;->of(D)I

    move-result v9

    invoke-virtual {v8, v9}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    :cond_4
    add-int/lit8 v1, v1, 0x1

    goto :goto_3

    :cond_5
    const-string v9, " (off: x96_top523_off.txt, then start the app again)"

    invoke-virtual {v8, v9}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v8}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v8

    sget-object v9, LX96Top523;->said:Ljava/lang/String;

    invoke-virtual {v8, v9}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z

    move-result v9

    if-nez v9, :cond_6

    sput-object v8, LX96Top523;->said:Ljava/lang/String;

    invoke-static {v8}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_6
    nop
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-object v6

    :catchall_0
    move-exception v0

    :cond_7
    return-object v7
.end method
