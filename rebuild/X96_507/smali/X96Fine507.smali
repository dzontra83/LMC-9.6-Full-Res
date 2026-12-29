.class public final LX96Fine507;
.super Ljava/lang/Object;
.source "X96Fine507.java"

# interfaces
.implements Ljava/lang/Runnable;


# static fields
.field static final CLOUDS:Ljava/lang/String; = "x96_cloud507_off.txt"

.field static final DETAIL:Ljava/lang/String; = "x96_detail507_off.txt"

.field private static volatile day:I

.field private static there:I

.field private static volatile when:J


# instance fields
.field private final k:I

.field private n:I


# direct methods
.method private constructor <init>(I)V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput p1, p0, LX96Fine507;->k:I

    return-void
.end method

.method private static both(I)I
    .locals 4

    new-instance v0, LX96Fine507;

    invoke-direct {v0, p0}, LX96Fine507;-><init>(I)V

    const/4 v1, 0x0

    :try_start_0
    new-instance v2, Ljava/lang/Thread;

    const-string v3, "x96fine507"

    invoke-direct {v2, v0, v3}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;Ljava/lang/String;)V

    invoke-virtual {v2}, Ljava/lang/Thread;->start()V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    goto :goto_0

    :catchall_0
    move-object v2, v1

    :goto_0
    if-nez v2, :cond_0

    invoke-virtual {v0}, LX96Fine507;->run()V

    :cond_0
    const/4 v3, 0x0

    invoke-static {p0, v3}, LX96Fine507;->step(II)I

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
    iget v0, v0, LX96Fine507;->n:I

    add-int/2addr p0, v0

    return p0
.end method

.method public static declared-synchronized go(JIIIIII)V
    .locals 20

    move/from16 v2, p2

    move/from16 v3, p3

    const-string v10, "X96_507 "

    const-string v11, "clouds: "

    const-string v12, "X96_507 finished picture as in 506, this kind is not known ("

    const-string v13, "X96_507 finished picture: "

    const-class v14, LX96Fine507;

    monitor-enter v14

    const/4 v15, 0x3

    move/from16 v0, p7

    if-eq v0, v15, :cond_0

    monitor-exit v14

    return-void

    :cond_0
    :try_start_0
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v16

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const/16 v1, 0x1800

    const/4 v4, -0x1

    const/4 v5, 0x1

    const/4 v6, 0x0

    if-eq v3, v1, :cond_2

    :cond_1
    move v0, v4

    goto :goto_0

    :cond_2
    const/16 v1, 0x2000

    if-ne v2, v1, :cond_3

    move v0, v6

    goto :goto_0

    :cond_3
    const/16 v1, 0x1fe0

    if-ne v2, v1, :cond_1

    const-string v1, "9"

    const-string v7, "X96ID"

    invoke-interface {v0, v7}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v7

    invoke-virtual {v1, v7}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v1

    if-nez v1, :cond_1

    const-string v1, "9"

    const-string v7, "X96CAM"

    invoke-interface {v0, v7}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    invoke-virtual {v1, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-nez v0, :cond_1

    move v0, v5

    :goto_0
    if-ltz v0, :cond_5

    const-string v1, "x96_detail507_off.txt"

    invoke-static {v1}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v1

    if-nez v1, :cond_4

    const-string v1, "quick_save"

    invoke-static {v1}, Lmod/Fix/Pref;->MenuValue(Ljava/lang/String;)I

    move-result v1

    if-ne v1, v5, :cond_5

    :cond_4
    move v7, v4

    goto :goto_1

    :cond_5
    move v7, v0

    :goto_1
    sget-wide v0, LX96Fine507;->when:J

    sub-long v0, v16, v0

    const-wide/32 v8, 0x1d4c0

    cmp-long v0, v0, v8

    if-gez v0, :cond_6

    sget v0, LX96Fine507;->day:I

    if-lez v0, :cond_6

    const-string v0, "x96_cloud507_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    if-nez v0, :cond_6

    sget v0, LX96Fine507;->day:I

    move v8, v0

    goto :goto_2

    :cond_6
    move v8, v6

    :goto_2
    if-gez v7, :cond_7

    if-eqz v8, :cond_8

    :cond_7
    invoke-static {}, LX96Fine507;->lib()Z

    move-result v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    if-nez v0, :cond_9

    :cond_8
    monitor-exit v14

    return-void

    :cond_9
    if-gez v7, :cond_a

    const/4 v0, 0x0

    :goto_3
    move/from16 v4, p4

    move-object v9, v0

    move/from16 p7, v6

    move/from16 v18, v15

    move-wide/from16 v0, p0

    move/from16 v6, p6

    move v15, v5

    move/from16 v5, p5

    goto :goto_4

    :cond_a
    :try_start_1
    invoke-static {v15}, LX96Fine507;->said(I)I

    move-result v0

    invoke-static {v0}, Ljava/nio/ByteBuffer;->allocateDirect(I)Ljava/nio/ByteBuffer;

    move-result-object v0

    goto :goto_3

    :goto_4
    invoke-static/range {v0 .. v9}, LX96Fine507;->start(JIIIIIIILjava/nio/ByteBuffer;)I

    move-result v0

    move-object v1, v9

    if-eqz v0, :cond_b

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1, v12}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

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

    monitor-exit v14

    return-void

    :cond_b
    const/4 v0, 0x2

    if-ltz v7, :cond_d

    :try_start_2
    invoke-static/range {p7 .. p7}, LX96Fine507;->both(I)I

    move/from16 v4, p7

    invoke-static {v15, v4}, LX96Fine507;->step(II)I

    move-result v6

    if-lez v6, :cond_c

    invoke-static {v0}, LX96Fine507;->both(I)I

    move-result v5

    goto :goto_5

    :cond_c
    move v5, v4

    goto :goto_5

    :cond_d
    move/from16 v4, p7

    move v5, v4

    move v6, v5

    :goto_5
    if-lez v8, :cond_e

    if-gtz v6, :cond_e

    invoke-static/range {v18 .. v18}, LX96Fine507;->both(I)I

    :cond_e
    if-gez v7, :cond_f

    const-string v2, ""

    move/from16 p1, v0

    move-object/from16 p0, v1

    goto :goto_7

    :cond_f
    if-nez v7, :cond_10

    const-string v7, "14"

    goto :goto_6

    :cond_10
    const-string v7, "85"

    :goto_6
    div-int/lit8 v6, v6, 0xa

    invoke-static {v15}, LX96Fine507;->said(I)I

    move-result v9

    invoke-static {v4}, LX96Fine507;->said(I)I

    move-result v12

    const-wide/16 v18, 0x64

    move/from16 p1, v0

    move-object/from16 p0, v1

    int-to-long v0, v5

    mul-long v0, v0, v18

    int-to-long v4, v2

    int-to-long v2, v3

    mul-long/2addr v4, v2

    div-long/2addr v0, v4

    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v2, v7}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v3, " mm detail: strength "

    invoke-virtual {v2, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v6}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v3, " %, edges "

    invoke-virtual {v2, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v9}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v3, ", grain "

    invoke-virtual {v2, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v12}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v3, ", "

    invoke-virtual {v2, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v0, v1}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v0, " % of the picture; "

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v2

    :goto_7
    if-lez v8, :cond_11

    invoke-static/range {p1 .. p1}, LX96Fine507;->said(I)I

    move-result v0

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1, v11}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " pixels ("

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v8}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " %); "

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    goto :goto_8

    :cond_11
    const-string v0, ""

    :goto_8
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v3

    sub-long v3, v3, v16

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1, v10}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v3, v4}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v0, " ms"

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    const/16 v0, 0x9

    const/4 v4, 0x0

    invoke-static {v0, v4}, LX96Fine507;->step(II)I

    if-eqz p0, :cond_12

    invoke-virtual/range {p0 .. p0}, Ljava/nio/ByteBuffer;->capacity()I

    move-result v0
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_0

    if-nez v0, :cond_12

    monitor-exit v14

    return-void

    :catchall_0
    move-exception v0

    :try_start_3
    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1, v13}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_1

    :cond_12
    monitor-exit v14

    return-void

    :catchall_1
    move-exception v0

    :try_start_4
    monitor-exit v14
    :try_end_4
    .catchall {:try_start_4 .. :try_end_4} :catchall_1

    throw v0
