.class public final LX96Raw10;
.super Ljava/lang/Object;
.source "X96Raw10.java"

# interfaces
.implements Lprw;
.implements Lprv;


# static fields
.field private static last:J

.field private static room:Ljava/nio/ByteBuffer;

.field private static there:I


# instance fields
.field private final f:Lprw;

.field private open:Z


# direct methods
.method private constructor <init>(Lprw;)V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput-object p1, p0, LX96Raw10;->f:Lprw;

    return-void
.end method

.method private static declared-synchronized lib()Z
    .locals 5

    const-string v0, "X9U_016 RAW10: "

    const-class v1, LX96Raw10;

    monitor-enter v1

    :try_start_0
    sget v2, LX96Raw10;->there:I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_1

    const/4 v3, 0x1

    if-nez v2, :cond_0

    const/4 v2, -0x1

    :try_start_1
    sput v2, LX96Raw10;->there:I

    const-string v2, "x96raw10"

    invoke-static {v2}, Ljava/lang/System;->loadLibrary(Ljava/lang/String;)V

    sput v3, LX96Raw10;->there:I

    const-string v2, "X9U_016 GCam\'s small frames are RAW10: ours read them too"

    invoke-static {v2}, Lacquire;->lg(Ljava/lang/String;)V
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
    sget v0, LX96Raw10;->there:I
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

.method static look(Ljava/lang/Object;)V
    .locals 8

    instance-of v0, p0, Lprw;

    if-eqz v0, :cond_4

    move-object v0, p0

    check-cast v0, Lprw;

    invoke-interface {v0}, Lprw;->a()I

    move-result v1

    const/16 v2, 0x25

    if-ne v1, v2, :cond_4

    invoke-static {}, LX96Raw10;->lib()Z

    move-result v1

    if-nez v1, :cond_0

    goto :goto_1

    :cond_0
    invoke-interface {v0}, Lprw;->d()J

    move-result-wide v1

    const-class v3, LX96Raw10;

    monitor-enter v3

    :try_start_0
    sget-wide v4, LX96Raw10;->last:J

    cmp-long p0, v1, v4

    if-ltz p0, :cond_1

    sub-long v4, v1, v4

    const-wide/32 v6, 0x3473bc0

    cmp-long p0, v4, v6

    if-ltz p0, :cond_2

    :cond_1
    invoke-static {v0}, LX96Raw10;->plane(Lprw;)Lprv;

    move-result-object p0

    if-nez p0, :cond_3

    :cond_2
    :goto_0
    monitor-exit v3

    return-void

    :cond_3
    sput-wide v1, LX96Raw10;->last:J

    new-instance p0, LX96Raw10;

    invoke-direct {p0, v0}, LX96Raw10;-><init>(Lprw;)V

    invoke-static {p0}, LX96Dark483;->look(Ljava/lang/Object;)V

    invoke-static {p0}, LX96Move490;->look(Ljava/lang/Object;)V

    goto :goto_0

    :catchall_0
    move-exception p0

    monitor-exit v3
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    throw p0

    :cond_4
    :goto_1
    invoke-static {p0}, LX96Dark483;->look(Ljava/lang/Object;)V

    invoke-static {p0}, LX96Move490;->look(Ljava/lang/Object;)V

    return-void
.end method

.method private static plane(Lprw;)Lprv;
    .locals 10

    invoke-interface {p0}, Lprw;->g()Ljava/util/List;

    move-result-object v0

    const/4 v1, 0x0

    if-eqz v0, :cond_1

    invoke-interface {v0}, Ljava/util/List;->size()I

    move-result v2

    const/4 v3, 0x1

    if-eq v2, v3, :cond_0

    goto :goto_0

    :cond_0
    const/4 v2, 0x0

    invoke-interface {v0, v2}, Ljava/util/List;->get(I)Ljava/lang/Object;

    move-result-object v0

    check-cast v0, Lprv;

    invoke-interface {v0}, Lprv;->getBuffer()Ljava/nio/ByteBuffer;

    move-result-object v2

    invoke-interface {p0}, Lprw;->c()I

    move-result v4

    invoke-interface {p0}, Lprw;->b()I

    move-result p0

    invoke-interface {v0}, Lprv;->getRowStride()I

    move-result v5

    if-eqz v2, :cond_1

    invoke-virtual {v2}, Ljava/nio/ByteBuffer;->isDirect()Z

    move-result v6

    if-eqz v6, :cond_1

    invoke-virtual {v2}, Ljava/nio/ByteBuffer;->isReadOnly()Z

    move-result v6

    if-nez v6, :cond_1

    invoke-virtual {v2}, Ljava/nio/ByteBuffer;->position()I

    move-result v6

    if-nez v6, :cond_1

    const/16 v6, 0x3e8

    if-lt v4, v6, :cond_1

    rem-int/lit8 v6, v4, 0x4

    if-nez v6, :cond_1

    rem-int/lit8 v6, p0, 0x4

    if-nez v6, :cond_1

    div-int/lit8 v4, v4, 0x4

    mul-int/lit8 v4, v4, 0x5

    if-lt v5, v4, :cond_1

    invoke-virtual {v2}, Ljava/nio/ByteBuffer;->capacity()I

    move-result v2

    int-to-long v6, v2

    int-to-long v8, v5

    sub-int/2addr p0, v3

    int-to-long v2, p0

    mul-long/2addr v8, v2

    int-to-long v2, v4

    add-long/2addr v8, v2

    cmp-long p0, v6, v8

    if-ltz p0, :cond_1

    return-object v0

    :cond_1
    :goto_0
    return-object v1
