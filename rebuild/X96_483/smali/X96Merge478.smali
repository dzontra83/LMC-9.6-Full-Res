.class public final LX96Merge478;
.super Ljava/lang/Object;
.source "X96Merge478.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/MemberClasses;
    value = {
        LX96Merge478$Frame;
    }
.end annotation


# static fields
.field private static final BLACK:[F

.field private static final BZ:[F

.field private static final FNV:I = -0x2ce113bd

.field private static final GAIN:[F

.field private static final GRID:I = 0x9

.field private static final PART:[[I

.field private static final PIECE:[I

.field private static final RG:[F

.field private static final TEX:[[I

.field private static chosen:I

.field private static log:Ljava/lang/String;

.field private static started:Z


# direct methods
.method static bridge synthetic -$$Nest$sfgetBZ()[F
    .locals 1

    sget-object v0, LX96Merge478;->BZ:[F

    return-object v0
.end method

.method static bridge synthetic -$$Nest$sfgetGAIN()[F
    .locals 1

    sget-object v0, LX96Merge478;->GAIN:[F

    return-object v0
.end method

.method static bridge synthetic -$$Nest$sfgetRG()[F
    .locals 1

    sget-object v0, LX96Merge478;->RG:[F

    return-object v0
.end method

.method static bridge synthetic -$$Nest$sfgetTEX()[[I
    .locals 1

    sget-object v0, LX96Merge478;->TEX:[[I

    return-object v0
.end method

.method static constructor <clinit>()V
    .locals 5

    const/16 v0, 0x20

    new-array v1, v0, [I

    fill-array-data v1, :array_0

    sput-object v1, LX96Merge478;->PIECE:[I

    const/4 v1, 0x4

    new-array v2, v1, [F

    fill-array-data v2, :array_1

    sput-object v2, LX96Merge478;->GAIN:[F

    new-array v2, v1, [F

    fill-array-data v2, :array_2

    sput-object v2, LX96Merge478;->BLACK:[F

    new-array v1, v1, [F

    fill-array-data v1, :array_3

    sput-object v1, LX96Merge478;->RG:[F

    const/4 v1, 0x2

    new-array v1, v1, [F

    fill-array-data v1, :array_4

    sput-object v1, LX96Merge478;->BZ:[F

    const/16 v1, 0xff0

    filled-new-array {v1, v0}, [I

    move-result-object v1

    const/16 v2, 0xc00

    filled-new-array {v0, v2}, [I

    move-result-object v0

    filled-new-array {v1, v0}, [[I

    move-result-object v0

    sput-object v0, LX96Merge478;->TEX:[[I

    const/16 v0, 0x1db0

    const/16 v1, 0x8

    const/16 v2, 0x100

    const/16 v3, 0x30

    filled-new-array {v0, v1, v2, v3}, [I

    move-result-object v0

    const/16 v4, 0x15e0

    filled-new-array {v1, v4, v3, v2}, [I

    move-result-object v1

    filled-new-array {v0, v1}, [[I

    move-result-object v0

    sput-object v0, LX96Merge478;->PART:[[I

    const/4 v0, -0x1

    sput v0, LX96Merge478;->chosen:I

    const-string v0, ""

    sput-object v0, LX96Merge478;->log:Ljava/lang/String;

    return-void

    nop

    :array_0
    .array-data 4
        0x63af08
        0x142
        0x5fb4c0
        0x3b
        0x60b41b
        0x40
        0x60b45c
        0x40
        0x525766
        0x4b
        0x5fb4fc
        0xac
        0x51621d
        0x76
        0x5066d0
        0x5c
        0x4b4435
        0x5e
        0x5257c7    # 7.561999E-39f
        0x63
        0x66aff3
        0x735
        0x4f4768
        0x49
        0x564f36
        0x223
        0x5b4f6e
        0x1129
        0x67c5e9
        0x14b0
        0x5c6a5c
        0x76a
    .end array-data

    :array_1
    .array-data 4
        0x3b00f990    # 0.001968f
        0x3a88b546    # 0.001043f
        0x3a88b546    # 0.001043f
        0x3ae53eb4    # 0.001749f
    .end array-data

    :array_2
    .array-data 4
        -0x41feffa0
        -0x4277531e
        -0x4277531e
        -0x421ab192    # -0.111966f
    .end array-data

    :array_3
    .array-data 4
        0x3ebc0011
        0x41c394e4
        0x3ebc0011
        0x41cd79db
    .end array-data

    :array_4
    .array-data 4
        -0x3f20c821
        0x4160089a    # 14.0021f
    .end array-data
.end method

.method private constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method private static bayer(I[D)I
    .locals 12
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/io/IOException;
        }
    .end annotation

    sget-object v0, LX96Merge478;->TEX:[[I

    aget-object p0, v0, p0

    const/4 v0, 0x0

    aget v1, p0, v0

    const/4 v8, 0x1

    aget v2, p0, v8

    mul-int p0, v1, v2

    const/4 v9, 0x4

    mul-int/2addr p0, v9

    invoke-static {p0}, LX96Merge478;->floats(I)Ljava/nio/FloatBuffer;

    move-result-object v6

    move p0, v0

    :goto_0
    if-ge p0, v2, :cond_4

    move v3, v0

    :goto_1
    if-ge v3, v1, :cond_3

    move v4, v0

    :goto_2
    if-ge v4, v9, :cond_2

    mul-int/lit8 v5, v3, 0x2

    and-int/lit8 v7, v4, 0x1

    if-nez v7, :cond_0

    and-int/lit8 v7, v3, 0x1

    goto :goto_3

    :cond_0
    and-int/lit8 v7, v3, 0x1

    rsub-int/lit8 v7, v7, 0x1

    :goto_3
    sub-int/2addr v5, v7

    mul-int/lit8 v7, p0, 0x2

    shr-int/lit8 v10, v4, 0x1

    if-nez v10, :cond_1

    and-int/lit8 v10, p0, 0x1

    goto :goto_4

    :cond_1
    and-int/lit8 v10, p0, 0x1

    rsub-int/lit8 v10, v10, 0x1

    :goto_4
    sub-int/2addr v7, v10

    invoke-static {v7, v0}, Ljava/lang/Math;->max(II)I

    move-result v7

    mul-int/lit8 v7, v7, 0x2

    mul-int/2addr v7, v1

    invoke-static {v5, v0}, Ljava/lang/Math;->max(II)I

    move-result v5

    add-int/2addr v7, v5

    aget-wide v10, p1, v7

    double-to-float v5, v10

    invoke-virtual {v6, v5}, Ljava/nio/FloatBuffer;->put(F)Ljava/nio/FloatBuffer;

    add-int/lit8 v4, v4, 0x1

    goto :goto_2

    :cond_2
    add-int/lit8 v3, v3, 0x1

    goto :goto_1

    :cond_3
    add-int/lit8 p0, p0, 0x1

    goto :goto_0

    :cond_4
    const/16 v5, 0x1406

    const/16 v7, 0x2600

    const v3, 0x881a

    const/16 v4, 0x1908

    invoke-static/range {v1 .. v7}, LX96Merge478;->texture(IIIIILjava/nio/Buffer;I)I

    move-result p0

    const/4 v6, 0x0

    invoke-static/range {v1 .. v7}, LX96Merge478;->texture(IIIIILjava/nio/Buffer;I)I

    move-result p1

    filled-new-array {p1}, [I

    move-result-object v3

    invoke-static {v3}, LX96Merge478;->target([I)I

    move-result v3

    const-string v4, "#version 310 es\nprecision highp float;\nuniform highp sampler2D s;\nout vec4 o;\nvoid main() { o = texelFetch(s, ivec2(gl_FragCoord.xy), 0); }\n"

    invoke-static {v4}, LX96Merge478;->link(Ljava/lang/String;)I

    move-result v4

    if-eqz v4, :cond_5

    invoke-static {v4}, Landroid/opengl/GLES30;->glUseProgram(I)V

    const v5, 0x84c0

    invoke-static {v5}, Landroid/opengl/GLES30;->glActiveTexture(I)V

    const/16 v5, 0xde1

    invoke-static {v5, p0}, Landroid/opengl/GLES30;->glBindTexture(II)V

    const-string v5, "s"

    invoke-static {v4, v5}, Landroid/opengl/GLES30;->glGetUniformLocation(ILjava/lang/String;)I

    move-result v5

    invoke-static {v5, v0}, Landroid/opengl/GLES30;->glUniform1i(II)V

    invoke-static {v0, v0, v1, v2}, Landroid/opengl/GLES30;->glViewport(IIII)V

    const/4 v1, 0x3

    invoke-static {v9, v0, v1}, Landroid/opengl/GLES30;->glDrawArrays(III)V

    filled-new-array {v3}, [I

    move-result-object v1

    invoke-static {v8, v1, v0}, Landroid/opengl/GLES30;->glDeleteFramebuffers(I[II)V

    filled-new-array {p0}, [I

    move-result-object p0

    invoke-static {v8, p0, v0}, Landroid/opengl/GLES30;->glDeleteTextures(I[II)V

    invoke-static {v4}, Landroid/opengl/GLES30;->glDeleteProgram(I)V

    return p1

    :cond_5
    new-instance p0, Ljava/io/IOException;

    sget-object p1, LX96Merge478;->log:Ljava/lang/String;

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "copy: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-direct {p0, p1}, Ljava/io/IOException;-><init>(Ljava/lang/String;)V

    throw p0
.end method

.method static compare([D[DD)[D
    .locals 24

    move-object/from16 v0, p0

    const-wide/16 v1, 0x0

    const/4 v3, 0x0

    move-wide v5, v1

    move-wide v7, v5

    move-wide v9, v7

    move v4, v3

    :goto_0
    array-length v11, v0

    const-wide v12, 0x4023fae147ae147bL    # 9.99

    const/4 v14, 0x3

    if-ge v4, v11, :cond_5

    move v11, v3

    :goto_1
    if-ge v11, v14, :cond_4

    add-int/lit8 v15, v4, 0x3

    add-int/2addr v15, v11

    aget-wide v16, v0, v15

    aget-wide v18, p1, v15

    cmpl-double v15, v16, v1

    if-nez v15, :cond_0

    cmpl-double v20, v18, v1

    if-nez v20, :cond_0

    goto :goto_3

    :cond_0
    if-lez v15, :cond_3

    cmpl-double v15, v18, v1

    if-gtz v15, :cond_1

    goto :goto_2

    :cond_1
    div-double v20, v18, v16

    const-wide/high16 v22, 0x3ff0000000000000L    # 1.0

    sub-double v20, v20, v22

    invoke-static/range {v20 .. v21}, Ljava/lang/Math;->abs(D)D

    move-result-wide v1

    invoke-static {v5, v6, v1, v2}, Ljava/lang/Math;->max(DD)D

    move-result-wide v1

    add-int v5, v4, v11

    aget-wide v20, p1, v5

    div-double v20, v20, v18

    aget-wide v5, v0, v5

    div-double v5, v5, v16

    sub-double v20, v20, v5

    invoke-static/range {v20 .. v21}, Ljava/lang/Math;->abs(D)D

    move-result-wide v5

    const-wide v15, 0x408ff80000000000L    # 1023.0

    mul-double/2addr v5, v15

    div-double v5, v5, p2

    const-wide v15, 0x412e848000000000L    # 1000000.0

    cmpg-double v17, v5, v15

    if-ltz v17, :cond_2

    move-wide v5, v15

    :cond_2
    mul-double v15, v5, v5

    add-double/2addr v7, v15

    invoke-static {v9, v10, v5, v6}, Ljava/lang/Math;->max(DD)D

    move-result-wide v5

    move-wide v9, v5

    move-wide v5, v1

    goto :goto_3

    :cond_3
    :goto_2
    move-wide v5, v12

    :goto_3
    add-int/lit8 v11, v11, 0x1

    const-wide/16 v1, 0x0

    goto :goto_1

    :cond_4
    add-int/lit8 v4, v4, 0x6

    const-wide/16 v1, 0x0

    goto :goto_0

    :cond_5
    invoke-static {v5, v6, v12, v13}, Ljava/lang/Math;->min(DD)D

    move-result-wide v1

    array-length v0, v0

    const/4 v4, 0x2

    div-int/2addr v0, v4

    int-to-double v5, v0

    div-double/2addr v7, v5

    invoke-static {v7, v8}, Ljava/lang/Math;->sqrt(D)D

    move-result-wide v5

    new-array v0, v14, [D

    aput-wide v1, v0, v3

    const/4 v1, 0x1

    aput-wide v5, v0, v1

    aput-wide v9, v0, v4

    return-object v0
.end method

.method private static drawn(Ljava/lang/String;)I
    .locals 46
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/lang/Exception;
        }
    .end annotation

    const/16 v0, 0xbd0

    invoke-static {v0}, Landroid/opengl/GLES30;->glDisable(I)V

    const/4 v0, 0x1

    new-array v1, v0, [I

    const/4 v2, 0x2

    new-array v3, v2, [I

    const/4 v4, 0x0

    invoke-static {v0, v1, v4}, Landroid/opengl/GLES30;->glGenVertexArrays(I[II)V

    aget v1, v1, v4

    invoke-static {v1}, Landroid/opengl/GLES30;->glBindVertexArray(I)V

    invoke-static {}, LX96Merge478;->frames()[LX96Merge478$Frame;

    move-result-object v1

    const/4 v5, 0x4

    new-array v6, v5, [[D

    new-array v7, v5, [I

    move v8, v4

    :goto_0
    if-ge v8, v2, :cond_0

    sget-object v9, LX96Merge478;->TEX:[[I

    aget-object v9, v9, v8

    aget v10, v9, v4

    mul-int/lit8 v11, v10, 0x2

    aget v9, v9, v0

    mul-int/lit8 v12, v9, 0x2

    const/16 v16, 0x0

    const/16 v17, 0x2600

    const v13, 0x881a

    const/16 v14, 0x1908

    const/16 v15, 0x1406

    invoke-static/range {v11 .. v17}, LX96Merge478;->texture(IIIIILjava/nio/Buffer;I)I

    move-result v9

    const v13, 0x822f

    const v14, 0x8227

    invoke-static/range {v11 .. v17}, LX96Merge478;->texture(IIIIILjava/nio/Buffer;I)I

    move-result v10

    filled-new-array {v9, v10}, [I

    move-result-object v9

    invoke-static {v9}, LX96Merge478;->target([I)I

    move-result v9

    aput v9, v3, v8

    add-int/lit8 v8, v8, 0x1

    goto :goto_0

    :cond_0
    array-length v8, v1

    move v9, v4

    :goto_1
    const/16 v11, 0xa

    const/4 v12, 0x0

    if-ge v9, v8, :cond_d

    aget-object v14, v1, v9

    iget v15, v14, LX96Merge478$Frame;->s:I

    mul-int/2addr v15, v2

    move/from16 v16, v2

    iget-boolean v2, v14, LX96Merge478$Frame;->dots:Z

    add-int/2addr v15, v2

    sget-object v2, LX96Merge478;->TEX:[[I

    const/16 v17, 0x14

    iget v10, v14, LX96Merge478$Frame;->s:I

    aget-object v10, v2, v10

    aget v18, v10, v4

    iget v10, v14, LX96Merge478$Frame;->s:I

    aget-object v2, v2, v10

    aget v19, v2, v0

    aget-object v2, v6, v15

    if-nez v2, :cond_1

    iget v2, v14, LX96Merge478$Frame;->s:I

    iget-boolean v10, v14, LX96Merge478$Frame;->dots:Z

    invoke-static {v2, v10}, LX96Merge478;->photosites(IZ)[D

    move-result-object v2

    aput-object v2, v6, v15

    iget v2, v14, LX96Merge478$Frame;->s:I

    aget-object v10, v6, v15

    invoke-static {v2, v10}, LX96Merge478;->bayer(I[D)I

    move-result v2

    aput v2, v7, v15

    :cond_1
    iget-object v2, v14, LX96Merge478$Frame;->wild:[F

    if-nez v2, :cond_2

    move v2, v0

    goto :goto_2

    :cond_2
    mul-int v2, v18, v19

    :goto_2
    aget-object v10, v6, v15

    iput-object v10, v14, LX96Merge478$Frame;->ph:[D

    iget-object v10, v14, LX96Merge478$Frame;->tex:[I

    aget v15, v7, v15

    aput v15, v10, v4

    mul-int/lit8 v10, v2, 0x4

    invoke-static {v10}, LX96Merge478;->floats(I)Ljava/nio/FloatBuffer;

    move-result-object v15

    invoke-static {v10}, LX96Merge478;->floats(I)Ljava/nio/FloatBuffer;

    move-result-object v10

    move v13, v4

    const/16 v27, 0x3

    :goto_3
    if-ge v13, v2, :cond_7

    move/from16 v28, v4

    if-ne v2, v0, :cond_3

    iget-wide v4, v14, LX96Merge478$Frame;->fx:D

    double-to-float v4, v4

    goto :goto_4

    :cond_3
    iget-object v4, v14, LX96Merge478$Frame;->wild:[F

    mul-int/lit8 v5, v13, 0x3

    aget v4, v4, v5

    :goto_4
    invoke-virtual {v15, v4}, Ljava/nio/FloatBuffer;->put(F)Ljava/nio/FloatBuffer;

    move-result-object v4

    move v5, v0

    move-object/from16 v30, v1

    if-ne v2, v0, :cond_4

    iget-wide v0, v14, LX96Merge478$Frame;->fy:D

    double-to-float v0, v0

    goto :goto_5

    :cond_4
    iget-object v0, v14, LX96Merge478$Frame;->wild:[F

    mul-int/lit8 v1, v13, 0x3

    add-int/2addr v1, v5

    aget v0, v0, v1

    :goto_5
    invoke-virtual {v4, v0}, Ljava/nio/FloatBuffer;->put(F)Ljava/nio/FloatBuffer;

    move-result-object v0

    invoke-virtual {v0, v12}, Ljava/nio/FloatBuffer;->put(F)Ljava/nio/FloatBuffer;

    move-result-object v0

    invoke-virtual {v0, v12}, Ljava/nio/FloatBuffer;->put(F)Ljava/nio/FloatBuffer;

    move/from16 v0, v28

    :goto_6
    const/4 v1, 0x4

    if-ge v0, v1, :cond_6

    move-object v1, v6

    if-ne v2, v5, :cond_5

    iget-wide v5, v14, LX96Merge478$Frame;->trust:D

    double-to-float v5, v5

    goto :goto_7

    :cond_5
    iget-object v5, v14, LX96Merge478$Frame;->wild:[F

    mul-int/lit8 v6, v13, 0x3

    add-int/lit8 v6, v6, 0x2

    aget v5, v5, v6

    :goto_7
    invoke-virtual {v10, v5}, Ljava/nio/FloatBuffer;->put(F)Ljava/nio/FloatBuffer;

    add-int/lit8 v0, v0, 0x1

    move-object v6, v1

    const/4 v5, 0x1

    goto :goto_6

    :cond_6
    move-object v1, v6

    add-int/lit8 v13, v13, 0x1

    move/from16 v4, v28

    move-object/from16 v1, v30

    const/4 v0, 0x1

    const/4 v5, 0x4

    goto :goto_3

    :cond_7
    move-object/from16 v30, v1

    move/from16 v28, v4

    move-object v1, v6

    iget-object v0, v14, LX96Merge478$Frame;->tex:[I

    const/4 v5, 0x1

    if-ne v2, v5, :cond_8

    move/from16 v20, v5

    goto :goto_8

    :cond_8
    move/from16 v20, v18

    :goto_8
    if-ne v2, v5, :cond_9

    move/from16 v21, v5

    goto :goto_9

    :cond_9
    move/from16 v21, v19

    :goto_9
    const/16 v24, 0x1406

    const/16 v26, 0x2600

    const v22, 0x881a

    const/16 v23, 0x1908

    move-object/from16 v25, v15

    invoke-static/range {v20 .. v26}, LX96Merge478;->texture(IIIIILjava/nio/Buffer;I)I

    move-result v4

    aput v4, v0, v5

    iget-object v0, v14, LX96Merge478$Frame;->tex:[I

    if-ne v2, v5, :cond_a

    move/from16 v20, v5

    goto :goto_a

    :cond_a
    move/from16 v20, v18

    :goto_a
    if-ne v2, v5, :cond_b

    const/16 v21, 0x1

    goto :goto_b

    :cond_b
    move/from16 v21, v19

    :goto_b
    const/16 v24, 0x1406

    const/16 v26, 0x2600

    const v22, 0x881a

    const/16 v23, 0x1908

    move-object/from16 v25, v10

    invoke-static/range {v20 .. v26}, LX96Merge478;->texture(IIIIILjava/nio/Buffer;I)I

    move-result v2

    aput v2, v0, v27

    mul-int/lit8 v0, v18, 0x4

    mul-int v0, v0, v19

    invoke-static {v0}, Ljava/nio/ByteBuffer;->allocateDirect(I)Ljava/nio/ByteBuffer;

    move-result-object v0

    invoke-static {}, Ljava/nio/ByteOrder;->nativeOrder()Ljava/nio/ByteOrder;

    move-result-object v2

    invoke-virtual {v0, v2}, Ljava/nio/ByteBuffer;->order(Ljava/nio/ByteOrder;)Ljava/nio/ByteBuffer;

    move-result-object v0

    invoke-virtual {v0}, Ljava/nio/ByteBuffer;->asIntBuffer()Ljava/nio/IntBuffer;

    move-result-object v0

    iget-wide v12, v14, LX96Merge478$Frame;->cx:D

    sget-object v2, LX96Merge478;->RG:[F

    aget v4, v2, v28

    float-to-double v5, v4

    sub-double/2addr v12, v5

    const/4 v5, 0x1

    aget v4, v2, v5

    float-to-double v5, v4

    div-double/2addr v12, v5

    const-wide v20, 0x408ff80000000000L    # 1023.0

    mul-double v12, v12, v20

    invoke-static {v12, v13}, Ljava/lang/Math;->rint(D)D

    move-result-wide v4

    double-to-int v4, v4

    iget-wide v5, v14, LX96Merge478$Frame;->cy:D

    aget v12, v2, v16

    float-to-double v12, v12

    sub-double/2addr v5, v12

    aget v2, v2, v27

    float-to-double v12, v2

    div-double/2addr v5, v12

    mul-double v5, v5, v20

    invoke-static {v5, v6}, Ljava/lang/Math;->rint(D)D

    move-result-wide v5

    double-to-int v2, v5

    shl-int/2addr v2, v11

    or-int/2addr v2, v4

    iget-wide v4, v14, LX96Merge478$Frame;->cz:D

    sget-object v6, LX96Merge478;->BZ:[F

    aget v11, v6, v28

    float-to-double v11, v11

    sub-double v11, v4, v11

    const/4 v5, 0x1

    aget v4, v6, v5

    float-to-double v5, v4

    div-double/2addr v11, v5

    mul-double v11, v11, v20

    invoke-static {v11, v12}, Ljava/lang/Math;->rint(D)D

    move-result-wide v4

    double-to-int v4, v4

    shl-int/lit8 v4, v4, 0x14

    or-int/2addr v2, v4

    move/from16 v4, v28

    :goto_c
    mul-int v5, v18, v19

    if-ge v4, v5, :cond_c

    invoke-virtual {v0, v2}, Ljava/nio/IntBuffer;->put(I)Ljava/nio/IntBuffer;

    add-int/lit8 v4, v4, 0x1

    goto :goto_c

    :cond_c
    iget-object v2, v14, LX96Merge478$Frame;->tex:[I

    const v22, 0x8368

    const/16 v24, 0x2601

    const v20, 0x8059

    const/16 v21, 0x1908

    move-object/from16 v23, v0

    invoke-static/range {v18 .. v24}, LX96Merge478;->texture(IIIIILjava/nio/Buffer;I)I

    move-result v0

    aput v0, v2, v16

    invoke-static {v14}, LX96Merge478;->picture(LX96Merge478$Frame;)[D

    move-result-object v0

    iput-object v0, v14, LX96Merge478$Frame;->sum:[D

    add-int/lit8 v9, v9, 0x1

    move-object v6, v1

    move/from16 v2, v16

    move/from16 v4, v28

    move-object/from16 v1, v30

    const/4 v0, 0x1

    const/4 v5, 0x4

    goto/16 :goto_1

    :cond_d
    move-object/from16 v30, v1

    move/from16 v16, v2

    move/from16 v28, v4

    const/16 v17, 0x14

    const/16 v27, 0x3

    invoke-static {}, Landroid/opengl/GLES30;->glGetError()I

    move-result v0

    sget-object v1, LX96Text478;->OLD:[[Ljava/lang/String;

    array-length v1, v1

    const/16 v2, 0x8

    add-int/2addr v1, v2

    if-nez v0, :cond_35

    new-array v0, v1, [Ljava/lang/String;

    new-array v4, v1, [I

    new-array v6, v1, [D

    new-array v7, v1, [Z

    const/16 v5, 0x1f01

    invoke-static {v5}, Landroid/opengl/GLES30;->glGetString(I)Ljava/lang/String;

    move-result-object v5

    const/16 v8, 0x1f02

    invoke-static {v8}, Landroid/opengl/GLES30;->glGetString(I)Ljava/lang/String;

    move-result-object v8

    new-instance v9, Ljava/lang/StringBuilder;

    const-string v13, "X96_478 merge test: "

    invoke-direct {v9, v13}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v9, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v14, ", "

    invoke-virtual {v9, v14}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v9, v8}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v5, "; each text against the exact sums: largest error of a frame\'s weights, error of its colours in 1/1023 (rms, largest)"

    invoke-virtual {v9, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v9}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v5

    invoke-static {v5}, Lacquire;->lg(Ljava/lang/String;)V

    move/from16 v8, v28

    move v9, v8

    :goto_d
    const-wide/16 v18, 0x0

    const-string v15, ""

    if-ge v8, v1, :cond_2b

    invoke-static {}, LX96Merge478;->pause()V

    invoke-static {}, Ljava/lang/System;->nanoTime()J

    move-result-wide v20

    if-ge v8, v2, :cond_e

    new-instance v5, Ljava/lang/StringBuilder;

    const-string v10, "W"

    invoke-direct {v5, v10}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v5, v8}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v5}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v5

    goto :goto_e

    :cond_e
    sget-object v5, LX96Text478;->OLD:[[Ljava/lang/String;

    add-int/lit8 v10, v8, -0x8

    aget-object v5, v5, v10

    aget-object v5, v5, v28

    :goto_e
    aput-object v5, v0, v8

    if-ge v8, v2, :cond_f

    invoke-static {v8}, LX96Merge478;->pre(I)Ljava/lang/String;

    move-result-object v5

    move-object v10, v5

    goto :goto_f

    :cond_f
    move-object v10, v15

    :goto_f
    if-ge v8, v2, :cond_10

    const-string v5, "#if defined(QUAD_BAYER)&&!defined(SABRE_RGB)\n#ifndef X96A\n#define X96A 0\n#endif\n#ifndef X96B\n#define X96B 0\n#endif\n#ifndef X96C\n#define X96C 0\n#endif\n#define X96W (4*X96C+2*X96B+X96A)\nint X96C0(ivec2 v){int i=((v.y&1)<<1)|(v.x&1);\n#if defined(BAYER_BGGR)\n#define X96S wzyx\n#define X96I(i) (3-i)\nreturn 3-i;\n#elif defined(BAYER_GRBG)\n#define X96S yxwz\n#define X96I(i) (i^1)\nreturn i^1;\n#elif defined(BAYER_GBRG)\n#define X96S zwxy\n#define X96I(i) (i^2)\nreturn i^2;\n#else\n#define X96S xyzw\n#define X96I(i) i\nreturn i;\n#endif\n}vec3 X96J(vec3 c){float h=.5*(c.x+c.y);float q=sqrt(max(.25*(c.x-c.y)*(c.x-c.y)+c.z*c.z,.0));float l1=h+q,l2=max(h-q,.0);vec2 u=(abs(c.z)>1e-6)?normalize(vec2(l1-c.y,c.z)):((c.x>=c.y)?vec2(1.,.0):vec2(.0,1.));vec2 v=vec2(-u.y,u.x);float an=(l1-l2)/max(l1+l2,1e-6);float a=l1*mix(1.,float(1.),an),b=l2*mix(1.,float(.5),an);return vec3(a*u.x*u.x+b*v.x*v.x,a*u.y*u.y+b*v.y*v.y,a*u.x*u.y+b*v.x*v.y);}void SampleNeighborhoodRBF(in vec2 uv,in vec3 cv,out vec3 ai,out vec3 aw){vec2 t=uv*(tex_size.xy*2.)-1.;ivec2 c=ivec2(floor(t));ivec2 lim=ivec2(tex_size.xy)*2;vec3 qc=X96J(cv);\n#if X96W==0\nvec3 cc=qc*float(1.);vec3 sw=vec3(.0),sv=vec3(.0),sx=vec3(.0),sy=vec3(.0);float gxx=.0,gyy=.0,gxy=.0,gxv=.0,gyv=.0,gvv=.0;float g1=1e30,g2=-1e30;vec2 r1=vec2(1e30),r2=vec2(-1e30);for(int y=-2;y<=2;++y){for(int x=-2;x<=2;++x){ivec2 p=c+ivec2(x,y);ivec2 v=p+((p&3)+1)/2;if(any(lessThan(v,ivec2(2)))||any(greaterThanEqual(v,lim)))continue;vec4 ce=vec4(texelFetch(bayer_texture,v>>1,0));int ch=X96C0(v);float val=ce[((v.y&1)<<1)|(v.x&1)]*gains[ch]+black_levels_times_gains[ch];vec2 d=vec2(p)+.5-t;if(ch==1||ch==2){float k=GetKernelWeight(d,qc);sw.g+=k;sv.g+=k*val;sx.g+=k*d.x;sy.g+=k*d.y;gxx+=k*d.x*d.x;gyy+=k*d.y*d.y;gxy+=k*d.x*d.y;gxv+=k*d.x*val;gyv+=k*d.y*val;gvv+=k*val*val;g1=min(g1,val);g2=max(g2,val);}else{float k=GetKernelWeight(d,cc);int o=ch==0?0:2;sw[o]+=k;sv[o]+=k*val;sx[o]+=k*d.x;sy[o]+=k*d.y;if(o==0){r1.x=min(r1.x,val);r2.x=max(r2.x,val);}else{r1.y=min(r1.y,val);r2.y=max(r2.y,val);}}}}\n#else\nvec3 sw=vec3(.0),sv=sw,sx=sw,sy=sw,L=vec3(1e30),H=-L;float gxx=.0,gyy=.0,gxy=.0,gxv=.0,gyv=.0,gvv=.0;vec4 e,G=gains.X96S,K=black_levels_times_gains.X96S;ivec2 z=(c-1)>>1;vec2 o=vec2(c)+.5-t;\n#define X96O(q) all(greaterThan(q,ivec2(0)))&&all(lessThan(q,lim/2))\n#if X96W > 4\n#define X96E texture(bayer_texture,(vec2(q)+.5)*tex_size.zw)\n#define X96U(x,y) vec2 s=abs(vec2(z&1)-vec2(x&1,y&1)),u=vec2(c&1)-2.+2.*vec2(x,y)-s,v=u-1.+2.*s;\n#else\n#define X96E texelFetch(bayer_texture,q,0)\n#define X96U(x,y) ivec2 s=q&1;vec2 u=vec2(2*q-s-c),v=vec2(2*q-1+s-c);\n#endif\n#define X96T(x,y) {ivec2 q=z+ivec2(x,y);X96U(x,y)if(X96O(q)){e=vec4(X96E)*G+K;X96M}}\n#if X96W != 4\nif(x96_fw<=.0){ai=sw;aw=sw;return;}\n#endif\n#if !X96B\n#define X96G {sw.g+=k;sv.g+=k*a;sx.g+=k*d.x;sy.g+=k*d.y;gxx+=k*d.x*d.x;gyy+=k*d.y*d.y;gxy+=k*d.x*d.y;gxv+=k*d.x*a;gyv+=k*d.y*a;gvv+=k*a*a;L.g=min(L.g,a);H.g=max(H.g,a);}\n#define X96N(o) {sw.o+=k;sv.o+=k*a;sx.o+=k*d.x;sy.o+=k*d.y;L.o=min(L.o,a);H.o=max(H.o,a);}\n#define X96P(i,a) {float k=GetKernelWeight(d,qc);if(i==1||i==2)X96G else if(i==0)X96N(r)else X96N(b)}\n#if X96W==4\nfor(int y=-2;y<=2;++y)for(int x=-2;x<=2;++x){ivec2 p=c+ivec2(x,y),v=p+((p&3)+1)/2,q=v>>1;if(!(X96O(q)))continue;e=vec4(texelFetch(bayer_texture,q,0))*G+K;v&=1;vec2 d=vec2(p)+.5-t,f=v.y==0?e.xy:e.zw;float a=v.x==0?f.x:f.y;int i=X96C0(v);X96P(i,a)}\n#else\n#define X96Q(i,X,Y) if(abs(X)<2.5&&abs(Y)<2.5){float a=e[i];vec2 d=vec2(X,Y)+o;const int n=X96I(i);X96P(n,a)}\n#define X96M X96Q(0,u.x,u.y)X96Q(1,v.x,u.y)X96Q(2,u.x,v.y)X96Q(3,v.x,v.y)\n#endif\n#else\nvec4 W=vec4(.0),V=W,A=W,B=W,M=W+1e30,N=-M;\n#define X96M vec4 X=vec2(u.x,v.x).xyxy+o.x,Y=vec2(u.y,v.y).xxyy+o.y;bvec4 m=lessThan(abs(vec4(u,v)),vec4(2.5));m=bvec4(m.x&&m.y,m.z&&m.y,m.x&&m.w,m.z&&m.w);vec4 k=mix(vec4(.0),exp2(-.5*(X*X*qc.x+Y*Y*qc.y+X*Y*qc.z*2.))+.00005,m),h=k*e,f=k*X,g=k*Y;W+=k;V+=h;A+=f;B+=g;M=min(M,mix(vec4(1e30),e,m));N=max(N,mix(vec4(-1e30),e,m));X=X.X96S;Y=Y.X96S;f=f.X96S;h=h.X96S;gxx+=dot(f.yz,X.yz);gyy+=dot(g.X96S.yz,Y.yz);gxy+=dot(f.yz,Y.yz);gxv+=dot(h.yz,X.yz);gyv+=dot(h.yz,Y.yz);gvv+=dot(h.yz,e.X96S.yz);\n#endif\n#if X96A\nX96T(0,0)X96T(1,0)X96T(2,0)X96T(0,1)X96T(1,1)X96T(2,1)X96T(0,2)X96T(1,2)X96T(2,2)\n#elif X96W != 4\nfor(int y=-1;y<=1;++y)for(int x=-1;x<=1;++x)X96T(x+1,y+1)\n#endif\n#if X96B\n#define X96R(f) vec3(f.X96S.x,f.X96S.y+f.X96S.z,f.X96S.w)\nsw=X96R(W);sv=X96R(V);sx=X96R(A);sy=X96R(B);M=M.X96S;N=N.X96S;L=vec3(M.x,min(M.y,M.z),M.w);H=vec3(N.x,max(N.y,N.z),N.w);\n#endif\nfloat g1=L.g,g2=H.g;vec2 r1=L.rb,r2=H.rb;\n#endif\nif(sw.r>.0&&sw.g>.0&&sw.b>.0){vec3 m=sv/sw,mx=sx/sw,my=sy/sw;float cxx=gxx-sw.g*mx.g*mx.g,cyy=gyy-sw.g*my.g*my.g,cxy=gxy-sw.g*mx.g*my.g;float cxv=gxv-sw.g*mx.g*m.g,cyv=gyv-sw.g*my.g*m.g;float det=cxx*cyy-cxy*cxy;vec2 gd=vec2(.0);if(det>1e-4*sw.g*sw.g)gd=vec2(cyy*cxv-cxy*cyv,cxx*cyv-cxy*cxv)/det;float gr=(g2-g1)*float(.0);float vt=gvv-sw.g*m.g*m.g;float ve=gd.x*cxv+gd.y*cyv;gd*=clamp(ve/max(vt,1e-12),.0,1.);if(x96_fw<float(X96_FWMIN))gd=vec2(.0);float g0=clamp(m.g-float(1.)*dot(gd,vec2(mx.g,my.g)),g1,g2);float r0=clamp(m.r-float(1.)*dot(gd,vec2(mx.r,my.r)),r1.x-gr,r2.x+gr);float b0=clamp(m.b-float(1.)*dot(gd,vec2(mx.b,my.b)),r1.y-gr,r2.y+gr);if(gains.y<7e-4||gains.y>2.3e-3)sw*=inversesqrt(gains.y*959.);ai=vec3(r0,g0,b0)*sw;aw=sw;return;}X96NatSampleNeighborhoodRBF(uv,cv,ai,aw);}\n#endif\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n"

    goto :goto_10

    :cond_10
    sget-object v5, LX96Text478;->OLD:[[Ljava/lang/String;

    add-int/lit8 v23, v8, -0x8

    aget-object v5, v5, v23

    const/16 v22, 0x1

    aget-object v23, v5, v22

    move-object/from16 v5, v23

    :goto_10
    move-object/from16 v2, p0

    invoke-static {v2, v10, v5}, LX96Merge478;->program(Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;

    move-result-object v5

    invoke-static {v5}, LX96Merge478;->link(Ljava/lang/String;)I

    move-result v5

    aput v5, v4, v8

    invoke-static {}, Ljava/lang/System;->nanoTime()J

    move-result-wide v24

    sub-long v24, v24, v20

    aget v5, v4, v8

    if-nez v5, :cond_12

    aget-object v5, v0, v8

    sget-object v10, LX96Merge478;->log:Ljava/lang/String;

    invoke-virtual {v10}, Ljava/lang/String;->length()I

    move-result v10

    const/16 v15, 0x12c

    if-le v10, v15, :cond_11

    sget-object v10, LX96Merge478;->log:Ljava/lang/String;

    move/from16 v12, v28

    invoke-virtual {v10, v12, v15}, Ljava/lang/String;->substring(II)Ljava/lang/String;

    move-result-object v10

    goto :goto_11

    :cond_11
    sget-object v10, LX96Merge478;->log:Ljava/lang/String;

    :goto_11
    const/16 v12, 0x20

    invoke-virtual {v10, v11, v12}, Ljava/lang/String;->replace(CC)Ljava/lang/String;

    move-result-object v10

    new-instance v12, Ljava/lang/StringBuilder;

    invoke-direct {v12, v13}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v12, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v5, " refused by the driver: "

    invoke-virtual {v12, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v12, v10}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v12}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v5

    invoke-static {v5}, Lacquire;->lg(Ljava/lang/String;)V

    move-object/from16 v26, v0

    move-object/from16 v20, v6

    move-object/from16 v40, v7

    move v0, v9

    move-object/from16 v12, v30

    const/4 v5, 0x1

    const/16 v29, 0x4

    move v9, v8

    goto/16 :goto_26

    :cond_12
    new-instance v10, Ljava/lang/StringBuilder;

    invoke-direct {v10}, Ljava/lang/StringBuilder;-><init>()V

    const/4 v5, 0x1

    aput-boolean v5, v7, v8

    move-object/from16 v12, v30

    array-length v5, v12

    new-array v5, v5, [[D

    move-object/from16 v26, v0

    const/4 v11, 0x0

    :goto_12
    array-length v0, v12

    const-string v30, " WRONG"

    if-gt v11, v0, :cond_24

    const/high16 v31, 0x3f800000    # 1.0f

    const/4 v0, 0x7

    move/from16 v32, v0

    if-le v8, v0, :cond_13

    array-length v0, v12

    if-ge v11, v0, :cond_13

    aget-object v0, v12, v11

    iget v0, v0, LX96Merge478$Frame;->light:F

    cmpl-float v0, v0, v31

    if-eqz v0, :cond_13

    move-object/from16 v35, v5

    move-object/from16 v20, v6

    move-object/from16 v40, v7

    move/from16 v41, v9

    const/16 v29, 0x4

    move v9, v8

    goto/16 :goto_21

    :cond_13
    array-length v0, v12

    if-ge v11, v0, :cond_14

    aget-object v0, v12, v11

    iget v0, v0, LX96Merge478$Frame;->s:I

    move/from16 v33, v0

    goto :goto_13

    :cond_14
    const/16 v33, 0x1

    :goto_13
    const v0, 0x8d40

    aget v2, v3, v33

    invoke-static {v0, v2}, Landroid/opengl/GLES30;->glBindFramebuffer(II)V

    const/16 v0, 0xc11

    invoke-static {v0}, Landroid/opengl/GLES30;->glDisable(I)V

    const/4 v2, 0x0

    invoke-static {v2, v2, v2, v2}, Landroid/opengl/GLES30;->glClearColor(FFFF)V

    const/16 v20, 0x4000

    invoke-static/range {v20 .. v20}, Landroid/opengl/GLES30;->glClear(I)V

    move/from16 v20, v0

    array-length v0, v12

    const/16 v34, 0xbe2

    if-ge v11, v0, :cond_15

    invoke-static/range {v34 .. v34}, Landroid/opengl/GLES30;->glDisable(I)V

    aget v0, v4, v8

    aget-object v2, v12, v11

    invoke-static {v0, v2}, LX96Merge478;->use(ILX96Merge478$Frame;)V

    move-object/from16 v35, v5

    move/from16 v0, v27

    const/4 v2, 0x0

    const/4 v5, 0x4

    invoke-static {v5, v2, v0}, Landroid/opengl/GLES30;->glDrawArrays(III)V

    aget-object v0, v12, v11

    iget-object v0, v0, LX96Merge478$Frame;->sum:[D

    move-object/from16 v40, v7

    move/from16 v41, v9

    const/4 v5, 0x4

    const/4 v7, 0x3

    goto/16 :goto_18

    :cond_15
    move-object/from16 v35, v5

    invoke-static/range {v34 .. v34}, Landroid/opengl/GLES30;->glEnable(I)V

    const v0, 0x8006

    invoke-static {v0}, Landroid/opengl/GLES30;->glBlendEquation(I)V

    const/4 v5, 0x1

    invoke-static {v5, v5}, Landroid/opengl/GLES30;->glBlendFunc(II)V

    invoke-static/range {v20 .. v20}, Landroid/opengl/GLES30;->glEnable(I)V

    aget-object v0, v12, v16

    iget-object v0, v0, LX96Merge478$Frame;->sum:[D

    array-length v0, v0

    new-array v2, v0, [D

    const/16 v22, 0x5

    move/from16 v36, v5

    const/16 v5, 0x8

    move-object/from16 v37, v2

    if-ge v8, v5, :cond_16

    move/from16 v23, v5

    const/4 v5, 0x4

    new-array v2, v5, [I

    const/16 v28, 0x0

    aput v16, v2, v28

    aput v32, v2, v36

    aput v23, v2, v16

    const/16 v27, 0x3

    aput v22, v2, v27

    goto :goto_14

    :cond_16
    const/4 v5, 0x4

    const/16 v27, 0x3

    const/16 v28, 0x0

    new-array v2, v5, [I

    aput v16, v2, v28

    aput v27, v2, v36

    aput v5, v2, v16

    aput v22, v2, v27

    :goto_14
    array-length v5, v2

    move-object/from16 v22, v2

    const/4 v2, 0x0

    :goto_15
    if-ge v2, v5, :cond_19

    aget v32, v22, v2

    move/from16 v38, v2

    aget v2, v4, v8

    move/from16 v39, v5

    aget-object v5, v12, v32

    invoke-static {v2, v5}, LX96Merge478;->use(ILX96Merge478$Frame;)V

    const/4 v2, 0x0

    :goto_16
    aget-object v5, v12, v32

    iget v5, v5, LX96Merge478$Frame;->H:I

    if-ge v2, v5, :cond_17

    aget-object v5, v12, v32

    iget v5, v5, LX96Merge478$Frame;->W:I

    move-object/from16 v40, v7

    const/16 v7, 0x100

    move/from16 v41, v9

    const/4 v9, 0x0

    invoke-static {v9, v2, v5, v7}, Landroid/opengl/GLES30;->glScissor(IIII)V

    const/4 v5, 0x4

    const/4 v7, 0x3

    invoke-static {v5, v9, v7}, Landroid/opengl/GLES30;->glDrawArrays(III)V

    invoke-static {}, Landroid/opengl/GLES30;->glFlush()V

    add-int/lit16 v2, v2, 0x100

    move-object/from16 v7, v40

    move/from16 v9, v41

    goto :goto_16

    :cond_17
    move-object/from16 v40, v7

    move/from16 v41, v9

    const/4 v5, 0x4

    const/4 v7, 0x3

    const/4 v2, 0x0

    :goto_17
    if-ge v2, v0, :cond_18

    aget-wide v42, v37, v2

    aget-object v9, v12, v32

    iget-object v9, v9, LX96Merge478$Frame;->sum:[D

    aget-wide v44, v9, v2

    add-double v42, v42, v44

    aput-wide v42, v37, v2

    add-int/lit8 v2, v2, 0x1

    goto :goto_17

    :cond_18
    add-int/lit8 v2, v38, 0x1

    move/from16 v5, v39

    move-object/from16 v7, v40

    move/from16 v9, v41

    goto :goto_15

    :cond_19
    move-object/from16 v40, v7

    move/from16 v41, v9

    const/4 v5, 0x4

    const/4 v7, 0x3

    invoke-static/range {v20 .. v20}, Landroid/opengl/GLES30;->glDisable(I)V

    invoke-static/range {v34 .. v34}, Landroid/opengl/GLES30;->glDisable(I)V

    move-object/from16 v0, v37

    :goto_18
    sget-object v2, LX96Merge478;->PART:[[I

    aget-object v2, v2, v33

    invoke-static {v2}, LX96Merge478;->read([I)[D

    move-result-object v2

    array-length v9, v12

    if-ge v11, v9, :cond_1a

    aget-object v9, v12, v11

    iget v9, v9, LX96Merge478$Frame;->light:F

    move/from16 v5, v31

    invoke-static {v5, v9}, Ljava/lang/Math;->max(FF)F

    move-result v5

    move v9, v8

    float-to-double v7, v5

    goto :goto_19

    :cond_1a
    move v9, v8

    const-wide/high16 v7, 0x3ff0000000000000L    # 1.0

    :goto_19
    invoke-static {v0, v2, v7, v8}, LX96Merge478;->compare([D[DD)[D

    move-result-object v0

    array-length v5, v12

    if-ge v11, v5, :cond_1b

    aget-object v5, v12, v11

    iget-boolean v5, v5, LX96Merge478$Frame;->dots:Z

    if-eqz v5, :cond_1b

    const/4 v7, 0x1

    goto :goto_1a

    :cond_1b
    const/4 v7, 0x0

    :goto_1a
    const/16 v28, 0x0

    aget-wide v31, v0, v28

    const-wide v33, 0x3f947ae147ae147bL    # 0.02

    cmpg-double v5, v31, v33

    if-gez v5, :cond_1e

    const/4 v5, 0x1

    aget-wide v31, v0, v5

    const/16 v29, 0x4

    if-eqz v7, :cond_1c

    const/4 v8, 0x6

    goto :goto_1b

    :cond_1c
    move/from16 v8, v16

    :goto_1b
    move-object/from16 v20, v6

    int-to-double v5, v8

    cmpg-double v5, v31, v5

    if-gez v5, :cond_1f

    aget-wide v5, v0, v16

    if-eqz v7, :cond_1d

    const/16 v7, 0x3c

    goto :goto_1c

    :cond_1d
    move/from16 v7, v17

    :goto_1c
    int-to-double v7, v7

    cmpg-double v5, v5, v7

    if-gez v5, :cond_1f

    const/4 v6, 0x1

    goto :goto_1d

    :cond_1e
    move-object/from16 v20, v6

    const/16 v29, 0x4

    :cond_1f
    const/4 v6, 0x0

    :goto_1d
    array-length v5, v12

    if-ge v11, v5, :cond_20

    aput-object v2, v35, v11

    :cond_20
    aget-boolean v2, v40, v9

    and-int/2addr v2, v6

    aput-boolean v2, v40, v9

    if-nez v11, :cond_21

    move-object v2, v15

    goto :goto_1e

    :cond_21
    move-object v2, v14

    :goto_1e
    invoke-virtual {v10, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    array-length v2, v12

    if-ne v11, v2, :cond_22

    const-string v2, "four in strips "

    goto :goto_1f

    :cond_22
    move-object v2, v15

    :goto_1f
    invoke-virtual {v10, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    sget-object v2, Ljava/util/Locale;->US:Ljava/util/Locale;

    const/16 v28, 0x0

    aget-wide v7, v0, v28

    const-wide/high16 v31, 0x4059000000000000L    # 100.0

    mul-double v7, v7, v31

    invoke-static {v7, v8}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v7

    const/4 v5, 0x1

    aget-wide v31, v0, v5

    invoke-static/range {v31 .. v32}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v8

    aget-wide v31, v0, v16

    invoke-static/range {v31 .. v32}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v0

    filled-new-array {v7, v8, v0}, [Ljava/lang/Object;

    move-result-object v0

    const-string v7, "%.1f%% %.2f/%.1f"

    invoke-static {v2, v7, v0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    invoke-virtual {v10, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    if-eqz v6, :cond_23

    move-object v0, v15

    goto :goto_20

    :cond_23
    move-object/from16 v0, v30

    :goto_20
    invoke-virtual {v10, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    :goto_21
    add-int/lit8 v11, v11, 0x1

    move-object/from16 v2, p0

    move v8, v9

    move-object/from16 v6, v20

    move-object/from16 v5, v35

    move-object/from16 v7, v40

    move/from16 v9, v41

    const/16 v27, 0x3

    goto/16 :goto_12

    :cond_24
    move-object/from16 v35, v5

    move-object/from16 v20, v6

    move-object/from16 v40, v7

    move/from16 v41, v9

    const/16 v29, 0x4

    move v9, v8

    invoke-static {}, Landroid/opengl/GLES30;->glGetError()I

    move-result v0

    if-eqz v0, :cond_25

    const/16 v28, 0x0

    aput-boolean v28, v40, v9

    const-string v2, " GL 0x"

    invoke-virtual {v10, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-static {v0}, Ljava/lang/Integer;->toHexString(I)Ljava/lang/String;

    move-result-object v0

    invoke-virtual {v10, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    :cond_25
    aget-object v0, v26, v9

    aget-boolean v2, v40, v9

    if-eqz v2, :cond_26

    const-string v30, " right"

    :cond_26
    move-object/from16 v2, v30

    invoke-static {v10}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v6

    const-wide/32 v7, 0xf4240

    div-long v7, v24, v7

    new-instance v10, Ljava/lang/StringBuilder;

    invoke-direct {v10, v13}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v10, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v10, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, " | "

    invoke-virtual {v10, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v10, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, " | compiled in "

    invoke-virtual {v10, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v10, v7, v8}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v0, " ms"

    invoke-virtual {v10, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v10}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    const/16 v0, 0x8

    if-lt v9, v0, :cond_27

    aget-boolean v0, v40, v9

    const/4 v5, 0x1

    xor-int/2addr v0, v5

    or-int v0, v41, v0

    goto :goto_22

    :cond_27
    const/4 v5, 0x1

    move/from16 v0, v41

    :goto_22
    aget-boolean v2, v40, v9

    if-nez v2, :cond_2a

    const/16 v2, 0x9

    :goto_23
    array-length v6, v12

    if-ge v2, v6, :cond_2a

    aget-object v6, v26, v9

    aget-object v7, v12, v2

    iget v7, v7, LX96Merge478$Frame;->s:I

    if-nez v7, :cond_28

    const-string v7, "full width"

    goto :goto_24

    :cond_28
    const-string v7, "full height"

    :goto_24
    aget-object v8, v12, v2

    iget-wide v10, v8, LX96Merge478$Frame;->fx:D

    cmpl-double v8, v10, v18

    if-nez v8, :cond_29

    const-string v8, ", not shifted"

    goto :goto_25

    :cond_29
    const-string v8, ", shifted"

    :goto_25
    aget-object v10, v12, v2

    aget-object v11, v35, v2

    invoke-static {v10, v11}, LX96Merge478;->shares(LX96Merge478$Frame;[D)Ljava/lang/String;

    move-result-object v10

    new-instance v11, Ljava/lang/StringBuilder;

    invoke-direct {v11, v13}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v11, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v6, " share of its weight that a photosite gets, "

    invoke-virtual {v11, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v11, v7}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v11, v8}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v6, ": "

    invoke-virtual {v11, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v11, v10}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v11}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v6

    invoke-static {v6}, Lacquire;->lg(Ljava/lang/String;)V

    add-int/lit8 v2, v2, 0x1

    goto :goto_23

    :cond_2a
    :goto_26
    add-int/lit8 v8, v9, 0x1

    move v9, v0

    move-object/from16 v30, v12

    move-object/from16 v6, v20

    move-object/from16 v0, v26

    move-object/from16 v7, v40

    const/16 v2, 0x8

    const/16 v11, 0xa

    const/4 v12, 0x0

    const/16 v27, 0x3

    const/16 v28, 0x0

    goto/16 :goto_d

    :cond_2b
    move-object/from16 v26, v0

    move-object v0, v6

    move-object/from16 v40, v7

    move/from16 v41, v9

    move-object/from16 v12, v30

    invoke-static {v4, v0, v12, v3}, LX96Merge478;->time([I[D[LX96Merge478$Frame;[I)V

    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2}, Ljava/lang/StringBuilder;-><init>()V

    const/4 v3, 0x0

    const/4 v12, 0x0

    :goto_27
    if-ge v3, v1, :cond_31

    aget-wide v4, v0, v3

    cmpl-double v4, v4, v18

    if-lez v4, :cond_2f

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->length()I

    move-result v4

    if-nez v4, :cond_2c

    move-object v4, v15

    goto :goto_28

    :cond_2c
    move-object v4, v14

    :goto_28
    invoke-virtual {v2, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    aget-object v4, v26, v3

    invoke-virtual {v2, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    sget-object v4, Ljava/util/Locale;->US:Ljava/util/Locale;

    aget-wide v5, v0, v3

    invoke-static {v5, v6}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v5

    filled-new-array {v5}, [Ljava/lang/Object;

    move-result-object v5

    const-string v6, " %.0f"

    invoke-static {v4, v6, v5}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v4

    invoke-virtual {v2, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    aget-boolean v4, v40, v3

    if-eqz v4, :cond_2d

    move-object v4, v15

    goto :goto_29

    :cond_2d
    const-string v4, " (wrong)"

    :goto_29
    invoke-virtual {v2, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const/16 v5, 0x8

    if-ge v3, v5, :cond_30

    aget-boolean v4, v40, v3

    if-eqz v4, :cond_30

    aget-wide v6, v0, v3

    if-nez v12, :cond_2e

    const-wide v8, 0x3fed70a3d70a3d71L    # 0.92

    const/16 v28, 0x0

    aget-wide v10, v0, v28

    mul-double/2addr v10, v8

    goto :goto_2a

    :cond_2e
    aget-wide v10, v0, v12

    :goto_2a
    cmpg-double v4, v6, v10

    if-gez v4, :cond_30

    move v12, v3

    goto :goto_2b

    :cond_2f
    const/16 v5, 0x8

    :cond_30
    :goto_2b
    add-int/lit8 v3, v3, 0x1

    goto :goto_27

    :cond_31
    invoke-static {v2}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    const/16 v28, 0x0

    aget-boolean v1, v40, v28

    if-eqz v1, :cond_32

    move-object v1, v15

    goto :goto_2c

    :cond_32
    const-string v1, "; W0 itself is not right"

    :goto_2c
    if-eqz v41, :cond_33

    goto :goto_2d

    :cond_33
    const-string v15, "; the texts of 474 and 477 look right here, so this test does not see their fault"

    :goto_2d
    new-instance v2, Ljava/lang/StringBuilder;

    const-string v3, "X96_478 merge test: ms for a 50 MP frame: "

    invoke-direct {v2, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v15}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    const/16 v28, 0x0

    aget-boolean v0, v40, v28

    if-eqz v0, :cond_34

    if-eqz v41, :cond_34

    return v12

    :cond_34
    return v28

    :cond_35
    new-instance v1, Ljava/io/IOException;

    invoke-static {v0}, Ljava/lang/Integer;->toHexString(I)Ljava/lang/String;

    move-result-object v0

    new-instance v2, Ljava/lang/StringBuilder;

    const-string v3, "GL 0x"

    invoke-direct {v2, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-direct {v1, v0}, Ljava/io/IOException;-><init>(Ljava/lang/String;)V

    throw v1
.end method

.method static exact(LX96Merge478$Frame;II[D)V
    .locals 58

    move-object/from16 v0, p0

    move/from16 v1, p1

    move/from16 v2, p2

    int-to-double v3, v1

    const-wide/high16 v5, 0x3fe0000000000000L    # 0.5

    add-double/2addr v3, v5

    const/4 v7, 0x0

    invoke-virtual {v0, v7, v1, v2}, LX96Merge478$Frame;->at(III)D

    move-result-wide v8

    iget v10, v0, LX96Merge478$Frame;->W:I

    int-to-double v10, v10

    mul-double/2addr v8, v10

    add-double/2addr v3, v8

    const-wide/high16 v8, 0x3ff0000000000000L    # 1.0

    sub-double/2addr v3, v8

    int-to-double v10, v2

    add-double/2addr v10, v5

    const/4 v12, 0x1

    invoke-virtual {v0, v12, v1, v2}, LX96Merge478$Frame;->at(III)D

    move-result-wide v13

    iget v15, v0, LX96Merge478$Frame;->H:I

    move-wide/from16 v16, v5

    int-to-double v5, v15

    mul-double/2addr v13, v5

    add-double/2addr v10, v13

    sub-double/2addr v10, v8

    const/4 v5, 0x2

    invoke-virtual {v0, v5, v1, v2}, LX96Merge478$Frame;->at(III)D

    move-result-wide v1

    invoke-static {v3, v4}, Ljava/lang/Math;->floor(D)D

    move-result-wide v13

    double-to-int v6, v13

    invoke-static {v10, v11}, Ljava/lang/Math;->floor(D)D

    move-result-wide v13

    double-to-int v13, v13

    iget-wide v14, v0, LX96Merge478$Frame;->cx:D

    move/from16 v18, v7

    move-wide/from16 v19, v8

    iget-wide v7, v0, LX96Merge478$Frame;->cy:D

    add-double/2addr v14, v7

    mul-double v14, v14, v16

    iget-wide v7, v0, LX96Merge478$Frame;->cx:D

    move v9, v12

    move/from16 p1, v13

    iget-wide v12, v0, LX96Merge478$Frame;->cy:D

    sub-double/2addr v7, v12

    const-wide/high16 v12, 0x3fd0000000000000L    # 0.25

    mul-double/2addr v7, v12

    iget-wide v12, v0, LX96Merge478$Frame;->cx:D

    move/from16 p2, v9

    move-wide/from16 v21, v10

    iget-wide v9, v0, LX96Merge478$Frame;->cy:D

    sub-double/2addr v12, v9

    mul-double/2addr v7, v12

    iget-wide v9, v0, LX96Merge478$Frame;->cz:D

    iget-wide v11, v0, LX96Merge478$Frame;->cz:D

    mul-double/2addr v9, v11

    add-double/2addr v7, v9

    invoke-static {v7, v8}, Ljava/lang/Math;->sqrt(D)D

    move-result-wide v7

    add-double v9, v14, v7

    sub-double/2addr v14, v7

    const-wide/16 v7, 0x0

    invoke-static {v14, v15, v7, v8}, Ljava/lang/Math;->max(DD)D

    move-result-wide v11

    iget-wide v13, v0, LX96Merge478$Frame;->cz:D

    invoke-static {v13, v14}, Ljava/lang/Math;->abs(D)D

    move-result-wide v13

    const-wide v7, 0x3eb0c6f7a0b5ed8dL    # 1.0E-6

    cmpl-double v13, v13, v7

    if-lez v13, :cond_0

    iget-wide v13, v0, LX96Merge478$Frame;->cy:D

    sub-double v13, v9, v13

    move v15, v5

    move/from16 v23, v6

    iget-wide v5, v0, LX96Merge478$Frame;->cz:D

    invoke-static {v13, v14, v5, v6}, Ljava/lang/Math;->hypot(DD)D

    move-result-wide v24

    div-double v13, v13, v24

    div-double v5, v5, v24

    goto :goto_1

    :cond_0
    move v15, v5

    move/from16 v23, v6

    iget-wide v5, v0, LX96Merge478$Frame;->cx:D

    iget-wide v13, v0, LX96Merge478$Frame;->cy:D

    cmpl-double v5, v5, v13

    if-ltz v5, :cond_1

    move-wide/from16 v13, v19

    goto :goto_0

    :cond_1
    const-wide/16 v13, 0x0

    :goto_0
    sub-double v5, v19, v13

    :goto_1
    sub-double v24, v9, v11

    mul-double v24, v24, v16

    move-wide/from16 v26, v1

    add-double v1, v9, v11

    invoke-static {v1, v2, v7, v8}, Ljava/lang/Math;->max(DD)D

    move-result-wide v1

    div-double v24, v24, v1

    sub-double v1, v19, v24

    mul-double/2addr v11, v1

    mul-double v1, v9, v13

    mul-double/2addr v1, v13

    mul-double v7, v11, v5

    mul-double/2addr v7, v5

    add-double/2addr v1, v7

    mul-double v7, v9, v5

    mul-double/2addr v7, v5

    mul-double v24, v11, v13

    mul-double v24, v24, v13

    add-double v7, v7, v24

    sub-double/2addr v9, v11

    mul-double/2addr v9, v13

    mul-double/2addr v5, v9

    const/4 v10, 0x3

    new-array v11, v10, [D

    new-array v12, v10, [D

    new-array v13, v10, [D

    new-array v14, v10, [D

    new-array v9, v10, [D

    const-wide v24, 0x46293e5939a08ceaL    # 1.0E30

    aput-wide v24, v9, v18

    aput-wide v24, v9, p2

    aput-wide v24, v9, v15

    move/from16 v24, v15

    new-array v15, v10, [D

    const-wide v28, -0x39d6c1a6c65f7316L    # -1.0E30

    aput-wide v28, v15, v18

    aput-wide v28, v15, p2

    aput-wide v28, v15, v24

    const/16 v25, -0x2

    move-wide/from16 v41, v1

    move/from16 v10, v25

    const-wide/16 v29, 0x0

    const-wide/16 v31, 0x0

    const-wide/16 v33, 0x0

    const-wide/16 v35, 0x0

    const-wide/16 v37, 0x0

    const-wide/16 v39, 0x0

    :goto_2
    move/from16 v1, v24

    if-gt v10, v1, :cond_4

    move/from16 v2, v25

    :goto_3
    move/from16 v24, v1

    if-gt v2, v1, :cond_3

    add-int v1, v23, v2

    move/from16 v43, v2

    add-int v2, p1, v10

    shr-int/lit8 v44, v2, 0x1

    and-int/lit8 v44, v44, 0x1

    mul-int/lit8 v44, v44, 0x2

    shr-int/lit8 v45, v1, 0x1

    and-int/lit8 v45, v45, 0x1

    add-int v44, v44, v45

    add-int/lit8 v45, v44, 0x1

    move-wide/from16 v46, v3

    div-int/lit8 v3, v45, 0x2

    move-wide/from16 v48, v5

    int-to-double v4, v1

    add-double v4, v4, v16

    sub-double v4, v4, v46

    move-wide/from16 v50, v4

    int-to-double v4, v2

    add-double v4, v4, v16

    sub-double v4, v4, v21

    mul-double v52, v50, v50

    mul-double v52, v52, v41

    mul-double v54, v4, v4

    mul-double v54, v54, v7

    add-double v52, v52, v54

    move v6, v1

    move/from16 v45, v2

    const-wide/high16 v1, 0x4000000000000000L    # 2.0

    mul-double v54, v50, v1

    mul-double v54, v54, v4

    mul-double v54, v54, v48

    add-double v52, v52, v54

    const-wide/high16 v54, -0x4020000000000000L    # -0.5

    move-wide/from16 v56, v4

    mul-double v4, v52, v54

    invoke-static {v1, v2, v4, v5}, Ljava/lang/Math;->pow(DD)D

    move-result-wide v1

    const-wide v4, 0x3f0a36e2eb1c432dL    # 5.0E-5

    add-double/2addr v1, v4

    iget-object v4, v0, LX96Merge478$Frame;->ph:[D

    iget v5, v0, LX96Merge478$Frame;->W:I

    mul-int v5, v5, v45

    add-int/2addr v5, v6

    aget-wide v4, v4, v5

    sget-object v6, LX96Merge478;->GAIN:[F

    aget v6, v6, v44

    move-wide/from16 v52, v1

    float-to-double v1, v6

    mul-double/2addr v4, v1

    sget-object v1, LX96Merge478;->BLACK:[F

    aget v1, v1, v44

    float-to-double v1, v1

    add-double/2addr v4, v1

    iget v1, v0, LX96Merge478$Frame;->light:F

    float-to-double v1, v1

    mul-double/2addr v4, v1

    aget-wide v1, v11, v3

    add-double v1, v1, v52

    aput-wide v1, v11, v3

    aget-wide v1, v12, v3

    mul-double v44, v52, v4

    add-double v1, v1, v44

    aput-wide v1, v12, v3

    aget-wide v1, v13, v3

    mul-double v54, v52, v50

    add-double v1, v1, v54

    aput-wide v1, v13, v3

    aget-wide v1, v14, v3

    mul-double v52, v52, v56

    add-double v1, v1, v52

    aput-wide v1, v14, v3

    aget-wide v1, v9, v3

    invoke-static {v1, v2, v4, v5}, Ljava/lang/Math;->min(DD)D

    move-result-wide v1

    aput-wide v1, v9, v3

    aget-wide v1, v15, v3

    invoke-static {v1, v2, v4, v5}, Ljava/lang/Math;->max(DD)D

    move-result-wide v1

    aput-wide v1, v15, v3

    move/from16 v1, p2

    if-ne v3, v1, :cond_2

    move-object v1, v9

    mul-double v2, v54, v50

    add-double v29, v29, v2

    mul-double v2, v52, v56

    add-double v31, v31, v2

    mul-double v2, v54, v56

    add-double v33, v33, v2

    mul-double v54, v54, v4

    add-double v35, v35, v54

    mul-double v52, v52, v4

    add-double v37, v37, v52

    mul-double v44, v44, v4

    add-double v39, v39, v44

    goto :goto_4

    :cond_2
    move-object v1, v9

    :goto_4
    add-int/lit8 v2, v43, 0x1

    move-object v9, v1

    move/from16 v1, v24

    move-wide/from16 v3, v46

    move-wide/from16 v5, v48

    const/16 p2, 0x1

    goto/16 :goto_3

    :cond_3
    move-wide/from16 v46, v3

    move-wide/from16 v48, v5

    move-object v1, v9

    add-int/lit8 v10, v10, 0x1

    const/16 p2, 0x1

    goto/16 :goto_2

    :cond_4
    move-object v1, v9

    move/from16 v9, p2

    aget-wide v2, v12, v9

    aget-wide v4, v11, v9

    div-double/2addr v2, v4

    aget-wide v6, v13, v9

    div-double/2addr v6, v4

    aget-wide v8, v14, v9

    div-double/2addr v8, v4

    mul-double v16, v4, v6

    mul-double v16, v16, v6

    sub-double v29, v29, v16

    mul-double v16, v4, v8

    mul-double v16, v16, v8

    sub-double v31, v31, v16

    mul-double v16, v4, v6

    mul-double v16, v16, v8

    sub-double v33, v33, v16

    mul-double/2addr v6, v4

    mul-double/2addr v6, v2

    sub-double v35, v35, v6

    mul-double/2addr v8, v4

    mul-double/2addr v8, v2

    sub-double v37, v37, v8

    mul-double v6, v29, v31

    mul-double v8, v33, v33

    sub-double/2addr v6, v8

    const-wide v8, 0x3f1a36e2eb1c432dL    # 1.0E-4

    mul-double/2addr v8, v4

    mul-double/2addr v8, v4

    cmpl-double v8, v6, v8

    if-lez v8, :cond_5

    const-wide v8, 0x3fee666666666666L    # 0.95

    cmpl-double v8, v26, v8

    if-ltz v8, :cond_5

    mul-double v31, v31, v35

    mul-double v8, v33, v37

    sub-double v31, v31, v8

    div-double v31, v31, v6

    mul-double v29, v29, v37

    mul-double v33, v33, v35

    sub-double v29, v29, v33

    div-double v29, v29, v6

    mul-double v35, v35, v31

    mul-double v37, v37, v29

    add-double v35, v35, v37

    mul-double/2addr v4, v2

    mul-double/2addr v4, v2

    sub-double v2, v39, v4

    const-wide v4, 0x3d719799812dea11L    # 1.0E-12

    invoke-static {v2, v3, v4, v5}, Ljava/lang/Math;->max(DD)D

    move-result-wide v2

    div-double v2, v35, v2

    move-wide/from16 v4, v19

    invoke-static {v4, v5, v2, v3}, Ljava/lang/Math;->min(DD)D

    move-result-wide v2

    const-wide/16 v4, 0x0

    invoke-static {v4, v5, v2, v3}, Ljava/lang/Math;->max(DD)D

    move-result-wide v2

    mul-double v7, v31, v2

    mul-double v2, v2, v29

    goto :goto_5

    :cond_5
    const-wide/16 v4, 0x0

    move-wide v2, v4

    move-wide v7, v2

    :goto_5
    move/from16 v4, v18

    :goto_6
    const/4 v5, 0x3

    if-ge v4, v5, :cond_6

    aget-wide v9, v15, v4

    aget-wide v5, v1, v4

    aget-wide v16, v12, v4

    aget-wide v18, v13, v4

    mul-double v18, v18, v7

    sub-double v16, v16, v18

    aget-wide v18, v14, v4

    mul-double v18, v18, v2

    sub-double v16, v16, v18

    aget-wide v18, v11, v4

    move-object/from16 p1, v1

    move-wide/from16 v20, v2

    div-double v1, v16, v18

    invoke-static {v5, v6, v1, v2}, Ljava/lang/Math;->max(DD)D

    move-result-wide v1

    invoke-static {v9, v10, v1, v2}, Ljava/lang/Math;->min(DD)D

    move-result-wide v1

    aget-wide v5, v11, v4

    mul-double/2addr v1, v5

    mul-double v1, v1, v26

    iget-wide v5, v0, LX96Merge478$Frame;->count:D

    mul-double/2addr v1, v5

    aput-wide v1, p3, v4

    add-int/lit8 v1, v4, 0x3

    aget-wide v2, v11, v4

    mul-double v2, v2, v26

    iget-wide v5, v0, LX96Merge478$Frame;->count:D

    mul-double/2addr v2, v5

    aput-wide v2, p3, v1

    add-int/lit8 v4, v4, 0x1

    move-object/from16 v1, p1

    move-wide/from16 v2, v20

    goto :goto_6

    :cond_6
    return-void
.end method

.method private static file()Ljava/io/File;
    .locals 3

    new-instance v0, Ljava/io/File;

    invoke-static {}, Landroid/app/ActivityThread;->currentApplication()Landroid/app/Application;

    move-result-object v1

    invoke-virtual {v1}, Landroid/app/Application;->getFilesDir()Ljava/io/File;

    move-result-object v1

    const-string v2, "x96_merge478.txt"

    invoke-direct {v0, v1, v2}, Ljava/io/File;-><init>(Ljava/io/File;Ljava/lang/String;)V

    return-object v0
.end method

.method private static floats(I)Ljava/nio/FloatBuffer;
    .locals 1

    mul-int/lit8 p0, p0, 0x4

    invoke-static {p0}, Ljava/nio/ByteBuffer;->allocateDirect(I)Ljava/nio/ByteBuffer;

    move-result-object p0

    invoke-static {}, Ljava/nio/ByteOrder;->nativeOrder()Ljava/nio/ByteOrder;

    move-result-object v0

    invoke-virtual {p0, v0}, Ljava/nio/ByteBuffer;->order(Ljava/nio/ByteOrder;)Ljava/nio/ByteBuffer;

    move-result-object p0

    invoke-virtual {p0}, Ljava/nio/ByteBuffer;->asFloatBuffer()Ljava/nio/FloatBuffer;

    move-result-object p0

    return-object p0
.end method

.method private static varargs four(ILjava/lang/String;[F)V
    .locals 3

    invoke-static {p0, p1}, Landroid/opengl/GLES30;->glGetUniformLocation(ILjava/lang/String;)I

    move-result p0

    const/4 p1, 0x0

    aget p1, p2, p1

    const/4 v0, 0x1

    aget v0, p2, v0

    const/4 v1, 0x2

    aget v1, p2, v1

    const/4 v2, 0x3

    aget p2, p2, v2

    invoke-static {p0, p1, v0, v1, p2}, Landroid/opengl/GLES30;->glUniform4f(IFFFF)V

    return-void
.end method

.method static frames()[LX96Merge478$Frame;
    .locals 28

    const/16 v0, 0xc

    new-array v0, v0, [LX96Merge478$Frame;

    new-instance v1, LX96Merge478$Frame;

    const-wide/high16 v13, 0x3ff0000000000000L    # 1.0

    const/4 v15, 0x0

    const/4 v2, 0x0

    const-wide/16 v3, 0x0

    const-wide/16 v5, 0x0

    const-wide v7, 0x3feccccccccccccdL    # 0.9

    const-wide v9, 0x3feccccccccccccdL    # 0.9

    const-wide/16 v11, 0x0

    invoke-direct/range {v1 .. v15}, LX96Merge478$Frame;-><init>(IDDDDDDZ)V

    aput-object v1, v0, v2

    new-instance v3, LX96Merge478$Frame;

    const-wide/high16 v15, 0x3ff0000000000000L    # 1.0

    const/16 v17, 0x0

    const/4 v4, 0x0

    const-wide v5, 0x3ff999999999999aL    # 1.6

    const-wide v7, -0x3ffe666666666666L    # -2.2

    const-wide v9, 0x4003333333333333L    # 2.4

    const-wide v11, 0x3fe999999999999aL    # 0.8

    const-wide v13, 0x3fe6666666666666L    # 0.7

    invoke-direct/range {v3 .. v17}, LX96Merge478$Frame;-><init>(IDDDDDDZ)V

    const/4 v1, 0x1

    aput-object v3, v0, v1

    new-instance v4, LX96Merge478$Frame;

    const-wide/high16 v16, 0x3ff0000000000000L    # 1.0

    const/16 v18, 0x0

    const/4 v5, 0x1

    const-wide/16 v6, 0x0

    const-wide/16 v8, 0x0

    const-wide v10, 0x3feccccccccccccdL    # 0.9

    const-wide v12, 0x3feccccccccccccdL    # 0.9

    const-wide/16 v14, 0x0

    invoke-direct/range {v4 .. v18}, LX96Merge478$Frame;-><init>(IDDDDDDZ)V

    const/4 v1, 0x2

    aput-object v4, v0, v1

    new-instance v5, LX96Merge478$Frame;

    const-wide/high16 v17, 0x3ff0000000000000L    # 1.0

    const/16 v19, 0x0

    const/4 v6, 0x1

    const-wide v7, 0x3fd3333333333333L    # 0.3

    const-wide v9, 0x3fe6666666666666L    # 0.7

    const-wide v11, 0x3fd851eb851eb852L    # 0.38

    const-wide v13, 0x3fd8f5c28f5c28f6L    # 0.39

    const-wide v15, 0x3f70624dd2f1a9fcL    # 0.004

    invoke-direct/range {v5 .. v19}, LX96Merge478$Frame;-><init>(IDDDDDDZ)V

    const/4 v1, 0x3

    aput-object v5, v0, v1

    new-instance v6, LX96Merge478$Frame;

    const-wide/high16 v18, 0x3ff0000000000000L    # 1.0

    const/16 v20, 0x0

    const/4 v7, 0x1

    const-wide v8, -0x400999999999999aL    # -1.4

    const-wide v10, 0x400a666666666666L    # 3.3

    const-wide v12, 0x3fe3333333333333L    # 0.6

    const-wide v14, 0x3ff6666666666666L    # 1.4

    const-wide v16, -0x402ccccccccccccdL    # -0.3

    invoke-direct/range {v6 .. v20}, LX96Merge478$Frame;-><init>(IDDDDDDZ)V

    const/4 v1, 0x4

    aput-object v6, v0, v1

    new-instance v7, LX96Merge478$Frame;

    const-wide/16 v19, 0x0

    const/16 v21, 0x0

    const/4 v8, 0x1

    const-wide/16 v9, 0x0

    const-wide/16 v11, 0x0

    const-wide v13, 0x3fe6666666666666L    # 0.7

    const-wide v15, 0x3fe3333333333333L    # 0.6

    const-wide v17, 0x3fb999999999999aL    # 0.1

    invoke-direct/range {v7 .. v21}, LX96Merge478$Frame;-><init>(IDDDDDDZ)V

    const/4 v1, 0x5

    aput-object v7, v0, v1

    new-instance v8, LX96Merge478$Frame;

    const-wide/16 v20, 0x0

    const/16 v22, 0x0

    const/4 v9, 0x0

    const-wide/16 v10, 0x0

    const-wide/16 v12, 0x0

    const-wide v14, 0x3fe6666666666666L    # 0.7

    const-wide v16, 0x3fe3333333333333L    # 0.6

    const-wide v18, 0x3fb999999999999aL    # 0.1

    invoke-direct/range {v8 .. v22}, LX96Merge478$Frame;-><init>(IDDDDDDZ)V

    const/4 v1, 0x6

    aput-object v8, v0, v1

    new-instance v9, LX96Merge478$Frame;

    const/16 v23, 0x0

    const/high16 v24, 0x3e000000    # 0.125f

    const/4 v10, 0x1

    const-wide v11, 0x3fd3333333333333L    # 0.3

    const-wide v13, 0x3fe6666666666666L    # 0.7

    const-wide v15, 0x3fdccccccccccccdL    # 0.45

    const-wide/high16 v17, 0x3fe0000000000000L    # 0.5

    const-wide v19, 0x3f947ae147ae147bL    # 0.02

    const-wide/high16 v21, 0x3ff0000000000000L    # 1.0

    invoke-direct/range {v9 .. v24}, LX96Merge478$Frame;-><init>(IDDDDDDZF)V

    const/4 v1, 0x7

    aput-object v9, v0, v1

    new-instance v10, LX96Merge478$Frame;

    const/16 v24, 0x0

    const/high16 v25, 0x40800000    # 4.0f

    const/4 v11, 0x1

    const-wide v12, 0x3ff3333333333333L    # 1.2

    const-wide v14, -0x401ccccccccccccdL    # -0.6

    const-wide v16, 0x3fe6666666666666L    # 0.7

    const-wide v18, 0x3feccccccccccccdL    # 0.9

    const-wide v20, 0x3fb999999999999aL    # 0.1

    const-wide v22, 0x3fef0a3d70a3d70aL    # 0.97

    invoke-direct/range {v10 .. v25}, LX96Merge478$Frame;-><init>(IDDDDDDZF)V

    const/16 v1, 0x8

    aput-object v10, v0, v1

    new-instance v11, LX96Merge478$Frame;

    const-wide v23, 0x3feccccccccccccdL    # 0.9

    const/16 v25, 0x1

    const/4 v12, 0x0

    const-wide v13, 0x3fd3333333333333L    # 0.3

    const-wide v15, 0x3fe6666666666666L    # 0.7

    const-wide v17, 0x3fdccccccccccccdL    # 0.45

    const-wide/high16 v19, 0x3fe0000000000000L    # 0.5

    const-wide/16 v21, 0x0

    invoke-direct/range {v11 .. v25}, LX96Merge478$Frame;-><init>(IDDDDDDZ)V

    const/16 v1, 0x9

    aput-object v11, v0, v1

    new-instance v12, LX96Merge478$Frame;

    const-wide v24, 0x3feccccccccccccdL    # 0.9

    const/16 v26, 0x1

    const/4 v13, 0x1

    const-wide/16 v14, 0x0

    const-wide/16 v16, 0x0

    const-wide/high16 v18, 0x3fe0000000000000L    # 0.5

    const-wide/high16 v20, 0x3fe0000000000000L    # 0.5

    const-wide/16 v22, 0x0

    invoke-direct/range {v12 .. v26}, LX96Merge478$Frame;-><init>(IDDDDDDZ)V

    const/16 v1, 0xa

    aput-object v12, v0, v1

    new-instance v13, LX96Merge478$Frame;

    const-wide v25, 0x3feccccccccccccdL    # 0.9

    const/16 v27, 0x1

    const/4 v14, 0x1

    const-wide v15, 0x3fd3333333333333L    # 0.3

    const-wide v17, 0x3fe6666666666666L    # 0.7

    const-wide v19, 0x3fdccccccccccccdL    # 0.45

    const-wide/high16 v21, 0x3fe0000000000000L    # 0.5

    const-wide/16 v23, 0x0

    invoke-direct/range {v13 .. v27}, LX96Merge478$Frame;-><init>(IDDDDDDZ)V

    const/16 v1, 0xb

    aput-object v13, v0, v1

    return-object v0
.end method

.method private static key()Ljava/lang/String;
    .locals 4

    const v0, 0x7a22b20c

    invoke-static {v0}, Ljava/lang/Integer;->toHexString(I)Ljava/lang/String;

    move-result-object v0

    sget-object v1, Landroid/os/Build;->FINGERPRINT:Ljava/lang/String;

    new-instance v2, Ljava/lang/StringBuilder;

    const-string v3, "478 "

    invoke-direct {v2, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, " "

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    return-object v0
.end method

.method private static link(Ljava/lang/String;)I
    .locals 6

    invoke-static {}, Landroid/opengl/GLES30;->glCreateProgram()I

    move-result v0

    const/4 v1, 0x1

    new-array v1, v1, [I

    const-string v2, "#version 310 es\nout highp vec2 tex_coord;\nvoid main() { vec2 p = vec2(float(gl_VertexID & 1), float(gl_VertexID >> 1)) * 2.0; tex_coord = p; gl_Position = vec4(p * 2.0 - 1.0, 0.0, 1.0); }\n"

    filled-new-array {v2, p0}, [Ljava/lang/String;

    move-result-object p0

    const/4 v2, 0x0

    move v3, v2

    :goto_0
    const/4 v4, 0x2

    if-ge v3, v4, :cond_2

    if-nez v3, :cond_0

    const v4, 0x8b31

    goto :goto_1

    :cond_0
    const v4, 0x8b30

    :goto_1
    invoke-static {v4}, Landroid/opengl/GLES30;->glCreateShader(I)I

    move-result v4

    aget-object v5, p0, v3

    invoke-static {v4, v5}, Landroid/opengl/GLES30;->glShaderSource(ILjava/lang/String;)V

    invoke-static {v4}, Landroid/opengl/GLES30;->glCompileShader(I)V

    const v5, 0x8b81

    invoke-static {v4, v5, v1, v2}, Landroid/opengl/GLES30;->glGetShaderiv(II[II)V

    aget v5, v1, v2

    if-nez v5, :cond_1

    invoke-static {v4}, Landroid/opengl/GLES30;->glGetShaderInfoLog(I)Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    sput-object p0, LX96Merge478;->log:Ljava/lang/String;

    invoke-static {v4}, Landroid/opengl/GLES30;->glDeleteShader(I)V

    invoke-static {v0}, Landroid/opengl/GLES30;->glDeleteProgram(I)V

    return v2

    :cond_1
    invoke-static {v0, v4}, Landroid/opengl/GLES30;->glAttachShader(II)V

    invoke-static {v4}, Landroid/opengl/GLES30;->glDeleteShader(I)V

    add-int/lit8 v3, v3, 0x1

    goto :goto_0

    :cond_2
    invoke-static {v0}, Landroid/opengl/GLES30;->glLinkProgram(I)V

    const p0, 0x8b82

    invoke-static {v0, p0, v1, v2}, Landroid/opengl/GLES30;->glGetProgramiv(II[II)V

    aget p0, v1, v2

    if-nez p0, :cond_3

    invoke-static {v0}, Landroid/opengl/GLES30;->glGetProgramInfoLog(I)Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    sput-object p0, LX96Merge478;->log:Ljava/lang/String;

    invoke-static {v0}, Landroid/opengl/GLES30;->glDeleteProgram(I)V

    return v2

    :cond_3
    return v0
.end method

.method static declared-synchronized mode(I)I
    .locals 3

    const-class v0, LX96Merge478;

    monitor-enter v0

    and-int/lit16 p0, p0, -0x2c1

    :try_start_0
    invoke-static {}, LX96Merge478;->way()I

    move-result v1
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    and-int/lit8 v2, v1, 0x1

    shl-int/lit8 v2, v2, 0x6

    or-int/2addr p0, v2

    shr-int/lit8 v2, v1, 0x1

    and-int/lit8 v2, v2, 0x1

    shl-int/lit8 v2, v2, 0x7

    or-int/2addr p0, v2

    shr-int/lit8 v1, v1, 0x2

    and-int/lit8 v1, v1, 0x1

    shl-int/lit8 v1, v1, 0x9

    or-int/2addr p0, v1

    monitor-exit v0

    return p0

    :catchall_0
    monitor-exit v0

    return p0
.end method

.method private static one(Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;
    .locals 2

    invoke-virtual {p0, p1}, Ljava/lang/String;->indexOf(Ljava/lang/String;)I

    move-result v0

    if-ltz v0, :cond_0

    add-int/lit8 v1, v0, 0x1

    invoke-virtual {p0, p1, v1}, Ljava/lang/String;->indexOf(Ljava/lang/String;I)I

    move-result v1

    if-gez v1, :cond_0

    const/4 v1, 0x0

    invoke-virtual {p0, v1, v0}, Ljava/lang/String;->substring(II)Ljava/lang/String;

    move-result-object v1

    invoke-virtual {p1}, Ljava/lang/String;->length()I

    move-result p1

    add-int/2addr v0, p1

    invoke-virtual {p0, v0}, Ljava/lang/String;->substring(I)Ljava/lang/String;

    move-result-object p0

    new-instance p1, Ljava/lang/StringBuilder;

    invoke-direct {p1}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {p1, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p1, p2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    return-object p0

    :cond_0
    new-instance p0, Ljava/lang/IllegalStateException;

    const-string p1, "program"

    invoke-direct {p0, p1}, Ljava/lang/IllegalStateException;-><init>(Ljava/lang/String;)V

    throw p0
.end method

.method private static pause()V
    .locals 2
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/lang/InterruptedException;
        }
    .end annotation

    :goto_0
    invoke-static {}, LX96Timer475;->busy()Z

    move-result v0

    if-eqz v0, :cond_0

    const-wide/16 v0, 0xc8

    invoke-static {v0, v1}, Ljava/lang/Thread;->sleep(J)V

    goto :goto_0

    :cond_0
    return-void
.end method

.method static photosites(IZ)[D
    .locals 17

    sget-object v0, LX96Merge478;->TEX:[[I

    aget-object v0, v0, p0

    const/4 v1, 0x0

    aget v2, v0, v1

    mul-int/lit8 v2, v2, 0x2

    const/4 v3, 0x1

    aget v0, v0, v3

    mul-int/lit8 v0, v0, 0x2

    mul-int v4, v2, v0

    new-array v4, v4, [D

    const/4 v5, 0x4

    new-array v5, v5, [D

    fill-array-data v5, :array_0

    new-instance v6, Ljava/util/Random;

    const-wide/16 v7, 0x1de

    invoke-direct {v6, v7, v8}, Ljava/util/Random;-><init>(J)V

    move v7, v1

    :goto_0
    if-ge v7, v0, :cond_3

    move v8, v1

    :goto_1
    if-ge v8, v2, :cond_2

    shr-int/lit8 v9, v7, 0x1

    and-int/2addr v9, v3

    mul-int/lit8 v9, v9, 0x2

    shr-int/lit8 v10, v8, 0x1

    and-int/2addr v10, v3

    add-int/2addr v9, v10

    mul-int v10, v7, v2

    add-int/2addr v10, v8

    const-wide/high16 v11, 0x4050000000000000L    # 64.0

    if-eqz p1, :cond_0

    rem-int/lit8 v9, v8, 0x9

    const/4 v13, 0x5

    if-ne v9, v13, :cond_1

    rem-int/lit8 v9, v7, 0x9

    if-ne v9, v13, :cond_1

    const-wide v11, 0x408f400000000000L    # 1000.0

    goto :goto_2

    :cond_0
    const-wide v13, 0x4070400000000000L    # 260.0

    aget-wide v15, v5, v9

    mul-double/2addr v15, v13

    add-double/2addr v15, v11

    const-wide/high16 v11, 0x4032000000000000L    # 18.0

    invoke-virtual {v6}, Ljava/util/Random;->nextGaussian()D

    move-result-wide v13

    mul-double/2addr v13, v11

    add-double/2addr v15, v13

    div-int/lit8 v11, v8, 0x14

    div-int/lit8 v12, v7, 0xf

    add-int/2addr v11, v12

    rem-int/lit8 v11, v11, 0x2

    mul-int/lit8 v11, v11, 0x5a

    int-to-double v11, v11

    aget-wide v13, v5, v9

    mul-double/2addr v11, v13

    add-double/2addr v15, v11

    invoke-static/range {v15 .. v16}, Ljava/lang/Math;->rint(D)D

    move-result-wide v11

    :cond_1
    :goto_2
    aput-wide v11, v4, v10

    add-int/lit8 v8, v8, 0x1

    goto :goto_1

    :cond_2
    add-int/lit8 v7, v7, 0x1

    goto :goto_0

    :cond_3
    return-object v4

    :array_0
    .array-data 8
        0x3fe199999999999aL    # 0.55
        0x3ff0000000000000L    # 1.0
        0x3ff0000000000000L    # 1.0
        0x3fe0000000000000L    # 0.5
    .end array-data
.end method

.method static picture(LX96Merge478$Frame;)[D
    .locals 11

    sget-object v0, LX96Merge478;->PART:[[I

    iget v1, p0, LX96Merge478$Frame;->s:I

    aget-object v0, v0, v1

    const/4 v1, 0x2

    aget v2, v0, v1

    const/4 v3, 0x3

    aget v4, v0, v3

    mul-int/2addr v2, v4

    const/4 v4, 0x6

    mul-int/2addr v2, v4

    new-array v2, v2, [D

    new-array v5, v4, [D

    const/4 v6, 0x0

    move v7, v6

    :goto_0
    aget v8, v0, v3

    if-ge v7, v8, :cond_1

    move v8, v6

    :goto_1
    aget v9, v0, v1

    if-ge v8, v9, :cond_0

    aget v9, v0, v6

    add-int/2addr v9, v8

    const/4 v10, 0x1

    aget v10, v0, v10

    add-int/2addr v10, v7

    invoke-static {p0, v9, v10, v5}, LX96Merge478;->exact(LX96Merge478$Frame;II[D)V

    aget v9, v0, v1

    mul-int/2addr v9, v7

    add-int/2addr v9, v8

    mul-int/2addr v9, v4

    invoke-static {v5, v6, v2, v9, v4}, Ljava/lang/System;->arraycopy(Ljava/lang/Object;ILjava/lang/Object;II)V

    add-int/lit8 v8, v8, 0x1

    goto :goto_1

    :cond_0
    add-int/lit8 v7, v7, 0x1

    goto :goto_0

    :cond_1
    return-object v2
.end method

.method static pre(I)Ljava/lang/String;
    .locals 3

    and-int/lit8 v0, p0, 0x1

    const-string v1, ""

    if-eqz v0, :cond_0

    const-string v0, "#define X96A 1//G 1.0\n"

    goto :goto_0

    :cond_0
    move-object v0, v1

    :goto_0
    and-int/lit8 v2, p0, 0x2

    if-eqz v2, :cond_1

    const-string v2, "#define X96B 1// 0.0\n#define X96_CLIN 0.0\n"

    goto :goto_1

    :cond_1
    move-object v2, v1

    :goto_1
    and-int/lit8 p0, p0, 0x4

    if-eqz p0, :cond_2

    const-string v1, "#define X96C  1\n"

    :cond_2
    new-instance p0, Ljava/lang/StringBuilder;

    invoke-direct {p0}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {p0, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    return-object p0
.end method

.method static program(Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;
    .locals 4

    const-string v0, "void SampleNeighborhoodRBF("

    const-string v1, "void X96NatSampleNeighborhoodRBF("

    invoke-static {p0, v0, v1}, LX96Merge478;->one(Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;

    move-result-object p0

    const-string v0, "void main()"

    invoke-virtual {p0, v0}, Ljava/lang/String;->indexOf(Ljava/lang/String;)I

    move-result v0

    invoke-virtual {p0, v0}, Ljava/lang/String;->substring(I)Ljava/lang/String;

    move-result-object v1

    const-string v2, "texture(rejection_texture, zoomed_tc)"

    const-string v3, "texture(rejection_texture, zoomed_tc + x96_sh)"

    invoke-static {v1, v2, v3}, LX96Merge478;->one(Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;

    move-result-object v1

    const-string v2, "vec2 flow_tc = zoomed_tc *"

    const-string v3, "vec2 flow_tc = (zoomed_tc + x96_sh) *"

    invoke-static {v1, v2, v3}, LX96Merge478;->one(Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;

    move-result-object v1

    const-string v2, "texture(kernel_covariance_texture, sampl_uv)"

    const-string v3, "texture(kernel_covariance_texture, sampl_uv + x96_sh)"

    invoke-static {v1, v2, v3}, LX96Merge478;->one(Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;

    move-result-object v1

    const-string v2, "SampleNeighborhoodRBF(sampl_uv, covariance,"

    const-string v3, "x96_fw = frame_weight; SampleNeighborhoodRBF(sampl_uv, covariance,"

    invoke-static {v1, v2, v3}, LX96Merge478;->one(Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;

    move-result-object v1

    const/4 v2, 0x0

    invoke-virtual {p0, v2, v0}, Ljava/lang/String;->substring(II)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    invoke-direct {v0}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, "float x96_fw = 1.0;\n#define X96_FWMIN 0.95\n#define x96_sh (vec2(0.5) * tex_size.zw)\n"

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, p2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, "\n"

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    return-object p0
.end method

.method private static read([I)[D
    .locals 13

    const/4 v0, 0x2

    aget v1, p0, v0

    const/4 v2, 0x3

    aget v3, p0, v2

    mul-int/2addr v1, v3

    mul-int/lit8 v3, v1, 0x6

    new-array v3, v3, [D

    mul-int/lit8 v4, v1, 0x4

    invoke-static {v4}, LX96Merge478;->floats(I)Ljava/nio/FloatBuffer;

    move-result-object v11

    const/4 v4, 0x0

    move v12, v4

    :goto_0
    if-ge v12, v0, :cond_3

    const v5, 0x8ce0

    add-int/2addr v5, v12

    invoke-static {v5}, Landroid/opengl/GLES30;->glReadBuffer(I)V

    invoke-virtual {v11, v4}, Ljava/nio/FloatBuffer;->position(I)Ljava/nio/FloatBuffer;

    aget v5, p0, v4

    const/4 v6, 0x1

    aget v6, p0, v6

    aget v7, p0, v0

    aget v8, p0, v2

    const/16 v9, 0x1908

    const/16 v10, 0x1406

    invoke-static/range {v5 .. v11}, Landroid/opengl/GLES30;->glReadPixels(IIIIIILjava/nio/Buffer;)V

    move v5, v4

    :goto_1
    if-ge v5, v1, :cond_2

    move v6, v4

    :goto_2
    if-nez v12, :cond_0

    const/4 v7, 0x4

    goto :goto_3

    :cond_0
    move v7, v0

    :goto_3
    if-ge v6, v7, :cond_1

    mul-int/lit8 v7, v5, 0x6

    mul-int/lit8 v8, v12, 0x4

    add-int/2addr v7, v8

    add-int/2addr v7, v6

    mul-int/lit8 v8, v5, 0x4

    add-int/2addr v8, v6

    invoke-virtual {v11, v8}, Ljava/nio/FloatBuffer;->get(I)F

    move-result v8

    float-to-double v8, v8

    aput-wide v8, v3, v7

    add-int/lit8 v6, v6, 0x1

    goto :goto_2

    :cond_1
    add-int/lit8 v5, v5, 0x1

    goto :goto_1

    :cond_2
    add-int/lit8 v12, v12, 0x1

    goto :goto_0

    :cond_3
    return-object v3
.end method

.method private static say(ILjava/lang/String;)I
    .locals 3

    sget v0, LX96Merge478;->chosen:I

    if-eq p0, v0, :cond_1

    sput p0, LX96Merge478;->chosen:I

    if-nez p0, :cond_0

    const-string v0, " (as in 476), "

    goto :goto_0

    :cond_0
    const-string v0, ", "

    :goto_0
    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "X96_478 GR1 merge: text W"

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-static {p1}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_1
    return p0
.end method

.method static shares(LX96Merge478$Frame;[D)Ljava/lang/String;
    .locals 24

    move-object/from16 v0, p0

    const/4 v1, 0x3

    new-array v2, v1, [I

    const/4 v3, 0x2

    const/4 v4, 0x7

    aput v4, v2, v3

    const/4 v5, 0x1

    const/4 v6, 0x4

    aput v6, v2, v5

    const/4 v7, 0x0

    aput v3, v2, v7

    sget-object v8, Ljava/lang/Double;->TYPE:Ljava/lang/Class;

    invoke-static {v8, v2}, Ljava/lang/reflect/Array;->newInstance(Ljava/lang/Class;[I)Ljava/lang/Object;

    move-result-object v2

    check-cast v2, [[[D

    new-array v8, v1, [I

    aput v4, v8, v3

    aput v6, v8, v5

    aput v3, v8, v7

    sget-object v9, Ljava/lang/Double;->TYPE:Ljava/lang/Class;

    invoke-static {v9, v8}, Ljava/lang/reflect/Array;->newInstance(Ljava/lang/Class;[I)Ljava/lang/Object;

    move-result-object v8

    check-cast v8, [[[D

    sget-object v9, LX96Merge478;->PART:[[I

    iget v10, v0, LX96Merge478$Frame;->s:I

    aget-object v9, v9, v10

    const/4 v11, 0x5

    :goto_0
    iget v12, v0, LX96Merge478$Frame;->H:I

    if-ge v11, v12, :cond_5

    const/4 v12, 0x5

    :goto_1
    iget v13, v0, LX96Merge478$Frame;->W:I

    if-ge v12, v13, :cond_4

    const/4 v14, -0x3

    :goto_2
    if-gt v14, v1, :cond_3

    const/4 v15, -0x3

    :goto_3
    if-gt v15, v1, :cond_2

    sub-int v16, v12, v15

    move/from16 v17, v7

    move-object/from16 v18, v8

    iget-wide v7, v0, LX96Merge478$Frame;->fx:D

    iget v10, v0, LX96Merge478$Frame;->W:I

    move/from16 v20, v14

    int-to-double v13, v10

    mul-double/2addr v7, v13

    const-wide/high16 v13, 0x3fe0000000000000L    # 0.5

    sub-double/2addr v7, v13

    invoke-static {v7, v8}, Ljava/lang/Math;->floor(D)D

    move-result-wide v7

    double-to-int v7, v7

    sub-int v16, v16, v7

    aget v7, v9, v17

    sub-int v7, v16, v7

    sub-int v8, v11, v20

    move-wide/from16 v21, v13

    iget-wide v13, v0, LX96Merge478$Frame;->fy:D

    iget v10, v0, LX96Merge478$Frame;->H:I

    move/from16 v23, v5

    int-to-double v4, v10

    mul-double/2addr v13, v4

    sub-double v13, v13, v21

    invoke-static {v13, v14}, Ljava/lang/Math;->floor(D)D

    move-result-wide v4

    double-to-int v4, v4

    sub-int/2addr v8, v4

    aget v4, v9, v23

    sub-int/2addr v8, v4

    if-ltz v7, :cond_1

    if-ltz v8, :cond_1

    aget v4, v9, v3

    if-ge v7, v4, :cond_1

    aget v5, v9, v1

    if-lt v8, v5, :cond_0

    goto :goto_4

    :cond_0
    shr-int/lit8 v5, v11, 0x1

    and-int/lit8 v5, v5, 0x1

    mul-int/2addr v5, v3

    shr-int/lit8 v10, v12, 0x1

    and-int/lit8 v10, v10, 0x1

    add-int/2addr v5, v10

    add-int/lit8 v10, v5, 0x1

    div-int/2addr v10, v3

    mul-int/2addr v8, v4

    add-int/2addr v8, v7

    mul-int/lit8 v8, v8, 0x6

    add-int/2addr v8, v10

    sget-object v4, LX96Merge478;->BLACK:[F

    aget v4, v4, v5

    sget-object v7, LX96Merge478;->GAIN:[F

    aget v5, v7, v5

    const/high16 v7, 0x42800000    # 64.0f

    mul-float/2addr v5, v7

    add-float/2addr v4, v5

    float-to-double v4, v4

    iget-object v7, v0, LX96Merge478$Frame;->sum:[D

    aget-wide v13, v7, v8

    iget-object v7, v0, LX96Merge478$Frame;->sum:[D

    add-int/lit8 v10, v8, 0x3

    aget-wide v21, v7, v10

    mul-double v21, v21, v4

    sub-double v13, v13, v21

    aget-wide v7, p1, v8

    aget-wide v21, p1, v10

    mul-double v4, v4, v21

    sub-double/2addr v7, v4

    aget-object v4, v2, v17

    and-int/lit8 v5, v11, 0x3

    aget-object v4, v4, v5

    add-int/lit8 v10, v20, 0x3

    aget-wide v21, v4, v10

    add-double v21, v21, v13

    aput-wide v21, v4, v10

    aget-object v4, v18, v17

    aget-object v4, v4, v5

    aget-wide v21, v4, v10

    add-double v21, v21, v7

    aput-wide v21, v4, v10

    aget-object v4, v2, v23

    and-int/lit8 v5, v12, 0x3

    aget-object v4, v4, v5

    add-int/lit8 v10, v15, 0x3

    aget-wide v21, v4, v10

    add-double v21, v21, v13

    aput-wide v21, v4, v10

    aget-object v4, v18, v23

    aget-object v4, v4, v5

    aget-wide v13, v4, v10

    add-double/2addr v13, v7

    aput-wide v13, v4, v10

    :cond_1
    :goto_4
    add-int/lit8 v15, v15, 0x1

    move/from16 v7, v17

    move-object/from16 v8, v18

    move/from16 v14, v20

    move/from16 v5, v23

    const/4 v4, 0x7

    goto/16 :goto_3

    :cond_2
    move/from16 v23, v5

    move/from16 v17, v7

    move-object/from16 v18, v8

    move/from16 v20, v14

    add-int/lit8 v14, v20, 0x1

    const/4 v4, 0x7

    goto/16 :goto_2

    :cond_3
    move/from16 v23, v5

    move/from16 v17, v7

    move-object/from16 v18, v8

    add-int/lit8 v12, v12, 0x9

    const/4 v4, 0x7

    goto/16 :goto_1

    :cond_4
    move/from16 v23, v5

    move/from16 v17, v7

    move-object/from16 v18, v8

    add-int/lit8 v11, v11, 0x9

    const/4 v4, 0x7

    goto/16 :goto_0

    :cond_5
    move/from16 v23, v5

    move/from16 v17, v7

    move-object/from16 v18, v8

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v4, "(distance -3 to 3)"

    invoke-direct {v0, v4}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    array-length v4, v2

    const-wide/16 v7, 0x0

    move/from16 v5, v17

    :goto_5
    if-ge v5, v4, :cond_8

    aget-object v9, v2, v5

    array-length v10, v9

    move/from16 v11, v17

    :goto_6
    if-ge v11, v10, :cond_7

    aget-object v12, v9, v11

    array-length v13, v12

    move/from16 v14, v17

    :goto_7
    move-object/from16 v19, v2

    if-ge v14, v13, :cond_6

    aget-wide v1, v12, v14

    invoke-static {v7, v8, v1, v2}, Ljava/lang/Math;->max(DD)D

    move-result-wide v7

    add-int/lit8 v14, v14, 0x1

    move-object/from16 v2, v19

    const/4 v1, 0x3

    goto :goto_7

    :cond_6
    add-int/lit8 v11, v11, 0x1

    const/4 v1, 0x3

    goto :goto_6

    :cond_7
    move-object/from16 v19, v2

    add-int/lit8 v5, v5, 0x1

    const/4 v1, 0x3

    goto :goto_5

    :cond_8
    move-object/from16 v19, v2

    move/from16 v1, v17

    :goto_8
    if-ge v1, v3, :cond_f

    move/from16 v2, v17

    :goto_9
    if-ge v2, v6, :cond_e

    if-nez v1, :cond_9

    const-string v4, " row "

    goto :goto_a

    :cond_9
    const-string v4, " column "

    :goto_a
    invoke-virtual {v0, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v2}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const/16 v4, 0x3a

    invoke-virtual {v0, v4}, Ljava/lang/StringBuilder;->append(C)Ljava/lang/StringBuilder;

    move/from16 v4, v17

    const/4 v5, 0x7

    :goto_b
    if-ge v4, v5, :cond_c

    const/16 v9, 0x20

    invoke-virtual {v0, v9}, Ljava/lang/StringBuilder;->append(C)Ljava/lang/StringBuilder;

    aget-object v9, v19, v1

    aget-object v9, v9, v2

    aget-wide v9, v9, v4

    const-wide v11, 0x3f60624dd2f1a9fcL    # 0.002

    mul-double/2addr v11, v7

    cmpl-double v11, v9, v11

    if-lez v11, :cond_a

    aget-object v11, v18, v1

    aget-object v11, v11, v2

    aget-wide v11, v11, v4

    const-wide/high16 v13, 0x4059000000000000L    # 100.0

    mul-double/2addr v11, v13

    div-double/2addr v11, v9

    invoke-static {v11, v12}, Ljava/lang/Math;->round(D)J

    move-result-wide v9

    new-instance v11, Ljava/lang/StringBuilder;

    invoke-direct {v11}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v11, v9, v10}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v9, "%"

    invoke-virtual {v11, v9}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v11}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v9

    goto :goto_c

    :cond_a
    aget-object v9, v18, v1

    aget-object v9, v9, v2

    aget-wide v9, v9, v4

    invoke-static {v9, v10}, Ljava/lang/Math;->abs(D)D

    move-result-wide v9

    const-wide v11, 0x3f847ae147ae147bL    # 0.01

    mul-double/2addr v11, v7

    cmpl-double v9, v9, v11

    if-lez v9, :cond_b

    const-string v9, "extra"

    goto :goto_c

    :cond_b
    const-string v9, "-"

    :goto_c
    invoke-virtual {v0, v9}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    add-int/lit8 v4, v4, 0x1

    goto :goto_b

    :cond_c
    move/from16 v4, v23

    const/4 v15, 0x3

    if-ne v1, v4, :cond_d

    if-ne v2, v15, :cond_d

    const-string v9, ""

    goto :goto_d

    :cond_d
    const-string v9, ","

    :goto_d
    invoke-virtual {v0, v9}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    add-int/lit8 v2, v2, 0x1

    move/from16 v23, v4

    goto/16 :goto_9

    :cond_e
    move/from16 v4, v23

    const/4 v5, 0x7

    const/4 v15, 0x3

    add-int/lit8 v1, v1, 0x1

    goto/16 :goto_8

    :cond_f
    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    return-object v0
.end method

.method static source()Ljava/lang/String;
    .locals 8
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/io/IOException;
        }
    .end annotation

    :try_start_0
    invoke-static {}, LX96Clean473;->library()[Ljava/lang/String;

    move-result-object v0

    const/4 v1, 0x1

    aget-object v0, v0, v1
    :try_end_0
    .catch Ljava/io/IOException; {:try_start_0 .. :try_end_0} :catch_0

    goto :goto_0

    :catch_0
    new-instance v0, Ljava/io/File;

    invoke-static {}, Landroid/app/ActivityThread;->currentApplication()Landroid/app/Application;

    move-result-object v1

    invoke-virtual {v1}, Landroid/app/Application;->getFilesDir()Ljava/io/File;

    move-result-object v1

    const-string v2, "libgcastartup.so"

    invoke-direct {v0, v1, v2}, Ljava/io/File;-><init>(Ljava/io/File;Ljava/lang/String;)V

    invoke-virtual {v0}, Ljava/io/File;->getPath()Ljava/lang/String;

    move-result-object v0

    :goto_0
    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "#version 310 es\n"

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    new-instance v2, Ljava/io/RandomAccessFile;

    const-string v3, "r"

    invoke-direct {v2, v0, v3}, Ljava/io/RandomAccessFile;-><init>(Ljava/lang/String;Ljava/lang/String;)V

    const/4 v0, 0x0

    move v3, v0

    :goto_1
    :try_start_1
    sget-object v4, LX96Merge478;->PIECE:[I

    array-length v5, v4

    if-ge v3, v5, :cond_0

    add-int/lit8 v5, v3, 0x1

    aget v5, v4, v5

    new-array v5, v5, [B

    aget v4, v4, v3

    int-to-long v6, v4

    invoke-virtual {v2, v6, v7}, Ljava/io/RandomAccessFile;->seek(J)V

    invoke-virtual {v2, v5}, Ljava/io/RandomAccessFile;->readFully([B)V

    new-instance v4, Ljava/lang/String;

    const-string v6, "ISO-8859-1"

    invoke-direct {v4, v5, v6}, Ljava/lang/String;-><init>([BLjava/lang/String;)V

    invoke-virtual {v1, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    add-int/lit8 v3, v3, 0x2

    goto :goto_1

    :cond_0
    invoke-virtual {v2}, Ljava/io/RandomAccessFile;->close()V

    const v2, -0x7ee3623b

    :goto_2
    invoke-virtual {v1}, Ljava/lang/StringBuilder;->length()I

    move-result v3

    if-ge v0, v3, :cond_1

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->charAt(I)C

    move-result v3

    xor-int/2addr v2, v3

    const v3, 0x1000193

    mul-int/2addr v2, v3

    add-int/lit8 v0, v0, 0x1

    goto :goto_2

    :cond_1
    const v0, -0x2ce113bd

    if-ne v2, v0, :cond_2

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    goto :goto_3

    :cond_2
    const/4 v0, 0x0

    :goto_3
    return-object v0

    :catchall_0
    move-exception v0

    :try_start_2
    invoke-virtual {v2}, Ljava/io/RandomAccessFile;->close()V
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    goto :goto_4

    :catchall_1
    move-exception v1

    invoke-virtual {v0, v1}, Ljava/lang/Throwable;->addSuppressed(Ljava/lang/Throwable;)V

    :goto_4
    throw v0
.end method

.method private static store(Ljava/lang/String;)V
    .locals 4
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/io/IOException;
        }
    .end annotation

    const-string v0, "\n"

    new-instance v1, Ljava/io/FileWriter;

    invoke-static {}, LX96Merge478;->file()Ljava/io/File;

    move-result-object v2

    invoke-direct {v1, v2}, Ljava/io/FileWriter;-><init>(Ljava/io/File;)V

    :try_start_0
    invoke-static {}, LX96Merge478;->key()Ljava/lang/String;

    move-result-object v2

    new-instance v3, Ljava/lang/StringBuilder;

    invoke-direct {v3}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v3, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-virtual {v1, p0}, Ljava/io/FileWriter;->write(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    invoke-virtual {v1}, Ljava/io/FileWriter;->close()V

    return-void

    :catchall_0
    move-exception p0

    :try_start_1
    invoke-virtual {v1}, Ljava/io/FileWriter;->close()V
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_1

    goto :goto_0

    :catchall_1
    move-exception v0

    invoke-virtual {p0, v0}, Ljava/lang/Throwable;->addSuppressed(Ljava/lang/Throwable;)V

    :goto_0
    throw p0
.end method

.method static stored()I
    .locals 6

    const/4 v0, -0x1

    :try_start_0
    new-instance v1, Ljava/io/BufferedReader;

    new-instance v2, Ljava/io/FileReader;

    invoke-static {}, LX96Merge478;->file()Ljava/io/File;

    move-result-object v3

    invoke-direct {v2, v3}, Ljava/io/FileReader;-><init>(Ljava/io/File;)V

    invoke-direct {v1, v2}, Ljava/io/BufferedReader;-><init>(Ljava/io/Reader;)V
    :try_end_0
    .catch Ljava/io/IOException; {:try_start_0 .. :try_end_0} :catch_0

    :try_start_1
    invoke-static {}, LX96Merge478;->key()Ljava/lang/String;

    move-result-object v2

    invoke-virtual {v1}, Ljava/io/BufferedReader;->readLine()Ljava/lang/String;

    move-result-object v3

    invoke-virtual {v2, v3}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v2
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    if-nez v2, :cond_0

    :try_start_2
    invoke-virtual {v1}, Ljava/io/BufferedReader;->close()V
    :try_end_2
    .catch Ljava/io/IOException; {:try_start_2 .. :try_end_2} :catch_0

    return v0

    :cond_0
    :try_start_3
    invoke-virtual {v1}, Ljava/io/BufferedReader;->readLine()Ljava/lang/String;

    move-result-object v2

    const/4 v3, 0x0

    if-eqz v2, :cond_1

    const-string v4, "[0-7]"

    invoke-virtual {v2, v4}, Ljava/lang/String;->matches(Ljava/lang/String;)Z

    move-result v4

    if-eqz v4, :cond_1

    invoke-virtual {v2, v3}, Ljava/lang/String;->charAt(I)C

    move-result v2
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_0

    add-int/lit8 v2, v2, -0x30

    :try_start_4
    invoke-virtual {v1}, Ljava/io/BufferedReader;->close()V
    :try_end_4
    .catch Ljava/io/IOException; {:try_start_4 .. :try_end_4} :catch_0

    return v2

    :cond_1
    const/4 v4, 0x3

    if-eqz v2, :cond_2

    :try_start_5
    const-string v5, "running [1-9]"

    invoke-virtual {v2, v5}, Ljava/lang/String;->matches(Ljava/lang/String;)Z

    move-result v5

    if-eqz v5, :cond_2

    const/16 v5, 0x8

    invoke-virtual {v2, v5}, Ljava/lang/String;->charAt(I)C

    move-result v2
    :try_end_5
    .catchall {:try_start_5 .. :try_end_5} :catchall_0

    add-int/lit8 v2, v2, -0x30

    goto :goto_0

    :cond_2
    move v2, v4

    :goto_0
    if-ge v2, v4, :cond_3

    rsub-int/lit8 v3, v2, -0x1

    :cond_3
    :try_start_6
    invoke-virtual {v1}, Ljava/io/BufferedReader;->close()V
    :try_end_6
    .catch Ljava/io/IOException; {:try_start_6 .. :try_end_6} :catch_0

    return v3

    :catchall_0
    move-exception v2

    :try_start_7
    invoke-virtual {v1}, Ljava/io/BufferedReader;->close()V
    :try_end_7
    .catchall {:try_start_7 .. :try_end_7} :catchall_1

    goto :goto_1

    :catchall_1
    move-exception v1

    :try_start_8
    invoke-virtual {v2, v1}, Ljava/lang/Throwable;->addSuppressed(Ljava/lang/Throwable;)V

    :goto_1
    throw v2
    :try_end_8
    .catch Ljava/io/IOException; {:try_start_8 .. :try_end_8} :catch_0

    :catch_0
    return v0
.end method

.method private static varargs target([I)I
    .locals 8
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/io/IOException;
        }
    .end annotation

    const/4 v0, 0x1

    new-array v1, v0, [I

    array-length v2, p0

    new-array v2, v2, [I

    const/4 v3, 0x0

    invoke-static {v0, v1, v3}, Landroid/opengl/GLES30;->glGenFramebuffers(I[II)V

    aget v0, v1, v3

    const v4, 0x8d40

    invoke-static {v4, v0}, Landroid/opengl/GLES30;->glBindFramebuffer(II)V

    move v0, v3

    :goto_0
    array-length v5, p0

    if-ge v0, v5, :cond_0

    const v5, 0x8ce0

    add-int/2addr v5, v0

    aput v5, v2, v0

    const/16 v6, 0xde1

    aget v7, p0, v0

    invoke-static {v4, v5, v6, v7, v3}, Landroid/opengl/GLES30;->glFramebufferTexture2D(IIIII)V

    add-int/lit8 v0, v0, 0x1

    goto :goto_0

    :cond_0
    array-length p0, p0

    invoke-static {p0, v2, v3}, Landroid/opengl/GLES30;->glDrawBuffers(I[II)V

    invoke-static {v4}, Landroid/opengl/GLES30;->glCheckFramebufferStatus(I)I

    move-result p0

    const v0, 0x8cd5

    if-ne p0, v0, :cond_1

    aget p0, v1, v3

    return p0

    :cond_1
    new-instance v0, Ljava/io/IOException;

    invoke-static {p0}, Ljava/lang/Integer;->toHexString(I)Ljava/lang/String;

    move-result-object p0

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "framebuffer 0x"

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-direct {v0, p0}, Ljava/io/IOException;-><init>(Ljava/lang/String;)V

    throw v0
.end method

.method static test(Ljava/lang/String;)I
    .locals 13
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/lang/Exception;
        }
    .end annotation

    const/4 v0, 0x0

    invoke-static {v0}, Landroid/opengl/EGL14;->eglGetDisplay(I)Landroid/opengl/EGLDisplay;

    move-result-object v1

    const/4 v9, 0x2

    new-array v2, v9, [I

    const/4 v10, 0x1

    invoke-static {v1, v2, v0, v2, v10}, Landroid/opengl/EGL14;->eglInitialize(Landroid/opengl/EGLDisplay;[II[II)Z

    move-result v2

    if-eqz v2, :cond_4

    const/16 v2, 0x3055

    invoke-static {v1, v2}, Landroid/opengl/EGL14;->eglQueryString(Landroid/opengl/EGLDisplay;I)Ljava/lang/String;

    move-result-object v2

    invoke-static {v2}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v11

    new-array v4, v10, [Landroid/opengl/EGLConfig;

    new-array v7, v10, [I

    const/16 v2, 0x40

    const/16 v3, 0x3033

    const/16 v5, 0x3040

    const/16 v12, 0x3038

    filled-new-array {v5, v2, v3, v10, v12}, [I

    move-result-object v2

    const/4 v6, 0x1

    const/4 v8, 0x0

    const/4 v3, 0x0

    const/4 v5, 0x0

    invoke-static/range {v1 .. v8}, Landroid/opengl/EGL14;->eglChooseConfig(Landroid/opengl/EGLDisplay;[II[Landroid/opengl/EGLConfig;II[II)Z

    move-result v2

    if-eqz v2, :cond_3

    aget v2, v7, v0

    if-lt v2, v10, :cond_3

    const-string v2, "EGL_IMG_context_priority"

    invoke-virtual {v11, v2}, Ljava/lang/String;->contains(Ljava/lang/CharSequence;)Z

    move-result v2

    const/16 v3, 0x3098

    const/4 v5, 0x3

    if-eqz v2, :cond_0

    const/4 v2, 0x5

    new-array v2, v2, [I

    aput v3, v2, v0

    aput v5, v2, v10

    const/16 v3, 0x3100

    aput v3, v2, v9

    const/16 v3, 0x3103

    aput v3, v2, v5

    const/4 v3, 0x4

    aput v12, v2, v3

    goto :goto_0

    :cond_0
    new-array v2, v5, [I

    aput v3, v2, v0

    aput v5, v2, v10

    aput v12, v2, v9

    :goto_0
    aget-object v3, v4, v0

    sget-object v5, Landroid/opengl/EGL14;->EGL_NO_CONTEXT:Landroid/opengl/EGLContext;

    invoke-static {v1, v3, v5, v2, v0}, Landroid/opengl/EGL14;->eglCreateContext(Landroid/opengl/EGLDisplay;Landroid/opengl/EGLConfig;Landroid/opengl/EGLContext;[II)Landroid/opengl/EGLContext;

    move-result-object v2

    if-eqz v2, :cond_2

    sget-object v3, Landroid/opengl/EGL14;->EGL_NO_CONTEXT:Landroid/opengl/EGLContext;

    invoke-virtual {v2, v3}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z

    move-result v3

    if-nez v3, :cond_2

    aget-object v3, v4, v0

    const/16 v4, 0x3057

    const/16 v5, 0x3056

    filled-new-array {v4, v10, v5, v10, v12}, [I

    move-result-object v4

    invoke-static {v1, v3, v4, v0}, Landroid/opengl/EGL14;->eglCreatePbufferSurface(Landroid/opengl/EGLDisplay;Landroid/opengl/EGLConfig;[II)Landroid/opengl/EGLSurface;

    move-result-object v3

    :try_start_0
    invoke-static {v1, v3, v3, v2}, Landroid/opengl/EGL14;->eglMakeCurrent(Landroid/opengl/EGLDisplay;Landroid/opengl/EGLSurface;Landroid/opengl/EGLSurface;Landroid/opengl/EGLContext;)Z

    move-result v0

    if-eqz v0, :cond_1

    invoke-static {p0}, LX96Merge478;->drawn(Ljava/lang/String;)I

    move-result p0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    sget-object v0, Landroid/opengl/EGL14;->EGL_NO_SURFACE:Landroid/opengl/EGLSurface;

    sget-object v4, Landroid/opengl/EGL14;->EGL_NO_SURFACE:Landroid/opengl/EGLSurface;

    sget-object v5, Landroid/opengl/EGL14;->EGL_NO_CONTEXT:Landroid/opengl/EGLContext;

    invoke-static {v1, v0, v4, v5}, Landroid/opengl/EGL14;->eglMakeCurrent(Landroid/opengl/EGLDisplay;Landroid/opengl/EGLSurface;Landroid/opengl/EGLSurface;Landroid/opengl/EGLContext;)Z

    invoke-static {v1, v3}, Landroid/opengl/EGL14;->eglDestroySurface(Landroid/opengl/EGLDisplay;Landroid/opengl/EGLSurface;)Z

    invoke-static {v1, v2}, Landroid/opengl/EGL14;->eglDestroyContext(Landroid/opengl/EGLDisplay;Landroid/opengl/EGLContext;)Z

    invoke-static {}, Landroid/opengl/EGL14;->eglReleaseThread()Z

    return p0

    :cond_1
    :try_start_1
    new-instance p0, Ljava/io/IOException;

    const-string v0, "eglMakeCurrent"

    invoke-direct {p0, v0}, Ljava/io/IOException;-><init>(Ljava/lang/String;)V

    throw p0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    :catchall_0
    move-exception v0

    move-object p0, v0

    sget-object v0, Landroid/opengl/EGL14;->EGL_NO_SURFACE:Landroid/opengl/EGLSurface;

    sget-object v4, Landroid/opengl/EGL14;->EGL_NO_SURFACE:Landroid/opengl/EGLSurface;

    sget-object v5, Landroid/opengl/EGL14;->EGL_NO_CONTEXT:Landroid/opengl/EGLContext;

    invoke-static {v1, v0, v4, v5}, Landroid/opengl/EGL14;->eglMakeCurrent(Landroid/opengl/EGLDisplay;Landroid/opengl/EGLSurface;Landroid/opengl/EGLSurface;Landroid/opengl/EGLContext;)Z

    invoke-static {v1, v3}, Landroid/opengl/EGL14;->eglDestroySurface(Landroid/opengl/EGLDisplay;Landroid/opengl/EGLSurface;)Z

    invoke-static {v1, v2}, Landroid/opengl/EGL14;->eglDestroyContext(Landroid/opengl/EGLDisplay;Landroid/opengl/EGLContext;)Z

    invoke-static {}, Landroid/opengl/EGL14;->eglReleaseThread()Z

    throw p0

    :cond_2
    new-instance p0, Ljava/io/IOException;

    const-string v0, "eglCreateContext"

    invoke-direct {p0, v0}, Ljava/io/IOException;-><init>(Ljava/lang/String;)V

    throw p0

    :cond_3
    new-instance p0, Ljava/io/IOException;

    const-string v0, "eglChooseConfig"

    invoke-direct {p0, v0}, Ljava/io/IOException;-><init>(Ljava/lang/String;)V

    throw p0

    :cond_4
    new-instance p0, Ljava/io/IOException;

    const-string v0, "eglInitialize"

    invoke-direct {p0, v0}, Ljava/io/IOException;-><init>(Ljava/lang/String;)V

    throw p0
.end method

.method private static texture(IIIIILjava/nio/Buffer;I)I
    .locals 13

    move-object/from16 v8, p5

    move/from16 v9, p6

    const/4 v0, 0x1

    new-array v10, v0, [I

    const/4 v11, 0x0

    invoke-static {v0, v10, v11}, Landroid/opengl/GLES30;->glGenTextures(I[II)V

    aget v1, v10, v11

    const/16 v12, 0xde1

    invoke-static {v12, v1}, Landroid/opengl/GLES30;->glBindTexture(II)V

    invoke-static {v12, v0, p2, p0, p1}, Landroid/opengl/GLES30;->glTexStorage2D(IIIII)V

    const/16 p2, 0xcf5

    invoke-static {p2, v0}, Landroid/opengl/GLES30;->glPixelStorei(II)V

    if-eqz v8, :cond_0

    invoke-virtual {v8, v11}, Ljava/nio/Buffer;->position(I)Ljava/nio/Buffer;

    const/4 v2, 0x0

    const/4 v3, 0x0

    const/16 v0, 0xde1

    const/4 v1, 0x0

    move v4, p0

    move v5, p1

    move/from16 v6, p3

    move/from16 v7, p4

    invoke-static/range {v0 .. v8}, Landroid/opengl/GLES30;->glTexSubImage2D(IIIIIIIILjava/nio/Buffer;)V

    :cond_0
    const/16 p0, 0x2801

    invoke-static {v12, p0, v9}, Landroid/opengl/GLES30;->glTexParameteri(III)V

    const/16 p0, 0x2800

    invoke-static {v12, p0, v9}, Landroid/opengl/GLES30;->glTexParameteri(III)V

    const/16 p0, 0x2802

    const p1, 0x812f

    invoke-static {v12, p0, p1}, Landroid/opengl/GLES30;->glTexParameteri(III)V

    const/16 p0, 0x2803

    invoke-static {v12, p0, p1}, Landroid/opengl/GLES30;->glTexParameteri(III)V

    aget p0, v10, v11

    return p0
.end method

.method private static time([I[D[LX96Merge478$Frame;[I)V
    .locals 16
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/lang/InterruptedException;
        }
    .end annotation

    move-object/from16 v0, p0

    array-length v1, v0

    const/4 v2, 0x2

    new-array v3, v2, [I

    const/4 v4, 0x1

    aput v1, v3, v4

    const/4 v1, 0x0

    aput v2, v3, v1

    sget-object v5, Ljava/lang/Double;->TYPE:Ljava/lang/Class;

    invoke-static {v5, v3}, Ljava/lang/reflect/Array;->newInstance(Ljava/lang/Class;[I)Ljava/lang/Object;

    move-result-object v3

    check-cast v3, [[D

    const/16 v5, 0xc11

    invoke-static {v5}, Landroid/opengl/GLES30;->glDisable(I)V

    const/16 v5, 0xbe2

    invoke-static {v5}, Landroid/opengl/GLES30;->glEnable(I)V

    const v5, 0x8006

    invoke-static {v5}, Landroid/opengl/GLES30;->glBlendEquation(I)V

    invoke-static {v4, v4}, Landroid/opengl/GLES30;->glBlendFunc(II)V

    move v5, v1

    :goto_0
    const/4 v6, 0x5

    if-ge v5, v6, :cond_6

    move v6, v1

    :goto_1
    array-length v7, v0

    if-ge v6, v7, :cond_5

    move v7, v1

    :goto_2
    if-ge v7, v2, :cond_4

    aget v8, v0, v6

    if-eqz v8, :cond_4

    invoke-static {}, LX96Merge478;->pause()V

    const/4 v8, 0x3

    if-nez v7, :cond_0

    move v9, v1

    goto :goto_3

    :cond_0
    move v9, v8

    :goto_3
    aget-object v9, p2, v9

    const v10, 0x8d40

    aget v11, p3, v7

    invoke-static {v10, v11}, Landroid/opengl/GLES30;->glBindFramebuffer(II)V

    aget v10, v0, v6

    invoke-static {v10, v9}, LX96Merge478;->use(ILX96Merge478$Frame;)V

    const/4 v10, 0x4

    invoke-static {v10, v1, v8}, Landroid/opengl/GLES30;->glDrawArrays(III)V

    invoke-static {}, Landroid/opengl/GLES30;->glFinish()V

    invoke-static {}, Ljava/lang/System;->nanoTime()J

    move-result-wide v11

    move v13, v1

    :goto_4
    if-ge v13, v10, :cond_1

    invoke-static {v10, v1, v8}, Landroid/opengl/GLES30;->glDrawArrays(III)V

    add-int/lit8 v13, v13, 0x1

    goto :goto_4

    :cond_1
    invoke-static {}, Landroid/opengl/GLES30;->glFinish()V

    invoke-static {}, Ljava/lang/System;->nanoTime()J

    move-result-wide v13

    sub-long/2addr v13, v11

    long-to-double v10, v13

    const-wide v12, 0x412e848000000000L    # 1000000.0

    div-double/2addr v10, v12

    const-wide/high16 v12, 0x4010000000000000L    # 4.0

    div-double/2addr v10, v12

    const-wide v12, 0x40bfe00000000000L    # 8160.0

    mul-double/2addr v10, v12

    const-wide/high16 v12, 0x40b8000000000000L    # 6144.0

    mul-double/2addr v10, v12

    iget v8, v9, LX96Merge478$Frame;->W:I

    int-to-double v12, v8

    div-double/2addr v10, v12

    iget v8, v9, LX96Merge478$Frame;->H:I

    int-to-double v8, v8

    div-double/2addr v10, v8

    if-lez v5, :cond_3

    aget-object v8, v3, v7

    aget-wide v12, v8, v6

    const-wide/16 v14, 0x0

    cmpl-double v9, v12, v14

    if-eqz v9, :cond_2

    cmpg-double v9, v10, v12

    if-gez v9, :cond_3

    :cond_2
    aput-wide v10, v8, v6

    :cond_3
    add-int/lit8 v7, v7, 0x1

    goto :goto_2

    :cond_4
    add-int/lit8 v6, v6, 0x1

    goto :goto_1

    :cond_5
    add-int/lit8 v5, v5, 0x1

    goto :goto_0

    :cond_6
    move v2, v1

    :goto_5
    array-length v5, v0

    if-ge v2, v5, :cond_7

    aget-object v5, v3, v1

    aget-wide v5, v5, v2

    aget-object v7, v3, v4

    aget-wide v7, v7, v2

    add-double/2addr v5, v7

    const-wide/high16 v7, 0x4000000000000000L    # 2.0

    div-double/2addr v5, v7

    aput-wide v5, p1, v2

    add-int/lit8 v2, v2, 0x1

    goto :goto_5

    :cond_7
    return-void
.end method

.method private static times([FF)[F
    .locals 7

    const/4 v0, 0x0

    aget v1, p0, v0

    mul-float/2addr v1, p1

    const/4 v2, 0x1

    aget v3, p0, v2

    mul-float/2addr v3, p1

    const/4 v4, 0x2

    aget v5, p0, v4

    mul-float/2addr v5, p1

    const/4 v6, 0x3

    aget p0, p0, v6

    mul-float/2addr p0, p1

    const/4 p1, 0x4

    new-array p1, p1, [F

    aput v1, p1, v0

    aput v3, p1, v2

    aput v5, p1, v4

    aput p0, p1, v6

    return-object p1
.end method

.method private static use(ILX96Merge478$Frame;)V
    .locals 13

    sget-object v0, LX96Merge478;->TEX:[[I

    iget v1, p1, LX96Merge478$Frame;->s:I

    aget-object v1, v0, v1

    const/4 v2, 0x0

    aget v1, v1, v2

    iget v3, p1, LX96Merge478$Frame;->s:I

    aget-object v0, v0, v3

    const/4 v3, 0x1

    aget v0, v0, v3

    invoke-static {p0}, Landroid/opengl/GLES30;->glUseProgram(I)V

    const-string v4, "kernel_covariance_texture"

    const-string v5, "rejection_texture"

    const-string v6, "bayer_texture"

    const-string v7, "flow_texture"

    filled-new-array {v6, v7, v4, v5}, [Ljava/lang/String;

    move-result-object v4

    move v5, v2

    :goto_0
    const/4 v6, 0x4

    if-ge v5, v6, :cond_0

    aget-object v6, v4, v5

    invoke-static {p0, v6}, Landroid/opengl/GLES30;->glGetUniformLocation(ILjava/lang/String;)I

    move-result v6

    invoke-static {v6, v5}, Landroid/opengl/GLES30;->glUniform1i(II)V

    const v6, 0x84c0

    add-int/2addr v6, v5

    invoke-static {v6}, Landroid/opengl/GLES30;->glActiveTexture(I)V

    iget-object v6, p1, LX96Merge478$Frame;->tex:[I

    aget v6, v6, v5

    const/16 v7, 0xde1

    invoke-static {v7, v6}, Landroid/opengl/GLES30;->glBindTexture(II)V

    add-int/lit8 v5, v5, 0x1

    goto :goto_0

    :cond_0
    int-to-float v4, v1

    int-to-float v5, v0

    const/high16 v7, 0x3f800000    # 1.0f

    div-float v8, v7, v4

    div-float v9, v7, v5

    new-array v10, v6, [F

    aput v4, v10, v2

    aput v5, v10, v3

    const/4 v11, 0x2

    aput v8, v10, v11

    const/4 v8, 0x3

    aput v9, v10, v8

    const-string v9, "tex_size"

    invoke-static {p0, v9, v10}, LX96Merge478;->four(ILjava/lang/String;[F)V

    new-array v9, v6, [F

    fill-array-data v9, :array_0

    const-string v10, "frame_info"

    invoke-static {p0, v10, v9}, LX96Merge478;->four(ILjava/lang/String;[F)V

    const/high16 v9, -0x40000000    # -2.0f

    div-float v10, v9, v4

    div-float/2addr v9, v5

    new-array v12, v6, [F

    aput v7, v12, v2

    aput v7, v12, v3

    aput v10, v12, v11

    aput v9, v12, v8

    const-string v9, "flow_scale_offset"

    invoke-static {p0, v9, v12}, LX96Merge478;->four(ILjava/lang/String;[F)V

    const-string v9, "cov_range_rg"

    sget-object v10, LX96Merge478;->RG:[F

    invoke-static {p0, v9, v10}, LX96Merge478;->four(ILjava/lang/String;[F)V

    const-string v9, "cov_range_b"

    invoke-static {p0, v9}, Landroid/opengl/GLES30;->glGetUniformLocation(ILjava/lang/String;)I

    move-result v9

    sget-object v10, LX96Merge478;->BZ:[F

    aget v12, v10, v2

    aget v10, v10, v3

    invoke-static {v9, v12, v10}, Landroid/opengl/GLES30;->glUniform2f(IFF)V

    const/high16 v9, 0x3f400000    # 0.75f

    div-float v4, v9, v4

    div-float/2addr v9, v5

    sub-float v5, v7, v4

    sub-float/2addr v7, v9

    new-array v6, v6, [F

    aput v4, v6, v2

    aput v9, v6, v3

    aput v5, v6, v11

    aput v7, v6, v8

    const-string v3, "frame_border_padded"

    invoke-static {p0, v3, v6}, LX96Merge478;->four(ILjava/lang/String;[F)V

    sget-object v3, LX96Merge478;->GAIN:[F

    iget v4, p1, LX96Merge478$Frame;->light:F

    invoke-static {v3, v4}, LX96Merge478;->times([FF)[F

    move-result-object v3

    const-string v4, "gains"

    invoke-static {p0, v4, v3}, LX96Merge478;->four(ILjava/lang/String;[F)V

    sget-object v3, LX96Merge478;->BLACK:[F

    iget p1, p1, LX96Merge478$Frame;->light:F

    invoke-static {v3, p1}, LX96Merge478;->times([FF)[F

    move-result-object p1

    const-string v3, "black_levels_times_gains"

    invoke-static {p0, v3, p1}, LX96Merge478;->four(ILjava/lang/String;[F)V

    mul-int/2addr v1, v11

    mul-int/2addr v0, v11

    invoke-static {v2, v2, v1, v0}, Landroid/opengl/GLES30;->glViewport(IIII)V

    return-void

    nop

    :array_0
    .array-data 4
        0x41800000    # 16.0f
        0x0
        0x41880000    # 17.0f
        0x3f800000    # 1.0f
    .end array-data
.end method

.method private static way()I
    .locals 6

    const-string v0, "x96_fastmerge477_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v1

    const/4 v2, 0x0

    if-eqz v1, :cond_0

    invoke-static {v2, v0}, LX96Merge478;->say(ILjava/lang/String;)I

    move-result v0

    return v0

    :cond_0
    const/4 v0, 0x1

    move v1, v0

    :goto_0
    const/16 v3, 0x8

    if-ge v1, v3, :cond_2

    new-instance v3, Ljava/lang/StringBuilder;

    const-string v4, "x96_merge478_"

    invoke-direct {v3, v4}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v3, v1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v5, ".txt"

    invoke-virtual {v3, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v3

    invoke-static {v3}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v3

    if-eqz v3, :cond_1

    new-instance v0, Ljava/lang/StringBuilder;

    invoke-direct {v0, v4}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v1, v0}, LX96Merge478;->say(ILjava/lang/String;)I

    move-result v0

    return v0

    :cond_1
    add-int/lit8 v1, v1, 0x1

    goto :goto_0

    :cond_2
    invoke-static {}, LX96Merge478;->stored()I

    move-result v1

    sget-boolean v3, LX96Merge478;->started:Z

    if-nez v3, :cond_4

    if-ltz v1, :cond_3

    const-string v3, "x96_mergetest478_on.txt"

    invoke-static {v3}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v3

    if-eqz v3, :cond_4

    :cond_3
    const-string v3, "quick_save"

    invoke-static {v3}, Lmod/Fix/Pref;->MenuValue(Ljava/lang/String;)I

    move-result v3

    const/4 v4, 0x3

    if-ne v3, v4, :cond_4

    sput-boolean v0, LX96Merge478;->started:Z

    new-instance v3, Ljava/lang/Thread;

    new-instance v4, LX96Merge478;

    invoke-direct {v4}, LX96Merge478;-><init>()V

    const-string v5, "X96Merge478"

    invoke-direct {v3, v4, v5}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;Ljava/lang/String;)V

    invoke-virtual {v3, v0}, Ljava/lang/Thread;->setDaemon(Z)V

    invoke-virtual {v3}, Ljava/lang/Thread;->start()V

    :cond_4
    invoke-static {v1, v2}, Ljava/lang/Math;->max(II)I

    move-result v0

    if-gez v1, :cond_5

    const-string v1, "not tested with this phone software yet"

    goto :goto_1

    :cond_5
    if-nez v1, :cond_6

    const-string v1, "result of the test"

    goto :goto_1

    :cond_6
    const-string v1, "found by the test"

    :goto_1
    invoke-static {v0, v1}, LX96Merge478;->say(ILjava/lang/String;)I

    move-result v0

    return v0
.end method


# virtual methods
.method public run()V
    .locals 7

    const-string p0, "X96_478 merge test: done in "

    const-string v0, "X96_478 merge test: the app ended in the middle of it "

    const-string v1, "running "

    const/16 v2, 0xa

    :try_start_0
    invoke-static {v2}, Landroid/os/Process;->setThreadPriority(I)V

    const-wide/16 v2, 0x9c4

    invoke-static {v2, v3}, Ljava/lang/Thread;->sleep(J)V

    invoke-static {}, LX96Merge478;->pause()V

    invoke-static {}, Ljava/lang/System;->nanoTime()J

    move-result-wide v2

    invoke-static {}, LX96Merge478;->source()Ljava/lang/String;

    move-result-object v4

    if-nez v4, :cond_0

    const-string p0, "X96_478 merge test: GCam\'s merge program is another one in this library, W0 stays"

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    return-void

    :cond_0
    invoke-static {}, LX96Merge478;->stored()I

    move-result v5

    rsub-int/lit8 v5, v5, -0x1

    const/4 v6, 0x0

    invoke-static {v6, v5}, Ljava/lang/Math;->max(II)I

    move-result v5

    if-lez v5, :cond_1

    new-instance v6, Ljava/lang/StringBuilder;

    invoke-direct {v6, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v6, v5}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " x, again"

    invoke-virtual {v6, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_1
    add-int/lit8 v5, v5, 0x1

    new-instance v0, Ljava/lang/StringBuilder;

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, v5}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Merge478;->store(Ljava/lang/String;)V

    invoke-static {v4}, LX96Merge478;->test(Ljava/lang/String;)I

    move-result v0

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    invoke-static {v1}, LX96Merge478;->store(Ljava/lang/String;)V

    invoke-static {}, Lacquire;->sq217()V

    invoke-static {}, Ljava/lang/System;->nanoTime()J

    move-result-wide v4

    sub-long/2addr v4, v2

    const-wide/32 v1, 0xf4240

    div-long/2addr v4, v1

    if-nez v0, :cond_2

    const-string v1, " stays"

    goto :goto_0

    :cond_2
    const/16 v1, 0x8

    invoke-static {v1}, LX96Cfa187;->u(I)I

    move-result v1

    if-nez v1, :cond_3

    const-string v1, " is used from now on"

    goto :goto_0

    :cond_3
    const-string v1, " is used from the next app start on (a GR1 photo was already merged)"

    :goto_0
    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2, p0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, v4, v5}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string p0, " ms, W"

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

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

    const-string v1, "X96_478 merge test: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, ", W0 stays"

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    return-void
.end method
