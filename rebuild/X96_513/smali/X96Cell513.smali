.class public final LX96Cell513;
.super Ljava/lang/Object;
.source "X96Cell513.java"

# interfaces
.implements Ljava/lang/Runnable;


# static fields
.field static final MODE:Ljava/lang/String; = "vivo.control.forceSensorMode"

.field static final OFF:Ljava/lang/String; = "x96_200raw513_off.txt"

.field private static final THREADS:I = 0x6

.field private static there:I


# instance fields
.field private final next:Ljava/util/concurrent/atomic/AtomicInteger;

.field private final parts:I

.field private final t:I

.field private final what:I


# direct methods
.method private constructor <init>(IIILjava/util/concurrent/atomic/AtomicInteger;)V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput p1, p0, LX96Cell513;->what:I

    iput p2, p0, LX96Cell513;->parts:I

    iput p3, p0, LX96Cell513;->t:I

    iput-object p4, p0, LX96Cell513;->next:Ljava/util/concurrent/atomic/AtomicInteger;

    return-void
.end method

.method private static all(II)V
    .locals 8

    new-instance v0, Ljava/util/concurrent/atomic/AtomicInteger;

    invoke-direct {v0}, Ljava/util/concurrent/atomic/AtomicInteger;-><init>()V

    const/4 v1, 0x6

    new-array v2, v1, [Ljava/lang/Thread;

    const/4 v3, 0x1

    move v4, v3

    :goto_0
    if-ge v4, v1, :cond_0

    :try_start_0
    new-instance v5, Ljava/lang/Thread;

    new-instance v6, LX96Cell513;

    invoke-direct {v6, p0, p1, v4, v0}, LX96Cell513;-><init>(IIILjava/util/concurrent/atomic/AtomicInteger;)V

    const-string v7, "x96cell"

    invoke-direct {v5, v6, v7}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;Ljava/lang/String;)V

    invoke-virtual {v5}, Ljava/lang/Thread;->start()V

    aput-object v5, v2, v4
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :catchall_0
    add-int/lit8 v4, v4, 0x1

    goto :goto_0

    :cond_0
    new-instance v4, LX96Cell513;

    const/4 v5, 0x0

    invoke-direct {v4, p0, p1, v5, v0}, LX96Cell513;-><init>(IIILjava/util/concurrent/atomic/AtomicInteger;)V

    invoke-virtual {v4}, LX96Cell513;->run()V

    move p0, v5

    :goto_1
    if-ge v5, v1, :cond_2

    aget-object p1, v2, v5

    :goto_2
    if-eqz p1, :cond_1

    :try_start_1
    invoke-virtual {p1}, Ljava/lang/Thread;->join()V
    :try_end_1
    .catch Ljava/lang/InterruptedException; {:try_start_1 .. :try_end_1} :catch_0

    const/4 p1, 0x0

    goto :goto_2

    :catch_0
    move p0, v3

    goto :goto_2

    :cond_1
    add-int/lit8 v5, v5, 0x1

    goto :goto_1

    :cond_2
    if-eqz p0, :cond_3

    invoke-static {}, Ljava/lang/Thread;->currentThread()Ljava/lang/Thread;

    move-result-object p0

    invoke-virtual {p0}, Ljava/lang/Thread;->interrupt()V

    :cond_3
    return-void
.end method

.method private static native end()V
.end method

