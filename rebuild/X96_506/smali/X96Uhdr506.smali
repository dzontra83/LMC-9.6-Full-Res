.class public final LX96Uhdr506;
.super Ljava/lang/Object;
.source "X96Uhdr506.java"


# annotations
.annotation system Ldalvik/annotation/MemberClasses;
    value = {
        LX96Uhdr506$Broken;,
        LX96Uhdr506$Head;
    }
.end annotation


# static fields
.field private static final MORE:[B

.field private static final MPF:[B

.field static final OFF:Ljava/lang/String; = "x96_lutuhdr506_off.txt"

.field private static final XMP:[B


# direct methods
.method static constructor <clinit>()V
    .locals 2

    const-string v0, "http://ns.adobe.com/xap/1.0/\u0000"

    sget-object v1, Ljava/nio/charset/StandardCharsets;->ISO_8859_1:Ljava/nio/charset/Charset;

    invoke-virtual {v0, v1}, Ljava/lang/String;->getBytes(Ljava/nio/charset/Charset;)[B

    move-result-object v0

    sput-object v0, LX96Uhdr506;->XMP:[B

    const-string v0, "http://ns.adobe.com/xmp/extension/\u0000"

    sget-object v1, Ljava/nio/charset/StandardCharsets;->ISO_8859_1:Ljava/nio/charset/Charset;

    invoke-virtual {v0, v1}, Ljava/lang/String;->getBytes(Ljava/nio/charset/Charset;)[B

    move-result-object v0

    sput-object v0, LX96Uhdr506;->MORE:[B

    const-string v0, "MPF\u0000"

    sget-object v1, Ljava/nio/charset/StandardCharsets;->ISO_8859_1:Ljava/nio/charset/Charset;

    invoke-virtual {v0, v1}, Ljava/lang/String;->getBytes(Ljava/nio/charset/Charset;)[B

    move-result-object v0

    sput-object v0, LX96Uhdr506;->MPF:[B

    return-void
.end method

.method private constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method private static entries(Ljava/nio/ByteBuffer;I)I
    .locals 11

    invoke-virtual {p0}, Ljava/nio/ByteBuffer;->capacity()I

    move-result v0

    add-int/lit8 v1, p1, 0xa

    const/4 v2, -0x1

    if-ge v0, v1, :cond_0

    return v2

    :cond_0
    invoke-virtual {p0, p1}, Ljava/nio/ByteBuffer;->get(I)B

    move-result v1

    const/16 v3, 0x49

    if-ne v1, v3, :cond_1

    sget-object v1, Ljava/nio/ByteOrder;->LITTLE_ENDIAN:Ljava/nio/ByteOrder;

    goto :goto_0

    :cond_1
    sget-object v1, Ljava/nio/ByteOrder;->BIG_ENDIAN:Ljava/nio/ByteOrder;

    :goto_0
    invoke-virtual {p0, v1}, Ljava/nio/ByteBuffer;->order(Ljava/nio/ByteOrder;)Ljava/nio/ByteBuffer;

    add-int/lit8 v1, p1, 0x4

    invoke-virtual {p0, v1}, Ljava/nio/ByteBuffer;->getInt(I)I

    move-result v1

    add-int/2addr v1, p1

    add-int/lit8 v3, p1, 0x8

    if-lt v1, v3, :cond_6

    add-int/lit8 v3, v1, 0x2

    if-le v3, v0, :cond_2

    goto :goto_2

    :cond_2
    invoke-virtual {p0, v1}, Ljava/nio/ByteBuffer;->getShort(I)S

    move-result v4

    const/4 v5, 0x0

    move v6, v2

    move v7, v6

    :goto_1
    if-ge v5, v4, :cond_5

    add-int/lit8 v8, v1, 0xe

    mul-int/lit8 v9, v5, 0xc

    add-int/2addr v8, v9

    if-gt v8, v0, :cond_5

    add-int/2addr v9, v3

    invoke-virtual {p0, v9}, Ljava/nio/ByteBuffer;->getShort(I)S

    move-result v8

    const v10, 0xffff

    and-int/2addr v8, v10

    const v10, 0xb001

    if-ne v8, v10, :cond_3

    add-int/lit8 v6, v9, 0x8

    invoke-virtual {p0, v6}, Ljava/nio/ByteBuffer;->getInt(I)I

    move-result v6

    :cond_3
    const v10, 0xb002

    if-ne v8, v10, :cond_4

    add-int/lit8 v8, v9, 0x4

    invoke-virtual {p0, v8}, Ljava/nio/ByteBuffer;->getInt(I)I

    move-result v8

    const/16 v10, 0x20

    if-ne v8, v10, :cond_4

    add-int/lit8 v9, v9, 0x8

    invoke-virtual {p0, v9}, Ljava/nio/ByteBuffer;->getInt(I)I

    move-result v7

    add-int/2addr v7, p1

    :cond_4
    add-int/lit8 v5, v5, 0x1

    goto :goto_1

    :cond_5
    const/4 p0, 0x2

    if-ne v6, p0, :cond_6

    if-le v7, p1, :cond_6

    add-int/lit8 p0, v7, 0x20

    if-gt p0, v0, :cond_6

    return v7

    :cond_6
    :goto_2
    return v2
.end method

.method private static head(Ljava/io/RandomAccessFile;)LX96Uhdr506$Head;
    .locals 18
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/io/IOException;
        }
    .end annotation

    move-object/from16 v0, p0

    new-instance v1, LX96Uhdr506$Head;

    const/4 v2, 0x0

    invoke-direct {v1, v2}, LX96Uhdr506$Head;-><init>(LX96Uhdr506-IA;)V

    const-wide/16 v2, 0x0

    invoke-virtual {v0, v2, v3}, Ljava/io/RandomAccessFile;->seek(J)V

    invoke-virtual {v0}, Ljava/io/RandomAccessFile;->read()I

    move-result v4

    const/16 v5, 0xff

    if-ne v4, v5, :cond_c

    invoke-virtual {v0}, Ljava/io/RandomAccessFile;->read()I

    move-result v4

    const/16 v6, 0xd8

    if-ne v4, v6, :cond_c

    invoke-virtual {v0}, Ljava/io/RandomAccessFile;->length()J

    move-result-wide v6

    const-wide/16 v8, 0x2

    move-wide v10, v8

    :goto_0
    invoke-virtual {v0, v10, v11}, Ljava/io/RandomAccessFile;->seek(J)V

    invoke-virtual {v0}, Ljava/io/RandomAccessFile;->read()I

    move-result v4

    if-ne v4, v5, :cond_b

    invoke-virtual {v0}, Ljava/io/RandomAccessFile;->read()I

    move-result v4

    invoke-virtual {v0}, Ljava/io/RandomAccessFile;->readUnsignedShort()I

    move-result v12

    const/16 v13, 0xc0

    if-lt v4, v13, :cond_a

    const/4 v14, 0x2

    if-lt v12, v14, :cond_a

    add-long v14, v10, v8

    move-wide/from16 v16, v2

    int-to-long v2, v12

    add-long/2addr v14, v2

    cmp-long v2, v14, v6

    if-gtz v2, :cond_a

    const/16 v2, 0xe0

    if-lt v4, v2, :cond_0

    const/16 v2, 0xef

    if-le v4, v2, :cond_2

    :cond_0
    const/16 v2, 0xfe

    if-ne v4, v2, :cond_1

    goto :goto_1

    :cond_1
    iget-wide v2, v1, LX96Uhdr506$Head;->pictureAt:J

    cmp-long v2, v2, v16

    if-nez v2, :cond_2

    iput-wide v10, v1, LX96Uhdr506$Head;->pictureAt:J

    :cond_2
    :goto_1
    if-eq v4, v13, :cond_9

    const/16 v2, 0xc1

    if-eq v4, v2, :cond_9

    const/16 v2, 0xc2

    if-ne v4, v2, :cond_3

    goto :goto_3

    :cond_3
    const/16 v2, 0xda

    if-eq v4, v2, :cond_8

    const/16 v2, 0xe1

    if-eq v4, v2, :cond_4

    const/16 v2, 0xe2

    if-ne v4, v2, :cond_7

    :cond_4
    add-int/lit8 v2, v12, 0x2

    new-array v2, v2, [B

    invoke-virtual {v0, v10, v11}, Ljava/io/RandomAccessFile;->seek(J)V

    invoke-virtual {v0, v2}, Ljava/io/RandomAccessFile;->readFully([B)V

    sget-object v3, LX96Uhdr506;->XMP:[B

    invoke-static {v2, v3}, LX96Uhdr506;->starts([B[B)Z

    move-result v3

    if-eqz v3, :cond_5

    iget-object v3, v1, LX96Uhdr506$Head;->xmp:Ljava/util/List;

    invoke-interface {v3, v2}, Ljava/util/List;->add(Ljava/lang/Object;)Z

    iget-object v3, v1, LX96Uhdr506$Head;->note:Ljava/lang/String;

    new-instance v4, Ljava/lang/String;

    sget-object v13, Ljava/nio/charset/StandardCharsets;->ISO_8859_1:Ljava/nio/charset/Charset;

    invoke-direct {v4, v2, v13}, Ljava/lang/String;-><init>([BLjava/nio/charset/Charset;)V

    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v2, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v2

    iput-object v2, v1, LX96Uhdr506$Head;->note:Ljava/lang/String;

    goto :goto_2

    :cond_5
    sget-object v3, LX96Uhdr506;->MORE:[B

    invoke-static {v2, v3}, LX96Uhdr506;->starts([B[B)Z

    move-result v3

    if-eqz v3, :cond_6

    iget-object v3, v1, LX96Uhdr506$Head;->xmp:Ljava/util/List;

    invoke-interface {v3, v2}, Ljava/util/List;->add(Ljava/lang/Object;)Z

    goto :goto_2

    :cond_6
    sget-object v3, LX96Uhdr506;->MPF:[B

    invoke-static {v2, v3}, LX96Uhdr506;->starts([B[B)Z

    move-result v3

    if-eqz v3, :cond_7

    iput-object v2, v1, LX96Uhdr506$Head;->mpf:[B

    iput-wide v10, v1, LX96Uhdr506$Head;->mpfAt:J

    :cond_7
    :goto_2
    add-int/lit8 v12, v12, 0x2

    int-to-long v2, v12

    add-long/2addr v10, v2

    move-wide/from16 v2, v16

    goto/16 :goto_0

    :cond_8
    new-instance v0, Ljava/io/IOException;

    const-string v1, "no size"

    invoke-direct {v0, v1}, Ljava/io/IOException;-><init>(Ljava/lang/String;)V

    throw v0

    :cond_9
    :goto_3
    invoke-virtual {v0}, Ljava/io/RandomAccessFile;->read()I

    invoke-virtual {v0}, Ljava/io/RandomAccessFile;->readInt()I

    move-result v0

    iput v0, v1, LX96Uhdr506$Head;->size:I

    return-object v1

    :cond_a
    new-instance v0, Ljava/io/IOException;

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "part "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v4}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v2, " at "

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v10, v11}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    invoke-direct {v0, v1}, Ljava/io/IOException;-><init>(Ljava/lang/String;)V

    throw v0

    :cond_b
    new-instance v0, Ljava/io/IOException;

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "part at "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v10, v11}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    invoke-direct {v0, v1}, Ljava/io/IOException;-><init>(Ljava/lang/String;)V

    throw v0

    :cond_c
    new-instance v0, Ljava/io/IOException;

    const-string v1, "no JPEG"

    invoke-direct {v0, v1}, Ljava/io/IOException;-><init>(Ljava/lang/String;)V

    throw v0
.end method

.method public static keep(Ljava/io/File;Ljava/io/File;)V
    .locals 6

    const-string v0, "X96_506 "

    if-eqz p0, :cond_1

    if-eqz p1, :cond_1

    :try_start_0
    const-string v1, "x96_lutuhdr506_off.txt"

    invoke-static {v1}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v1

    if-eqz v1, :cond_0

    goto :goto_0

    :cond_0
    invoke-static {}, Ljava/lang/System;->nanoTime()J

    move-result-wide v1

    invoke-static {p0, p1}, LX96Uhdr506;->put(Ljava/io/File;Ljava/io/File;)Ljava/lang/String;

    move-result-object p1

    if-eqz p1, :cond_1

    invoke-virtual {p0}, Ljava/io/File;->getName()Ljava/lang/String;

    move-result-object v3

    invoke-static {}, Ljava/lang/System;->nanoTime()J

    move-result-wide v4

    sub-long/2addr v4, v1

    const-wide/32 v1, 0xf4240

    div-long/2addr v4, v1

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v2, ": "

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p1, ", "

    invoke-virtual {v1, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v4, v5}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string p1, " ms (off: x96_lutuhdr506_off.txt)"

    invoke-virtual {v1, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-static {p1}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_0
    .catch LX96Uhdr506$Broken; {:try_start_0 .. :try_end_0} :catch_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p1

    invoke-virtual {p0}, Ljava/io/File;->getName()Ljava/lang/String;

    move-result-object p0

    invoke-static {p1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p1

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, ": LUT photo without UHDR: "

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    goto :goto_0

    :catch_0
    move-exception p0

    new-instance p1, Ljava/lang/IllegalStateException;

    invoke-virtual {p0}, LX96Uhdr506$Broken;->getMessage()Ljava/lang/String;

    move-result-object p0

    invoke-direct {p1, p0}, Ljava/lang/IllegalStateException;-><init>(Ljava/lang/String;)V

    throw p1

    :cond_1
    :goto_0
    return-void
.end method

.method static put(Ljava/io/File;Ljava/io/File;)Ljava/lang/String;
    .locals 18
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/io/IOException;
        }
    .end annotation

    const-string v0, "\""

    const-string v1, "LUT photo without UHDR, no gain map where the photo says ("

    new-instance v2, Ljava/io/RandomAccessFile;

    const-string v3, "r"

    move-object/from16 v4, p0

    invoke-direct {v2, v4, v3}, Ljava/io/RandomAccessFile;-><init>(Ljava/io/File;Ljava/lang/String;)V

    :try_start_0
    invoke-static {v2}, LX96Uhdr506;->head(Ljava/io/RandomAccessFile;)LX96Uhdr506$Head;

    move-result-object v3

    iget-object v4, v3, LX96Uhdr506$Head;->mpf:[B

    if-eqz v4, :cond_f

    iget-object v4, v3, LX96Uhdr506$Head;->note:Ljava/lang/String;

    const-string v5, "hdrgm:Version"

    invoke-virtual {v4, v5}, Ljava/lang/String;->contains(Ljava/lang/CharSequence;)Z

    move-result v4

    if-eqz v4, :cond_f

    iget-object v4, v3, LX96Uhdr506$Head;->note:Ljava/lang/String;

    const-string v5, "\"GainMap\""

    invoke-virtual {v4, v5}, Ljava/lang/String;->contains(Ljava/lang/CharSequence;)Z

    move-result v4

    if-nez v4, :cond_0

    goto/16 :goto_8

    :cond_0
    iget-object v4, v3, LX96Uhdr506$Head;->mpf:[B

    invoke-static {v4}, Ljava/nio/ByteBuffer;->wrap([B)Ljava/nio/ByteBuffer;

    move-result-object v4

    const/16 v5, 0x8

    invoke-static {v4, v5}, LX96Uhdr506;->entries(Ljava/nio/ByteBuffer;I)I

    move-result v6

    if-gez v6, :cond_1

    const-string v0, "LUT photo without UHDR, the photo\'s MPF is not as expected"
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_3

    invoke-virtual {v2}, Ljava/io/RandomAccessFile;->close()V

    return-object v0

    :cond_1
    add-int/lit8 v7, v6, 0x14

    :try_start_1
    invoke-virtual {v4, v7}, Ljava/nio/ByteBuffer;->getInt(I)I

    move-result v7

    int-to-long v7, v7

    const-wide v9, 0xffffffffL

    and-long/2addr v7, v9

    iget-wide v11, v3, LX96Uhdr506$Head;->mpfAt:J

    int-to-long v13, v5

    add-long/2addr v11, v13

    add-int/lit8 v6, v6, 0x18

    invoke-virtual {v4, v6}, Ljava/nio/ByteBuffer;->getInt(I)I

    move-result v4

    int-to-long v13, v4

    and-long/2addr v9, v13

    add-long/2addr v11, v9

    const-wide/16 v9, 0x64

    cmp-long v4, v7, v9

    if-ltz v4, :cond_e

    const-wide/32 v9, 0x1c9c380

    cmp-long v4, v7, v9

    if-gtz v4, :cond_e

    iget-wide v9, v3, LX96Uhdr506$Head;->pictureAt:J

    cmp-long v4, v11, v9

    if-lez v4, :cond_e

    add-long v9, v11, v7

    invoke-virtual {v2}, Ljava/io/RandomAccessFile;->length()J

    move-result-wide v13

    cmp-long v4, v9, v13

    if-gtz v4, :cond_e

    iget-object v4, v3, LX96Uhdr506$Head;->note:Ljava/lang/String;

    new-instance v6, Ljava/lang/StringBuilder;

    invoke-direct {v6, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v6, v7, v8}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    invoke-virtual {v6, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-virtual {v4, v0}, Ljava/lang/String;->contains(Ljava/lang/CharSequence;)Z

    move-result v0

    if-nez v0, :cond_2

    goto/16 :goto_7

    :cond_2
    long-to-int v0, v7

    new-array v1, v0, [B

    invoke-virtual {v2, v11, v12}, Ljava/io/RandomAccessFile;->seek(J)V

    invoke-virtual {v2, v1}, Ljava/io/RandomAccessFile;->readFully([B)V

    const/4 v4, 0x0

    aget-byte v6, v1, v4

    const/4 v7, -0x1

    if-ne v6, v7, :cond_d

    const/4 v6, 0x1

    aget-byte v6, v1, v6

    const/16 v8, -0x28

    if-ne v6, v8, :cond_d

    add-int/lit8 v6, v0, -0x2

    aget-byte v6, v1, v6

    if-ne v6, v7, :cond_d

    add-int/lit8 v6, v0, -0x1

    aget-byte v6, v1, v6
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_3

    const/16 v7, -0x27

    if-eq v6, v7, :cond_3

    goto/16 :goto_6

    :cond_3
    invoke-virtual {v2}, Ljava/io/RandomAccessFile;->close()V

    new-instance v2, Ljava/io/RandomAccessFile;

    const-string v6, "rw"

    move-object/from16 v7, p1

    invoke-direct {v2, v7, v6}, Ljava/io/RandomAccessFile;-><init>(Ljava/io/File;Ljava/lang/String;)V

    :try_start_2
    invoke-static {v2}, LX96Uhdr506;->head(Ljava/io/RandomAccessFile;)LX96Uhdr506$Head;

    move-result-object v6

    invoke-virtual {v2}, Ljava/io/RandomAccessFile;->length()J

    move-result-wide v7

    iget v9, v6, LX96Uhdr506$Head;->size:I

    iget v10, v3, LX96Uhdr506$Head;->size:I

    if-eq v9, v10, :cond_4

    const-string v0, "LUT photo without UHDR, other picture size (watermark frame?)"
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    invoke-virtual {v2}, Ljava/io/RandomAccessFile;->close()V

    return-object v0

    :cond_4
    :try_start_3
    iget-object v9, v6, LX96Uhdr506$Head;->mpf:[B

    if-nez v9, :cond_c

    iget-object v9, v6, LX96Uhdr506$Head;->note:Ljava/lang/String;

    const-string v10, "hdrgm:"

    invoke-virtual {v9, v10}, Ljava/lang/String;->contains(Ljava/lang/CharSequence;)Z

    move-result v9

    if-eqz v9, :cond_5

    goto/16 :goto_4

    :cond_5
    const-wide/16 v9, 0x2

    sub-long v9, v7, v9

    invoke-virtual {v2, v9, v10}, Ljava/io/RandomAccessFile;->seek(J)V

    invoke-virtual {v2}, Ljava/io/RandomAccessFile;->read()I

    move-result v9

    const/16 v10, 0xff

    if-ne v9, v10, :cond_b

    invoke-virtual {v2}, Ljava/io/RandomAccessFile;->read()I

    move-result v9

    const/16 v10, 0xd9

    if-eq v9, v10, :cond_6

    goto/16 :goto_3

    :cond_6
    iget-object v9, v3, LX96Uhdr506$Head;->mpf:[B

    array-length v9, v9

    iget-object v10, v3, LX96Uhdr506$Head;->xmp:Ljava/util/List;

    invoke-interface {v10}, Ljava/util/List;->iterator()Ljava/util/Iterator;

    move-result-object v10

    :goto_0
    invoke-interface {v10}, Ljava/util/Iterator;->hasNext()Z

    move-result v11

    if-eqz v11, :cond_7

    invoke-interface {v10}, Ljava/util/Iterator;->next()Ljava/lang/Object;

    move-result-object v11

    check-cast v11, [B

    array-length v11, v11

    add-int/2addr v9, v11

    goto :goto_0

    :cond_7
    invoke-static {v9}, Ljava/nio/ByteBuffer;->allocate(I)Ljava/nio/ByteBuffer;

    move-result-object v10

    iget-object v11, v3, LX96Uhdr506$Head;->xmp:Ljava/util/List;

    invoke-interface {v11}, Ljava/util/List;->iterator()Ljava/util/Iterator;

    move-result-object v11

    :goto_1
    invoke-interface {v11}, Ljava/util/Iterator;->hasNext()Z

    move-result v12

    if-eqz v12, :cond_8

    invoke-interface {v11}, Ljava/util/Iterator;->next()Ljava/lang/Object;

    move-result-object v12

    check-cast v12, [B

    invoke-virtual {v10, v12}, Ljava/nio/ByteBuffer;->put([B)Ljava/nio/ByteBuffer;

    goto :goto_1

    :cond_8
    invoke-virtual {v10}, Ljava/nio/ByteBuffer;->position()I

    move-result v11

    iget-object v12, v3, LX96Uhdr506$Head;->mpf:[B

    invoke-virtual {v10, v12}, Ljava/nio/ByteBuffer;->put([B)Ljava/nio/ByteBuffer;

    invoke-virtual {v10}, Ljava/nio/ByteBuffer;->array()[B

    move-result-object v10

    int-to-long v12, v9

    add-long v14, v7, v12

    iget-wide v4, v6, LX96Uhdr506$Head;->pictureAt:J

    move-object/from16 p1, v10

    int-to-long v9, v11

    add-long/2addr v4, v9

    const-wide/16 v9, 0x8

    add-long/2addr v4, v9

    iget-object v3, v3, LX96Uhdr506$Head;->mpf:[B

    array-length v3, v3

    move-object/from16 v9, p1

    invoke-static {v9, v11, v3}, Ljava/nio/ByteBuffer;->wrap([BII)Ljava/nio/ByteBuffer;

    move-result-object v3

    invoke-virtual {v3}, Ljava/nio/ByteBuffer;->slice()Ljava/nio/ByteBuffer;

    move-result-object v3

    const/16 v10, 0x8

    invoke-static {v3, v10}, LX96Uhdr506;->entries(Ljava/nio/ByteBuffer;I)I

    move-result v10

    move-wide/from16 p0, v4

    int-to-long v4, v0

    add-long/2addr v4, v14

    const-wide/32 v16, 0x7fffffff

    cmp-long v11, v4, v16

    if-lez v11, :cond_9

    const-string v0, "LUT photo without UHDR, too large"
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_1

    invoke-virtual {v2}, Ljava/io/RandomAccessFile;->close()V

    return-object v0

    :cond_9
    add-int/lit8 v11, v10, 0x4

    move/from16 v16, v10

    long-to-int v10, v14

    :try_start_4
    invoke-virtual {v3, v11, v10}, Ljava/nio/ByteBuffer;->putInt(II)Ljava/nio/ByteBuffer;

    add-int/lit8 v10, v16, 0x18

    move-wide/from16 v16, v12

    sub-long v11, v14, p0

    long-to-int v11, v11

    invoke-virtual {v3, v10, v11}, Ljava/nio/ByteBuffer;->putInt(II)Ljava/nio/ByteBuffer;
    :try_end_4
    .catchall {:try_start_4 .. :try_end_4} :catchall_1

    :try_start_5
    invoke-virtual {v2, v4, v5}, Ljava/io/RandomAccessFile;->setLength(J)V

    invoke-virtual {v2, v14, v15}, Ljava/io/RandomAccessFile;->seek(J)V

    invoke-virtual {v2, v1}, Ljava/io/RandomAccessFile;->write([B)V
    :try_end_5
    .catch Ljava/io/IOException; {:try_start_5 .. :try_end_5} :catch_0
    .catchall {:try_start_5 .. :try_end_5} :catchall_1

    const/high16 v1, 0x100000

    :try_start_6
    new-array v3, v1, [B

    :goto_2
    iget-wide v4, v6, LX96Uhdr506$Head;->pictureAt:J

    cmp-long v4, v7, v4

    if-lez v4, :cond_a

    int-to-long v4, v1

    iget-wide v10, v6, LX96Uhdr506$Head;->pictureAt:J

    sub-long v10, v7, v10

    invoke-static {v4, v5, v10, v11}, Ljava/lang/Math;->min(JJ)J

    move-result-wide v4

    long-to-int v4, v4

    int-to-long v10, v4

    sub-long/2addr v7, v10

    invoke-virtual {v2, v7, v8}, Ljava/io/RandomAccessFile;->seek(J)V

    const/4 v5, 0x0

    invoke-virtual {v2, v3, v5, v4}, Ljava/io/RandomAccessFile;->readFully([BII)V

    add-long v12, v7, v16

    invoke-virtual {v2, v12, v13}, Ljava/io/RandomAccessFile;->seek(J)V

    invoke-virtual {v2, v3, v5, v4}, Ljava/io/RandomAccessFile;->write([BII)V

    goto :goto_2

    :cond_a
    iget-wide v3, v6, LX96Uhdr506$Head;->pictureAt:J

    invoke-virtual {v2, v3, v4}, Ljava/io/RandomAccessFile;->seek(J)V

    invoke-virtual {v2, v9}, Ljava/io/RandomAccessFile;->write([B)V
    :try_end_6
    .catchall {:try_start_6 .. :try_end_6} :catchall_0

    invoke-virtual {v2}, Ljava/io/RandomAccessFile;->close()V

    div-int/lit16 v0, v0, 0x3e8

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "LUT photo keeps its UHDR, gain map "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " kB"

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    return-object v0

    :catchall_0
    move-exception v0

    :try_start_7
    new-instance v1, LX96Uhdr506$Broken;

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v3, Ljava/lang/StringBuilder;

    invoke-direct {v3}, Ljava/lang/StringBuilder;-><init>()V

    const-string v4, "X96_506 UHDR not written: "

    invoke-virtual {v3, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-direct {v1, v0}, LX96Uhdr506$Broken;-><init>(Ljava/lang/String;)V

    throw v1

    :catch_0
    move-exception v0

    invoke-virtual {v2, v7, v8}, Ljava/io/RandomAccessFile;->setLength(J)V

    throw v0

    :cond_b
    :goto_3
    const-string v0, "LUT photo without UHDR, the new file has no end"
    :try_end_7
    .catchall {:try_start_7 .. :try_end_7} :catchall_1

    invoke-virtual {v2}, Ljava/io/RandomAccessFile;->close()V

    return-object v0

    :cond_c
    :goto_4
    :try_start_8
    const-string v0, "LUT photo has its own gain map"
    :try_end_8
    .catchall {:try_start_8 .. :try_end_8} :catchall_1

    invoke-virtual {v2}, Ljava/io/RandomAccessFile;->close()V

    return-object v0

    :catchall_1
    move-exception v0

    move-object v1, v0

    :try_start_9
    invoke-virtual {v2}, Ljava/io/RandomAccessFile;->close()V
    :try_end_9
    .catchall {:try_start_9 .. :try_end_9} :catchall_2

    goto :goto_5

    :catchall_2
    move-exception v0

    invoke-virtual {v1, v0}, Ljava/lang/Throwable;->addSuppressed(Ljava/lang/Throwable;)V

    :goto_5
    throw v1

    :cond_d
    :goto_6
    :try_start_a
    const-string v0, "LUT photo without UHDR, that is no gain map"
    :try_end_a
    .catchall {:try_start_a .. :try_end_a} :catchall_3

    invoke-virtual {v2}, Ljava/io/RandomAccessFile;->close()V

    return-object v0

    :cond_e
    :goto_7
    :try_start_b
    new-instance v0, Ljava/lang/StringBuilder;

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, v11, v12}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v1, ", "

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v7, v8}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v1, " bytes)"

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0
    :try_end_b
    .catchall {:try_start_b .. :try_end_b} :catchall_3

    invoke-virtual {v2}, Ljava/io/RandomAccessFile;->close()V

    return-object v0

    :cond_f
    :goto_8
    invoke-virtual {v2}, Ljava/io/RandomAccessFile;->close()V

    const/4 v0, 0x0

    return-object v0

    :catchall_3
    move-exception v0

    move-object v1, v0

    :try_start_c
    invoke-virtual {v2}, Ljava/io/RandomAccessFile;->close()V
    :try_end_c
    .catchall {:try_start_c .. :try_end_c} :catchall_4

    goto :goto_9

    :catchall_4
    move-exception v0

    invoke-virtual {v1, v0}, Ljava/lang/Throwable;->addSuppressed(Ljava/lang/Throwable;)V

    :goto_9
    throw v1
.end method

.method private static starts([B[B)Z
    .locals 4

    array-length v0, p0

    array-length v1, p1

    add-int/lit8 v1, v1, 0x4

    const/4 v2, 0x0

    if-ge v0, v1, :cond_0

    return v2

    :cond_0
    move v0, v2

    :goto_0
    array-length v1, p1

    if-ge v0, v1, :cond_2

    add-int/lit8 v1, v0, 0x4

    aget-byte v1, p0, v1

    aget-byte v3, p1, v0

    if-eq v1, v3, :cond_1

    return v2

    :cond_1
    add-int/lit8 v0, v0, 0x1

    goto :goto_0

    :cond_2
    const/4 p0, 0x1

    return p0
.end method