.end method

.method private static native quad(Ljava/nio/ByteBuffer;III)I
.end method

.method static quad(Lprw;)V
    .locals 11

    invoke-interface {p0}, Lprw;->c()I

    move-result v0

    invoke-interface {p0}, Lprw;->b()I

    move-result v1

    invoke-interface {p0}, Lprw;->a()I

    move-result v2

    const/16 v3, 0x25

    if-ne v2, v3, :cond_0

    const/16 v2, 0x1000

    if-gt v0, v2, :cond_0

    invoke-static {}, LX96Raw10;->lib()Z

    move-result v2

    if-eqz v2, :cond_0

    invoke-static {p0}, LX96Raw10;->plane(Lprw;)Lprv;

    move-result-object v2

    goto :goto_0

    :cond_0
    const/4 v2, 0x0

    :goto_0
    const-string v3, "x"

    if-nez v2, :cond_1

    invoke-interface {p0}, Lprw;->a()I

    move-result p0

    new-instance v2, Ljava/lang/StringBuilder;

    const-string v4, "X96_187 GR_METER skipped: format "

    invoke-direct {v2, v4}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, ", "

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    return-void

    :cond_1
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v4

    const-string v5, "X96CFA187"

    invoke-interface {v4, v5}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v6

    check-cast v6, Ljava/util/HashSet;

    if-nez v6, :cond_2

    new-instance v6, Ljava/util/HashSet;

    invoke-direct {v6}, Ljava/util/HashSet;-><init>()V

    invoke-interface {v4, v5, v6}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    :cond_2
    invoke-virtual {v6}, Ljava/util/HashSet;->size()I

    move-result v4

    const/16 v5, 0x40

    if-lt v4, v5, :cond_3

    invoke-virtual {v6}, Ljava/util/HashSet;->clear()V

    :cond_3
    invoke-interface {p0}, Lprw;->d()J

    move-result-wide v4

    invoke-static {v4, v5}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v4

    invoke-virtual {v6, v4}, Ljava/util/HashSet;->add(Ljava/lang/Object;)Z

    move-result v4

    if-nez v4, :cond_4

    const-string p0, "X96_187 GR_METER frame already in quad order (metered before)"

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    return-void

    :cond_4
    invoke-static {}, Ljava/lang/System;->nanoTime()J

    move-result-wide v4

    invoke-interface {v2}, Lprv;->getBuffer()Ljava/nio/ByteBuffer;

    move-result-object v6

    invoke-interface {v2}, Lprv;->getRowStride()I

    move-result v7

    invoke-static {v6, v0, v1, v7}, LX96Raw10;->quad(Ljava/nio/ByteBuffer;III)I

    move-result v6

    invoke-interface {p0}, Lprw;->d()J

    move-result-wide v7

    invoke-interface {v2}, Lprv;->getRowStride()I

    move-result p0

    invoke-static {}, Ljava/lang/System;->nanoTime()J

    move-result-wide v9

    sub-long/2addr v9, v4

    new-instance v2, Ljava/lang/StringBuilder;

    const-string v4, "X96_187 GR_METER RAW10 standard->quad ts="

    invoke-direct {v2, v4}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, v7, v8}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v4, " "

    invoke-virtual {v2, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " rs="

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, " rc="

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v6}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, " ns="

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v9, v10}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    return-void
.end method

.method private static native unpack(Ljava/nio/ByteBuffer;Ljava/nio/ByteBuffer;III)I
.end method


# virtual methods
.method public a()I
    .locals 0

    const/16 p0, 0x20

    return p0
.end method

.method public b()I
    .locals 0

    iget-object p0, p0, LX96Raw10;->f:Lprw;

    invoke-interface {p0}, Lprw;->b()I

    move-result p0

    return p0
.end method

.method public c()I
    .locals 0

    iget-object p0, p0, LX96Raw10;->f:Lprw;

    invoke-interface {p0}, Lprw;->c()I

    move-result p0

    return p0
.end method

.method public close()V
    .locals 0

    return-void