.method static lib()Z
    .locals 4

    sget v0, LX96Cell513;->there:I

    const/4 v1, 0x1

    if-nez v0, :cond_0

    const/4 v0, -0x1

    :try_start_0
    sput v0, LX96Cell513;->there:I

    const-string v0, "x96cell513"

    invoke-static {v0}, Ljava/lang/System;->loadLibrary(Ljava/lang/String;)V

    sput v1, LX96Cell513;->there:I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    goto :goto_0

    :catchall_0
    move-exception v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v2, Ljava/lang/StringBuilder;

    const-string v3, "raw frames: "

    invoke-direct {v2, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V

    :cond_0
    :goto_0
    sget v0, LX96Cell513;->there:I

    if-lez v0, :cond_1

    goto :goto_1

    :cond_1
    const/4 v1, 0x0

    :goto_1
    return v1
.end method

.method static declared-synchronized sort(Ljava/nio/ByteBuffer;IIIDD)Ljava/lang/String;
    .locals 7

    const-string v0, "raw frame: not known ("

    const-string v1, "raw frame: "

    const-class v2, LX96Cell513;

    monitor-enter v2

    :try_start_0
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v3
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_2

    const/4 v5, 0x0

    :try_start_1
    invoke-virtual {p0}, Ljava/nio/ByteBuffer;->isReadOnly()Z

    move-result v6

    if-nez v6, :cond_4

    invoke-static {}, LX96Cell513;->lib()Z

    move-result v6

    if-nez v6, :cond_0

    goto :goto_1

    :cond_0
    double-to-float p5, p4

    double-to-float p6, p6

    const/4 p4, 0x6

    invoke-static/range {p0 .. p6}, LX96Cell513;->start(Ljava/nio/ByteBuffer;IIIIFF)I

    move-result p0

    if-eqz p0, :cond_1

    new-instance p1, Ljava/lang/StringBuilder;

    invoke-direct {p1, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, ")"

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->say(Ljava/lang/String;)V
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    :try_start_2
    invoke-static {}, LX96Cell513;->end()V
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_2

    monitor-exit v2

    return-object v5

    :cond_1
    const/4 p0, 0x0

    :try_start_3
    invoke-static {p0, p0, p0}, LX96Cell513;->step(III)I

    move-result p1

    const/4 p2, 0x1

    if-ne p1, p2, :cond_2

    const-string p0, "in order already (R G / G B)"
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_0

    :try_start_4
    invoke-static {}, LX96Cell513;->end()V
    :try_end_4
    .catchall {:try_start_4 .. :try_end_4} :catchall_2

    monitor-exit v2

    return-object p0

    :cond_2
    const/16 p3, 0x18

    :try_start_5
    invoke-static {p2, p3}, LX96Cell513;->all(II)V

    const/4 p2, 0x2

    invoke-static {p2, p0, p0}, LX96Cell513;->step(III)I

    const/4 p0, 0x3

    const/16 p2, 0x60

    invoke-static {p0, p2}, LX96Cell513;->all(II)V

    const/4 p0, 0x4

    if-ne p1, p0, :cond_3

    const-string p0, "raw cells of 4 x 4"

    goto :goto_0

    :cond_3
    const-string p0, "too dark to see the order, taken as raw cells of 4 x 4"

    :goto_0
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide p1

    sub-long/2addr p1, v3

    new-instance p3, Ljava/lang/StringBuilder;

    invoke-direct {p3}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {p3, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, ", put in order in "

    invoke-virtual {p3, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p3, p1, p2}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string p0, " ms"

    invoke-virtual {p3, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0
    :try_end_5
    .catchall {:try_start_5 .. :try_end_5} :catchall_0

    :try_start_6
    invoke-static {}, LX96Cell513;->end()V
    :try_end_6
    .catchall {:try_start_6 .. :try_end_6} :catchall_2

    monitor-exit v2

    return-object p0

    :cond_4
    :goto_1
    :try_start_7
    invoke-static {}, LX96Cell513;->end()V
    :try_end_7
    .catchall {:try_start_7 .. :try_end_7} :catchall_2

    monitor-exit v2

    return-object v5

    :catchall_0
    move-exception v0

    move-object p0, v0

    :try_start_8
    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance p1, Ljava/lang/StringBuilder;

    invoke-direct {p1, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->say(Ljava/lang/String;)V
    :try_end_8
    .catchall {:try_start_8 .. :try_end_8} :catchall_1

    :try_start_9
    invoke-static {}, LX96Cell513;->end()V
    :try_end_9
    .catchall {:try_start_9 .. :try_end_9} :catchall_2

    monitor-exit v2

    return-object v5

    :catchall_1
    move-exception v0

    move-object p0, v0

    :try_start_a
    invoke-static {}, LX96Cell513;->end()V

    throw p0

    :catchall_2
    move-exception v0

    move-object p0, v0

    monitor-exit v2
    :try_end_a
    .catchall {:try_start_a .. :try_end_a} :catchall_2

    throw p0
.end method

.method private static native start(Ljava/nio/ByteBuffer;IIIIFF)I
.end method

.method private static native step(III)I
.end method


# virtual methods
.method public run()V
    .locals 3

    :goto_0
    iget-object v0, p0, LX96Cell513;->next:Ljava/util/concurrent/atomic/AtomicInteger;

    invoke-virtual {v0}, Ljava/util/concurrent/atomic/AtomicInteger;->getAndIncrement()I

    move-result v0

    iget v1, p0, LX96Cell513;->parts:I

    if-ge v0, v1, :cond_0

    iget v1, p0, LX96Cell513;->what:I

    iget v2, p0, LX96Cell513;->t:I

    invoke-static {v1, v0, v2}, LX96Cell513;->step(III)I

    goto :goto_0

    :cond_0
    return-void
.end method
