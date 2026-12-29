.class public final LX96Lines019;
.super Ljava/lang/Object;
.source "X96Lines019.java"

# interfaces
.implements Ljava/lang/Runnable;


# static fields
.field static final OFF:Ljava/lang/String; = "x9u_lines019_off.txt"

.field private static there:I


# instance fields
.field private final k:I

.field private n:I


# direct methods
.method private constructor <init>(I)V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput p1, p0, LX96Lines019;->k:I

    return-void
.end method

.method private static both(I)I
    .locals 4

    new-instance v0, LX96Lines019;

    invoke-direct {v0, p0}, LX96Lines019;-><init>(I)V

    const/4 v1, 0x0

    :try_start_0
    new-instance v2, Ljava/lang/Thread;

    const-string v3, "x96lines019"

    invoke-direct {v2, v0, v3}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;Ljava/lang/String;)V

    invoke-virtual {v2}, Ljava/lang/Thread;->start()V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    goto :goto_0

    :catchall_0
    move-object v2, v1

    :goto_0
    if-nez v2, :cond_0

    invoke-virtual {v0}, LX96Lines019;->run()V

    :cond_0
    const/4 v3, 0x0

    invoke-static {p0, v3}, LX96Lines019;->step(II)I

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
    iget v0, v0, LX96Lines019;->n:I

    add-int/2addr p0, v0

    return p0
.end method

.method public static declared-synchronized go(JIIIIII)V
    .locals 8

    const-string v0, "X9U_019 fine lines taken out: up to "

    const-string v1, "X9U_019 lines: this kind of picture is not known: "

    const-string v2, "X9U_019 lines: "

    const-class v3, LX96Lines019;

    monitor-enter v3

    const/4 v4, 0x3

    if-ne p7, v4, :cond_4

    int-to-long v4, p2

    int-to-long v6, p3

    mul-long/2addr v4, v6

    const-wide/32 v6, 0x2625a00

    cmp-long p7, v4, v6

    if-ltz p7, :cond_4

    :try_start_0
    const-string p7, "x9u_lines019_off.txt"

    invoke-static {p7}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result p7

    if-eqz p7, :cond_0

    goto/16 :goto_1

    :cond_0
    sget p7, LX96Lines019;->there:I

    const/4 v4, 0x1

    if-nez p7, :cond_1

    const/4 p7, -0x1

    sput p7, LX96Lines019;->there:I

    const-string p7, "x96lines019"

    invoke-static {p7}, Ljava/lang/System;->loadLibrary(Ljava/lang/String;)V

    sput v4, LX96Lines019;->there:I

    :cond_1
    sget p7, LX96Lines019;->there:I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    if-gez p7, :cond_2

    monitor-exit v3

    return-void

    :cond_2
    :try_start_1
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v5

    invoke-static/range {p0 .. p6}, LX96Lines019;->start(JIIIII)I

    move-result p0

    if-eqz p0, :cond_3

    new-instance p0, Ljava/lang/StringBuilder;

    invoke-direct {p0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p0, p2}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p1, "x"

    invoke-virtual {p0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0, p3}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p1, " steps "

    invoke-virtual {p0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0, p4}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p1, " "

    invoke-virtual {p0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0, p5}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p1, " "

    invoke-virtual {p0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0, p6}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {p0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    monitor-exit v3

    return-void

    :cond_3
    const/4 p0, 0x0

    :try_start_2
    invoke-static {p0}, LX96Lines019;->both(I)I

    invoke-static {v4, p0}, LX96Lines019;->step(II)I

    move-result p0

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide p1

    const/4 p3, 0x2

    invoke-static {p3}, LX96Lines019;->both(I)I

    move-result p3

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide p4

    int-to-float p0, p0

    const/high16 p6, 0x42c80000    # 100.0f

    div-float/2addr p0, p6

    div-int/lit16 p3, p3, 0x3e8

    mul-int/lit8 p3, p3, 0x10

    sub-long/2addr p4, v5

    sub-long/2addr p1, v5

    new-instance p6, Ljava/lang/StringBuilder;

    invoke-direct {p6, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p6, p0}, Ljava/lang/StringBuilder;->append(F)Ljava/lang/StringBuilder;

    const-string p0, " %, "

    invoke-virtual {p6, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p6, p3}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, "k pixels, "

    invoke-virtual {p6, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p6, p4, p5}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string p0, " ms (reading "

    invoke-virtual {p6, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p6, p1, p2}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string p0, ")"

    invoke-virtual {p6, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p6}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_0

    goto :goto_0

    :catchall_0
    move-exception v0

    move-object p0, v0

    :try_start_3
    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance p1, Ljava/lang/StringBuilder;

    invoke-direct {p1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_1

    :goto_0
    monitor-exit v3

    return-void

    :catchall_1
    move-exception v0

    move-object p0, v0

    :try_start_4
    monitor-exit v3
    :try_end_4
    .catchall {:try_start_4 .. :try_end_4} :catchall_1

    throw p0

    :cond_4
    :goto_1
    monitor-exit v3

    return-void
.end method

.method private static native start(JIIIII)I
.end method

.method private static native step(II)I
.end method


# virtual methods
.method public run()V
    .locals 2

    iget v0, p0, LX96Lines019;->k:I

    const/4 v1, 0x1

    invoke-static {v0, v1}, LX96Lines019;->step(II)I

    move-result v0

    iput v0, p0, LX96Lines019;->n:I

    return-void
.end method
