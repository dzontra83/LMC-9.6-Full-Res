.class public final LX96Dark029;
.super Ljava/lang/Object;
.source "X96Dark029.java"

# interfaces
.implements Ljava/lang/Runnable;


# static fields
.field private static final LIT:J = 0x59682f00L

.field static final OFF:Ljava/lang/String; = "x9u_dark029_off.txt"

.field private static there:I


# instance fields
.field private final k:I

.field private n:I


# direct methods
.method private constructor <init>(I)V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput p1, p0, LX96Dark029;->k:I

    return-void
.end method

.method private static both(I)I
    .locals 4

    new-instance v0, LX96Dark029;

    invoke-direct {v0, p0}, LX96Dark029;-><init>(I)V

    const/4 v1, 0x0

    :try_start_0
    new-instance v2, Ljava/lang/Thread;

    const-string v3, "x96dark029"

    invoke-direct {v2, v0, v3}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;Ljava/lang/String;)V

    invoke-virtual {v2}, Ljava/lang/Thread;->start()V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    goto :goto_0

    :catchall_0
    move-object v2, v1

    :goto_0
    if-nez v2, :cond_0

    invoke-virtual {v0}, LX96Dark029;->run()V

    :cond_0
    const/4 v3, 0x0

    invoke-static {p0, v3}, LX96Dark029;->step(II)I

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
    iget v0, v0, LX96Dark029;->n:I

    add-int/2addr p0, v0

    return p0
.end method

.method public static declared-synchronized go(JIIIIII)V
    .locals 15

    move/from16 v2, p2

    move/from16 v3, p3

    const-string v8, "X9U_029 dark places: this kind of picture is not known ("

    const-class v9, LX96Dark029;

    monitor-enter v9

    const/4 v0, 0x3

    move/from16 v1, p7

    if-ne v1, v0, :cond_7

    int-to-long v0, v2

    int-to-long v4, v3

    mul-long v10, v0, v4

    const-wide/32 v0, 0x2625a00

    cmp-long v0, v10, v0

    if-ltz v0, :cond_7

    :try_start_0
    invoke-static {}, Lacquire;->vt468()J

    move-result-wide v0

    const-wide/32 v4, 0x59682f00

    cmp-long v0, v0, v4

    if-lez v0, :cond_7

    const-string v0, "x9u_dark029_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    if-eqz v0, :cond_0

    goto/16 :goto_3

    :cond_0
    sget v0, LX96Dark029;->there:I

    const/4 v12, 0x1

    if-nez v0, :cond_1

    const/4 v0, -0x1

    sput v0, LX96Dark029;->there:I

    const-string v0, "x96dark029"

    invoke-static {v0}, Ljava/lang/System;->loadLibrary(Ljava/lang/String;)V

    sput v12, LX96Dark029;->there:I

    :cond_1
    sget v0, LX96Dark029;->there:I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    if-gez v0, :cond_2

    monitor-exit v9

    return-void

    :cond_2
    :try_start_1
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v13

    div-int/lit8 v0, v3, 0x8

    const v1, 0x8000

    mul-int/2addr v0, v1

    invoke-static {v0}, Ljava/nio/ByteBuffer;->allocateDirect(I)Ljava/nio/ByteBuffer;

    move-result-object v7

    move-wide v0, p0

    move/from16 v4, p4

    move/from16 v5, p5

    move/from16 v6, p6

    invoke-static/range {v0 .. v7}, LX96Dark029;->start(JIIIIILjava/nio/ByteBuffer;)I

    move-result v0

    if-eqz v0, :cond_3

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1, v8}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, "): "

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, "x"

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v3}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " steps "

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

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    monitor-exit v9

    return-void

    :cond_3
    :try_start_2
    div-int/lit8 v0, v2, 0x8

    div-int/lit8 v1, v3, 0x8

    mul-int/2addr v0, v1

    const/4 v1, 0x0

    invoke-static {v1}, LX96Dark029;->both(I)I

    move-result v2

    div-int/lit16 v3, v0, 0xc8

    if-le v2, v3, :cond_5

    :goto_0
    const/4 v3, 0x4

    if-gt v12, v3, :cond_4

    invoke-static {v12}, LX96Dark029;->both(I)I

    add-int/lit8 v12, v12, 0x1

    goto :goto_0

    :cond_4
    const/4 v3, 0x5

    invoke-static {v3}, LX96Dark029;->both(I)I

    move-result v3

    if-lez v3, :cond_5

    const/4 v3, 0x6

    invoke-static {v3}, LX96Dark029;->both(I)I

    const/4 v3, 0x7

    invoke-static {v3}, LX96Dark029;->both(I)I

    move-result v3

    goto :goto_1

    :cond_5
    move v3, v1

    :goto_1
    const/16 v4, 0x9

    invoke-static {v4, v1}, LX96Dark029;->step(II)I

    invoke-virtual {v7}, Ljava/nio/ByteBuffer;->capacity()I

    move-result v1
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_0

    if-nez v1, :cond_6

    monitor-exit v9

    return-void

    :cond_6
    int-to-long v1, v2

    const-wide/16 v4, 0x64

    mul-long/2addr v1, v4

    int-to-long v6, v0

    :try_start_3
    div-long/2addr v1, v6

    int-to-long v6, v3

    mul-long/2addr v6, v4

    div-long/2addr v6, v10

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v3

    sub-long/2addr v3, v13

    new-instance v0, Ljava/lang/StringBuilder;

    invoke-direct {v0}, Ljava/lang/StringBuilder;-><init>()V

    const-string v5, "X9U_029 dark places: "

    invoke-virtual {v0, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v1, v2}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v1, " % of the picture is nearly black, "

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v6, v7}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v1, " % smoothed, "

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v3, v4}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v1, " ms (off: x9u_dark029_off.txt)"

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_0

    goto :goto_2

    :catchall_0
    move-exception v0

    :try_start_4
    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1}, Ljava/lang/StringBuilder;-><init>()V

    const-string v2, "X9U_029 dark places: "

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_4
    .catchall {:try_start_4 .. :try_end_4} :catchall_1

    :goto_2
    monitor-exit v9

    return-void

    :catchall_1
    move-exception v0

    :try_start_5
    monitor-exit v9
    :try_end_5
    .catchall {:try_start_5 .. :try_end_5} :catchall_1

    throw v0

    :cond_7
    :goto_3
    monitor-exit v9

    return-void
.end method

.method private static native start(JIIIIILjava/nio/ByteBuffer;)I
.end method

.method private static native step(II)I
.end method


# virtual methods
.method public run()V
    .locals 2

    iget v0, p0, LX96Dark029;->k:I

    const/4 v1, 0x1

    invoke-static {v0, v1}, LX96Dark029;->step(II)I

    move-result v0

    iput v0, p0, LX96Dark029;->n:I

    return-void
.end method