.end method

.method public d()J
    .locals 2

    iget-object p0, p0, LX96Raw10;->f:Lprw;

    invoke-interface {p0}, Lprw;->d()J

    move-result-wide v0

    return-wide v0
.end method

.method public e()Landroid/graphics/Rect;
    .locals 0

    iget-object p0, p0, LX96Raw10;->f:Lprw;

    invoke-interface {p0}, Lprw;->e()Landroid/graphics/Rect;

    move-result-object p0

    return-object p0
.end method

.method public f()Landroid/hardware/HardwareBuffer;
    .locals 0

    const/4 p0, 0x0

    return-object p0
.end method

.method public g()Ljava/util/List;
    .locals 0

    invoke-static {p0}, Ljava/util/Collections;->singletonList(Ljava/lang/Object;)Ljava/util/List;

    move-result-object p0

    return-object p0
.end method

.method public getBuffer()Ljava/nio/ByteBuffer;
    .locals 5

    iget-object v0, p0, LX96Raw10;->f:Lprw;

    invoke-interface {v0}, Lprw;->c()I

    move-result v0

    iget-object v1, p0, LX96Raw10;->f:Lprw;

    invoke-interface {v1}, Lprw;->b()I

    move-result v1

    mul-int/lit8 v2, v0, 0x2

    mul-int/2addr v2, v1

    sget-object v3, LX96Raw10;->room:Ljava/nio/ByteBuffer;

    if-eqz v3, :cond_0

    invoke-virtual {v3}, Ljava/nio/ByteBuffer;->capacity()I

    move-result v3

    if-eq v3, v2, :cond_1

    :cond_0
    invoke-static {v2}, Ljava/nio/ByteBuffer;->allocateDirect(I)Ljava/nio/ByteBuffer;

    move-result-object v2

    invoke-static {}, Ljava/nio/ByteOrder;->nativeOrder()Ljava/nio/ByteOrder;

    move-result-object v3

    invoke-virtual {v2, v3}, Ljava/nio/ByteBuffer;->order(Ljava/nio/ByteOrder;)Ljava/nio/ByteBuffer;

    move-result-object v2

    sput-object v2, LX96Raw10;->room:Ljava/nio/ByteBuffer;

    :cond_1
    iget-boolean v2, p0, LX96Raw10;->open:Z

    if-nez v2, :cond_3

    iget-object v2, p0, LX96Raw10;->f:Lprw;

    invoke-interface {v2}, Lprw;->g()Ljava/util/List;

    move-result-object v2

    const/4 v3, 0x0

    invoke-interface {v2, v3}, Ljava/util/List;->get(I)Ljava/lang/Object;

    move-result-object v2

    check-cast v2, Lprv;

    invoke-interface {v2}, Lprv;->getBuffer()Ljava/nio/ByteBuffer;

    move-result-object v3

    sget-object v4, LX96Raw10;->room:Ljava/nio/ByteBuffer;

    invoke-interface {v2}, Lprv;->getRowStride()I

    move-result v2

    invoke-static {v3, v4, v0, v1, v2}, LX96Raw10;->unpack(Ljava/nio/ByteBuffer;Ljava/nio/ByteBuffer;III)I

    move-result v2

    const/4 v3, 0x1

    if-ne v2, v3, :cond_2

    iput-boolean v3, p0, LX96Raw10;->open:Z

    goto :goto_0

    :cond_2
    new-instance p0, Ljava/lang/IllegalStateException;

    new-instance v3, Ljava/lang/StringBuilder;

    const-string v4, "RAW10 "

    invoke-direct {v3, v4}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, "x"

    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, ": "

    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v2}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-direct {p0, v0}, Ljava/lang/IllegalStateException;-><init>(Ljava/lang/String;)V

    throw p0

    :cond_3
    :goto_0
    sget-object p0, LX96Raw10;->room:Ljava/nio/ByteBuffer;

    return-object p0
.end method

.method public getPixelStride()I
    .locals 0

    const/4 p0, 0x2

    return p0
.end method

.method public getRowStride()I
    .locals 0

    iget-object p0, p0, LX96Raw10;->f:Lprw;

    invoke-interface {p0}, Lprw;->c()I

    move-result p0

    mul-int/lit8 p0, p0, 0x2

    return p0
.end method

.method public h(Lprs;)V
    .locals 0

    return-void
.end method

.method public i()Z
    .locals 0

    iget-object p0, p0, LX96Raw10;->f:Lprw;

    invoke-interface {p0}, Lprw;->i()Z

    move-result p0

    return p0
.end method

.method public j()Lpic;
    .locals 0

    iget-object p0, p0, LX96Raw10;->f:Lprw;

    invoke-interface {p0}, Lprw;->j()Lpic;

    move-result-object p0

    return-object p0
.end method
