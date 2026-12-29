.class public final LX96Str498;
.super Ljava/lang/Object;
.source "X96Str498.java"


# static fields
.field private static there:I


# direct methods
.method public constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method public static go(JIII)I
    .locals 1

    if-gez p4, :cond_0

    const/16 v0, 0x2000

    if-ne p2, v0, :cond_0

    const/16 v0, 0x1800

    if-ne p3, v0, :cond_0

    const-string v0, "x96_fast498_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    if-nez v0, :cond_0

    invoke-static {}, LX96Str498;->lib()Z

    move-result v0

    if-eqz v0, :cond_0

    neg-int v0, p4

    invoke-static {p0, p1, p2, p3, v0}, LX96Str498;->z(JIII)I

    move-result v0

    if-ltz v0, :cond_0

    return v0

    :cond_0
    invoke-static {p0, p1, p2, p3, p4}, LX96Cfa187;->z(JIII)I

    move-result p0

    return p0
.end method

.method private static declared-synchronized lib()Z
    .locals 5

    const-string v0, "X96_498 14 mm stripes as in 497: "

    const-class v1, LX96Str498;

    monitor-enter v1

    :try_start_0
    sget v2, LX96Str498;->there:I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_1

    const/4 v3, 0x1

    if-nez v2, :cond_0

    const/4 v2, -0x1

    :try_start_1
    sput v2, LX96Str498;->there:I

    const-string v2, "x96str498"

    invoke-static {v2}, Ljava/lang/System;->loadLibrary(Ljava/lang/String;)V

    sput v3, LX96Str498;->there:I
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
    sget v0, LX96Str498;->there:I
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

.method private static native z(JIII)I
.end method
