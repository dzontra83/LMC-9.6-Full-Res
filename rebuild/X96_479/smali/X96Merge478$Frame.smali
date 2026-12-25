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

.field final cx:D

.field final cy:D

.field final cz:D

.field final dots:Z

.field final fx:D

.field final fy:D

.field ph:[D

.field final s:I

.field sum:[D

.field final tex:[I

.field final trust:D

.field wild:[F


# direct methods
.method constructor <init>(IDDDDDDZ)V
    .locals 16

    move-object/from16 v0, p0

    move/from16 v1, p1

    invoke-direct {v0}, Ljava/lang/Object;-><init>()V

    const/4 v2, 0x4

    new-array v2, v2, [I

    iput-object v2, v0, LX96Merge478$Frame;->tex:[I

    iput v1, v0, LX96Merge478$Frame;->s:I

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetTEX()[[I

    move-result-object v2

    aget-object v2, v2, v1

    const/4 v3, 0x0

    aget v2, v2, v3

    const/4 v4, 0x2

    mul-int/2addr v2, v4

    iput v2, v0, LX96Merge478$Frame;->W:I

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetTEX()[[I

    move-result-object v5

    aget-object v5, v5, v1

    const/4 v6, 0x1

    aget v5, v5, v6

    mul-int/2addr v5, v4

    iput v5, v0, LX96Merge478$Frame;->H:I

    int-to-double v7, v2

    div-double v7, p2, v7

    invoke-static {v7, v8}, LX96Merge478$Frame;->half(D)D

    move-result-wide v7

    iput-wide v7, v0, LX96Merge478$Frame;->fx:D

    int-to-double v7, v5

    div-double v7, p4, v7

    invoke-static {v7, v8}, LX96Merge478$Frame;->half(D)D

    move-result-wide v7

    iput-wide v7, v0, LX96Merge478$Frame;->fy:D

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetRG()[F

    move-result-object v2

    aget v2, v2, v3

    float-to-double v7, v2

    sub-double v7, p6, v7

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetRG()[F

    move-result-object v2

    aget v2, v2, v6

    float-to-double v9, v2

    div-double/2addr v7, v9

    invoke-static {v7, v8}, LX96Merge478$Frame;->ten(D)D

    move-result-wide v7

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetRG()[F

    move-result-object v2

    aget v2, v2, v6

    float-to-double v9, v2

    mul-double/2addr v7, v9

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetRG()[F

    move-result-object v2

    aget v2, v2, v3

    float-to-double v9, v2

    add-double/2addr v7, v9

    iput-wide v7, v0, LX96Merge478$Frame;->cx:D

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetRG()[F

    move-result-object v2

    aget v2, v2, v4

    float-to-double v7, v2

    sub-double v7, p8, v7

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetRG()[F

    move-result-object v2

    const/4 v5, 0x3

    aget v2, v2, v5

    float-to-double v9, v2

    div-double/2addr v7, v9

    invoke-static {v7, v8}, LX96Merge478$Frame;->ten(D)D

    move-result-wide v7

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetRG()[F

    move-result-object v2

    aget v2, v2, v5

    float-to-double v9, v2

    mul-double/2addr v7, v9

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetRG()[F

    move-result-object v2

    aget v2, v2, v4

    float-to-double v9, v2

    add-double/2addr v7, v9

    iput-wide v7, v0, LX96Merge478$Frame;->cy:D

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetBZ()[F

    move-result-object v2

    aget v2, v2, v3

    float-to-double v7, v2

    sub-double v7, p10, v7

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetBZ()[F

    move-result-object v2

    aget v2, v2, v6

    float-to-double v9, v2

    div-double/2addr v7, v9

    invoke-static {v7, v8}, LX96Merge478$Frame;->ten(D)D

    move-result-wide v7

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetBZ()[F

    move-result-object v2

    aget v2, v2, v6

    float-to-double v9, v2

    mul-double/2addr v7, v9

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetBZ()[F

    move-result-object v2

    aget v2, v2, v3

    float-to-double v9, v2

    add-double/2addr v7, v9

    iput-wide v7, v0, LX96Merge478$Frame;->cz:D

    invoke-static/range {p12 .. p13}, LX96Merge478$Frame;->half(D)D

    move-result-wide v7

    iput-wide v7, v0, LX96Merge478$Frame;->trust:D

    move/from16 v2, p14

    iput-boolean v2, v0, LX96Merge478$Frame;->dots:Z

    const-wide/16 v7, 0x0

    cmpl-double v2, p12, v7

    if-lez v2, :cond_0

    goto :goto_1

    :cond_0
    new-instance v2, Ljava/util/Random;

    int-to-long v7, v1

    invoke-direct {v2, v7, v8}, Ljava/util/Random;-><init>(J)V

    const/16 v4, 0x8

    new-array v7, v4, [D

    fill-array-data v7, :array_0

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetTEX()[[I

    move-result-object v8

    aget-object v8, v8, v1

    aget v8, v8, v3

    invoke-static {}, LX96Merge478;->-$$Nest$sfgetTEX()[[I

    move-result-object v9

    aget-object v1, v9, v1

    aget v1, v1, v6

    mul-int/2addr v8, v1

    mul-int/2addr v8, v5

    new-array v1, v8, [F

    iput-object v1, v0, LX96Merge478$Frame;->wild:[F

    :goto_0
    iget-object v1, v0, LX96Merge478$Frame;->wild:[F

    array-length v5, v1

    if-ge v3, v5, :cond_1

    const/4 v5, 0x6

    invoke-virtual {v2, v5}, Ljava/util/Random;->nextInt(I)I

    move-result v6

    int-to-double v8, v6

    const-wide v10, 0x400399999999999aL    # 2.45

    sub-double/2addr v8, v10

    invoke-virtual {v2}, Ljava/util/Random;->nextDouble()D

    move-result-wide v12

    const-wide v14, 0x3feccccccccccccdL    # 0.9

    mul-double/2addr v12, v14

    add-double/2addr v8, v12

    iget v6, v0, LX96Merge478$Frame;->W:I

    int-to-double v12, v6

    div-double/2addr v8, v12

    invoke-static {v8, v9}, LX96Merge478$Frame;->half(D)D

    move-result-wide v8

    double-to-float v6, v8

    aput v6, v1, v3

    iget-object v1, v0, LX96Merge478$Frame;->wild:[F

    add-int/lit8 v6, v3, 0x1

    invoke-virtual {v2, v5}, Ljava/util/Random;->nextInt(I)I

    move-result v5

    int-to-double v8, v5

    sub-double/2addr v8, v10

    invoke-virtual {v2}, Ljava/util/Random;->nextDouble()D

    move-result-wide v10

    mul-double/2addr v10, v14

    add-double/2addr v8, v10

    iget v5, v0, LX96Merge478$Frame;->H:I

    int-to-double v10, v5

    div-double/2addr v8, v10

    invoke-static {v8, v9}, LX96Merge478$Frame;->half(D)D

    move-result-wide v8

    double-to-float v5, v8

    aput v5, v1, v6

    iget-object v1, v0, LX96Merge478$Frame;->wild:[F

    add-int/lit8 v5, v3, 0x2

    invoke-virtual {v2, v4}, Ljava/util/Random;->nextInt(I)I

    move-result v6

    aget-wide v8, v7, v6

    invoke-static {v8, v9}, LX96Merge478$Frame;->half(D)D

    move-result-wide v8

    double-to-float v6, v8

    aput v6, v1, v5

    add-int/lit8 v3, v3, 0x3

    goto :goto_0

    :cond_1
    :goto_1
    return-void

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
