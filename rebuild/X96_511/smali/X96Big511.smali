.class public final LX96Big511;
.super Ljava/lang/Object;
.source "X96Big511.java"

# interfaces
.implements Ljava/lang/Runnable;


# static fields
.field static final OFF:Ljava/lang/String; = "x96_200detail511_off.txt"

.field private static there:I


# instance fields
.field private final k:I

.field private n:I


# direct methods
.method private constructor <init>(I)V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput p1, p0, LX96Big511;->k:I

    return-void
.end method

.method private static both(I)I
    .locals 4

    new-instance v0, LX96Big511;

    invoke-direct {v0, p0}, LX96Big511;-><init>(I)V

    const/4 v1, 0x0

    :try_start_0
    new-instance v2, Ljava/lang/Thread;

    const-string v3, "x96big511"

    invoke-direct {v2, v0, v3}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;Ljava/lang/String;)V

    invoke-virtual {v2}, Ljava/lang/Thread;->start()V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    goto :goto_0

    :catchall_0
    move-object v2, v1

    :goto_0
    if-nez v2, :cond_0

    invoke-virtual {v0}, LX96Big511;->run()V

    :cond_0
    const/4 v3, 0x0

    invoke-static {p0, v3}, LX96Big511;->step(II)I

    move-result p0

    :goto_1
    if-eqz v2, :cond_1

    :try_start_1
    invoke-virtual {v2}, Ljava/lang/Thread;->join()V
    :try_end_1
    .catch Ljava/lang/InterruptedException; {:try_start_1 .. :try_end_1} :catch_0

    move-object v2, v1

    goto :goto_1

    :catch_0
    const/4 v3, 0x1

    goto :goto_1

    :cond_1
    if-eqz v3, :cond_2

    invoke-static {}, Ljava/lang/Thread;->currentThread()Ljava/lang/Thread;

    move-result-object v1

    invoke-virtual {v1}, Ljava/lang/Thread;->interrupt()V

    :cond_2
    iget v0, v0, LX96Big511;->n:I

    add-int/2addr p0, v0

    return p0
.end method

