.class public final LX96Grid020;
.super Ljava/lang/Object;
.source "X96Grid020.java"

# interfaces
.implements Ljava/lang/Runnable;


# static fields
.field static final EDGES:Ljava/lang/String; = "x9u_edges020_off.txt"

.field static final GRID:Ljava/lang/String; = "x9u_grid020_off.txt"

.field static final SHARP:Ljava/lang/String; = "x9u_sharp020_off.txt"

.field private static there:I


# instance fields
.field private final k:I

.field private n:I

.field private final power:I


# direct methods
.method private constructor <init>(II)V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput p1, p0, LX96Grid020;->k:I

    iput p2, p0, LX96Grid020;->power:I

    return-void
.end method

.method private static both(II)I
    .locals 3

    new-instance v0, LX96Grid020;

    invoke-direct {v0, p0, p1}, LX96Grid020;-><init>(II)V

    const/4 p0, 0x0

    :try_start_0
    new-instance p1, Ljava/lang/Thread;

    const-string v1, "x96grid020"

    invoke-direct {p1, v0, v1}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;Ljava/lang/String;)V

    invoke-virtual {p1}, Ljava/lang/Thread;->start()V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    goto :goto_0

    :catchall_0
    move-object p1, p0

    :goto_0
    if-nez p1, :cond_0

    invoke-virtual {v0}, LX96Grid020;->run()V

    :cond_0
    const/4 v1, 0x0

    invoke-direct {v0, v1}, LX96Grid020;->half(I)I

    move-result v2

    :goto_1
    if-eqz p1, :cond_1

    :try_start_1
    invoke-virtual {p1}, Ljava/lang/Thread;->join()V
    :try_end_1
    .catch Ljava/lang/InterruptedException; {:try_start_1 .. :try_end_1} :catch_0

    move-object p1, p0

    goto :goto_1

    :catch_0
    const/4 v1, 0x1

    goto :goto_1

    :cond_1
    if-eqz v1, :cond_2

    invoke-static {}, Ljava/lang/Thread;->currentThread()Ljava/lang/Thread;

    move-result-object p0

    invoke-virtual {p0}, Ljava/lang/Thread;->interrupt()V

    :cond_2
    iget p0, v0, LX96Grid020;->n:I

    add-int/2addr v2, p0

    return v2
.end method

