.class public final LX96Move490;
.super Ljava/lang/Object;
.source "X96Move490.java"


# static fields
.field private static final EDGE:F = 0.1f

.field private static final EDGES:I = 0x4

.field private static final LIT:J = 0x59682f00L

.field private static final LOOK:Ljava/lang/Object;

.field private static final N:I = 0x20

.field private static final R:I = 0x2

.field private static final SLOW:F = 0.045f

.field private static final T0:J

.field private static at:J

.field private static detail:[F

.field private static gh:I

.field private static gw:I

.field private static volatile hz60:Z

.field private static light:[F

.field private static map:[F

.field private static s0:Ljava/lang/Object;

.field private static s1:Ljava/lang/Object;

.field private static volatile seen:[[F

.field private static t0:Ljava/lang/Object;

.field private static t1:Ljava/lang/Object;

.field private static told:J

.field private static ts:J


# direct methods
.method static constructor <clinit>()V
    .locals 2

    const/4 v0, 0x0

    new-array v0, v0, [[F

    sput-object v0, LX96Move490;->seen:[[F

    new-instance v0, Ljava/lang/Object;

    invoke-direct {v0}, Ljava/lang/Object;-><init>()V

    sput-object v0, LX96Move490;->LOOK:Ljava/lang/Object;

    invoke-static {}, LX96Move490;->now()J

    move-result-wide v0

    sput-wide v0, LX96Move490;->T0:J

    return-void
.end method

.method private constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method private static again([F[F[ZII)[F
    .locals 26

    mul-int v0, p3, p4

    new-array v1, v0, [F

    new-array v2, v0, [F

    const/high16 v3, 0x7fc00000    # Float.NaN

    invoke-static {v1, v3}, Ljava/util/Arrays;->fill([FF)V

    const/4 v12, 0x3

    move v9, v12

    :goto_0
    add-int/lit8 v3, p4, -0x3

    const/4 v14, 0x1

    if-ge v9, v3, :cond_e

    move v8, v12

    :goto_1
    add-int/lit8 v3, p3, -0x3

    if-ge v8, v3, :cond_d

    mul-int v3, v9, p3

    add-int/2addr v3, v8

    aget-boolean v4, p2, v3

    if-eqz v4, :cond_c

    add-int v4, v8, v9

    and-int/2addr v4, v14

    if-nez v4, :cond_c

    const/4 v15, 0x0

    const/4 v4, -0x3

    move v5, v4

    move v6, v15

    move v7, v6

    move/from16 v16, v7

    :goto_2
    if-gt v5, v12, :cond_2

    move v10, v4

    :goto_3
    if-gt v10, v12, :cond_1

    add-int v11, v9, v5

    mul-int v11, v11, p3

    add-int/2addr v11, v8

    add-int/2addr v11, v10

    aget v13, p0, v11

    aget v11, p1, v11

    cmpl-float v17, v11, v11

    if-eqz v17, :cond_0

    move v11, v13

    :cond_0
    sub-float v11, v13, v11

    mul-float/2addr v11, v11

    add-float v16, v16, v11

    add-float/2addr v7, v13

    mul-float/2addr v13, v13

    add-float/2addr v6, v13

    add-int/lit8 v10, v10, 0x1

    goto :goto_3

    :cond_1
    add-int/lit8 v5, v5, 0x1

    goto :goto_2

    :cond_2
    mul-float/2addr v7, v7

    const/16 v4, 0x31

    int-to-float v4, v4

    div-float/2addr v7, v4

    sub-float v17, v6, v7

    const/16 v18, -0x5

    const v4, 0x7f7fffff    # Float.MAX_VALUE

    move/from16 v19, v15

    move/from16 v20, v19

    move/from16 v5, v18

    :goto_4
    const/4 v6, 0x5

    if-gt v5, v6, :cond_5

    move v13, v4

    move/from16 v4, v18

    :goto_5
    if-gt v4, v6, :cond_4

    int-to-float v10, v4

    int-to-float v11, v5

    move/from16 v7, p4

    move/from16 v22, v4

    move/from16 v21, v5

    move/from16 v23, v6

    move-object/from16 v4, p0

    move-object/from16 v5, p1

    move/from16 v6, p3

    invoke-static/range {v4 .. v13}, LX96Move490;->far([F[FIIIIFFIF)F

    move-result v24

    cmpg-float v4, v24, v13

    if-gez v4, :cond_3

    move/from16 v19, v10

    move/from16 v20, v11

    move/from16 v13, v24

    :cond_3
    add-int/lit8 v4, v22, 0x1

    move/from16 v5, v21

    move/from16 v6, v23

    goto :goto_5

    :cond_4
    move/from16 v21, v5

    add-int/lit8 v5, v21, 0x1

    move v4, v13

    goto :goto_4

    :cond_5
    const/16 v18, -0x1

    move/from16 v5, v18

    move/from16 v6, v19

    move/from16 v7, v20

    :goto_6
    if-gt v5, v14, :cond_a

    move v13, v4

    move/from16 v21, v6

    move/from16 v22, v7

    move/from16 v4, v18

    :goto_7
    if-gt v4, v14, :cond_9

    if-nez v4, :cond_7

    if-eqz v5, :cond_6

    goto :goto_8

    :cond_6
    move/from16 v24, v4

    move/from16 v23, v5

    goto :goto_9

    :cond_7
    :goto_8
    int-to-float v6, v4

    const/high16 v7, 0x40000000    # 2.0f

    div-float/2addr v6, v7

    add-float v10, v19, v6

    int-to-float v6, v5

    div-float/2addr v6, v7

    add-float v11, v20, v6

    move/from16 v6, p3

    move/from16 v7, p4

    move/from16 v24, v4

    move/from16 v23, v5

    move-object/from16 v4, p0

    move-object/from16 v5, p1

    invoke-static/range {v4 .. v13}, LX96Move490;->far([F[FIIIIFFIF)F

    move-result v25

    cmpg-float v4, v25, v13

    if-gez v4, :cond_8

    move/from16 v21, v10

    move/from16 v22, v11

    move/from16 v13, v25

    :cond_8
    :goto_9
    add-int/lit8 v4, v24, 0x1

    move/from16 v5, v23

    goto :goto_7

    :cond_9
    move/from16 v23, v5

    add-int/lit8 v5, v23, 0x1

    move v4, v13

    move/from16 v6, v21

    move/from16 v7, v22

    goto :goto_6

    :cond_a
    cmpl-float v5, v6, v15

    if-nez v5, :cond_b

    cmpl-float v5, v7, v15

    if-eqz v5, :cond_c

    :cond_b
    const v5, 0x3ecccccd    # 0.4f

    mul-float v16, v16, v5

    cmpg-float v5, v4, v16

    if-gez v5, :cond_c

    const/high16 v5, 0x3e800000    # 0.25f

    mul-float v17, v17, v5

    cmpg-float v4, v4, v17

    if-gez v4, :cond_c

    aput v6, v1, v3

    aput v7, v2, v3

    :cond_c
    add-int/lit8 v8, v8, 0x1

    goto/16 :goto_1

    :cond_d
    add-int/lit8 v9, v9, 0x1

    goto/16 :goto_0

    :cond_e
    new-array v0, v0, [F

    const/4 v3, 0x0

    const/4 v4, 0x2

    move v6, v3

    move v5, v4

    :goto_a
    add-int/lit8 v7, p4, -0x2

    if-ge v5, v7, :cond_15

    move v7, v4

    :goto_b
    add-int/lit8 v8, p3, -0x2

    if-ge v7, v8, :cond_14

    mul-int v8, v5, p3

    add-int/2addr v8, v7

    aget v9, v1, v8

    cmpl-float v9, v9, v9

    if-eqz v9, :cond_f

    goto :goto_e

    :cond_f
    const/4 v9, -0x2

    move v11, v3

    move v10, v9

    :goto_c
    if-gt v10, v4, :cond_12

    move v12, v9

    :goto_d
    if-gt v12, v4, :cond_11

    mul-int v13, v10, p3

    add-int/2addr v13, v8

    add-int/2addr v13, v12

    if-eq v13, v8, :cond_10

    aget v15, v1, v13

    cmpl-float v16, v15, v15

    if-nez v16, :cond_10

    aget v16, v1, v8

    sub-float v15, v15, v16

    invoke-static {v15}, Ljava/lang/Math;->abs(F)F

    move-result v15

    const/high16 v16, 0x3f800000    # 1.0f

    cmpg-float v15, v15, v16

    if-gtz v15, :cond_10

    aget v13, v2, v13

    aget v15, v2, v8

    sub-float/2addr v13, v15

    invoke-static {v13}, Ljava/lang/Math;->abs(F)F

    move-result v13

    cmpg-float v13, v13, v16

    if-gtz v13, :cond_10

    add-int/lit8 v11, v11, 0x1

    :cond_10
    add-int/lit8 v12, v12, 0x1

    goto :goto_d

    :cond_11
    add-int/lit8 v10, v10, 0x1

    goto :goto_c

    :cond_12
    const/4 v9, 0x4

    if-lt v11, v9, :cond_13

    add-int/lit8 v9, v6, 0x1

    aget v10, v1, v8

    float-to-double v10, v10

    aget v8, v2, v8

    float-to-double v12, v8

    invoke-static {v10, v11, v12, v13}, Ljava/lang/Math;->hypot(DD)D

    move-result-wide v10

    double-to-float v8, v10

    aput v8, v0, v6

    move v6, v9

    :cond_13
    :goto_e
    add-int/lit8 v7, v7, 0x1

    goto :goto_b

    :cond_14
    add-int/lit8 v5, v5, 0x1

    goto :goto_a

    :cond_15
    if-nez v6, :cond_16

    new-array v0, v4, [F

    return-object v0

    :cond_16
    invoke-static {v0, v3, v6}, Ljava/util/Arrays;->sort([FII)V

    const v1, 0x3f333333    # 0.7f

    int-to-float v2, v6

    mul-float/2addr v2, v1

    float-to-int v1, v2

    aget v0, v0, v1

    mul-int/2addr v6, v4

    int-to-float v1, v6

    new-array v2, v4, [F

    aput v0, v2, v3

    aput v1, v2, v14

    return-object v2
.end method

.method private static blink(Ljava/util/Map;)D
    .locals 17

    const-string v0, "X96VET"

    move-object/from16 v1, p0

    invoke-interface {v1, v0}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    instance-of v1, v0, Ljava/lang/Long;

    const-wide v2, 0x416312d000000000L    # 1.0E7

    const-wide/16 v4, 0x0

    if-eqz v1, :cond_0

    check-cast v0, Ljava/lang/Long;

    invoke-virtual {v0}, Ljava/lang/Long;->longValue()J

    move-result-wide v0

    long-to-double v0, v0

    div-double/2addr v0, v2

    goto :goto_0

    :cond_0
    move-wide v0, v4

    :goto_0
    const-wide v6, 0x3ff3333333333333L    # 1.2

    mul-double/2addr v6, v0

    invoke-static {v6, v7}, Ljava/lang/Math;->rint(D)D

    move-result-wide v8

    const-wide v10, 0x3feccccccccccccdL    # 0.9

    cmpl-double v10, v0, v10

    const-wide v11, 0x3f847ae147ae147bL    # 0.01

    const/4 v13, 0x1

    const/4 v14, 0x0

    if-lez v10, :cond_1

    invoke-static {v0, v1}, Ljava/lang/Math;->rint(D)D

    move-result-wide v15

    sub-double v15, v0, v15

    invoke-static/range {v15 .. v16}, Ljava/lang/Math;->abs(D)D

    move-result-wide v15

    cmpg-double v10, v15, v11

    if-gez v10, :cond_1

    move v10, v13

    goto :goto_1

    :cond_1
    move v10, v14

    :goto_1
    const-wide v15, 0x3fe999999999999aL    # 0.8

    cmpl-double v0, v0, v15

    if-lez v0, :cond_2

    sub-double/2addr v6, v8

    invoke-static {v6, v7}, Ljava/lang/Math;->abs(D)D

    move-result-wide v0

    cmpg-double v0, v0, v11

    if-gez v0, :cond_2

    move v0, v13

    goto :goto_2

    :cond_2
    move v0, v14

    :goto_2
    if-eqz v10, :cond_3

    if-nez v0, :cond_3

    sput-boolean v14, LX96Move490;->hz60:Z

    goto :goto_3

    :cond_3
    if-eqz v0, :cond_4

    if-nez v10, :cond_4

    const-wide/high16 v0, 0x4010000000000000L    # 4.0

    rem-double/2addr v8, v0

    cmpl-double v0, v8, v4

    if-eqz v0, :cond_4

    sput-boolean v13, LX96Move490;->hz60:Z

    :cond_4
    :goto_3
    sget-boolean v0, LX96Move490;->hz60:Z

    if-eqz v0, :cond_5

    const-wide v0, 0x415fca0555555555L    # 8333333.333333333

    return-wide v0

    :cond_5
    return-wide v2
.end method

.method private static box([FIII)[F
    .locals 9

    array-length v0, p0

    new-array v0, v0, [F

    array-length v1, p0

    new-array v1, v1, [F

    const/4 v2, 0x0

    move v3, v2

    :goto_0
    const/4 v4, 0x0

    if-ge v3, p2, :cond_4

    neg-int v5, p3

    move v6, v2

    :goto_1
    if-ge v5, p1, :cond_3

    add-int v7, v5, p3

    if-ge v7, p1, :cond_0

    mul-int v7, v3, p1

    add-int/2addr v7, v5

    add-int/2addr v7, p3

    aget v7, p0, v7

    add-float/2addr v4, v7

    add-int/lit8 v6, v6, 0x1

    :cond_0
    sub-int v7, v5, p3

    if-lez v7, :cond_1

    mul-int v7, v3, p1

    add-int/2addr v7, v5

    sub-int/2addr v7, p3

    add-int/lit8 v7, v7, -0x1

    aget v7, p0, v7

    sub-float/2addr v4, v7

    add-int/lit8 v6, v6, -0x1

    :cond_1
    if-ltz v5, :cond_2

    mul-int v7, v3, p1

    add-int/2addr v7, v5

    int-to-float v8, v6

    div-float v8, v4, v8

    aput v8, v0, v7

    :cond_2
    add-int/lit8 v5, v5, 0x1

    goto :goto_1

    :cond_3
    add-int/lit8 v3, v3, 0x1

    goto :goto_0

    :cond_4
    move p0, v2

    :goto_2
    if-ge p0, p1, :cond_9

    neg-int v3, p3

    move v6, v2

    move v5, v4

    :goto_3
    if-ge v3, p2, :cond_8

    add-int v7, v3, p3

    if-ge v7, p2, :cond_5

    mul-int/2addr v7, p1

    add-int/2addr v7, p0

    aget v7, v0, v7

    add-float/2addr v5, v7

    add-int/lit8 v6, v6, 0x1

    :cond_5
    sub-int v7, v3, p3

    if-lez v7, :cond_6

    add-int/lit8 v7, v7, -0x1

    mul-int/2addr v7, p1

    add-int/2addr v7, p0

    aget v7, v0, v7

    sub-float/2addr v5, v7

    add-int/lit8 v6, v6, -0x1

    :cond_6
    if-ltz v3, :cond_7

    mul-int v7, v3, p1

    add-int/2addr v7, p0

    int-to-float v8, v6

    div-float v8, v5, v8

    aput v8, v1, v7

    :cond_7
    add-int/lit8 v3, v3, 0x1

    goto :goto_3

    :cond_8
    add-int/lit8 p0, p0, 0x1

    goto :goto_2

    :cond_9
    return-object v1
.end method

.method private static cells(Ljava/nio/ShortBuffer;IIII)[F
    .locals 19

    move-object/from16 v0, p0

    move/from16 v1, p2

    move/from16 v2, p3

    move/from16 v3, p4

    mul-int v4, v2, v3

    new-array v4, v4, [F

    new-array v5, v1, [S

    new-array v6, v2, [I

    invoke-virtual {v0}, Ljava/nio/ShortBuffer;->capacity()I

    move-result v7

    const/4 v8, 0x0

    move v9, v8

    :goto_0
    if-ge v9, v3, :cond_6

    invoke-static {v6, v8}, Ljava/util/Arrays;->fill([II)V

    move v10, v8

    :goto_1
    const/16 v11, 0x10

    if-ge v10, v11, :cond_4

    move v11, v8

    :goto_2
    const/4 v12, 0x2

    if-ge v11, v12, :cond_3

    mul-int/lit8 v12, v9, 0x10

    add-int/2addr v12, v10

    add-int/2addr v12, v11

    mul-int v12, v12, p1

    add-int v13, v12, v1

    if-le v13, v7, :cond_0

    goto :goto_5

    :cond_0
    invoke-virtual {v0, v12}, Ljava/nio/Buffer;->position(I)Ljava/nio/Buffer;

    invoke-virtual {v0, v5}, Ljava/nio/ShortBuffer;->get([S)Ljava/nio/ShortBuffer;

    move v12, v8

    move v13, v12

    :goto_3
    if-ge v12, v2, :cond_2

    add-int/lit8 v14, v13, 0x10

    move v15, v8

    :goto_4
    if-ge v13, v14, :cond_1

    aget-short v16, v5, v13

    const v17, 0xffff

    and-int v16, v16, v17

    add-int/lit8 v18, v13, 0x1

    aget-short v18, v5, v18

    and-int v17, v18, v17

    add-int v16, v16, v17

    add-int v15, v15, v16

    add-int/lit8 v13, v13, 0x4

    goto :goto_4

    :cond_1
    aget v14, v6, v12

    add-int/2addr v14, v15

    aput v14, v6, v12

    add-int/lit8 v12, v12, 0x1

    goto :goto_3

    :cond_2
    :goto_5
    add-int/lit8 v11, v11, 0x1

    goto :goto_2

    :cond_3
    add-int/lit8 v10, v10, 0x8

    goto :goto_1

    :cond_4
    move v10, v8

    :goto_6
    if-ge v10, v2, :cond_5

    mul-int v11, v9, v2

    add-int/2addr v11, v10

    aget v12, v6, v10

    int-to-float v12, v12

    const/high16 v13, 0x42000000    # 32.0f

    div-float/2addr v12, v13

    aput v12, v4, v11

    add-int/lit8 v10, v10, 0x1

    goto :goto_6

    :cond_5
    add-int/lit8 v9, v9, 0x1

    goto :goto_0

    :cond_6
    return-object v4
.end method

.method static choose(JI[FZDI)J
    .locals 18

    move-wide/from16 v0, p0

    move/from16 v2, p2

    move-wide/from16 v3, p5

    long-to-double v5, v0

    int-to-double v7, v2

    mul-double/2addr v7, v5

    const/4 v9, 0x0

    aget v9, p3, v9

    const/4 v10, 0x0

    cmpl-float v11, v9, v10

    if-lez v11, :cond_3

    const/4 v2, 0x1

    aget v9, p3, v2

    float-to-double v11, v9

    const-wide v13, 0x3f847ae147ae147bL    # 0.01

    invoke-static {v11, v12, v13, v14}, Ljava/lang/Math;->max(DD)D

    move-result-wide v11

    const-wide v13, 0x4146e36000000000L    # 3000000.0

    div-double/2addr v13, v11

    const/4 v9, 0x3

    aget v11, p3, v9

    cmpl-float v11, v11, v10

    if-lez v11, :cond_0

    const-wide v11, 0x400b333333333333L    # 3.4

    goto :goto_0

    :cond_0
    const-wide v11, 0x3ffb333333333333L    # 1.7

    :goto_0
    div-double v11, v5, v11

    invoke-static {v13, v14, v11, v12}, Ljava/lang/Math;->max(DD)D

    move-result-wide v11

    invoke-static {v11, v12, v3, v4}, Ljava/lang/Math;->max(DD)D

    move-result-wide v11

    aget v9, p3, v9

    cmpl-float v9, v9, v10

    if-nez v9, :cond_1

    const/16 v9, 0x320

    move/from16 v10, p7

    invoke-static {v10, v9}, Ljava/lang/Math;->min(II)I

    move-result v9

    goto :goto_1

    :cond_1
    move/from16 v10, p7

    move v9, v10

    :goto_1
    div-double/2addr v11, v3

    const-wide v13, 0x3fc3333333333333L    # 0.15

    sub-double/2addr v11, v13

    invoke-static {v11, v12}, Ljava/lang/Math;->ceil(D)D

    move-result-wide v10

    double-to-int v10, v10

    invoke-static {v2, v10}, Ljava/lang/Math;->max(II)I

    move-result v2

    :goto_2
    int-to-double v10, v2

    mul-double/2addr v10, v3

    const-wide v12, 0x3fe999999999999aL    # 0.8

    mul-double/2addr v12, v5

    cmpg-double v12, v10, v12

    if-gtz v12, :cond_6

    div-double v12, v7, v10

    int-to-double v14, v9

    const-wide v16, 0x3ff051eb851eb852L    # 1.02

    mul-double v14, v14, v16

    cmpg-double v12, v12, v14

    if-gtz v12, :cond_2

    invoke-static {v10, v11}, Ljava/lang/Math;->round(D)J

    move-result-wide v0

    return-wide v0

    :cond_2
    add-int/lit8 v2, v2, 0x1

    goto :goto_2

    :cond_3
    cmpl-float v9, v9, v10

    if-nez v9, :cond_6

    const/16 v9, 0x190

    if-le v2, v9, :cond_6

    const-wide/32 v9, 0x1ab3f00

    cmp-long v2, v0, v9

    if-ltz v2, :cond_6

    if-eqz p4, :cond_4

    const-wide v9, 0x4197d78400000000L    # 1.0E8

    goto :goto_3

    :cond_4
    const-wide v9, 0x4187d78400000000L    # 5.0E7

    :goto_3
    const-wide/high16 v11, 0x4079000000000000L    # 400.0

    div-double/2addr v7, v11

    invoke-static {v9, v10, v7, v8}, Ljava/lang/Math;->min(DD)D

    move-result-wide v7

    if-eqz p4, :cond_5

    const-wide/high16 v9, 0x4000000000000000L    # 2.0

    goto :goto_4

    :cond_5
    const-wide v9, 0x3ff999999999999aL    # 1.6

    :goto_4
    mul-double/2addr v9, v5

    invoke-static {v7, v8, v9, v10}, Ljava/lang/Math;->min(DD)D

    move-result-wide v7

    div-double/2addr v7, v3

    const-wide v9, 0x3f947ae147ae147bL    # 0.02

    add-double/2addr v7, v9

    invoke-static {v7, v8}, Ljava/lang/Math;->floor(D)D

    move-result-wide v7

    mul-double/2addr v7, v3

    const-wide v2, 0x3ff3333333333333L    # 1.2

    mul-double/2addr v5, v2

    cmpl-double v2, v7, v5

    if-ltz v2, :cond_6

    invoke-static {v7, v8}, Ljava/lang/Math;->round(D)J

    move-result-wide v0

    :cond_6
    return-wide v0
.end method

.method static compare(Ljava/nio/ShortBuffer;IIIJ)[F
    .locals 2

    sget-object v1, LX96Move490;->LOOK:Ljava/lang/Object;

    monitor-enter v1

    :try_start_0
    invoke-static/range {p0 .. p5}, LX96Move490;->next(Ljava/nio/ShortBuffer;IIIJ)[F

    move-result-object p0

    monitor-exit v1

    return-object p0

    :catchall_0
    move-exception v0

    move-object p0, v0

    monitor-exit v1
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    throw p0
.end method

.method static et(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;
    .locals 1

    sget-object v0, LX96Move490;->t0:Ljava/lang/Object;

    if-ne p0, v0, :cond_0

    sget-object v0, LX96Move490;->s0:Ljava/lang/Object;

    if-eq p1, v0, :cond_1

    :cond_0
    invoke-static {p0, p1}, LX96Move490;->work(Ljava/lang/Object;Ljava/lang/Object;)V

    :cond_1
    sget-object p0, LX96Move490;->t1:Ljava/lang/Object;

    return-object p0
.end method

.method private static far([F[FIIIIFFIF)F
    .locals 18

    move/from16 v0, p6

    move/from16 v1, p7

    move/from16 v2, p8

    float-to-double v3, v0

    invoke-static {v3, v4}, Ljava/lang/Math;->rint(D)D

    move-result-wide v5

    cmpl-double v5, v3, v5

    const/4 v6, 0x1

    if-nez v5, :cond_1

    float-to-double v7, v1

    invoke-static {v7, v8}, Ljava/lang/Math;->rint(D)D

    move-result-wide v9

    cmpl-double v5, v7, v9

    if-eqz v5, :cond_0

    goto :goto_0

    :cond_0
    const/4 v5, 0x0

    goto :goto_1

    :cond_1
    :goto_0
    move v5, v6

    :goto_1
    invoke-static {v3, v4}, Ljava/lang/Math;->floor(D)D

    move-result-wide v3

    double-to-int v3, v3

    float-to-double v7, v1

    invoke-static {v7, v8}, Ljava/lang/Math;->floor(D)D

    move-result-wide v7

    double-to-int v4, v7

    int-to-float v7, v3

    sub-float/2addr v0, v7

    int-to-float v7, v4

    sub-float/2addr v1, v7

    neg-int v7, v2

    const/4 v8, 0x0

    move v9, v7

    :goto_2
    if-gt v9, v2, :cond_8

    move v10, v7

    :goto_3
    const v11, 0x7f7fffff    # Float.MAX_VALUE

    if-gt v10, v2, :cond_6

    add-int v12, p4, v10

    add-int/2addr v12, v3

    add-int v13, p5, v9

    add-int v14, v13, v4

    if-ltz v12, :cond_5

    if-ltz v14, :cond_5

    add-int/lit8 v15, p2, -0x2

    if-gt v12, v15, :cond_5

    add-int/lit8 v15, p3, -0x2

    if-le v14, v15, :cond_2

    goto :goto_5

    :cond_2
    mul-int v14, v14, p2

    add-int/2addr v14, v12

    if-nez v5, :cond_3

    aget v12, p1, v14

    goto :goto_4

    :cond_3
    const/high16 v12, 0x3f800000    # 1.0f

    sub-float v15, v12, v1

    sub-float/2addr v12, v0

    aget v16, p1, v14

    mul-float v16, v16, v12

    add-int/lit8 v17, v14, 0x1

    aget v17, p1, v17

    mul-float v17, v17, v0

    add-float v16, v16, v17

    mul-float v15, v15, v16

    add-int v14, v14, p2

    aget v16, p1, v14

    mul-float v12, v12, v16

    add-int/2addr v14, v6

    aget v14, p1, v14

    mul-float/2addr v14, v0

    add-float/2addr v12, v14

    mul-float/2addr v12, v1

    add-float/2addr v12, v15

    :goto_4
    cmpl-float v14, v12, v12

    if-eqz v14, :cond_4

    return v11

    :cond_4
    mul-int v13, v13, p2

    add-int v13, v13, p4

    add-int/2addr v13, v10

    aget v11, p0, v13

    sub-float/2addr v11, v12

    mul-float/2addr v11, v11

    add-float/2addr v8, v11

    add-int/lit8 v10, v10, 0x1

    goto :goto_3

    :cond_5
    :goto_5
    return v11

    :cond_6
    cmpl-float v10, v8, p9

    if-ltz v10, :cond_7

    return v11

    :cond_7
    add-int/lit8 v9, v9, 0x1

    goto :goto_2

    :cond_8
    return v8
.end method

.method private static half([FII)[F
    .locals 16

    move/from16 v0, p1

    move/from16 v1, p2

    mul-int/lit8 v2, v0, 0x2

    mul-int/lit8 v3, v1, 0x2

    mul-int v4, v0, v3

    new-array v4, v4, [F

    mul-int v5, v0, v1

    new-array v5, v5, [F

    const/4 v7, 0x0

    :goto_0
    const/high16 v8, 0x3e000000    # 0.125f

    const/high16 v9, 0x3ec00000    # 0.375f

    if-ge v7, v3, :cond_3

    mul-int v10, v7, v2

    const/4 v11, 0x0

    :goto_1
    if-ge v11, v0, :cond_2

    mul-int v12, v7, v0

    add-int/2addr v12, v11

    aget v13, p0, v10

    add-int/lit8 v14, v10, 0x1

    aget v15, p0, v14

    add-float/2addr v13, v15

    mul-float/2addr v13, v9

    if-lez v11, :cond_0

    add-int/lit8 v15, v10, -0x1

    goto :goto_2

    :cond_0
    move v15, v10

    :goto_2
    aget v15, p0, v15

    add-int/lit8 v6, v0, -0x1

    if-ge v11, v6, :cond_1

    add-int/lit8 v14, v10, 0x2

    :cond_1
    aget v6, p0, v14

    add-float/2addr v15, v6

    mul-float/2addr v15, v8

    add-float/2addr v13, v15

    aput v13, v4, v12

    add-int/lit8 v11, v11, 0x1

    add-int/lit8 v10, v10, 0x2

    goto :goto_1

    :cond_2
    add-int/lit8 v7, v7, 0x1

    goto :goto_0

    :cond_3
    const/4 v3, 0x0

    :goto_3
    if-ge v3, v1, :cond_7

    mul-int/lit8 v6, v3, 0x2

    mul-int/2addr v6, v0

    const/4 v7, 0x0

    :goto_4
    if-ge v7, v0, :cond_6

    mul-int v10, v3, v0

    add-int/2addr v10, v7

    aget v11, v4, v6

    add-int v12, v6, v0

    aget v13, v4, v12

    add-float/2addr v11, v13

    mul-float/2addr v11, v9

    if-lez v3, :cond_4

    sub-int v13, v6, v0

    goto :goto_5

    :cond_4
    move v13, v6

    :goto_5
    aget v13, v4, v13

    add-int/lit8 v14, v1, -0x1

    if-ge v3, v14, :cond_5

    add-int v12, v6, v2

    :cond_5
    aget v12, v4, v12

    add-float/2addr v13, v12

    mul-float/2addr v13, v8

    add-float/2addr v11, v13

    aput v11, v5, v10

    add-int/lit8 v7, v7, 0x1

    add-int/lit8 v6, v6, 0x1

    goto :goto_4

    :cond_6
    add-int/lit8 v3, v3, 0x1

    goto :goto_3

    :cond_7
    return-object v5
.end method

.method static iso(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;
    .locals 0

    invoke-static {p0, p1}, LX96Move490;->work(Ljava/lang/Object;Ljava/lang/Object;)V

    sget-object p0, LX96Move490;->s1:Ljava/lang/Object;

    return-object p0
.end method

.method private static lies(Ljava/util/Map;)Z
    .locals 21

    const-string v0, "X96GYRO205"

    move-object/from16 v1, p0

    invoke-interface {v1, v0}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    instance-of v1, v0, Lpph;

    const/4 v2, 0x0

    if-eqz v1, :cond_a

    check-cast v0, Lpph;

    iget-object v1, v0, Lpph;->b:Ljava/lang/Object;

    instance-of v1, v1, Lppj;

    if-nez v1, :cond_0

    goto/16 :goto_6

    :cond_0
    iget-object v0, v0, Lpph;->b:Ljava/lang/Object;

    move-object v1, v0

    check-cast v1, Lppj;

    const/4 v0, 0x3

    new-array v3, v0, [D

    new-array v4, v0, [D

    monitor-enter v1

    :try_start_0
    iget-object v5, v1, Lppj;->a:Ljava/util/List;

    invoke-interface {v5}, Ljava/util/List;->size()I

    move-result v6

    if-nez v6, :cond_1

    monitor-exit v1

    return v2

    :cond_1
    const-wide/16 v7, 0x0

    const/4 v9, 0x1

    move v13, v2

    move-wide v11, v7

    move v10, v9

    :goto_0
    if-gt v10, v6, :cond_6

    iget v14, v1, Lppj;->b:I

    sub-int/2addr v14, v10

    rem-int/2addr v14, v6

    add-int/2addr v14, v6

    rem-int/2addr v14, v6

    invoke-interface {v5, v14}, Ljava/util/List;->get(I)Ljava/lang/Object;

    move-result-object v14

    check-cast v14, Lppf;

    move/from16 p0, v2

    move-object v15, v3

    iget-wide v2, v14, Lppf;->e:J

    cmp-long v2, v2, v7

    if-gtz v2, :cond_2

    goto :goto_1

    :cond_2
    cmp-long v2, v11, v7

    if-nez v2, :cond_3

    iget-wide v11, v14, Lppf;->e:J

    :cond_3
    iget-wide v2, v14, Lppf;->e:J

    sub-long v2, v11, v2

    const-wide/32 v16, 0x59682f00

    cmp-long v2, v2, v16

    if-lez v2, :cond_4

    :goto_1
    move/from16 v18, v9

    goto :goto_3

    :cond_4
    iget v2, v14, Lppf;->f:F

    iget v3, v14, Lppf;->g:F

    iget v14, v14, Lppf;->h:F

    new-array v7, v0, [F

    aput v2, v7, p0

    aput v3, v7, v9

    const/4 v2, 0x2

    aput v14, v7, v2

    move/from16 v2, p0

    :goto_2
    if-ge v2, v0, :cond_5

    aget-wide v18, v15, v2

    aget v3, v7, v2

    move v8, v9

    move v14, v10

    float-to-double v9, v3

    add-double v18, v18, v9

    aput-wide v18, v15, v2

    aget-wide v9, v4, v2

    mul-float/2addr v3, v3

    move/from16 v18, v8

    move-wide/from16 v19, v9

    float-to-double v8, v3

    add-double v9, v19, v8

    aput-wide v9, v4, v2

    add-int/lit8 v2, v2, 0x1

    move v10, v14

    move/from16 v9, v18

    goto :goto_2

    :cond_5
    move/from16 v18, v9

    move v14, v10

    add-int/lit8 v13, v13, 0x1

    add-int/lit8 v10, v14, 0x1

    move/from16 v2, p0

    move-object v3, v15

    const-wide/16 v7, 0x0

    goto :goto_0

    :cond_6
    move/from16 p0, v2

    move-object v15, v3

    goto :goto_1

    :goto_3
    monitor-exit v1
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    const/16 v1, 0x3c

    if-lt v13, v1, :cond_9

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtimeNanos()J

    move-result-wide v1

    sub-long/2addr v1, v11

    invoke-static {v1, v2}, Ljava/lang/Math;->abs(J)J

    move-result-wide v1

    const-wide/32 v5, 0x1dcd6500

    cmp-long v1, v1, v5

    if-lez v1, :cond_7

    goto :goto_5

    :cond_7
    const-wide/16 v1, 0x0

    move/from16 v3, p0

    :goto_4
    if-ge v3, v0, :cond_8

    aget-wide v5, v4, v3

    int-to-double v7, v13

    div-double/2addr v5, v7

    aget-wide v9, v15, v3

    div-double v11, v9, v7

    div-double/2addr v9, v7

    mul-double/2addr v11, v9

    sub-double/2addr v5, v11

    add-double/2addr v1, v5

    add-int/lit8 v3, v3, 0x1

    goto :goto_4

    :cond_8
    const-wide v3, 0x3ee2dfd694ccab3fL    # 9.0E-6

    cmpg-double v0, v1, v3

    if-gez v0, :cond_9

    return v18

    :cond_9
    :goto_5
    return p0

    :catchall_0
    move-exception v0

    :try_start_1
    monitor-exit v1
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    throw v0

    :cond_a
    :goto_6
    move/from16 p0, v2

    return p0
.end method

.method static look(Ljava/lang/Object;)V
    .locals 8

    const/4 v1, 0x0

    :try_start_0
    instance-of v0, p0, Lprw;

    if-eqz v0, :cond_3

    invoke-static {}, Lacquire;->on()Z

    move-result v0

    if-nez v0, :cond_0

    goto/16 :goto_0

    :cond_0
    check-cast p0, Lprw;

    invoke-interface {p0}, Lprw;->c()I

    move-result v4

    invoke-interface {p0}, Lprw;->b()I

    move-result v5

    invoke-interface {p0}, Lprw;->a()I

    move-result v0

    const/16 v2, 0x20

    if-ne v0, v2, :cond_3

    const/16 v0, 0x3e8

    if-lt v4, v0, :cond_3

    const/16 v0, 0x1068

    if-gt v4, v0, :cond_3

    invoke-static {}, Lacquire;->vt468()J

    move-result-wide v2

    const-wide/32 v6, 0x59682f00

    cmp-long v0, v2, v6

    if-lez v0, :cond_3

    invoke-static {}, LX96Move490;->off()Z

    move-result v0

    if-eqz v0, :cond_1

    goto :goto_0

    :cond_1
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    invoke-static {v0}, LX96Move490;->blink(Ljava/util/Map;)D

    invoke-interface {p0}, Lprw;->g()Ljava/util/List;

    move-result-object v0

    invoke-interface {v0, v1}, Ljava/util/List;->get(I)Ljava/lang/Object;

    move-result-object v0

    check-cast v0, Lprv;

    invoke-interface {v0}, Lprv;->getBuffer()Ljava/nio/ByteBuffer;

    move-result-object v2

    invoke-virtual {v2}, Ljava/nio/ByteBuffer;->duplicate()Ljava/nio/ByteBuffer;

    move-result-object v2

    invoke-static {}, Ljava/nio/ByteOrder;->nativeOrder()Ljava/nio/ByteOrder;

    move-result-object v3

    invoke-virtual {v2, v3}, Ljava/nio/ByteBuffer;->order(Ljava/nio/ByteOrder;)Ljava/nio/ByteBuffer;

    move-result-object v2

    invoke-virtual {v2}, Ljava/nio/ByteBuffer;->asShortBuffer()Ljava/nio/ShortBuffer;

    move-result-object v2

    invoke-interface {v0}, Lprv;->getRowStride()I

    move-result v0

    div-int/lit8 v3, v0, 0x2

    invoke-interface {p0}, Lprw;->d()J

    move-result-wide v6

    invoke-static/range {v2 .. v7}, LX96Move490;->compare(Ljava/nio/ShortBuffer;IIIJ)[F

    move-result-object p0

    if-nez p0, :cond_2

    goto :goto_0

    :cond_2
    invoke-static {}, LX96Move490;->now()J

    move-result-wide v2

    sget-wide v4, LX96Move490;->T0:J

    sub-long/2addr v2, v4

    long-to-float v0, v2

    aput v0, p0, v1

    sget-object v0, LX96Move490;->seen:[[F

    array-length v2, v0

    const/4 v3, 0x1

    add-int/2addr v2, v3

    const/16 v4, 0x8

    invoke-static {v2, v4}, Ljava/lang/Math;->min(II)I

    move-result v2

    new-array v4, v2, [[F

    aput-object p0, v4, v1

    sub-int/2addr v2, v3

    invoke-static {v0, v1, v4, v3, v2}, Ljava/lang/System;->arraycopy(Ljava/lang/Object;ILjava/lang/Object;II)V

    sput-object v4, LX96Move490;->seen:[[F
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception v0

    move-object p0, v0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v2, "X96_490 viewfinder not compared: "

    invoke-direct {v0, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    new-array p0, v1, [[F

    sput-object p0, LX96Move490;->seen:[[F

    :cond_3
    :goto_0
    return-void
.end method

.method private static moved([F[F[F[F[FIIFFJ)[F
    .locals 51

    move-object/from16 v0, p0

    move/from16 v3, p5

    move-wide/from16 v9, p9

    mul-int v11, v3, p6

    new-array v2, v11, [F

    const/4 v12, 0x5

    new-array v13, v12, [F

    fill-array-data v13, :array_0

    const/4 v15, 0x0

    move v1, v15

    const/4 v4, 0x0

    :goto_0
    if-ge v1, v11, :cond_0

    aget v5, v0, v1

    mul-float/2addr v5, v5

    add-float/2addr v4, v5

    add-int/lit8 v1, v1, 0x1

    goto :goto_0

    :cond_0
    int-to-float v1, v11

    div-float v16, v4, v1

    const v5, 0x7f7fffff    # Float.MAX_VALUE

    move v7, v15

    move v8, v7

    const/4 v6, -0x6

    :goto_1
    const/high16 v17, 0x3f800000    # 1.0f

    const/16 v18, 0x4

    const/16 v19, 0x0

    const/4 v14, 0x6

    const/16 v20, 0x1

    if-gt v6, v14, :cond_5

    const/4 v4, -0x6

    :goto_2
    if-gt v4, v14, :cond_4

    move/from16 v22, v12

    neg-int v12, v6

    invoke-static {v15, v12}, Ljava/lang/Math;->max(II)I

    move-result v12

    add-int/lit8 v12, v12, 0x4

    move v14, v15

    move/from16 v23, v19

    :goto_3
    add-int/lit8 v25, p6, -0x4

    invoke-static {v15, v6}, Ljava/lang/Math;->max(II)I

    move-result v26

    sub-int v15, v25, v26

    if-ge v12, v15, :cond_2

    neg-int v15, v4

    move/from16 v25, v1

    const/4 v1, 0x0

    invoke-static {v1, v15}, Ljava/lang/Math;->max(II)I

    move-result v15

    add-int/lit8 v15, v15, 0x4

    shr-int/lit8 v26, v12, 0x1

    and-int/lit8 v26, v26, 0x1

    add-int v15, v15, v26

    :goto_4
    add-int/lit8 v26, v3, -0x4

    invoke-static {v1, v4}, Ljava/lang/Math;->max(II)I

    move-result v28

    sub-int v1, v26, v28

    if-ge v15, v1, :cond_1

    mul-int v1, v12, v3

    add-int/2addr v1, v15

    aget v1, v0, v1

    add-int v26, v12, v6

    mul-int v26, v26, v3

    add-int v26, v26, v15

    add-int v26, v26, v4

    aget v26, p1, v26

    sub-float v1, v1, v26

    mul-float/2addr v1, v1

    add-float v23, v23, v1

    add-int/lit8 v15, v15, 0x2

    add-int/lit8 v14, v14, 0x1

    const/4 v1, 0x0

    goto :goto_4

    :cond_1
    add-int/lit8 v12, v12, 0x2

    move/from16 v1, v25

    const/4 v15, 0x0

    goto :goto_3

    :cond_2
    move/from16 v25, v1

    int-to-float v1, v14

    div-float v23, v23, v1

    mul-int v1, v4, v4

    mul-int v12, v6, v6

    add-int/2addr v1, v12

    int-to-float v1, v1

    const v12, 0x3b03126f    # 0.002f

    mul-float/2addr v1, v12

    add-float v1, v1, v17

    mul-float v23, v23, v1

    cmpg-float v1, v23, v5

    if-gez v1, :cond_3

    move v7, v4

    move v8, v6

    move/from16 v5, v23

    :cond_3
    add-int/lit8 v4, v4, 0x1

    move/from16 v12, v22

    move/from16 v1, v25

    const/4 v14, 0x6

    const/4 v15, 0x0

    goto :goto_2

    :cond_4
    move/from16 v25, v1

    move/from16 v22, v12

    add-int/lit8 v6, v6, 0x1

    const/4 v15, 0x0

    goto/16 :goto_1

    :cond_5
    move/from16 v25, v1

    move/from16 v22, v12

    move v1, v14

    new-array v4, v1, [D

    int-to-double v6, v7

    const/16 v27, 0x0

    aput-wide v6, v4, v27

    const-wide/16 v14, 0x0

    aput-wide v14, v4, v20

    const/4 v12, 0x2

    aput-wide v14, v4, v12

    int-to-double v6, v8

    const/16 v21, 0x3

    aput-wide v6, v4, v21

    aput-wide v14, v4, v18

    aput-wide v14, v4, v22

    add-int/lit8 v1, v3, -0x1

    int-to-float v6, v1

    const/high16 v23, 0x40000000    # 2.0f

    div-float v6, v6, v23

    add-int/lit8 v7, p6, -0x1

    int-to-float v8, v7

    div-float v8, v8, v23

    int-to-float v14, v3

    div-float v14, v23, v14

    move/from16 v26, v12

    move-object v15, v13

    float-to-double v12, v5

    invoke-static {v12, v13}, Ljava/lang/Math;->sqrt(D)D

    new-array v12, v11, [F

    new-array v13, v11, [F

    new-array v5, v11, [F

    move-object/from16 v30, v12

    new-array v12, v11, [F

    move-object/from16 v33, v5

    move-object/from16 v31, v13

    move-object/from16 v32, v15

    move v13, v1

    move-object v5, v4

    move v15, v7

    move v7, v8

    move v8, v14

    const/4 v14, 0x0

    move-object/from16 v1, p1

    move/from16 v4, p6

    :goto_5
    invoke-static/range {v1 .. v8}, LX96Move490;->warp([F[FII[DFFF)V

    move-object/from16 v34, v5

    const/4 v1, 0x0

    const/4 v5, 0x0

    :goto_6
    if-ge v1, v11, :cond_7

    aget v35, v2, v1

    cmpl-float v36, v35, v35

    if-nez v36, :cond_6

    aget v36, v0, v1

    sub-float v36, v36, v35

    aput v36, v30, v1

    rem-int/lit8 v35, v1, 0x7

    if-nez v35, :cond_6

    add-int/lit8 v35, v5, 0x1

    invoke-static/range {v36 .. v36}, Ljava/lang/Math;->abs(F)F

    move-result v36

    aput v36, v12, v5

    move/from16 v5, v35

    :cond_6
    add-int/lit8 v1, v1, 0x1

    goto :goto_6

    :cond_7
    div-int/lit8 v1, v11, 0x15

    if-ge v5, v1, :cond_8

    goto/16 :goto_1b

    :cond_8
    const/4 v1, 0x0

    invoke-static {v12, v1, v5}, Ljava/util/Arrays;->sort([FII)V

    div-int/lit8 v5, v5, 0x2

    aget v1, v12, v5

    const/high16 v5, 0x3fc00000    # 1.5f

    mul-float/2addr v1, v5

    const v5, 0x3727c5ac    # 1.0E-5f

    invoke-static {v1, v5}, Ljava/lang/Math;->max(FF)F

    move-result v1

    const/4 v5, 0x0

    const/16 v35, 0x0

    :goto_7
    if-ge v5, v4, :cond_11

    move/from16 v36, v1

    const/4 v1, 0x0

    :goto_8
    if-ge v1, v3, :cond_10

    if-lez v1, :cond_9

    if-lez v5, :cond_9

    if-ge v1, v13, :cond_9

    if-ge v5, v15, :cond_9

    aget v37, v2, v35

    cmpl-float v37, v37, v37

    if-nez v37, :cond_9

    move/from16 v37, v20

    goto :goto_9

    :cond_9
    const/16 v37, 0x0

    :goto_9
    const/high16 v38, 0x3f000000    # 0.5f

    if-eqz v37, :cond_a

    add-int/lit8 v39, v35, 0x1

    aget v39, v2, v39

    add-int/lit8 v40, v35, -0x1

    aget v40, v2, v40

    sub-float v39, v39, v40

    mul-float v39, v39, v38

    goto :goto_a

    :cond_a
    move/from16 v39, v19

    :goto_a
    if-eqz v37, :cond_b

    add-int v40, v35, v3

    aget v40, v2, v40

    sub-int v41, v35, v3

    aget v41, v2, v41

    sub-float v40, v40, v41

    mul-float v40, v40, v38

    goto :goto_b

    :cond_b
    move/from16 v40, v19

    :goto_b
    if-eqz v37, :cond_c

    cmpl-float v38, v39, v39

    if-nez v38, :cond_c

    cmpl-float v38, v40, v40

    if-eqz v38, :cond_f

    :cond_c
    aget v38, v2, v35

    cmpl-float v38, v38, v38

    if-nez v38, :cond_d

    if-nez v37, :cond_e

    :cond_d
    aput v19, v30, v35

    :cond_e
    move/from16 v39, v19

    move/from16 v40, v39

    :cond_f
    aput v39, v31, v35

    aput v40, v33, v35

    add-int/lit8 v1, v1, 0x1

    add-int/lit8 v35, v35, 0x1

    goto :goto_8

    :cond_10
    add-int/lit8 v5, v5, 0x1

    move/from16 v1, v36

    goto :goto_7

    :cond_11
    move/from16 v36, v1

    const/4 v1, 0x6

    if-ne v14, v1, :cond_26

    const/16 v27, 0x0

    aget-wide v5, v34, v27

    aget-wide v7, v34, v21

    invoke-static {v5, v6, v7, v8}, Ljava/lang/Math;->hypot(DD)D

    move-result-wide v5

    const-wide/high16 v7, 0x4020000000000000L    # 8.0

    cmpl-double v1, v5, v7

    if-gtz v1, :cond_2c

    aget-wide v5, v34, v20

    invoke-static {v5, v6}, Ljava/lang/Math;->abs(D)D

    move-result-wide v5

    aget-wide v7, v34, v26

    invoke-static {v7, v8}, Ljava/lang/Math;->abs(D)D

    move-result-wide v7

    add-double/2addr v5, v7

    aget-wide v7, v34, v18

    invoke-static {v7, v8}, Ljava/lang/Math;->abs(D)D

    move-result-wide v7

    add-double/2addr v5, v7

    aget-wide v7, v34, v22

    invoke-static {v7, v8}, Ljava/lang/Math;->abs(D)D

    move-result-wide v7

    add-double/2addr v5, v7

    const-wide/high16 v7, 0x4018000000000000L    # 6.0

    cmpl-double v1, v5, v7

    if-lez v1, :cond_12

    goto/16 :goto_1b

    :cond_12
    const v1, 0x3e4ccccd    # 0.2f

    mul-float v1, v1, p7

    const/high16 v5, 0x42200000    # 40.0f

    div-float v5, p8, v5

    add-float/2addr v1, v5

    const/high16 v5, 0x42800000    # 64.0f

    div-float v5, p8, v5

    new-array v6, v11, [F

    const/4 v7, 0x0

    const/4 v8, 0x0

    :goto_c
    if-ge v7, v11, :cond_15

    aget v14, p2, v7

    add-float v24, v14, v1

    mul-float v28, v5, v23

    add-float v14, v14, v28

    mul-float v24, v24, v24

    div-float v14, v14, v24

    aput v14, v6, v7

    rem-int/lit8 v24, v7, 0x5

    if-nez v24, :cond_14

    aget v24, v31, v7

    cmpl-float v24, v24, v19

    if-nez v24, :cond_13

    aget v24, v33, v7

    cmpl-float v24, v24, v19

    if-eqz v24, :cond_14

    :cond_13
    add-int/lit8 v24, v8, 0x1

    aget v28, v30, v7

    mul-float v28, v28, v28

    div-float v28, v28, v14

    aput v28, v12, v8

    move/from16 v8, v24

    :cond_14
    add-int/lit8 v7, v7, 0x1

    goto :goto_c

    :cond_15
    div-int/lit8 v1, v11, 0xf

    if-ge v8, v1, :cond_16

    goto/16 :goto_1b

    :cond_16
    const/4 v1, 0x0

    invoke-static {v12, v1, v8}, Ljava/util/Arrays;->sort([FII)V

    div-int/lit8 v8, v8, 0x2

    aget v1, v12, v8

    const v5, 0x3ee8f5c3    # 0.455f

    div-float/2addr v1, v5

    new-array v5, v11, [Z

    const/4 v7, 0x0

    :goto_d
    if-ge v7, v11, :cond_1b

    aget v8, p2, v7

    const/high16 v14, 0x41000000    # 8.0f

    mul-float v14, v14, p7

    cmpl-float v8, v8, v14

    if-gtz v8, :cond_19

    aget v8, p3, v7

    cmpl-float v8, v8, v14

    if-lez v8, :cond_17

    goto :goto_e

    :cond_17
    move/from16 p1, v1

    :cond_18
    move-object/from16 v24, v5

    goto :goto_11

    :cond_19
    :goto_e
    div-int v8, v7, v3

    add-int/lit8 v14, v8, -0x1

    move/from16 p1, v1

    const/4 v1, 0x0

    invoke-static {v1, v14}, Ljava/lang/Math;->max(II)I

    move-result v14

    :goto_f
    add-int/lit8 v1, v8, 0x1

    invoke-static {v15, v1}, Ljava/lang/Math;->min(II)I

    move-result v1

    if-gt v14, v1, :cond_18

    rem-int v1, v7, v3

    move/from16 p8, v1

    add-int/lit8 v1, p8, -0x1

    move-object/from16 v24, v5

    const/4 v5, 0x0

    invoke-static {v5, v1}, Ljava/lang/Math;->max(II)I

    move-result v1

    :goto_10
    add-int/lit8 v5, p8, 0x1

    invoke-static {v13, v5}, Ljava/lang/Math;->min(II)I

    move-result v5

    if-gt v1, v5, :cond_1a

    mul-int v5, v14, v3

    add-int/2addr v5, v1

    aput-boolean v20, v24, v5

    add-int/lit8 v1, v1, 0x1

    goto :goto_10

    :cond_1a
    add-int/lit8 v14, v14, 0x1

    move-object/from16 v5, v24

    const/4 v1, 0x0

    goto :goto_f

    :goto_11
    add-int/lit8 v7, v7, 0x1

    move/from16 v1, p1

    move-object/from16 v5, v24

    goto :goto_d

    :cond_1b
    move/from16 p1, v1

    move-object/from16 v24, v5

    new-array v1, v11, [F

    new-array v5, v11, [F

    new-array v7, v11, [F

    move/from16 v13, v19

    const/4 v8, 0x0

    :goto_12
    const v14, 0x3dcccccd    # 0.1f

    if-ge v8, v11, :cond_1e

    aget-boolean v15, v24, v8

    if-nez v15, :cond_1d

    aget v15, v31, v8

    cmpl-float v15, v15, v19

    if-nez v15, :cond_1c

    aget v15, v33, v8

    cmpl-float v15, v15, v19

    if-eqz v15, :cond_1d

    :cond_1c
    aget v15, v30, v8

    mul-float/2addr v15, v15

    aput v15, v1, v8

    aget v15, v31, v8

    mul-float/2addr v15, v15

    aget v28, v33, v8

    mul-float v28, v28, v28

    add-float v15, v15, v28

    aput v15, v5, v8

    aget v15, v6, v8

    mul-float v15, v15, p1

    aget v28, p4, v8

    mul-float v28, v28, v14

    add-float v15, v15, v28

    aput v15, v7, v8

    aget v14, v1, v8

    add-float/2addr v13, v14

    :cond_1d
    add-int/lit8 v8, v8, 0x1

    goto :goto_12

    :cond_1e
    move/from16 v8, v26

    invoke-static {v1, v3, v4, v8}, LX96Move490;->box([FIII)[F

    move-result-object v1

    invoke-static {v5, v3, v4, v8}, LX96Move490;->box([FIII)[F

    move-result-object v5

    invoke-static {v7, v3, v4, v8}, LX96Move490;->box([FIII)[F

    move-result-object v6

    new-array v7, v11, [Z

    const/4 v8, 0x0

    const/4 v15, 0x0

    :goto_13
    const/high16 v28, 0x42000000    # 32.0f

    if-ge v8, v11, :cond_22

    aget-boolean v29, v24, v8

    if-nez v29, :cond_20

    aget v29, v6, v8

    cmpl-float v30, v29, v19

    if-eqz v30, :cond_20

    aget v30, v2, v8

    cmpl-float v30, v30, v30

    if-nez v30, :cond_20

    aget v30, v1, v8

    const/high16 v31, 0x40800000    # 4.0f

    mul-float v31, v31, v29

    cmpg-float v31, v30, v31

    if-ltz v31, :cond_20

    aget v31, v5, v8

    cmpg-float v33, v31, v29

    if-gez v33, :cond_1f

    goto :goto_14

    :cond_1f
    mul-float v29, v29, v23

    sub-float v30, v30, v29

    move/from16 p1, v14

    div-float v14, v30, v31

    move-object/from16 p2, v5

    move-object/from16 p3, v6

    float-to-double v5, v14

    invoke-static {v5, v6}, Ljava/lang/Math;->sqrt(D)D

    move-result-wide v5

    double-to-float v5, v5

    mul-float v5, v5, v28

    long-to-float v6, v9

    div-float/2addr v5, v6

    const v6, 0x3d3851ec    # 0.045f

    cmpl-float v6, v5, v6

    if-ltz v6, :cond_21

    add-int/lit8 v6, v15, 0x1

    aput v5, v12, v15

    aput-boolean v20, v7, v8

    move v15, v6

    goto :goto_15

    :cond_20
    :goto_14
    move-object/from16 p2, v5

    move-object/from16 p3, v6

    move/from16 p1, v14

    :cond_21
    :goto_15
    add-int/lit8 v8, v8, 0x1

    move/from16 v14, p1

    move-object/from16 v5, p2

    move-object/from16 v6, p3

    goto :goto_13

    :cond_22
    move/from16 p1, v14

    int-to-float v1, v15

    div-float v5, v1, v25

    div-float v13, v13, v25

    const v6, 0x3f19999a    # 0.6f

    mul-float v16, v16, v6

    cmpl-float v6, v13, v16

    if-lez v6, :cond_23

    const v6, 0x3e99999a    # 0.3f

    cmpl-float v6, v5, v6

    if-lez v6, :cond_23

    goto/16 :goto_1b

    :cond_23
    const v6, 0x3ba3d70a    # 0.005f

    mul-float v6, v6, v25

    cmpg-float v6, v1, v6

    if-gez v6, :cond_24

    move/from16 v6, v22

    new-array v0, v6, [F

    const/4 v6, 0x0

    aput v19, v0, v6

    aput v19, v0, v20

    const/16 v26, 0x2

    aput v19, v0, v26

    aput v5, v0, v21

    aput v19, v0, v18

    return-object v0

    :cond_24
    const/4 v6, 0x0

    invoke-static {v12, v6, v15}, Ljava/util/Arrays;->sort([FII)V

    const v6, 0x3f4ccccd    # 0.8f

    mul-float/2addr v6, v1

    float-to-int v6, v6

    aget v6, v12, v6

    invoke-static {v0, v2, v7, v3, v4}, LX96Move490;->again([F[F[ZII)[F

    move-result-object v0

    aget v2, v0, v20

    const v3, 0x3b449ba6    # 0.003f

    mul-float v3, v3, v25

    mul-float v1, v1, p1

    invoke-static {v3, v1}, Ljava/lang/Math;->max(FF)F

    move-result v1

    cmpl-float v1, v2, v1

    if-ltz v1, :cond_25

    const/4 v1, 0x5

    new-array v1, v1, [F

    const/16 v27, 0x0

    aput v19, v1, v27

    aput v17, v1, v20

    aget v0, v0, v27

    mul-float v0, v0, v28

    long-to-float v2, v9

    div-float/2addr v0, v2

    const/16 v26, 0x2

    aput v0, v1, v26

    aput v5, v1, v21

    aput v17, v1, v18

    return-object v1

    :cond_25
    const/4 v1, 0x5

    const/16 v26, 0x2

    const/16 v27, 0x0

    new-array v0, v1, [F

    aput v19, v0, v27

    aput v17, v0, v20

    aput v6, v0, v26

    aput v5, v0, v21

    aput v19, v0, v18

    return-object v0

    :cond_26
    move/from16 v1, v26

    const/16 v27, 0x0

    new-array v5, v1, [I

    const/4 v1, 0x7

    aput v1, v5, v20

    const/16 v24, 0x6

    aput v24, v5, v27

    sget-object v1, Ljava/lang/Double;->TYPE:Ljava/lang/Class;

    invoke-static {v1, v5}, Ljava/lang/reflect/Array;->newInstance(Ljava/lang/Class;[I)Ljava/lang/Object;

    move-result-object v1

    check-cast v1, [[D

    move/from16 v5, v20

    :goto_16
    if-ge v5, v15, :cond_2b

    move/from16 v0, v20

    :goto_17
    if-ge v0, v13, :cond_2a

    mul-int v35, v5, v3

    add-int v35, v35, v0

    move-object/from16 v37, v1

    aget v1, v31, v35

    move-object/from16 v38, v2

    aget v2, v33, v35

    cmpl-float v39, v1, v19

    if-nez v39, :cond_27

    cmpl-float v39, v2, v19

    if-nez v39, :cond_27

    move/from16 v39, v0

    const/16 v26, 0x2

    const/16 v27, 0x0

    goto/16 :goto_1a

    :cond_27
    int-to-float v3, v0

    sub-float/2addr v3, v6

    mul-float/2addr v3, v8

    move/from16 v39, v0

    int-to-float v0, v5

    sub-float/2addr v0, v7

    mul-float/2addr v0, v8

    aget v40, v30, v35

    mul-float v41, v36, v23

    div-float v40, v40, v41

    mul-float v40, v40, v40

    add-float v40, v40, v17

    div-float v40, v17, v40

    move/from16 v41, v0

    mul-float v0, v40, v40

    move/from16 v40, v3

    float-to-double v3, v1

    move/from16 v42, v1

    mul-float v1, v42, v40

    move-wide/from16 v43, v3

    float-to-double v3, v1

    mul-float v1, v42, v41

    move-wide/from16 v45, v3

    float-to-double v3, v1

    move-wide/from16 v47, v3

    float-to-double v3, v2

    mul-float v1, v2, v40

    move/from16 v40, v2

    float-to-double v1, v1

    move-wide/from16 v49, v1

    mul-float v1, v40, v41

    float-to-double v1, v1

    move-wide/from16 v40, v1

    const/4 v1, 0x6

    new-array v2, v1, [D

    const/16 v27, 0x0

    aput-wide v43, v2, v27

    aput-wide v45, v2, v20

    const/16 v26, 0x2

    aput-wide v47, v2, v26

    aput-wide v3, v2, v21

    aput-wide v49, v2, v18

    const/16 v22, 0x5

    aput-wide v40, v2, v22

    move/from16 v3, v27

    :goto_18
    if-ge v3, v1, :cond_29

    move-object v4, v2

    float-to-double v1, v0

    aget-wide v40, v4, v3

    mul-double v1, v1, v40

    move/from16 v40, v0

    move-wide/from16 v41, v1

    move/from16 v0, v27

    const/4 v1, 0x6

    :goto_19
    if-ge v0, v1, :cond_28

    aget-object v2, v37, v3

    aget-wide v43, v2, v0

    aget-wide v45, v4, v0

    mul-double v45, v45, v41

    add-double v43, v43, v45

    aput-wide v43, v2, v0

    add-int/lit8 v0, v0, 0x1

    goto :goto_19

    :cond_28
    aget-object v0, v37, v3

    aget-wide v43, v0, v1

    aget v2, v30, v35

    move/from16 v24, v1

    float-to-double v1, v2

    mul-double v1, v1, v41

    add-double v43, v43, v1

    aput-wide v43, v0, v24

    add-int/lit8 v3, v3, 0x1

    move-object v2, v4

    move/from16 v0, v40

    const/4 v1, 0x6

    goto :goto_18

    :cond_29
    :goto_1a
    add-int/lit8 v0, v39, 0x1

    move/from16 v3, p5

    move/from16 v4, p6

    move-object/from16 v1, v37

    move-object/from16 v2, v38

    goto/16 :goto_17

    :cond_2a
    move-object/from16 v37, v1

    move-object/from16 v38, v2

    const/16 v26, 0x2

    const/16 v27, 0x0

    add-int/lit8 v5, v5, 0x1

    move-object/from16 v0, p0

    move/from16 v3, p5

    move/from16 v4, p6

    goto/16 :goto_16

    :cond_2b
    move-object/from16 v37, v1

    move-object/from16 v38, v2

    const/16 v26, 0x2

    const/16 v27, 0x0

    invoke-static/range {v37 .. v37}, LX96Move490;->solve([[D)[D

    move-result-object v0

    if-nez v0, :cond_2d

    :cond_2c
    :goto_1b
    return-object v32

    :cond_2d
    move/from16 v1, v27

    const-wide/16 v2, 0x0

    :goto_1c
    const/4 v4, 0x6

    if-ge v1, v4, :cond_2e

    aget-wide v35, v34, v1

    aget-wide v39, v0, v1

    add-double v35, v35, v39

    aput-wide v35, v34, v1

    aget-wide v35, v0, v1

    invoke-static/range {v35 .. v36}, Ljava/lang/Math;->abs(D)D

    move-result-wide v4

    invoke-static {v2, v3, v4, v5}, Ljava/lang/Math;->max(DD)D

    move-result-wide v2

    add-int/lit8 v1, v1, 0x1

    goto :goto_1c

    :cond_2e
    const/4 v1, 0x5

    if-ge v14, v1, :cond_2f

    const-wide v4, 0x3f689374bc6a7efaL    # 0.003

    cmpg-double v0, v2, v4

    if-gez v0, :cond_2f

    move v14, v1

    :cond_2f
    add-int/lit8 v14, v14, 0x1

    move-object/from16 v0, p0

    move/from16 v3, p5

    move/from16 v22, v1

    move-object/from16 v5, v34

    move-object/from16 v2, v38

    move/from16 v4, p6

    move-object/from16 v1, p1

    goto/16 :goto_5

    nop

    :array_0
    .array-data 4
        0x0
        -0x40800000    # -1.0f
        0x0
        0x0
        0x0
    .end array-data
.end method

.method private static next(Ljava/nio/ShortBuffer;IIIJ)[F
    .locals 20

    move/from16 v0, p2

    div-int/lit8 v5, v0, 0x20

    div-int/lit8 v6, p3, 0x20

    mul-int v11, v5, v6

    mul-int/lit8 v1, v5, 0x2

    mul-int/lit8 v2, v6, 0x2

    move-object/from16 v3, p0

    move/from16 v4, p1

    invoke-static {v3, v4, v0, v1, v2}, LX96Move490;->cells(Ljava/nio/ShortBuffer;IIII)[F

    move-result-object v0

    invoke-static {v0, v5, v6}, LX96Move490;->half([FII)[F

    move-result-object v2

    add-int/lit8 v1, v11, 0x4

    div-int/lit8 v1, v1, 0x5

    new-array v3, v1, [F

    const/4 v4, 0x0

    aget v7, v2, v4

    move v8, v4

    :goto_0
    if-ge v8, v11, :cond_1

    aget v9, v2, v8

    invoke-static {v7, v9}, Ljava/lang/Math;->min(FF)F

    move-result v7

    rem-int/lit8 v9, v8, 0x5

    if-nez v9, :cond_0

    div-int/lit8 v9, v8, 0x5

    aget v10, v2, v8

    aput v10, v3, v9

    :cond_0
    add-int/lit8 v8, v8, 0x1

    goto :goto_0

    :cond_1
    invoke-static {v3}, Ljava/util/Arrays;->sort([F)V

    const v8, 0x44778000    # 990.0f

    cmpl-float v8, v7, v8

    const/high16 v9, 0x42800000    # 64.0f

    if-lez v8, :cond_2

    const/high16 v7, 0x44800000    # 1024.0f

    :goto_1
    move v8, v7

    goto :goto_2

    :cond_2
    const/high16 v8, 0x437a0000    # 250.0f

    cmpl-float v7, v7, v8

    if-lez v7, :cond_3

    const/high16 v7, 0x43800000    # 256.0f

    goto :goto_1

    :cond_3
    move v8, v9

    :goto_2
    div-int/lit8 v1, v1, 0x2

    aget v1, v3, v1

    sub-float/2addr v1, v8

    div-float v3, v8, v9

    invoke-static {v1, v3}, Ljava/lang/Math;->max(FF)F

    move-result v7

    const v1, 0x3e4ccccd    # 0.2f

    mul-float/2addr v1, v7

    const/high16 v3, 0x42200000    # 40.0f

    div-float v3, v8, v3

    add-float/2addr v1, v3

    move v3, v4

    :goto_3
    const/4 v9, 0x0

    if-ge v3, v11, :cond_4

    aget v10, v2, v3

    sub-float/2addr v10, v8

    invoke-static {v9, v10}, Ljava/lang/Math;->max(FF)F

    move-result v9

    aput v9, v2, v3

    add-int/lit8 v3, v3, 0x1

    goto :goto_3

    :cond_4
    move v3, v4

    :goto_4
    array-length v10, v0

    if-ge v3, v10, :cond_5

    aget v10, v0, v3

    sub-float/2addr v10, v8

    invoke-static {v9, v10}, Ljava/lang/Math;->max(FF)F

    move-result v10

    add-float/2addr v10, v1

    float-to-double v12, v10

    invoke-static {v12, v13}, Ljava/lang/Math;->log(D)D

    move-result-wide v12

    double-to-float v10, v12

    aput v10, v0, v3

    add-int/lit8 v3, v3, 0x1

    goto :goto_4

    :cond_5
    invoke-static {v0, v5, v6}, LX96Move490;->half([FII)[F

    move-result-object v1

    invoke-static {v0, v1, v5, v6}, LX96Move490;->rest([F[FII)[F

    move-result-object v12

    const/4 v0, 0x4

    invoke-static {v1, v5, v6, v0}, LX96Move490;->box([FIII)[F

    move-result-object v0

    move-object v3, v0

    move-object v0, v1

    sget-object v1, LX96Move490;->map:[F

    move-object v9, v3

    sget-object v3, LX96Move490;->light:[F

    sget-object v10, LX96Move490;->detail:[F

    move v13, v4

    :goto_5
    if-ge v13, v11, :cond_6

    aget v14, v0, v13

    aget v15, v9, v13

    sub-float/2addr v14, v15

    aput v14, v0, v13

    add-int/lit8 v13, v13, 0x1

    goto :goto_5

    :cond_6
    sget-wide v13, LX96Move490;->ts:J

    sub-long v13, p4, v13

    const-wide/32 v15, 0xf4240

    div-long/2addr v13, v15

    const-wide/16 v15, 0x3c

    if-eqz v1, :cond_7

    array-length v9, v1

    if-ne v9, v11, :cond_7

    sget v9, LX96Move490;->gw:I

    if-ne v9, v5, :cond_7

    cmp-long v9, v13, v15

    if-ltz v9, :cond_7

    const-wide/16 v17, 0x1c2

    cmp-long v9, v13, v17

    if-gtz v9, :cond_7

    const/4 v9, 0x1

    goto :goto_6

    :cond_7
    move v9, v4

    :goto_6
    const/16 v17, 0x0

    if-eqz v1, :cond_8

    const-wide/16 v18, 0x0

    cmp-long v18, v13, v18

    if-ltz v18, :cond_8

    cmp-long v15, v13, v15

    if-gez v15, :cond_8

    return-object v17

    :cond_8
    sput-object v0, LX96Move490;->map:[F

    sput-object v2, LX96Move490;->light:[F

    sput-object v12, LX96Move490;->detail:[F

    sput v5, LX96Move490;->gw:I

    sput v6, LX96Move490;->gh:I

    sput-wide p4, LX96Move490;->ts:J

    if-nez v9, :cond_9

    new-array v0, v4, [[F

    sput-object v0, LX96Move490;->seen:[[F

    return-object v17

    :cond_9
    :goto_7
    if-ge v4, v11, :cond_a

    aget v9, v10, v4

    aget v15, v12, v4

    add-float/2addr v9, v15

    aput v9, v10, v4

    add-int/lit8 v4, v4, 0x1

    goto :goto_7

    :cond_a
    move-object v4, v10

    move-wide v9, v13

    invoke-static/range {v0 .. v10}, LX96Move490;->moved([F[F[F[F[FIIFFJ)[F

    move-result-object v0

    return-object v0
.end method

.method static declared-synchronized noisy(Ljava/lang/Object;)Ljava/lang/Object;
    .locals 8

    const-string v0, "X96_491 noise reduction as for viewfinder ISO "

    const-class v1, LX96Move490;

    monitor-enter v1

    :try_start_0
    instance-of v2, p0, Ljava/lang/Integer;

    if-eqz v2, :cond_2

    sget-object v2, LX96Move490;->s1:Ljava/lang/Object;

    sget-object v3, LX96Move490;->s0:Ljava/lang/Object;

    if-eq v2, v3, :cond_2

    invoke-static {}, LX96Move490;->now()J

    move-result-wide v2

    sget-wide v4, LX96Move490;->at:J

    sub-long/2addr v2, v4

    const-wide/16 v4, 0x320

    cmp-long v2, v2, v4

    if-lez v2, :cond_0

    goto :goto_0

    :cond_0
    move-object v2, p0

    check-cast v2, Ljava/lang/Integer;

    invoke-virtual {v2}, Ljava/lang/Integer;->intValue()I

    move-result v2

    int-to-double v3, v2

    sget-object v5, LX96Move490;->s1:Ljava/lang/Object;

    check-cast v5, Ljava/lang/Integer;

    invoke-virtual {v5}, Ljava/lang/Integer;->intValue()I

    move-result v5

    int-to-double v5, v5

    mul-double/2addr v3, v5

    sget-object v5, LX96Move490;->s0:Ljava/lang/Object;

    check-cast v5, Ljava/lang/Integer;

    invoke-virtual {v5}, Ljava/lang/Integer;->intValue()I

    move-result v5

    int-to-double v5, v5

    div-double/2addr v3, v5

    invoke-static {v3, v4}, Ljava/lang/Math;->rint(D)D

    move-result-wide v3

    const-wide/high16 v5, 0x40d9000000000000L    # 25600.0

    invoke-static {v5, v6, v3, v4}, Ljava/lang/Math;->min(DD)D

    move-result-wide v3

    double-to-int v3, v3

    sget-wide v4, LX96Move490;->told:J

    sget-wide v6, LX96Move490;->at:J

    cmp-long v4, v4, v6

    if-eqz v4, :cond_1

    sput-wide v6, LX96Move490;->told:J

    new-instance v4, Ljava/lang/StringBuilder;

    invoke-direct {v4, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v4, v3}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " (it shows "

    invoke-virtual {v4, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v2}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, "): each frame of this photo has other light than usual"

    invoke-virtual {v4, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_1
    invoke-static {v3}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object p0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    monitor-exit v1

    return-object p0

    :cond_2
    :goto_0
    monitor-exit v1

    return-object p0

    :catchall_0
    monitor-exit v1

    return-object p0
.end method

.method private static now()J
    .locals 2

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v0

    return-wide v0
.end method

.method private static off()Z
    .locals 1

    const-string v0, "x96_motion490_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    return v0
.end method

.method private static rest([F[FII)[F
    .locals 14

    mul-int v0, p2, p3

    new-array v0, v0, [F

    mul-int/lit8 v1, p2, 0x2

    const/4 v2, 0x0

    move v3, v2

    :goto_0
    mul-int/lit8 v4, p3, 0x2

    if-ge v3, v4, :cond_1

    move v4, v2

    :goto_1
    if-ge v4, v1, :cond_0

    int-to-float v5, v4

    const/high16 v6, 0x40000000    # 2.0f

    div-float/2addr v5, v6

    const/high16 v7, 0x3e800000    # 0.25f

    sub-float/2addr v5, v7

    int-to-float v8, v3

    div-float/2addr v8, v6

    sub-float/2addr v8, v7

    add-int/lit8 v6, p2, -0x2

    float-to-double v9, v5

    invoke-static {v9, v10}, Ljava/lang/Math;->floor(D)D

    move-result-wide v9

    double-to-int v9, v9

    invoke-static {v6, v9}, Ljava/lang/Math;->min(II)I

    move-result v6

    invoke-static {v2, v6}, Ljava/lang/Math;->max(II)I

    move-result v6

    add-int/lit8 v9, p3, -0x2

    float-to-double v10, v8

    invoke-static {v10, v11}, Ljava/lang/Math;->floor(D)D

    move-result-wide v10

    double-to-int v10, v10

    invoke-static {v9, v10}, Ljava/lang/Math;->min(II)I

    move-result v9

    invoke-static {v2, v9}, Ljava/lang/Math;->max(II)I

    move-result v9

    mul-int v10, v9, p2

    add-int/2addr v10, v6

    int-to-float v6, v6

    sub-float/2addr v5, v6

    int-to-float v6, v9

    sub-float/2addr v8, v6

    mul-int v6, v3, v1

    add-int/2addr v6, v4

    aget v6, p0, v6

    const/high16 v9, 0x3f800000    # 1.0f

    sub-float v11, v9, v8

    sub-float/2addr v9, v5

    aget v12, p1, v10

    mul-float/2addr v12, v9

    add-int/lit8 v13, v10, 0x1

    aget v13, p1, v13

    mul-float/2addr v13, v5

    add-float/2addr v12, v13

    mul-float/2addr v11, v12

    add-int v10, v10, p2

    aget v12, p1, v10

    mul-float/2addr v9, v12

    add-int/lit8 v10, v10, 0x1

    aget v10, p1, v10

    mul-float/2addr v5, v10

    add-float/2addr v9, v5

    mul-float/2addr v8, v9

    add-float/2addr v11, v8

    sub-float/2addr v6, v11

    shr-int/lit8 v5, v3, 0x1

    mul-int v5, v5, p2

    shr-int/lit8 v8, v4, 0x1

    add-int/2addr v5, v8

    aget v8, v0, v5

    mul-float/2addr v7, v6

    mul-float/2addr v7, v6

    add-float/2addr v8, v7

    aput v8, v0, v5

    add-int/lit8 v4, v4, 0x1

    goto :goto_1

    :cond_0
    add-int/lit8 v3, v3, 0x1

    goto :goto_0

    :cond_1
    return-object v0
.end method

.method static scene([[FJ)[F
    .locals 19

    move-object/from16 v0, p0

    const/4 v3, 0x0

    const/4 v4, 0x0

    const/4 v5, 0x0

    const/4 v6, 0x0

    const/4 v7, 0x0

    const/4 v8, 0x0

    const/4 v9, 0x0

    :goto_0
    array-length v10, v0

    const/4 v11, 0x3

    const/4 v12, 0x2

    const/4 v13, 0x4

    const/4 v14, 0x1

    if-ge v3, v10, :cond_3

    move-wide/from16 v1, p1

    const/4 v15, 0x0

    const/16 v16, 0x0

    long-to-float v10, v1

    aget-object v17, v0, v3

    aget v18, v17, v16

    sub-float v10, v10, v18

    const v18, 0x44a28000    # 1300.0f

    cmpg-float v10, v10, v18

    if-gez v10, :cond_4

    aget v10, v17, v14

    cmpl-float v14, v10, v15

    if-lez v14, :cond_1

    if-ge v3, v13, :cond_1

    add-int/lit8 v4, v4, 0x1

    aget v10, v17, v11

    invoke-static {v9, v10}, Ljava/lang/Math;->max(FF)F

    move-result v9

    aget-object v10, v0, v3

    aget v11, v10, v13

    cmpl-float v11, v11, v15

    if-lez v11, :cond_0

    add-int/lit8 v6, v6, 0x1

    aget v10, v10, v12

    invoke-static {v7, v10}, Ljava/lang/Math;->max(FF)F

    move-result v7

    goto :goto_1

    :cond_0
    aget v10, v10, v12

    invoke-static {v8, v10}, Ljava/lang/Math;->max(FF)F

    move-result v8

    goto :goto_1

    :cond_1
    cmpl-float v10, v10, v15

    if-nez v10, :cond_2

    add-int/lit8 v5, v5, 0x1

    :cond_2
    :goto_1
    add-int/lit8 v3, v3, 0x1

    goto :goto_0

    :cond_3
    const/4 v15, 0x0

    const/16 v16, 0x0

    :cond_4
    if-lez v3, :cond_8

    aget-object v0, v0, v16

    aget v0, v0, v14

    cmpl-float v0, v0, v15

    if-gtz v0, :cond_5

    if-le v4, v14, :cond_8

    :cond_5
    if-le v6, v14, :cond_6

    goto :goto_2

    :cond_6
    invoke-static {v8, v7}, Ljava/lang/Math;->max(FF)F

    move-result v7

    :goto_2
    const/high16 v0, 0x3f800000    # 1.0f

    if-le v6, v14, :cond_7

    move v2, v0

    goto :goto_3

    :cond_7
    move v2, v15

    :goto_3
    new-array v1, v13, [F

    aput v0, v1, v16

    aput v7, v1, v14

    aput v9, v1, v12

    aput v2, v1, v11

    return-object v1

    :cond_8
    const/4 v0, 0x5

    if-lt v3, v0, :cond_9

    if-ne v5, v3, :cond_9

    move v0, v15

    goto :goto_4

    :cond_9
    const/high16 v0, -0x40800000    # -1.0f

    :goto_4
    new-array v1, v13, [F

    aput v0, v1, v16

    aput v15, v1, v14

    aput v15, v1, v12

    aput v15, v1, v11

    return-object v1
.end method

.method private static solve([[D)[D
    .locals 13

    array-length v0, p0

    const/4 v1, 0x0

    move v2, v1

    :goto_0
    if-ge v2, v0, :cond_0

    aget-object v3, p0, v2

    aget-wide v4, v3, v2

    const-wide v6, 0x3ff00068db8bac71L    # 1.0001

    mul-double/2addr v4, v6

    aput-wide v4, v3, v2

    add-int/lit8 v2, v2, 0x1

    goto :goto_0

    :cond_0
    move v2, v1

    :goto_1
    if-ge v2, v0, :cond_6

    add-int/lit8 v3, v2, 0x1

    move v5, v2

    move v4, v3

    :goto_2
    if-ge v4, v0, :cond_2

    aget-object v6, p0, v4

    aget-wide v6, v6, v2

    invoke-static {v6, v7}, Ljava/lang/Math;->abs(D)D

    move-result-wide v6

    aget-object v8, p0, v5

    aget-wide v8, v8, v2

    invoke-static {v8, v9}, Ljava/lang/Math;->abs(D)D

    move-result-wide v8

    cmpl-double v6, v6, v8

    if-lez v6, :cond_1

    move v5, v4

    :cond_1
    add-int/lit8 v4, v4, 0x1

    goto :goto_2

    :cond_2
    aget-object v4, p0, v2

    aget-object v6, p0, v5

    aput-object v6, p0, v2

    aput-object v4, p0, v5

    aget-object v4, p0, v2

    aget-wide v4, v4, v2

    invoke-static {v4, v5}, Ljava/lang/Math;->abs(D)D

    move-result-wide v4

    const-wide v6, 0x3d719799812dea11L    # 1.0E-12

    cmpg-double v4, v4, v6

    if-gez v4, :cond_3

    const/4 p0, 0x0

    return-object p0

    :cond_3
    move v4, v1

    :goto_3
    if-ge v4, v0, :cond_5

    if-eq v4, v2, :cond_4

    aget-object v5, p0, v4

    aget-wide v5, v5, v2

    aget-object v7, p0, v2

    aget-wide v7, v7, v2

    div-double/2addr v5, v7

    move v7, v2

    :goto_4
    if-gt v7, v0, :cond_4

    aget-object v8, p0, v4

    aget-wide v9, v8, v7

    aget-object v11, p0, v2

    aget-wide v11, v11, v7

    mul-double/2addr v11, v5

    sub-double/2addr v9, v11

    aput-wide v9, v8, v7

    add-int/lit8 v7, v7, 0x1

    goto :goto_4

    :cond_4
    add-int/lit8 v4, v4, 0x1

    goto :goto_3

    :cond_5
    move v2, v3

    goto :goto_1

    :cond_6
    new-array v2, v0, [D

    :goto_5
    if-ge v1, v0, :cond_7

    aget-object v3, p0, v1

    aget-wide v4, v3, v0

    aget-wide v6, v3, v1

    div-double/2addr v4, v6

    aput-wide v4, v2, v1

    add-int/lit8 v1, v1, 0x1

    goto :goto_5

    :cond_7
    return-object v2
.end method

.method private static warp([F[FII[DFFF)V
    .locals 17

    move/from16 v0, p2

    move/from16 v1, p3

    const/4 v2, 0x0

    move v3, v2

    move v4, v3

    :goto_0
    if-ge v3, v1, :cond_3

    move v5, v2

    :goto_1
    if-ge v5, v0, :cond_2

    int-to-float v6, v5

    sub-float v6, v6, p5

    mul-float v6, v6, p7

    int-to-float v7, v3

    sub-float v7, v7, p6

    mul-float v7, v7, p7

    int-to-double v8, v5

    aget-wide v10, p4, v2

    add-double/2addr v8, v10

    const/4 v10, 0x1

    aget-wide v11, p4, v10

    float-to-double v13, v6

    mul-double/2addr v11, v13

    add-double/2addr v8, v11

    const/4 v6, 0x2

    aget-wide v11, p4, v6

    float-to-double v6, v7

    mul-double/2addr v11, v6

    add-double/2addr v8, v11

    double-to-float v8, v8

    int-to-double v11, v3

    const/4 v9, 0x3

    aget-wide v15, p4, v9

    add-double/2addr v11, v15

    const/4 v9, 0x4

    aget-wide v15, p4, v9

    mul-double/2addr v15, v13

    add-double/2addr v11, v15

    const/4 v13, 0x5

    aget-wide v13, p4, v13

    mul-double/2addr v13, v6

    add-double/2addr v11, v13

    double-to-float v6, v11

    if-lt v5, v9, :cond_1

    if-lt v3, v9, :cond_1

    add-int/lit8 v7, v0, -0x4

    if-ge v5, v7, :cond_1

    add-int/lit8 v7, v1, -0x4

    if-ge v3, v7, :cond_1

    const/high16 v7, 0x40800000    # 4.0f

    cmpl-float v9, v8, v7

    if-ltz v9, :cond_1

    cmpl-float v7, v6, v7

    if-ltz v7, :cond_1

    add-int/lit8 v7, v0, -0x5

    int-to-float v7, v7

    cmpg-float v7, v8, v7

    if-gtz v7, :cond_1

    add-int/lit8 v7, v1, -0x5

    int-to-float v7, v7

    cmpg-float v7, v6, v7

    if-lez v7, :cond_0

    goto :goto_2

    :cond_0
    float-to-int v7, v8

    add-int/lit8 v9, v0, -0x2

    invoke-static {v7, v9}, Ljava/lang/Math;->min(II)I

    move-result v7

    float-to-int v9, v6

    add-int/lit8 v11, v1, -0x2

    invoke-static {v9, v11}, Ljava/lang/Math;->min(II)I

    move-result v9

    mul-int v11, v9, v0

    add-int/2addr v11, v7

    int-to-float v7, v7

    sub-float/2addr v8, v7

    int-to-float v7, v9

    sub-float/2addr v6, v7

    const/high16 v7, 0x3f800000    # 1.0f

    sub-float v9, v7, v6

    sub-float/2addr v7, v8

    aget v12, p0, v11

    mul-float/2addr v12, v7

    add-int/lit8 v13, v11, 0x1

    aget v13, p0, v13

    mul-float/2addr v13, v8

    add-float/2addr v12, v13

    mul-float/2addr v9, v12

    add-int/2addr v11, v0

    aget v12, p0, v11

    mul-float/2addr v7, v12

    add-int/2addr v11, v10

    aget v10, p0, v11

    mul-float/2addr v8, v10

    add-float/2addr v7, v8

    mul-float/2addr v6, v7

    add-float/2addr v9, v6

    aput v9, p1, v4

    goto :goto_3

    :cond_1
    :goto_2
    const/high16 v6, 0x7fc00000    # Float.NaN

    aput v6, p1, v4

    :goto_3
    add-int/lit8 v5, v5, 0x1

    add-int/lit8 v4, v4, 0x1

    goto/16 :goto_1

    :cond_2
    add-int/lit8 v3, v3, 0x1

    goto/16 :goto_0

    :cond_3
    return-void
.end method

.method private static declared-synchronized work(Ljava/lang/Object;Ljava/lang/Object;)V
    .locals 21

    move-object/from16 v1, p0

    move-object/from16 v2, p1

    const-string v0, " -> "

    const-string v3, "X96_490 "

    const-string v4, "X96_490 shutter stays: "

    const-class v5, LX96Move490;

    monitor-enter v5

    :try_start_0
    invoke-static {}, LX96Move490;->now()J

    move-result-wide v6

    sget-object v8, LX96Move490;->t0:Ljava/lang/Object;

    if-eqz v8, :cond_0

    invoke-virtual {v1, v8}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z

    move-result v8

    if-eqz v8, :cond_0

    sget-object v8, LX96Move490;->s0:Ljava/lang/Object;

    invoke-virtual {v2, v8}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z

    move-result v8

    if-eqz v8, :cond_0

    sget-wide v8, LX96Move490;->at:J

    sub-long v8, v6, v8

    const-wide/16 v10, 0x320

    cmp-long v8, v8, v10

    if-gez v8, :cond_0

    sput-object v1, LX96Move490;->t0:Ljava/lang/Object;

    sput-object v2, LX96Move490;->s0:Ljava/lang/Object;
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_1

    monitor-exit v5

    return-void

    :cond_0
    :try_start_1
    sput-object v1, LX96Move490;->t1:Ljava/lang/Object;

    sput-object v1, LX96Move490;->t0:Ljava/lang/Object;

    sput-object v2, LX96Move490;->s1:Ljava/lang/Object;

    sput-object v2, LX96Move490;->s0:Ljava/lang/Object;

    sput-wide v6, LX96Move490;->at:J
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_1

    :try_start_2
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v8

    sget v9, Lmod/what_now;->GetMode:I

    invoke-static {}, Lacquire;->on()Z

    move-result v10

    if-eqz v10, :cond_f

    const/4 v10, 0x1

    if-eqz v9, :cond_1

    if-eq v9, v10, :cond_1

    const/4 v11, 0x7

    if-ne v9, v11, :cond_f

    :cond_1
    const-string v9, "X96MANUALNS"

    invoke-interface {v8, v9}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v9

    if-nez v9, :cond_f

    invoke-static {}, Lacquire;->vt468()J

    move-result-wide v11

    const-wide/32 v13, 0x59682f00

    cmp-long v9, v11, v13

    if-lez v9, :cond_f

    invoke-static {}, LX96Move490;->off()Z

    move-result v9

    if-eqz v9, :cond_2

    goto/16 :goto_9

    :cond_2
    move-object v9, v1

    check-cast v9, Ljava/lang/Long;

    invoke-virtual {v9}, Ljava/lang/Long;->longValue()J

    move-result-wide v11

    move-object v9, v2

    check-cast v9, Ljava/lang/Integer;

    invoke-virtual {v9}, Ljava/lang/Integer;->intValue()I

    move-result v13

    const-string v9, "X96ID"

    invoke-interface {v8, v9}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v9

    invoke-static {v8}, LX96Move490;->blink(Ljava/util/Map;)D

    move-result-wide v16

    sget-object v14, LX96Move490;->seen:[[F

    sget-wide v18, LX96Move490;->T0:J

    sub-long v6, v6, v18

    invoke-static {v14, v6, v7}, LX96Move490;->scene([[FJ)[F

    move-result-object v14

    const/4 v6, 0x0

    aget v7, v14, v6

    const/16 v19, 0x0

    cmpl-float v7, v7, v19

    if-nez v7, :cond_3

    invoke-static {v8}, LX96Move490;->lies(Ljava/util/Map;)Z

    move-result v7

    if-eqz v7, :cond_3

    move v15, v10

    goto :goto_0

    :cond_3
    move v15, v6

    :goto_0
    const-string v7, "9"

    invoke-virtual {v7, v9}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v7

    if-nez v7, :cond_5

    const-string v7, "9"

    move/from16 v20, v6

    const-string v6, "X96CAM"

    invoke-interface {v8, v6}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v6

    invoke-virtual {v7, v6}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v6

    if-eqz v6, :cond_4

    goto :goto_1

    :cond_4
    move/from16 v6, v20

    goto :goto_2

    :cond_5
    move/from16 v20, v6

    :goto_1
    move v6, v10

    :goto_2
    if-eqz v6, :cond_6

    aget v7, v14, v20

    cmpl-float v7, v7, v19

    if-nez v7, :cond_6

    if-nez v15, :cond_6

    move-wide v6, v11

    goto :goto_5

    :cond_6
    if-nez v6, :cond_8

    const-string v6, "5"

    invoke-virtual {v6, v9}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v6

    if-eqz v6, :cond_7

    goto :goto_3

    :cond_7
    const/16 v6, 0x640

    goto :goto_4

    :cond_8
    :goto_3
    const/16 v6, 0xc80

    :goto_4
    move/from16 v18, v6

    invoke-static/range {v11 .. v18}, LX96Move490;->choose(JI[FZDI)J

    move-result-wide v6

    :goto_5
    aget v8, v14, v20

    cmpg-float v9, v8, v19

    if-gez v9, :cond_9

    const-string v8, "not known if something moves"

    goto :goto_7

    :cond_9
    cmpl-float v8, v8, v19

    if-lez v8, :cond_b

    sget-object v8, Ljava/util/Locale;->US:Ljava/util/Locale;

    const/4 v9, 0x3

    aget v9, v14, v9

    cmpl-float v9, v9, v19

    if-lez v9, :cond_a

    const-string v9, "movement in the viewfinder, %.0f px in 100 ms, on %.1f %% of the picture"

    goto :goto_6

    :cond_a
    const-string v9, "something changes in the viewfinder (%.0f), on %.1f %% of the picture"

    :goto_6
    aget v10, v14, v10

    const/high16 v15, 0x42c80000    # 100.0f

    mul-float/2addr v10, v15

    invoke-static {v10}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v10

    const/16 v16, 0x2

    aget v14, v14, v16

    mul-float/2addr v14, v15

    invoke-static {v14}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v14

    filled-new-array {v10, v14}, [Ljava/lang/Object;

    move-result-object v10

    invoke-static {v8, v9, v10}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v8

    goto :goto_7

    :cond_b
    if-eqz v15, :cond_c

    const-string v8, "nothing moves, the phone lies still"

    goto :goto_7

    :cond_c
    const-string v8, "nothing moves"

    :goto_7
    cmp-long v9, v6, v11

    if-eqz v9, :cond_d

    invoke-static {v6, v7}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v10

    sput-object v10, LX96Move490;->t1:Ljava/lang/Object;

    long-to-double v14, v11

    int-to-double v1, v13

    mul-double/2addr v14, v1

    long-to-double v1, v6

    div-double/2addr v14, v1

    invoke-static {v14, v15}, Ljava/lang/Math;->rint(D)D

    move-result-wide v1

    double-to-int v1, v1

    invoke-static {v1}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v1

    sput-object v1, LX96Move490;->s1:Ljava/lang/Object;

    :cond_d
    if-nez v9, :cond_e

    const-string v0, " stay"

    goto :goto_8

    :cond_e
    sget-object v1, LX96Move490;->t1:Ljava/lang/Object;

    invoke-static {v1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v1

    sget-object v2, LX96Move490;->s1:Ljava/lang/Object;

    invoke-static {v2}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v2

    new-instance v6, Ljava/lang/StringBuilder;

    invoke-direct {v6, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v6, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, " ns ISO "

    invoke-virtual {v6, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    :goto_8
    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v8}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v2, ": "

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v11, v12}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v2, " ns ISO "

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v13}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_0

    goto :goto_a

    :cond_f
    :goto_9
    monitor-exit v5

    return-void

    :catchall_0
    move-exception v0

    :try_start_3
    sput-object p0, LX96Move490;->t1:Ljava/lang/Object;

    sput-object p1, LX96Move490;->s1:Ljava/lang/Object;

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1, v4}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_1

    :goto_a
    monitor-exit v5

    return-void

    :catchall_1
    move-exception v0

    :try_start_4
    monitor-exit v5
    :try_end_4
    .catchall {:try_start_4 .. :try_end_4} :catchall_1

    throw v0
.end method