.end method

.method static declared-synchronized lib()Z
    .locals 5

    const-string v0, "X96_507 finished picture as in 506: "

    const-class v1, LX96Fine507;

    monitor-enter v1

    :try_start_0
    sget v2, LX96Fine507;->there:I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_1

    const/4 v3, 0x1

    if-nez v2, :cond_0

    const/4 v2, -0x1

    :try_start_1
    sput v2, LX96Fine507;->there:I

    const-string v2, "x96fin507"

    invoke-static {v2}, Ljava/lang/System;->loadLibrary(Ljava/lang/String;)V

    sput v3, LX96Fine507;->there:I
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    goto :goto_0

    :catchall_0
    move-exception v2

    :try_start_2
    invoke-static {v2}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v2

    new-instance v4, Ljava/lang/StringBuilder;

    invoke-direct {v4, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v4, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_0
    :goto_0
    sget v0, LX96Fine507;->there:I
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    if-lez v0, :cond_1

    goto :goto_1

    :cond_1
    const/4 v3, 0x0

    :goto_1
    monitor-exit v1

    return v3

    :catchall_1
    move-exception v0

    :try_start_3
    monitor-exit v1
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_1

    throw v0
.end method

.method public static press()V
    .locals 5

    const/4 v0, 0x0

    :try_start_0
    invoke-static {}, LX96Glow497;->lit()J

    move-result-wide v1

    invoke-static {v1, v2}, LX96Sky505;->outside(J)Z

    move-result v1

    if-eqz v1, :cond_0

    invoke-static {}, LX96Sky505;->ratio()D

    move-result-wide v1

    const-wide v3, 0x3fee666666666666L    # 0.95

    sub-double/2addr v1, v3

    const-wide v3, 0x3fc999999999999aL    # 0.2

    div-double/2addr v1, v3

    const-wide/high16 v3, 0x3ff0000000000000L    # 1.0

    invoke-static {v3, v4, v1, v2}, Ljava/lang/Math;->min(DD)D

    move-result-wide v1

    const-wide/16 v3, 0x0

    invoke-static {v3, v4, v1, v2}, Ljava/lang/Math;->max(DD)D

    move-result-wide v1

    const-wide/high16 v3, 0x4059000000000000L    # 100.0

    mul-double/2addr v1, v3

    invoke-static {v1, v2}, Ljava/lang/Math;->round(D)J

    move-result-wide v1

    long-to-int v1, v1

    goto :goto_0

    :cond_0
    move v1, v0

    :goto_0
    sput v1, LX96Fine507;->day:I

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v1

    sput-wide v1, LX96Fine507;->when:J
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    sput v0, LX96Fine507;->day:I

    return-void
.end method

.method private static native said(I)I
.end method

.method private static native start(JIIIIIIILjava/nio/ByteBuffer;)I
.end method

.method private static native step(II)I
.end method


# virtual methods
.method public run()V
    .locals 2

    iget v0, p0, LX96Fine507;->k:I

    const/4 v1, 0x1

    invoke-static {v0, v1}, LX96Fine507;->step(II)I

    move-result v0

    iput v0, p0, LX96Fine507;->n:I

    return-void
.end method
