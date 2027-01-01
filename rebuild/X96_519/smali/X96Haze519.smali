.class public final LX96Haze519;
.super Ljava/lang/Object;

# interfaces
.implements Ljava/lang/Runnable;


# X96_519: "Something is off with 85mm in daylight" (30 Dec, two photos against the sun): the light that the lens spreads over the whole picture is taken off, outdoors by day (X96Sky505, at the press), all four lenses, all kinds
# of photos. The last step on GCam's finished picture; a LUT comes after it. How much of it there is, is measured in the picture itself, in native/haze519.c, two halves at the same time: a photo with real black in it, or without
# anything dark, stays bit for bit as it was. Built like X96Fine507. Off: x96_haze519_off.txt


# static fields
.field private static volatile day:Z

.field private static there:I

.field private static volatile when:J


# instance fields
.field private final k:I

.field private n:I


# direct methods
.method private constructor <init>(I)V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput p1, p0, LX96Haze519;->k:I

    return-void
.end method

# half 1 in a second thread, half 0 here; comes back when both are through, whatever happens
.method private static both(I)I
    .locals 4

    new-instance v0, LX96Haze519;

    invoke-direct {v0, p0}, LX96Haze519;-><init>(I)V

    const/4 v1, 0x0

    :try_start_0
    new-instance v2, Ljava/lang/Thread;

    const-string v3, "x96haze519"

    invoke-direct {v2, v0, v3}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;Ljava/lang/String;)V

    invoke-virtual {v2}, Ljava/lang/Thread;->start()V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    goto :goto_0

    :catchall_0
    move-object v2, v1

    :goto_0
    if-nez v2, :cond_0

    invoke-virtual {v0}, LX96Haze519;->run()V

    :cond_0
    const/4 v3, 0x0

    invoke-static {p0, v3}, LX96Haze519;->step(II)I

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
    iget v0, v0, LX96Haze519;->n:I

    add-int/2addr p0, v0

    return p0
.end method

# acquire.rg, the last step: first pixel; width, height; steps to the next pixel, row, colour; colours
.method public static declared-synchronized go(JIIIIII)V
    .locals 14

    const-class v13, LX96Haze519;

    monitor-enter v13

    :try_start_0
    move/from16 v0, p7

    const/4 v1, 0x3

    if-ne v0, v1, :cond_2

    sget-boolean v0, LX96Haze519;->day:Z

    if-eqz v0, :cond_2

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v10

    sget-wide v0, LX96Haze519;->when:J

    sub-long v0, v10, v0

    const-wide/32 v2, 0x1d4c0

    cmp-long v0, v0, v2

    if-gez v0, :cond_2

    const-string v12, "x96_haze519_off.txt"

    invoke-static {v12}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    if-nez v0, :cond_2

    invoke-static {}, LX96Haze519;->lib()Z

    move-result v0

    if-eqz v0, :cond_2

    invoke-static/range {p0 .. p6}, LX96Haze519;->start(JIIIII)I

    move-result v0

    if-eqz v0, :cond_0

    const-string v0, "X96_519 haze: this kind of picture is not known, it stays as in 518"

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    goto/16 :cond_2

    :cond_0
    const/4 v1, 0x0

    invoke-static {v1}, LX96Haze519;->both(I)I

    const/4 v0, 0x1

    invoke-static {v0, v1}, LX96Haze519;->step(II)I

    move-result v2

    invoke-static {v1}, LX96Haze519;->said(I)I

    move-result v0

    invoke-static {v0}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v3

    sget-object v9, Ljava/util/Locale;->US:Ljava/util/Locale;

    if-lez v2, :cond_1

    const/4 v0, 0x2

    invoke-static {v0}, LX96Haze519;->both(I)I

    move-result v0

    int-to-long v4, v0

    const-wide/16 v6, 0x64

    mul-long/2addr v4, v6

    move/from16 v0, p2

    int-to-long v6, v0

    div-long/2addr v4, v6

    move/from16 v0, p3

    int-to-long v6, v0

    div-long/2addr v4, v6

    invoke-static {v4, v5}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v5

    int-to-double v6, v2

    const-wide/high16 v0, 0x4059000000000000L    # 100.0

    div-double/2addr v6, v0

    invoke-static {v6, v7}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v4

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v6

    sub-long/2addr v6, v10

    invoke-static {v6, v7}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v6

    filled-new-array {v3, v4, v5, v6, v12}, [Ljava/lang/Object;

    move-result-object v0

    const-string v1, "X96_519 haze of the lens: the darkest places were at %d of 255, %.2f %% of white taken off, %d %% of the picture; %d ms (off: %s)"

    invoke-static {v9, v1, v0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    goto :goto_0

    :cond_1
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v6

    sub-long/2addr v6, v10

    invoke-static {v6, v7}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v6

    filled-new-array {v3, v6}, [Ljava/lang/Object;

    move-result-object v0

    const-string v1, "X96_519 haze of the lens: none, the darkest places are at %d of 255; %d ms"

    invoke-static {v9, v1, v0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :goto_0
    const/16 v0, 0x9

    const/4 v1, 0x0

    invoke-static {v0, v1}, LX96Haze519;->step(II)I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :cond_2
    monitor-exit v13

    return-void

    :catchall_0
    move-exception v0

    :try_start_1
    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    const-string v1, "X96_519 haze: "

    invoke-virtual {v1, v0}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_1

    monitor-exit v13

    return-void

    :catchall_1
    move-exception v0

    :try_start_2
    monitor-exit v13
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    throw v0
.end method

# the library; called with the lock of go()
.method private static lib()Z
    .locals 3

    sget v0, LX96Haze519;->there:I

    if-nez v0, :cond_0

    const/4 v0, -0x1

    :try_start_0
    sput v0, LX96Haze519;->there:I

    const-string v0, "x96haze519"

    invoke-static {v0}, Ljava/lang/System;->loadLibrary(Ljava/lang/String;)V

    const/4 v0, 0x1

    sput v0, LX96Haze519;->there:I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    goto :cond_0

    :catchall_0
    move-exception v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    const-string v1, "X96_519 no library, pictures as in 518: "

    invoke-virtual {v1, v0}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_0
    sget v0, LX96Haze519;->there:I

    const/4 v1, 0x0

    if-lez v0, :cond_1

    const/4 v1, 0x1

    :cond_1
    return v1
.end method

# acquire.apply("acquire"), right after X96Fine507.press(): the shutter was pressed
.method public static press()V
    .locals 3

    const/4 v0, 0x0

    :try_start_0
    invoke-static {}, LX96Glow497;->lit()J

    move-result-wide v1

    invoke-static {v1, v2}, LX96Sky505;->outside(J)Z

    move-result v1

    sput-boolean v1, LX96Haze519;->day:Z

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v1

    sput-wide v1, LX96Haze519;->when:J
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    sput-boolean v0, LX96Haze519;->day:Z

    return-void
.end method

.method private static native said(I)I
.end method

.method private static native start(JIIIII)I
.end method

.method private static native step(II)I
.end method


# virtual methods
.method public run()V
    .locals 2

    iget v0, p0, LX96Haze519;->k:I

    const/4 v1, 0x1

    invoke-static {v0, v1}, LX96Haze519;->step(II)I

    move-result v0

    iput v0, p0, LX96Haze519;->n:I

    return-void
.end method
