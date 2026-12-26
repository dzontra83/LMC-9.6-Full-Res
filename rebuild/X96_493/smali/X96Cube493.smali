.class public final LX96Cube493;
.super Ljava/lang/Object;
.source "X96Cube493.java"


# static fields
.field static final N:I = 0x40

.field static final OFF:Ljava/lang/String; = "x96_lutwhite493_off.txt"


# direct methods
.method public constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method static at([FIIII)[F
    .locals 0

    mul-int/2addr p4, p1

    add-int/2addr p4, p3

    mul-int/2addr p4, p1

    add-int/2addr p4, p2

    mul-int/lit8 p4, p4, 0x3

    add-int/lit8 p1, p4, 0x3

    invoke-static {p0, p4, p1}, Ljava/util/Arrays;->copyOfRange([FII)[F

    move-result-object p0

    return-object p0
.end method

.method static byt(F)I
    .locals 1

    const/4 v0, 0x0

    cmpg-float v0, p0, v0

    if-gtz v0, :cond_0

    const/4 p0, 0x0

    return p0

    :cond_0
    const/high16 v0, 0x3f800000    # 1.0f

    cmpl-float v0, p0, v0

    if-ltz v0, :cond_1

    const/16 p0, 0xff

    return p0

    :cond_1
    const/high16 v0, 0x437f0000    # 255.0f

    mul-float/2addr p0, v0

    invoke-static {p0}, Ljava/lang/Math;->round(F)I

    move-result p0

    return p0
.end method

.method public static c(Ljava/lang/String;)Landroid/graphics/Bitmap;
    .locals 19

    move-object/from16 v1, p0

    const-string v0, " "

    const-string v2, "LUT \'"

    const/4 v3, 0x0

    :try_start_0
    const-string v4, "x96_lutwhite493_off.txt"

    invoke-static {v4}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v4

    if-eqz v4, :cond_0

    return-object v3

    :cond_0
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v4

    const/4 v6, 0x1

    new-array v7, v6, [I

    invoke-static {v1, v7}, LX96Cube493;->read(Ljava/lang/String;[I)[F

    move-result-object v8

    const/4 v9, 0x0

    aget v10, v7, v9

    invoke-static {v8, v10}, LX96Cube493;->table([FI)[I

    move-result-object v12

    sget-object v10, Landroid/graphics/Bitmap$Config;->ARGB_8888:Landroid/graphics/Bitmap$Config;

    const/16 v11, 0x200

    invoke-static {v11, v11, v10}, Landroid/graphics/Bitmap;->createBitmap(IILandroid/graphics/Bitmap$Config;)Landroid/graphics/Bitmap;

    move-result-object v11

    const/16 v17, 0x200

    const/16 v18, 0x200

    const/4 v13, 0x0

    const/16 v14, 0x200

    const/4 v15, 0x0

    const/16 v16, 0x0

    invoke-virtual/range {v11 .. v18}, Landroid/graphics/Bitmap;->setPixels([IIIIIII)V

    aget v7, v7, v9

    const v10, 0x3ffff

    aget v10, v12, v10

    add-int/lit8 v12, v7, -0x2

    invoke-static {v8, v7, v12, v12, v12}, LX96Cube493;->at([FIIII)[F

    move-result-object v8

    new-instance v12, Ljava/io/File;

    invoke-direct {v12, v1}, Ljava/io/File;-><init>(Ljava/lang/String;)V

    invoke-virtual {v12}, Ljava/io/File;->getName()Ljava/lang/String;

    move-result-object v12

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v13

    sub-long/2addr v13, v4

    shr-int/lit8 v4, v10, 0x10

    and-int/lit16 v4, v4, 0xff

    shr-int/lit8 v5, v10, 0x8

    and-int/lit16 v5, v5, 0xff

    and-int/lit16 v10, v10, 0xff

    aget v9, v8, v9

    invoke-static {v9}, LX96Cube493;->byt(F)I

    move-result v9

    aget v6, v8, v6

    invoke-static {v6}, LX96Cube493;->byt(F)I

    move-result v6

    const/4 v15, 0x2

    aget v8, v8, v15

    invoke-static {v8}, LX96Cube493;->byt(F)I

    move-result v8

    new-instance v15, Ljava/lang/StringBuilder;

    invoke-direct {v15, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v15, v12}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v12, "\', size "

    invoke-virtual {v15, v12}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v15, v7}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v7, ", read in "

    invoke-virtual {v15, v7}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v15, v13, v14}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v7, " ms, white "

    invoke-virtual {v15, v7}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v15, v4}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v15, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v15, v5}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v15, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v15, v10}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v4, " (LMC\'s reader: "

    invoke-virtual {v15, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v15, v9}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v15, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v15, v6}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v15, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v15, v8}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, ")"

    invoke-virtual {v15, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v15}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Cube493;->say(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-object v11

    :catchall_0
    move-exception v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v4, Ljava/lang/StringBuilder;

    invoke-direct {v4, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v4, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v1, "\' left to LMC\'s reader: "

    invoke-virtual {v4, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Cube493;->say(Ljava/lang/String;)V

    return-object v3
.end method

.method static mix(FFF)F
    .locals 1

    const/high16 v0, 0x3f800000    # 1.0f

    sub-float/2addr v0, p2

    mul-float/2addr p0, v0

    mul-float/2addr p1, p2

    add-float/2addr p0, p1

    return p0
.end method

.method private static read(Ljava/io/BufferedReader;[I)[F
    .locals 9
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/io/IOException;
        }
    .end annotation

    const/4 v0, 0x0

    new-array v1, v0, [F

    invoke-virtual {p0}, Ljava/io/BufferedReader;->readLine()Ljava/lang/String;

    move-result-object v2

    move v3, v0

    move v4, v3

    :goto_0
    const/4 v5, 0x3

    if-eqz v2, :cond_9

    invoke-virtual {v2}, Ljava/lang/String;->trim()Ljava/lang/String;

    move-result-object v2

    invoke-virtual {v2}, Ljava/lang/String;->isEmpty()Z

    move-result v6

    if-eqz v6, :cond_0

    goto/16 :goto_3

    :cond_0
    const-string v6, "LUT_3D_SIZE"

    invoke-virtual {v2, v6}, Ljava/lang/String;->startsWith(Ljava/lang/String;)Z

    move-result v6

    const-string v7, "\\s+"

    if-eqz v6, :cond_2

    invoke-virtual {v2, v7}, Ljava/lang/String;->split(Ljava/lang/String;)[Ljava/lang/String;

    move-result-object v2

    const/4 v3, 0x1

    aget-object v2, v2, v3

    invoke-static {v2}, Ljava/lang/Integer;->parseInt(Ljava/lang/String;)I

    move-result v3

    const/4 v2, 0x2

    if-lt v3, v2, :cond_1

    const/16 v2, 0x100

    if-gt v3, v2, :cond_1

    array-length v1, v1

    if-gtz v1, :cond_1

    mul-int v1, v3, v3

    mul-int/2addr v1, v3

    mul-int/2addr v1, v5

    new-array v1, v1, [F

    goto :goto_3

    :cond_1
    const-string p0, "size"

    invoke-static {p0, v3}, LX96Cube493;->wrong(Ljava/lang/String;I)Ljava/lang/RuntimeException;

    move-result-object p0

    throw p0

    :cond_2
    invoke-virtual {v2, v0}, Ljava/lang/String;->charAt(I)C

    move-result v6

    const/16 v8, 0x2e

    if-eq v6, v8, :cond_3

    const/16 v8, 0x2d

    if-eq v6, v8, :cond_3

    const/16 v8, 0x30

    if-lt v6, v8, :cond_8

    const/16 v8, 0x39

    if-le v6, v8, :cond_3

    goto :goto_3

    :cond_3
    invoke-virtual {v2, v7}, Ljava/lang/String;->split(Ljava/lang/String;)[Ljava/lang/String;

    move-result-object v2

    array-length v6, v2

    if-eq v6, v5, :cond_4

    goto :goto_3

    :cond_4
    add-int/lit8 v6, v4, 0x3

    array-length v7, v1

    if-le v6, v7, :cond_6

    if-nez v3, :cond_5

    const-string p0, "no LUT_3D_SIZE,"

    goto :goto_1

    :cond_5
    const-string p0, "more lines than size"

    :goto_1
    invoke-static {p0, v3}, LX96Cube493;->wrong(Ljava/lang/String;I)Ljava/lang/RuntimeException;

    move-result-object p0

    throw p0

    :cond_6
    move v6, v0

    :goto_2
    if-ge v6, v5, :cond_8

    aget-object v7, v2, v6

    invoke-static {v7}, Ljava/lang/Float;->parseFloat(Ljava/lang/String;)F

    move-result v7

    cmpl-float v8, v7, v7

    if-nez v8, :cond_7

    add-int/lit8 v8, v4, 0x1

    aput v7, v1, v4

    add-int/lit8 v6, v6, 0x1

    move v4, v8

    goto :goto_2

    :cond_7
    const-string p0, "not a number, line"

    div-int/2addr v4, v5

    invoke-static {p0, v4}, LX96Cube493;->wrong(Ljava/lang/String;I)Ljava/lang/RuntimeException;

    move-result-object p0

    throw p0

    :cond_8
    :goto_3
    invoke-virtual {p0}, Ljava/io/BufferedReader;->readLine()Ljava/lang/String;

    move-result-object v2

    goto/16 :goto_0

    :cond_9
    if-eqz v3, :cond_a

    array-length p0, v1

    if-ne v4, p0, :cond_a

    aput v3, p1, v0

    return-object v1

    :cond_a
    div-int/2addr v4, v5

    new-instance p0, Ljava/lang/StringBuilder;

    const-string p1, "lines "

    invoke-direct {p0, p1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p0, v4}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p1, ", size"

    invoke-virtual {p0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0, v3}, LX96Cube493;->wrong(Ljava/lang/String;I)Ljava/lang/RuntimeException;

    move-result-object p0

    throw p0
.end method

.method static read(Ljava/lang/String;[I)[F
    .locals 2
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/io/IOException;
        }
    .end annotation

    new-instance v0, Ljava/io/BufferedReader;

    new-instance v1, Ljava/io/FileReader;

    invoke-direct {v1, p0}, Ljava/io/FileReader;-><init>(Ljava/lang/String;)V

    const/high16 p0, 0x10000

    invoke-direct {v0, v1, p0}, Ljava/io/BufferedReader;-><init>(Ljava/io/Reader;I)V

    :try_start_0
    invoke-static {v0, p1}, LX96Cube493;->read(Ljava/io/BufferedReader;[I)[F

    move-result-object p0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    invoke-virtual {v0}, Ljava/io/BufferedReader;->close()V

    return-object p0

    :catchall_0
    move-exception p0

    invoke-virtual {v0}, Ljava/io/BufferedReader;->close()V

    throw p0
.end method

.method static say(Ljava/lang/String;)V
    .locals 2

    const-string v0, "X96_493 "

    :try_start_0
    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :catchall_0
    return-void
.end method

.method static table([FI)[I
    .locals 23

    const/high16 v0, 0x40000

    new-array v0, v0, [I

    const/16 v1, 0x40

    new-array v2, v1, [I

    new-array v3, v1, [F

    const/4 v5, 0x0

    :goto_0
    if-ge v5, v1, :cond_0

    add-int/lit8 v6, p1, -0x1

    mul-int/2addr v6, v5

    div-int/lit8 v7, v6, 0x3f

    add-int/lit8 v8, p1, -0x2

    invoke-static {v7, v8}, Ljava/lang/Math;->min(II)I

    move-result v7

    aput v7, v2, v5

    mul-int/lit8 v7, v7, 0x3f

    sub-int/2addr v6, v7

    int-to-float v6, v6

    const/high16 v7, 0x427c0000    # 63.0f

    div-float/2addr v6, v7

    aput v6, v3, v5

    add-int/lit8 v5, v5, 0x1

    goto :goto_0

    :cond_0
    mul-int/lit8 v5, p1, 0x3

    mul-int v6, p1, p1

    const/4 v7, 0x3

    mul-int/2addr v6, v7

    new-array v8, v7, [F

    const/4 v9, 0x0

    :goto_1
    if-ge v9, v1, :cond_4

    const/4 v10, 0x0

    :goto_2
    if-ge v10, v1, :cond_3

    shr-int/lit8 v11, v9, 0x3

    mul-int/2addr v11, v1

    add-int/2addr v11, v10

    mul-int/lit16 v11, v11, 0x200

    and-int/lit8 v12, v9, 0x7

    mul-int/2addr v12, v1

    add-int/2addr v11, v12

    const/4 v12, 0x0

    :goto_3
    if-ge v12, v1, :cond_2

    aget v13, v2, v9

    mul-int v13, v13, p1

    aget v14, v2, v10

    add-int/2addr v13, v14

    mul-int v13, v13, p1

    aget v14, v2, v12

    add-int/2addr v13, v14

    mul-int/2addr v13, v7

    aget v14, v3, v12

    aget v15, v3, v10

    aget v1, v3, v9

    const/4 v4, 0x0

    const/16 v16, 0x0

    :goto_4
    const/16 v17, 0x1

    if-ge v4, v7, :cond_1

    move/from16 v18, v7

    aget v7, p0, v13

    add-int/lit8 v19, v13, 0x3

    move-object/from16 v20, v0

    aget v0, p0, v19

    invoke-static {v7, v0, v14}, LX96Cube493;->mix(FFF)F

    move-result v0

    add-int v7, v13, v5

    move-object/from16 v19, v2

    aget v2, p0, v7

    add-int/lit8 v7, v7, 0x3

    aget v7, p0, v7

    invoke-static {v2, v7, v14}, LX96Cube493;->mix(FFF)F

    move-result v2

    invoke-static {v0, v2, v15}, LX96Cube493;->mix(FFF)F

    move-result v0

    add-int v2, v13, v6

    aget v7, p0, v2

    add-int/lit8 v21, v2, 0x3

    move/from16 v22, v2

    aget v2, p0, v21

    invoke-static {v7, v2, v14}, LX96Cube493;->mix(FFF)F

    move-result v2

    add-int v7, v22, v5

    move-object/from16 v21, v3

    aget v3, p0, v7

    add-int/lit8 v7, v7, 0x3

    aget v7, p0, v7

    invoke-static {v3, v7, v14}, LX96Cube493;->mix(FFF)F

    move-result v3

    invoke-static {v2, v3, v15}, LX96Cube493;->mix(FFF)F

    move-result v2

    invoke-static {v0, v2, v1}, LX96Cube493;->mix(FFF)F

    move-result v0

    aput v0, v8, v4

    add-int/lit8 v4, v4, 0x1

    add-int/lit8 v13, v13, 0x1

    move/from16 v7, v18

    move-object/from16 v2, v19

    move-object/from16 v0, v20

    move-object/from16 v3, v21

    goto :goto_4

    :cond_1
    move-object/from16 v20, v0

    move-object/from16 v19, v2

    move-object/from16 v21, v3

    move/from16 v18, v7

    add-int v0, v11, v12

    aget v1, v8, v16

    invoke-static {v1}, LX96Cube493;->byt(F)I

    move-result v1

    shl-int/lit8 v1, v1, 0x10

    const/high16 v2, -0x1000000

    or-int/2addr v1, v2

    aget v2, v8, v17

    invoke-static {v2}, LX96Cube493;->byt(F)I

    move-result v2

    shl-int/lit8 v2, v2, 0x8

    or-int/2addr v1, v2

    const/4 v2, 0x2

    aget v2, v8, v2

    invoke-static {v2}, LX96Cube493;->byt(F)I

    move-result v2

    or-int/2addr v1, v2

    aput v1, v20, v0

    add-int/lit8 v12, v12, 0x1

    move-object/from16 v2, v19

    move-object/from16 v0, v20

    const/16 v1, 0x40

    goto/16 :goto_3

    :cond_2
    move-object/from16 v20, v0

    move-object/from16 v19, v2

    move-object/from16 v21, v3

    move/from16 v18, v7

    const/16 v16, 0x0

    add-int/lit8 v10, v10, 0x1

    const/16 v1, 0x40

    goto/16 :goto_2

    :cond_3
    move-object/from16 v20, v0

    move-object/from16 v19, v2

    move-object/from16 v21, v3

    move/from16 v18, v7

    const/16 v16, 0x0

    add-int/lit8 v9, v9, 0x1

    const/16 v1, 0x40

    goto/16 :goto_1

    :cond_4
    move-object/from16 v20, v0

    return-object v20
.end method

.method private static wrong(Ljava/lang/String;I)Ljava/lang/RuntimeException;
    .locals 2

    new-instance v0, Ljava/lang/IllegalStateException;

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, " "

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, p1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-direct {v0, p0}, Ljava/lang/IllegalStateException;-><init>(Ljava/lang/String;)V

    return-object v0
.end method