.method public static declared-synchronized go(JIIIIII)V
    .locals 20

    move/from16 v0, p2

    move/from16 v1, p3

    const-string v2, "; 230 mm sharper by "

    const-string v3, "X9U_020 grid in "

    const-string v4, "X9U_020 grid: this kind of picture is not known: "

    const-string v5, "X9U_020 grid: "

    const-class v6, LX96Grid020;

    monitor-enter v6

    const/4 v7, 0x3

    move/from16 v8, p7

    if-ne v8, v7, :cond_e

    int-to-long v7, v0

    int-to-long v9, v1

    mul-long/2addr v7, v9

    const-wide/32 v9, 0x2625a00

    cmp-long v7, v7, v9

    if-gez v7, :cond_0

    goto/16 :goto_5

    :cond_0
    :try_start_0
    invoke-static {}, LX96Phone;->photo()[J

    move-result-object v7

    const/16 v8, 0x2000

    if-ne v0, v8, :cond_1

    const-string v9, "x9u_edges020_off.txt"

    invoke-static {v9}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v9

    if-nez v9, :cond_1

    invoke-static/range {p0 .. p6}, LX96Uw497;->edges(JIIIII)V

    :cond_1
    const-string v9, "x9u_grid020_off.txt"

    invoke-static {v9}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v9

    const/4 v10, 0x1

    const/4 v11, 0x0

    if-eq v0, v8, :cond_2

    const-string v8, "x9u_sharp020_off.txt"

    invoke-static {v8}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v8

    if-nez v8, :cond_2

    move v8, v10

    goto :goto_0

    :cond_2
    move v8, v11

    :goto_0
    const-wide/16 v12, 0x5

    if-eqz v9, :cond_4

    if-eqz v8, :cond_3

    aget-wide v14, v7, v11
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    cmp-long v14, v14, v12

    if-eqz v14, :cond_4

    :cond_3
    monitor-exit v6

    return-void

    :cond_4
    :try_start_1
    sget v14, LX96Grid020;->there:I

    const/4 v15, -0x1

    if-nez v14, :cond_5

    sput v15, LX96Grid020;->there:I

    const-string v14, "x96grid020"

    invoke-static {v14}, Ljava/lang/System;->loadLibrary(Ljava/lang/String;)V

    sput v10, LX96Grid020;->there:I

    :cond_5
    sget v14, LX96Grid020;->there:I
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    if-gez v14, :cond_6

    monitor-exit v6

    return-void

    :cond_6
    :try_start_2
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v16

    invoke-static/range {p0 .. p6}, LX96Grid020;->start(JIIIII)I

    move-result v14

    if-eqz v14, :cond_7

    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2, v4}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, "x"

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " steps "

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    move/from16 v0, p4

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " "

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    move/from16 v0, p5

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " "

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    move/from16 v0, p6

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_0

    monitor-exit v6

    return-void

    :cond_7
    if-nez v9, :cond_8

    :try_start_3
    invoke-static {v11, v11}, LX96Grid020;->both(II)I

    invoke-static {v10, v11}, LX96Grid020;->step(II)I

    move-result v0

    const/4 v1, 0x2

    invoke-static {v1, v11}, LX96Grid020;->both(II)I

    move-result v1

    goto :goto_1

    :cond_8
    move v0, v11

    move v1, v0

    :goto_1
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v18

    if-nez v8, :cond_a

    :cond_9
    move v4, v11

    goto :goto_2

    :cond_a
    aget-wide v8, v7, v11

    cmp-long v4, v8, v12

    if-eqz v4, :cond_b

    const-wide/16 v12, 0x0

    cmp-long v4, v8, v12

    if-nez v4, :cond_9

    const/16 v4, 0x12c

    if-lt v0, v4, :cond_9

    :cond_b
    aget-wide v7, v7, v10

    invoke-static {v7, v8}, LX96Grid020;->power(J)I

    move-result v4

    :goto_2
    if-lez v4, :cond_c

    invoke-static {v4, v15}, LX96Grid020;->sharpen(II)I

    invoke-static {v15, v4}, LX96Grid020;->both(II)I

    move-result v11

    :cond_c
    div-int/lit8 v0, v0, 0xa

    div-int/lit16 v1, v1, 0x400

    sub-long v7, v18, v16

    if-lez v11, :cond_d

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v9

    sub-long v9, v9, v18

    new-instance v11, Ljava/lang/StringBuilder;

    invoke-direct {v11, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v11, v4}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v2, ", "

    invoke-virtual {v11, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v11, v9, v10}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v2, " ms"

    invoke-virtual {v11, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v11}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v2

    goto :goto_3

    :cond_d
    const-string v2, ""

    :goto_3
    new-instance v4, Ljava/lang/StringBuilder;

    invoke-direct {v4, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v4, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " % of the picture taken out, "

    invoke-virtual {v4, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " MP, "

    invoke-virtual {v4, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v7, v8}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v0, " ms"

    invoke-virtual {v4, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_0

    goto :goto_4

    :catchall_0
    move-exception v0

    :try_start_4
    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1, v5}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_4
    .catchall {:try_start_4 .. :try_end_4} :catchall_1

    :goto_4
    monitor-exit v6

    return-void

    :catchall_1
    move-exception v0

    :try_start_5
    monitor-exit v6
    :try_end_5
    .catchall {:try_start_5 .. :try_end_5} :catchall_1

    throw v0

    :cond_e
    :goto_5
    monitor-exit v6

    return-void
.end method

.method private half(I)I
    .locals 1

    iget v0, p0, LX96Grid020;->k:I

    if-gez v0, :cond_0

    iget p0, p0, LX96Grid020;->power:I

    invoke-static {p0, p1}, LX96Grid020;->sharpen(II)I

    move-result p0

    return p0

    :cond_0
    invoke-static {v0, p1}, LX96Grid020;->step(II)I

    move-result p0

    return p0
.end method

.method static power(J)I
    .locals 5

    const-wide/16 v0, 0x0

    cmp-long v0, p0, v0

    const-wide/16 v1, 0x0

    if-gtz v0, :cond_0

    move-wide p0, v1

    goto :goto_0

    :cond_0
    long-to-double p0, p0

    invoke-static {p0, p1}, Ljava/lang/Math;->log(D)D

    move-result-wide p0

    const-wide v3, 0x41ddcd6500000000L    # 2.0E9

    invoke-static {v3, v4}, Ljava/lang/Math;->log(D)D

    move-result-wide v3

    sub-double/2addr p0, v3

    const-wide/high16 v3, 0x4024000000000000L    # 10.0

    invoke-static {v3, v4}, Ljava/lang/Math;->log(D)D

    move-result-wide v3

    div-double/2addr p0, v3

    :goto_0
    const-wide/high16 v3, 0x3ff0000000000000L    # 1.0

    invoke-static {v3, v4, p0, p1}, Ljava/lang/Math;->min(DD)D

    move-result-wide p0

    invoke-static {v1, v2, p0, p1}, Ljava/lang/Math;->max(DD)D

    move-result-wide p0

    const-wide v0, 0x4051800000000000L    # 70.0

    mul-double/2addr p0, v0

    const-wide/high16 v0, 0x405e000000000000L    # 120.0

    sub-double/2addr v0, p0

    invoke-static {v0, v1}, Ljava/lang/Math;->round(D)J

    move-result-wide p0

    long-to-int p0, p0

    return p0
.end method

.method private static native sharpen(II)I
.end method

.method private static native start(JIIIII)I
.end method

.method private static native step(II)I
.end method


# virtual methods
.method public run()V
    .locals 1

    const/4 v0, 0x1

    invoke-direct {p0, v0}, LX96Grid020;->half(I)I

    move-result v0

    iput v0, p0, LX96Grid020;->n:I

    return-void
.end method