.method static declared-synchronized go(JIIIIII)Ljava/lang/String;
    .locals 19

    move/from16 v2, p2

    move/from16 v3, p3

    const-string v9, "detail: strength "

    const-string v10, "detail: none ("

    const-string v11, "detail: "

    const-string v0, "detail: none, "

    const-class v12, LX96Big511;

    monitor-enter v12

    const/16 v1, 0x3fc0

    const/4 v4, -0x1

    const/4 v13, 0x1

    const/4 v14, 0x0

    if-eq v2, v1, :cond_1

    :cond_0
    move v7, v4

    goto :goto_0

    :cond_1
    const/16 v1, 0x2fe0

    if-ne v3, v1, :cond_2

    move v7, v14

    goto :goto_0

    :cond_2
    const/16 v1, 0x3000

    if-ne v3, v1, :cond_0

    move v7, v13

    :goto_0
    if-ltz v7, :cond_9

    const/4 v1, 0x3

    move/from16 v4, p7

    if-eq v4, v1, :cond_3

    goto/16 :goto_3

    :cond_3
    :try_start_0
    const-string v0, "x96_200detail511_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    if-eqz v0, :cond_4

    const-string v0, "detail: switched off"
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    monitor-exit v12

    return-object v0

    :cond_4
    :try_start_1
    invoke-static {}, LX96Big511;->lib()Z

    move-result v0

    if-nez v0, :cond_5

    const-string v0, "detail: none, no library"
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    monitor-exit v12

    return-object v0

    :cond_5
    :try_start_2
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v15

    invoke-static {v1}, LX96Big511;->said(I)I

    move-result v0

    invoke-static {v0}, Ljava/nio/ByteBuffer;->allocateDirect(I)Ljava/nio/ByteBuffer;

    move-result-object v8

    move-wide/from16 v0, p0

    move/from16 v4, p4

    move/from16 v5, p5

    move/from16 v6, p6

    invoke-static/range {v0 .. v8}, LX96Big511;->start(JIIIIIILjava/nio/ByteBuffer;)I

    move-result v0

    if-eqz v0, :cond_6

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1, v10}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, "), steps "

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    move/from16 v4, p4

    invoke-virtual {v1, v4}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " "

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    move/from16 v5, p5

    invoke-virtual {v1, v5}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " "

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    move/from16 v6, p6

    invoke-virtual {v1, v6}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_0

    monitor-exit v12

    return-object v0

    :cond_6
    :try_start_3
    invoke-static {v14}, LX96Big511;->both(I)I

    invoke-static {v13, v14}, LX96Big511;->step(II)I

    move-result v0

    if-lez v0, :cond_7

    const/4 v1, 0x2

    invoke-static {v1}, LX96Big511;->both(I)I

    move-result v1

    goto :goto_1

    :cond_7
    move v1, v14

    :goto_1
    div-int/lit8 v0, v0, 0xa

    invoke-static {v13}, LX96Big511;->said(I)I

    move-result v4

    invoke-static {v14}, LX96Big511;->said(I)I

    move-result v5

    const-wide/16 p0, 0x64

    int-to-long v6, v1

    mul-long v6, v6, p0

    int-to-long v1, v2

    move-wide/from16 v17, v15

    int-to-long v14, v3

    mul-long/2addr v1, v14

    div-long/2addr v6, v1

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v1

    sub-long v1, v1, v17

    new-instance v3, Ljava/lang/StringBuilder;

    invoke-direct {v3, v9}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " %, edges "

    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v4}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, ", grain "

    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v5}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, ", "

    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v6, v7}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v0, " % of the picture, "

    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v1, v2}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v0, " ms; off: x96_200detail511_off.txt"

    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    const/16 v1, 0x9

    const/4 v10, 0x0

    invoke-static {v1, v10}, LX96Big511;->step(II)I

    invoke-virtual {v8}, Ljava/nio/ByteBuffer;->capacity()I

    move-result v1

    if-lez v1, :cond_8

    goto :goto_2

    :cond_8
    const-string v0, ""
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_0

    :goto_2
    monitor-exit v12

    return-object v0

    :cond_9
    :goto_3
    :try_start_4
    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, "x"

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v3}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " is not known"

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0
    :try_end_4
    .catchall {:try_start_4 .. :try_end_4} :catchall_0

    monitor-exit v12

    return-object v0

    :catchall_0
    move-exception v0

    :try_start_5
    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1, v11}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0
    :try_end_5
    .catchall {:try_start_5 .. :try_end_5} :catchall_1

    monitor-exit v12

    return-object v0

    :catchall_1
    move-exception v0

    :try_start_6
    monitor-exit v12
    :try_end_6
    .catchall {:try_start_6 .. :try_end_6} :catchall_1

    throw v0
.end method

.method private static lib()Z
    .locals 4

    sget v0, LX96Big511;->there:I

    const/4 v1, 0x1

    if-nez v0, :cond_0

    const/4 v0, -0x1

    :try_start_0
    sput v0, LX96Big511;->there:I

    const-string v0, "x96big511"

    invoke-static {v0}, Ljava/lang/System;->loadLibrary(Ljava/lang/String;)V

    sput v1, LX96Big511;->there:I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    goto :goto_0

    :catchall_0
    move-exception v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v2, Ljava/lang/StringBuilder;

    const-string v3, "detail: "

    invoke-direct {v2, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V

    :cond_0
    :goto_0
    sget v0, LX96Big511;->there:I

    if-lez v0, :cond_1

    goto :goto_1

    :cond_1
    const/4 v1, 0x0

    :goto_1
    return v1
.end method

.method private static native said(I)I
.end method

.method private static native start(JIIIIIILjava/nio/ByteBuffer;)I
.end method

.method private static native step(II)I
.end method


# virtual methods
.method public run()V
    .locals 2

    iget v0, p0, LX96Big511;->k:I

    const/4 v1, 0x1

    invoke-static {v0, v1}, LX96Big511;->step(II)I

    move-result v0

    iput v0, p0, LX96Big511;->n:I

    return-void
.end method
