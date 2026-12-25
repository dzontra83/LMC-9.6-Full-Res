.class final LX96Merge478$Frame;
.super Ljava/lang/Object;
.source "X96Merge478.java"


# annotations
.annotation system Ldalvik/annotation/EnclosingClass;
    value = LX96Merge478;
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x18
    name = "Frame"
.end annotation


# instance fields
.field final H:I

.field final W:I

.field final count:D

.field final cx:D

.field final cy:D

.field final cz:D

.field final dots:Z

.field final fx:D

.field final fy:D

.field final light:F

.field ph:[D

.field final s:I

.field sum:[D

.field final tex:[I

.field final trust:D

.field wild:[F


# direct methods
.method constructor <init>(IDDDDDDZ)V
    .locals 16

    const/high16 v15, 0x3f800000    # 1.0f

    move-object/from16 v0, p0

    move/from16 v1, p1

    move-wide/from16 v2, p2

    move-wide/from16 v4, p4

    move-wide/from16 v6, p6

    move-wide/from16 v8, p8

    move-wide/from16 v10, p10

    move-wide/from16 v12, p12

    move/from16 v14, p14

    invoke-direct/range {v0 .. v15}, LX96Merge478$Frame;-><init>(IDDDDDDZF)V

    return-void
.end method

.method constructor <init>(IDDDDDDZF)V
    .locals 13

    move/from16 v0, p15

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    const/4 v1, 0x4

    new-array v1, v1, [I

    iput-object v1, p0, LX96Merge478$Frame;->tex:[I

    iput p1, p0, LX96Merge478$Frame;->s:I

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetTEX()[[I

    move-result-object v1

    aget-object v1, v1, p1

    const/4 v2, 0x0

    aget v1, v1, v2

    const/4 v3, 0x2

    mul-int/2addr v1, v3

    iput v1, p0, LX96Merge478$Frame;->W:I

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetTEX()[[I

    move-result-object v4

    aget-object v4, v4, p1

    const/4 v5, 0x1

    aget v4, v4, v5

    mul-int/2addr v4, v3

    iput v4, p0, LX96Merge478$Frame;->H:I

    int-to-double v6, v1

    div-double v6, p2, v6

    invoke-static {v6, v7}, LX96Merge478$Frame;->half(D)D

    move-result-wide v6

    iput-wide v6, p0, LX96Merge478$Frame;->fx:D

    int-to-double v6, v4

    div-double v6, p4, v6

    invoke-static {v6, v7}, LX96Merge478$Frame;->half(D)D

    move-result-wide v6

    iput-wide v6, p0, LX96Merge478$Frame;->fy:D

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetRG()[F

    move-result-object v1

    aget v1, v1, v2

    float-to-double v6, v1

    sub-double v6, p6, v6

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetRG()[F

    move-result-object v1

    aget v1, v1, v5

    float-to-double v8, v1

    div-double/2addr v6, v8

    invoke-static {v6, v7}, LX96Merge478$Frame;->ten(D)D

    move-result-wide v6

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetRG()[F

    move-result-object v1

    aget v1, v1, v5

    float-to-double v8, v1

    mul-double/2addr v6, v8

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetRG()[F

    move-result-object v1

    aget v1, v1, v2

    float-to-double v8, v1

    add-double/2addr v6, v8

    iput-wide v6, p0, LX96Merge478$Frame;->cx:D

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetRG()[F

    move-result-object v1

    aget v1, v1, v3

    float-to-double v6, v1

    sub-double v6, p8, v6

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetRG()[F

    move-result-object v1

    const/4 v4, 0x3

    aget v1, v1, v4

    float-to-double v8, v1

    div-double/2addr v6, v8

    invoke-static {v6, v7}, LX96Merge478$Frame;->ten(D)D

    move-result-wide v6

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetRG()[F

    move-result-object v1

    aget v1, v1, v4

    float-to-double v8, v1

    mul-double/2addr v6, v8

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetRG()[F

    move-result-object v1

    aget v1, v1, v3

    float-to-double v8, v1

    add-double/2addr v6, v8

    iput-wide v6, p0, LX96Merge478$Frame;->cy:D

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetBZ()[F

    move-result-object v1

    aget v1, v1, v2

    float-to-double v6, v1

    sub-double v6, p10, v6

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetBZ()[F

    move-result-object v1

    aget v1, v1, v5

    float-to-double v8, v1

    div-double/2addr v6, v8

    invoke-static {v6, v7}, LX96Merge478$Frame;->ten(D)D

    move-result-wide v6

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetBZ()[F

    move-result-object v1

    aget v1, v1, v5

    float-to-double v8, v1

    mul-double/2addr v6, v8

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetBZ()[F

    move-result-object v1

    aget v1, v1, v2

    float-to-double v8, v1

    add-double/2addr v6, v8

    iput-wide v6, p0, LX96Merge478$Frame;->cz:D

    invoke-static/range {p12 .. p13}, LX96Merge478$Frame;->half(D)D

    move-result-wide v6

    iput-wide v6, p0, LX96Merge478$Frame;->trust:D

    move/from16 v1, p14

    iput-boolean v1, p0, LX96Merge478$Frame;->dots:Z

    iput v0, p0, LX96Merge478$Frame;->light:F

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetGAIN()[F

    move-result-object v1

    aget v1, v1, v5

    mul-float/2addr v1, v0

    float-to-double v0, v1

    const-wide v6, 0x3f46f0068db8bac7L    # 7.0E-4

    cmpg-double v3, v0, v6

    const-wide/high16 v6, 0x3ff0000000000000L    # 1.0

    if-ltz v3, :cond_0

    const-wide v8, 0x3f62d77318fc5048L    # 0.0023

    cmpl-double v3, v0, v8

    if-lez v3, :cond_1

    :cond_0
    const-wide v8, 0x408df80000000000L    # 959.0

    mul-double/2addr v0, v8

    invoke-static {v0, v1}, Ljava/lang/Math;->sqrt(D)D

    move-result-wide v0

    div-double/2addr v6, v0

    :cond_1
    iput-wide v6, p0, LX96Merge478$Frame;->count:D

    const-wide/16 v0, 0x0

    cmpl-double v0, p12, v0

    if-lez v0, :cond_2

    goto :goto_1

    :cond_2
    new-instance v0, Ljava/util/Random;

    int-to-long v6, p1

    invoke-direct {v0, v6, v7}, Ljava/util/Random;-><init>(J)V

    const/16 v1, 0x8

    new-array v3, v1, [D

    fill-array-data v3, :array_0

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetTEX()[[I

    move-result-object v6

    aget-object v6, v6, p1

    aget v6, v6, v2

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetTEX()[[I

    move-result-object v7

    aget-object p1, v7, p1

    aget p1, p1, v5

    mul-int/2addr v6, p1

    mul-int/2addr v6, v4

    new-array p1, v6, [F

    iput-object p1, p0, LX96Merge478$Frame;->wild:[F

    :goto_0
    iget-object p1, p0, LX96Merge478$Frame;->wild:[F

    array-length v4, p1

    if-ge v2, v4, :cond_3

    const/4 v4, 0x6

    invoke-virtual {v0, v4}, Ljava/util/Random;->nextInt(I)I

    move-result v5

    int-to-double v5, v5

    const-wide v7, 0x400399999999999aL    # 2.45

    sub-double/2addr v5, v7

    invoke-virtual {v0}, Ljava/util/Random;->nextDouble()D

    move-result-wide v9

    const-wide v11, 0x3feccccccccccccdL    # 0.9

    mul-double/2addr v9, v11

    add-double/2addr v5, v9

    iget v9, p0, LX96Merge478$Frame;->W:I

    int-to-double v9, v9

    div-double/2addr v5, v9

    invoke-static {v5, v6}, LX96Merge478$Frame;->half(D)D

    move-result-wide v5

    double-to-float v5, v5

    aput v5, p1, v2

    iget-object p1, p0, LX96Merge478$Frame;->wild:[F

    add-int/lit8 v5, v2, 0x1

    invoke-virtual {v0, v4}, Ljava/util/Random;->nextInt(I)I

    move-result v4

    int-to-double v9, v4

    sub-double/2addr v9, v7

    invoke-virtual {v0}, Ljava/util/Random;->nextDouble()D

    move-result-wide v6

    mul-double/2addr v6, v11

    add-double/2addr v9, v6

    iget v4, p0, LX96Merge478$Frame;->H:I

    int-to-double v6, v4

    div-double/2addr v9, v6

    invoke-static {v9, v10}, LX96Merge478$Frame;->half(D)D

    move-result-wide v6

    double-to-float v4, v6

    aput v4, p1, v5

    iget-object p1, p0, LX96Merge478$Frame;->wild:[F

    add-int/lit8 v4, v2, 0x2

    invoke-virtual {v0, v1}, Ljava/util/Random;->nextInt(I)I

    move-result v5

    aget-wide v5, v3, v5

    invoke-static {v5, v6}, LX96Merge478$Frame;->half(D)D

    move-result-wide v5

    double-to-float v5, v5

    aput v5, p1, v4

    add-int/lit8 v2, v2, 0x3

    goto :goto_0

    :cond_3
    :goto_1
    return-void

    nop

    :array_0
    .array-data 8
        0x0
        0x3fe0000000000000L    # 0.5
        0x3fee147ae147ae14L    # 0.94
        0x3feeb851eb851eb8L    # 0.96
        0x3ff0000000000000L    # 1.0
        0x3ff0000000000000L    # 1.0
        0x3ff0000000000000L    # 1.0
        0x3ff0000000000000L    # 1.0
    .end array-data
.end method

.method static half(D)D
    .locals 4

    const-wide/16 v0, 0x0

    cmpl-double v2, p0, v0

    if-nez v2, :cond_0

    return-wide v0

    :cond_0
    invoke-static {p0, p1}, Ljava/lang/Math;->getExponent(D)I

    move-result v0

    const/16 v1, -0xe

    invoke-static {v0, v1}, Ljava/lang/Math;->max(II)I

    move-result v0

    add-int/lit8 v0, v0, -0xa

    int-to-double v0, v0

    const-wide/high16 v2, 0x4000000000000000L    # 2.0

    invoke-static {v2, v3, v0, v1}, Ljava/lang/Math;->pow(DD)D

    move-result-wide v0

    div-double/2addr p0, v0

    invoke-static {p0, p1}, Ljava/lang/Math;->rint(D)D

    move-result-wide p0

    mul-double/2addr p0, v0

    return-wide p0
.end method

.method static ten(D)D
    .locals 4

    const-wide v0, 0x408ff80000000000L    # 1023.0

    mul-double/2addr p0, v0

    invoke-static {p0, p1}, Ljava/lang/Math;->rint(D)D

    move-result-wide p0

    invoke-static {v0, v1, p0, p1}, Ljava/lang/Math;->min(DD)D

    move-result-wide p0

    const-wide/16 v2, 0x0

    invoke-static {v2, v3, p0, p1}, Ljava/lang/Math;->max(DD)D

    move-result-wide p0

    div-double/2addr p0, v0

    return-wide p0
.end method


# virtual methods
.method at(III)D
    .locals 6

    iget-object v0, p0, LX96Merge478$Frame;->wild:[F

    const/4 v1, 0x1

    if-nez v0, :cond_2

    if-nez p1, :cond_0

    iget-wide p0, p0, LX96Merge478$Frame;->fx:D

    return-wide p0

    :cond_0
    if-ne p1, v1, :cond_1

    iget-wide p0, p0, LX96Merge478$Frame;->fy:D

    return-wide p0

    :cond_1
    iget-wide p0, p0, LX96Merge478$Frame;->trust:D

    return-wide p0

    :cond_2
    const/4 v2, 0x0

    const/4 v3, 0x2

    if-ge p1, v3, :cond_3

    move v4, v3

    goto :goto_0

    :cond_3
    move v4, v2

    :goto_0
    add-int/2addr p3, v1

    div-int/2addr p3, v3

    sub-int/2addr p3, v4

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetTEX()[[I

    move-result-object v5

    iget p0, p0, LX96Merge478$Frame;->s:I

    aget-object p0, v5, p0

    aget p0, p0, v2

    mul-int/2addr p3, p0

    add-int/2addr p2, v1

    div-int/2addr p2, v3

    add-int/2addr p3, p2

    sub-int/2addr p3, v4

    mul-int/lit8 p3, p3, 0x3

    add-int/2addr p3, p1

    aget p0, v0, p3

    float-to-double p0, p0

    return-wide p0
.end method
