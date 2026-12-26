.class public final LX96Lamp490;
.super Ljava/lang/Object;
.source "X96Lamp490.java"


# static fields
.field private static final LIT:J = 0x59682f00L

.field private static volatile at:J

.field private static volatile blown:I


# direct methods
.method private constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method private static lens(Ljava/util/Map;)Ljava/lang/String;
    .locals 8

    const-string v0, "X96ID"

    invoke-interface {p0, v0}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    invoke-static {}, Lacquire;->on()Z

    move-result v1

    const/4 v2, 0x0

    if-nez v1, :cond_4

    if-eqz v0, :cond_4

    const-string v1, "X96DCG339"

    invoke-interface {p0, v1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    invoke-virtual {v0, v1}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z

    move-result v1

    if-eqz v1, :cond_4

    const-string v1, "3"

    invoke-virtual {v1, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v1

    const-string v3, "9"

    if-nez v1, :cond_0

    const-string v1, "4"

    invoke-virtual {v1, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v1

    if-nez v1, :cond_0

    const-string v1, "5"

    invoke-virtual {v1, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v1

    if-nez v1, :cond_0

    invoke-virtual {v3, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v1

    if-nez v1, :cond_0

    goto :goto_3

    :cond_0
    invoke-virtual {v3, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v1

    if-nez v1, :cond_2

    const-string v1, "X96CAM"

    invoke-interface {p0, v1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object p0

    invoke-virtual {v3, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result p0

    if-eqz p0, :cond_1

    goto :goto_0

    :cond_1
    check-cast v0, Ljava/lang/String;

    goto :goto_1

    :cond_2
    :goto_0
    move-object v0, v3

    :goto_1
    invoke-static {}, Lacquire;->vt468()J

    move-result-wide v4

    invoke-virtual {v3, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result p0

    if-eqz p0, :cond_3

    const/4 p0, 0x1

    goto :goto_2

    :cond_3
    const/16 p0, 0x8

    :goto_2
    int-to-long v6, p0

    div-long/2addr v4, v6

    const-wide/32 v6, 0x59682f00

    cmp-long p0, v4, v6

    if-lez p0, :cond_4

    return-object v0

    :cond_4
    :goto_3
    return-object v2
.end method

.method static look(Ljava/lang/Object;)V
    .locals 14

    :try_start_0
    instance-of v0, p0, Lprw;

    if-eqz v0, :cond_8

    invoke-static {}, Lacquire;->on()Z

    move-result v0

    if-eqz v0, :cond_0

    goto/16 :goto_4

    :cond_0
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    invoke-static {v0}, LX96Lamp490;->lens(Ljava/util/Map;)Ljava/lang/String;

    move-result-object v0

    if-nez v0, :cond_1

    goto/16 :goto_4

    :cond_1
    check-cast p0, Lprw;

    invoke-interface {p0}, Lprw;->c()I

    move-result v1

    invoke-interface {p0}, Lprw;->b()I

    move-result v2

    const-string v3, "3"

    invoke-virtual {v3, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v3

    if-nez v3, :cond_3

    const-string v3, "4"

    invoke-virtual {v3, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_2

    goto :goto_0

    :cond_2
    const/16 v0, 0x3e80

    goto :goto_1

    :cond_3
    :goto_0
    const/16 v0, 0x2134

    :goto_1
    invoke-interface {p0}, Lprw;->a()I

    move-result v3

    const/16 v4, 0x20

    if-ne v3, v4, :cond_8

    const/16 v3, 0x3e8

    if-lt v1, v3, :cond_8

    const/16 v3, 0x1068

    if-gt v1, v3, :cond_8

    const-string v3, "x96_dcglamp490_off.txt"

    invoke-static {v3}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v3

    if-eqz v3, :cond_4

    goto/16 :goto_4

    :cond_4
    invoke-interface {p0}, Lprw;->g()Ljava/util/List;

    move-result-object p0

    const/4 v3, 0x0

    invoke-interface {p0, v3}, Ljava/util/List;->get(I)Ljava/lang/Object;

    move-result-object p0

    check-cast p0, Lprv;

    invoke-interface {p0}, Lprv;->getBuffer()Ljava/nio/ByteBuffer;

    move-result-object v4

    invoke-virtual {v4}, Ljava/nio/ByteBuffer;->duplicate()Ljava/nio/ByteBuffer;

    move-result-object v4

    invoke-static {}, Ljava/nio/ByteOrder;->nativeOrder()Ljava/nio/ByteOrder;

    move-result-object v5

    invoke-virtual {v4, v5}, Ljava/nio/ByteBuffer;->order(Ljava/nio/ByteOrder;)Ljava/nio/ByteBuffer;

    move-result-object v4

    invoke-virtual {v4}, Ljava/nio/ByteBuffer;->asShortBuffer()Ljava/nio/ShortBuffer;

    move-result-object v4

    invoke-interface {p0}, Lprv;->getRowStride()I

    move-result p0

    div-int/lit8 p0, p0, 0x2

    new-array v5, v1, [S

    const/16 v6, 0x10

    move v7, v3

    move v8, v7

    :goto_2
    if-ge v6, v2, :cond_7

    mul-int v9, v6, p0

    add-int v10, v9, v1

    invoke-virtual {v4}, Ljava/nio/ShortBuffer;->capacity()I

    move-result v11

    if-gt v10, v11, :cond_7

    invoke-virtual {v4, v9}, Ljava/nio/Buffer;->position(I)Ljava/nio/Buffer;

    invoke-virtual {v4, v5}, Ljava/nio/ShortBuffer;->get([S)Ljava/nio/ShortBuffer;

    move v9, v3

    :goto_3
    add-int/lit8 v10, v9, 0x3

    if-ge v10, v1, :cond_6

    aget-short v11, v5, v9

    const v12, 0xffff

    and-int/2addr v11, v12

    add-int/lit8 v13, v9, 0x2

    aget-short v13, v5, v13

    and-int/2addr v13, v12

    invoke-static {v11, v13}, Ljava/lang/Math;->min(II)I

    move-result v11

    add-int/lit8 v13, v9, 0x1

    aget-short v13, v5, v13

    and-int/2addr v13, v12

    aget-short v10, v5, v10

    and-int/2addr v10, v12

    invoke-static {v13, v10}, Ljava/lang/Math;->min(II)I

    move-result v10

    invoke-static {v11, v10}, Ljava/lang/Math;->max(II)I

    move-result v10

    if-lt v10, v0, :cond_5

    add-int/lit8 v8, v8, 0x1

    :cond_5
    add-int/lit8 v9, v9, 0x4

    add-int/lit8 v7, v7, 0x1

    goto :goto_3

    :cond_6
    add-int/lit8 v6, v6, 0x10

    goto :goto_2

    :cond_7
    if-lez v7, :cond_8

    const-wide/32 v0, 0xf4240

    int-to-long v2, v8

    mul-long/2addr v2, v0

    int-to-long v0, v7

    div-long/2addr v2, v0

    long-to-int p0, v2

    sput p0, LX96Lamp490;->blown:I

    invoke-static {}, LX96Lamp490;->now()J

    move-result-wide v0

    sput-wide v0, LX96Lamp490;->at:J
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "X96_490 DCG viewfinder not read: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_8
    :goto_4
    return-void
.end method

.method private static now()J
    .locals 2

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v0

    return-wide v0
.end method

.method static shot(Ljava/lang/Object;)V
    .locals 9

    const-string v0, "X96_490 DCG, lamps blown in the viewfinder ("

    const-string v1, "X96_490 DCG, merge as set: "

    :try_start_0
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v2

    sget v3, Lmod/what_now;->GetMode:I

    instance-of v4, p0, Lcom/google/googlex/gcam/ShotParams;

    if-eqz v4, :cond_6

    const/4 v4, 0x1

    if-eqz v3, :cond_0

    if-eq v3, v4, :cond_0

    const/4 v5, 0x7

    if-ne v3, v5, :cond_6

    :cond_0
    invoke-static {v2}, LX96Lamp490;->lens(Ljava/util/Map;)Ljava/lang/String;

    move-result-object v3

    if-eqz v3, :cond_6

    invoke-static {}, Lacquire;->he()Z

    move-result v3

    if-nez v3, :cond_6

    const-string v3, "X96MANUALNS"

    invoke-interface {v2, v3}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v3

    if-nez v3, :cond_6

    const-string v3, "x96_dcglamp490_off.txt"

    invoke-static {v3}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v3

    if-eqz v3, :cond_1

    goto/16 :goto_2

    :cond_1
    const-string v3, "X96CW"

    invoke-interface {v2, v3}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    invoke-static {}, LX96Lamp490;->now()J

    move-result-wide v5

    sget-wide v7, LX96Lamp490;->at:J

    sub-long/2addr v5, v7

    instance-of v3, v2, Ljava/lang/Integer;

    if-eqz v3, :cond_2

    check-cast v2, Ljava/lang/Integer;

    invoke-virtual {v2}, Ljava/lang/Integer;->intValue()I

    move-result v2

    const/16 v3, 0xf3c

    if-ge v2, v3, :cond_2

    goto :goto_2

    :cond_2
    const-wide/16 v2, 0xbb8

    cmp-long v2, v5, v2

    if-gtz v2, :cond_4

    sget v3, LX96Lamp490;->blown:I

    const/16 v5, 0x1f4

    if-ge v3, v5, :cond_3

    goto :goto_0

    :cond_3
    check-cast p0, Lcom/google/googlex/gcam/ShotParams;

    iget-wide v2, p0, Lcom/google/googlex/gcam/ShotParams;->a:J

    const/4 v5, 0x3

    invoke-static {v2, v3, p0, v5}, Lcom/google/googlex/gcam/GcamModuleJNI;->ShotParams_merge_method_override_set(JLcom/google/googlex/gcam/ShotParams;I)V

    iget-wide v2, p0, Lcom/google/googlex/gcam/ShotParams;->a:J

    invoke-static {v2, v3, p0, v4}, Lcom/google/googlex/gcam/GcamModuleJNI;->ShotParams_bento_enabled_set(JLcom/google/googlex/gcam/ShotParams;Z)V

    iget-wide v2, p0, Lcom/google/googlex/gcam/ShotParams;->a:J

    invoke-static {v2, v3, p0, v4}, Lcom/google/googlex/gcam/GcamModuleJNI;->ShotParams_bento_force_apply_set(JLcom/google/googlex/gcam/ShotParams;Z)V

    sget p0, LX96Lamp490;->blown:I

    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, " of a million places): this photo gets merge 3 with GCam\'s dark frame"

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    return-void

    :cond_4
    :goto_0
    if-lez v2, :cond_5

    const-string p0, "viewfinder not looked at"

    goto :goto_1

    :cond_5
    sget p0, LX96Lamp490;->blown:I

    new-instance v0, Ljava/lang/StringBuilder;

    invoke-direct {v0}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, " of a million places blown in the viewfinder"

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    :goto_1
    new-instance v0, Ljava/lang/StringBuilder;

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_6
    :goto_2
    return-void
.end method
