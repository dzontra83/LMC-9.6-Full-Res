.class public final LX96Plan475;
.super Ljava/lang/Object;
.source "X96Plan475.java"


# static fields
.field static volatile on:Z


# direct methods
.method private constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method private static both(JIIZ)J
    .locals 10

    const-string v0, "X96_475 tele: GCam\'s plan stays: ET="

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v1

    const-string v2, "X96ID"

    invoke-virtual {v1, v2}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    if-nez p3, :cond_9

    const-string v3, "5"

    invoke-virtual {v3, v2}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v3

    const-string v4, "9"

    if-nez v3, :cond_0

    invoke-virtual {v4, v2}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v2

    if-eqz v2, :cond_9

    :cond_0
    const-string v2, "x96_teleplan475_off.txt"

    invoke-static {v2}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v2

    if-eqz v2, :cond_1

    goto/16 :goto_3

    :cond_1
    const/4 v2, 0x1

    const/16 v3, 0xc80

    const/4 v5, 0x0

    if-le p2, v3, :cond_6

    const-string v6, "X96CAM"

    invoke-virtual {v1, v6}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v6

    invoke-virtual {v4, v6}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v4

    if-eqz v4, :cond_2

    const-string v4, "x96_tc458_off.txt"

    invoke-static {v4}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v4

    if-eqz v4, :cond_3

    :cond_2
    const-string v4, "x96_tele452_off.txt"

    invoke-static {v4}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v4

    if-eqz v4, :cond_4

    :cond_3
    move v4, v2

    goto :goto_0

    :cond_4
    move v4, v5

    :goto_0
    int-to-long v6, p2

    mul-long/2addr v6, p0

    const-wide/16 v8, 0xc80

    div-long/2addr v6, v8

    if-eqz v4, :cond_5

    const-wide/32 v8, 0x3f940ab

    goto :goto_1

    :cond_5
    const-wide/32 v8, 0x7735940

    :goto_1
    invoke-static {v6, v7, v8, v9}, Ljava/lang/Math;->min(JJ)J

    move-result-wide v6

    invoke-static {p0, p1, v6, v7}, Ljava/lang/Math;->max(JJ)J

    move-result-wide v6

    move v4, v3

    goto :goto_2

    :cond_6
    move-wide v6, p0

    move v4, p2

    :goto_2
    sput-boolean v2, LX96Plan475;->on:Z

    if-eqz p4, :cond_7

    :try_start_0
    invoke-static {v6, v7, v4, p3}, Lacquire;->balISO254(JII)I

    move-result p0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    int-to-long p0, p0

    sput-boolean v5, LX96Plan475;->on:Z

    return-wide p0

    :cond_7
    :try_start_1
    invoke-static {v6, v7, v4, p3}, Lacquire;->balET254(JII)J

    move-result-wide p3

    const-string v2, "X96VISO"

    invoke-virtual {v1, v2}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    instance-of v2, v1, Ljava/lang/Integer;

    if-eqz v2, :cond_8

    move-object v2, v1

    check-cast v2, Ljava/lang/Integer;

    invoke-virtual {v2}, Ljava/lang/Integer;->intValue()I

    move-result v2

    if-le v2, v3, :cond_8

    invoke-static {v1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v1

    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, p0, p1}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string p0, " ISO="

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, p2}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, " -> ET="

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, p3, p4}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string p0, " (viewfinder ISO "

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, ", off: x96_teleplan475_off.txt)"

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    :cond_8
    sput-boolean v5, LX96Plan475;->on:Z

    return-wide p3

    :catchall_0
    move-exception p0

    sput-boolean v5, LX96Plan475;->on:Z

    throw p0

    :cond_9
    :goto_3
    if-eqz p4, :cond_a

    invoke-static {p0, p1, p2, p3}, Lacquire;->balISO254(JII)I

    move-result p0

    int-to-long p0, p0

    return-wide p0

    :cond_a
    invoke-static {p0, p1, p2, p3}, Lacquire;->balET254(JII)J

    move-result-wide p0

    return-wide p0
.end method

.method static et(JII)J
    .locals 1

    const/4 v0, 0x0

    invoke-static {p0, p1, p2, p3, v0}, LX96Plan475;->both(JIIZ)J

    move-result-wide p0

    return-wide p0
.end method

.method static iso(JII)I
    .locals 1

    const/4 v0, 0x1

    invoke-static {p0, p1, p2, p3, v0}, LX96Plan475;->both(JIIZ)J

    move-result-wide p0

    long-to-int p0, p0

    return p0
.end method
