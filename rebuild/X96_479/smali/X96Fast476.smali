.class public final LX96Fast476;
.super Ljava/lang/Object;
.source "X96Fast476.java"


# static fields
.field static final CODE:Ljava/lang/String; = "ff1300f9750640f976e241a9776643a91f0700f1200356fa60030054c07e179b00f87fd3961cac94e01300f9e10315aae20316aa1f0700f121010054438000f1eb0000542004c1ac220cc1ac000481ac020c81ace20303aaf9ffff17c20000b4240040792104188b04240078420400d1fbffff17b506198bf70600f18cfdff54f51340f9e00314aae10315aa555e0f947f0740f2410000545043ac94e01340f9801100b48a0000141f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d5"

.field static final SITE:I = 0x34a7a88

.field private static final USED:[[Ljava/lang/String;

.field private static decided:Z


# direct methods
.method static constructor <clinit>()V
    .locals 13

    const-string v0, "1288"

    const-string v1, "380a550305b5ecc5"

    const-string v2, "the function"

    const-string v3, "34a78bc"

    filled-new-array {v2, v3, v0, v1}, [Ljava/lang/String;

    move-result-object v4

    const-string v0, "1052"

    const-string v1, "1e660c9809e38d4f"

    const-string v2, "its caller"

    const-string v3, "34940d4"

    filled-new-array {v2, v3, v0, v1}, [Ljava/lang/String;

    move-result-object v5

    const-string v0, "288"

    const-string v1, "152a82776a0a4792"

    const-string v2, "reading a pixel"

    const-string v3, "5da7a9c"

    filled-new-array {v2, v3, v0, v1}, [Ljava/lang/String;

    move-result-object v6

    const-string v0, "224"

    const-string v1, "054593ab599ee0f8"

    const-string v2, "width, height"

    const-string v3, "5da808c"

    filled-new-array {v2, v3, v0, v1}, [Ljava/lang/String;

    move-result-object v7

    const-string v0, "200"

    const-string v1, "aeeaea2d9fe5e325"

    const-string v2, "the upload"

    const-string v3, "387f468"

    filled-new-array {v2, v3, v0, v1}, [Ljava/lang/String;

    move-result-object v8

    const-string v0, "16"

    const-string v1, "c9d86372ebb68a56"

    const-string v2, "glFinish"

    const-string v3, "5fb8860"

    filled-new-array {v2, v3, v0, v1}, [Ljava/lang/String;

    move-result-object v9

    const-string v0, "24"

    const-string v1, "8767eeaf083af9da"

    const-string v3, "499f50"

    filled-new-array {v2, v3, v0, v1}, [Ljava/lang/String;

    move-result-object v10

    const-string v0, "8"

    const-string v1, "ba24848dc81bf12f"

    const-string v3, "8f8"

    filled-new-array {v2, v3, v0, v1}, [Ljava/lang/String;

    move-result-object v11

    const-string v0, "9"

    const-string v1, "9c83891414df7d97"

    const-string v3, "1736d"

    filled-new-array {v2, v3, v0, v1}, [Ljava/lang/String;

    move-result-object v12

    filled-new-array/range {v4 .. v12}, [[Ljava/lang/String;

    move-result-object v0

    sput-object v0, LX96Fast476;->USED:[[Ljava/lang/String;

    return-void
.end method

.method private constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method static declared-synchronized go()V
    .locals 7

    const-string v0, "X96_476 GR1 input: "

    const-string v1, "X96_476 GR1 input: left as it is, "

    const-class v2, LX96Fast476;

    monitor-enter v2

    :try_start_0
    sget-boolean v3, LX96Fast476;->decided:Z
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_1

    if-eqz v3, :cond_0

    monitor-exit v2

    return-void

    :cond_0
    :try_start_1
    invoke-static {}, LX96Clean473;->library()[Ljava/lang/String;

    move-result-object v3
    :try_end_1
    .catch Ljava/io/IOException; {:try_start_1 .. :try_end_1} :catch_0
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    const/4 v4, 0x1

    :try_start_2
    sput-boolean v4, LX96Fast476;->decided:Z

    const-string v5, "x96_fastinput476_off.txt"

    invoke-static {v5}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v5

    if-eqz v5, :cond_1

    const-string v0, "X96_476 GR1 input: off, GCam copies pixel by pixel"

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_0

    monitor-exit v2

    return-void

    :cond_1
    const/4 v5, 0x0

    :try_start_3
    aget-object v5, v3, v5

    const/16 v6, 0x10

    invoke-static {v5, v6}, Ljava/lang/Long;->parseLong(Ljava/lang/String;I)J

    move-result-wide v5

    aget-object v3, v3, v4

    invoke-static {v5, v6, v3}, LX96Fast476;->write(JLjava/lang/String;)Ljava/lang/String;

    move-result-object v3

    new-instance v4, Ljava/lang/StringBuilder;

    invoke-direct {v4, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v4, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_0

    goto :goto_0

    :catchall_0
    move-exception v0

    :try_start_4
    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v3, Ljava/lang/StringBuilder;

    invoke-direct {v3, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_4
    .catchall {:try_start_4 .. :try_end_4} :catchall_1

    :goto_0
    monitor-exit v2

    return-void

    :catch_0
    monitor-exit v2

    return-void

    :catchall_1
    move-exception v0

    :try_start_5
    monitor-exit v2
    :try_end_5
    .catchall {:try_start_5 .. :try_end_5} :catchall_1

    throw v0
.end method

.method private static write(JLjava/lang/String;)Ljava/lang/String;
    .locals 16
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/lang/Exception;
        }
    .end annotation

    invoke-static {}, Ljava/lang/System;->nanoTime()J

    move-result-wide v0

    const-string v2, "ff1300f9750640f976e241a9776643a91f0700f1200356fa60030054c07e179b00f87fd3961cac94e01300f9e10315aae20316aa1f0700f121010054438000f1eb0000542004c1ac220cc1ac000481ac020c81ace20303aaf9ffff17c20000b4240040792104188b04240078420400d1fbffff17b506198bf70600f18cfdff54f51340f9e00314aae10315aa555e0f947f0740f2410000545043ac94e01340f9801100b48a0000141f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d5"

    invoke-static {v2}, LX96Clean473;->hex(Ljava/lang/String;)[B

    move-result-object v2

    array-length v3, v2

    new-array v4, v3, [B

    new-instance v5, Ljava/io/RandomAccessFile;

    const-string v6, "r"

    move-object/from16 v7, p2

    invoke-direct {v5, v7, v6}, Ljava/io/RandomAccessFile;-><init>(Ljava/lang/String;Ljava/lang/String;)V

    :try_start_0
    sget-object v6, LX96Fast476;->USED:[[Ljava/lang/String;

    array-length v7, v6

    const/4 v9, 0x0

    :goto_0
    if-ge v9, v7, :cond_2

    aget-object v10, v6, v9

    const/4 v11, 0x2

    aget-object v11, v10, v11

    invoke-static {v11}, Ljava/lang/Integer;->parseInt(Ljava/lang/String;)I

    move-result v11

    new-array v11, v11, [B

    const/4 v12, 0x1

    aget-object v12, v10, v12

    const/16 v13, 0x10

    invoke-static {v12, v13}, Ljava/lang/Integer;->parseInt(Ljava/lang/String;I)I

    move-result v12

    int-to-long v12, v12

    invoke-virtual {v5, v12, v13}, Ljava/io/RandomAccessFile;->seek(J)V

    invoke-virtual {v5, v11}, Ljava/io/RandomAccessFile;->readFully([B)V

    new-instance v12, Ljava/lang/StringBuilder;

    invoke-direct {v12}, Ljava/lang/StringBuilder;-><init>()V

    const-string v13, "SHA-256"

    invoke-static {v13}, Ljava/security/MessageDigest;->getInstance(Ljava/lang/String;)Ljava/security/MessageDigest;

    move-result-object v13

    invoke-virtual {v13, v11}, Ljava/security/MessageDigest;->digest([B)[B

    move-result-object v11

    const/16 v13, 0x8

    invoke-static {v11, v13}, Ljava/util/Arrays;->copyOf([BI)[B

    move-result-object v11

    array-length v13, v11

    const/4 v14, 0x0

    :goto_1
    if-ge v14, v13, :cond_0

    aget-byte v15, v11, v14

    const/16 p2, 0x0

    const-string v8, "%02x"

    and-int/lit16 v15, v15, 0xff

    invoke-static {v15}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v15

    filled-new-array {v15}, [Ljava/lang/Object;

    move-result-object v15

    invoke-static {v8, v15}, Ljava/lang/String;->format(Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v8

    invoke-virtual {v12, v8}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    add-int/lit8 v14, v14, 0x1

    goto :goto_1

    :cond_0
    const/16 p2, 0x0

    invoke-virtual {v12}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v8

    const/4 v11, 0x3

    aget-object v11, v10, v11

    invoke-virtual {v8, v11}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v8

    if-nez v8, :cond_1

    aget-object v0, v10, p2

    invoke-static {v12}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v1

    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2}, Ljava/lang/StringBuilder;-><init>()V

    const-string v3, "left as it is, "

    invoke-virtual {v2, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, " is different in this library ("

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, ")"

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    invoke-virtual {v5}, Ljava/io/RandomAccessFile;->close()V

    return-object v0

    :cond_1
    add-int/lit8 v9, v9, 0x1

    goto/16 :goto_0

    :cond_2
    const-wide/32 v6, 0x34a7a88

    :try_start_1
    invoke-virtual {v5, v6, v7}, Ljava/io/RandomAccessFile;->seek(J)V

    invoke-virtual {v5, v4}, Ljava/io/RandomAccessFile;->readFully([B)V
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    invoke-virtual {v5}, Ljava/io/RandomAccessFile;->close()V

    invoke-static {v4}, LX96Clean473;->print([B)Ljava/lang/String;

    move-result-object v5

    invoke-static {v2}, LX96Clean473;->print([B)Ljava/lang/String;

    move-result-object v8

    add-long v6, p0, v6

    invoke-static {v6, v7, v3}, LX96Clean473;->memory(JI)Ljava/lang/String;

    move-result-object v9

    invoke-virtual {v5, v9}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v9

    if-nez v9, :cond_3

    const-string v0, "left as it is, the library in memory is not the file"

    return-object v0

    :cond_3
    invoke-static {v6, v7, v2}, Lacquire;->mem469(J[B)Ljava/lang/String;

    invoke-static {v6, v7, v3}, LX96Clean473;->memory(JI)Ljava/lang/String;

    move-result-object v2

    invoke-virtual {v8, v2}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v2

    if-eqz v2, :cond_4

    invoke-static {}, Ljava/lang/System;->nanoTime()J

    move-result-wide v2

    sub-long/2addr v2, v0

    const-wide/32 v0, 0xf4240

    div-long/2addr v2, v0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "straight from the frame, no copy pixel by pixel, "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, v2, v3}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v1, " ms (off: x96_fastinput476_off.txt, then restart)"

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    return-object v0

    :cond_4
    invoke-static {v6, v7, v4}, Lacquire;->mem469(J[B)Ljava/lang/String;

    invoke-static {v6, v7, v3}, LX96Clean473;->memory(JI)Ljava/lang/String;

    move-result-object v0

    invoke-virtual {v5, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_5

    const-string v0, "as before"

    goto :goto_2

    :cond_5
    const-string v0, "memory is WRONG"

    :goto_2
    const-string v1, "NOT written, "

    invoke-virtual {v1, v0}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v0

    return-object v0

    :catchall_0
    move-exception v0

    move-object v1, v0

    :try_start_2
    invoke-virtual {v5}, Ljava/io/RandomAccessFile;->close()V
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    goto :goto_3

    :catchall_1
    move-exception v0

    invoke-virtual {v1, v0}, Ljava/lang/Throwable;->addSuppressed(Ljava/lang/Throwable;)V

    :goto_3
    throw v1
.end method
