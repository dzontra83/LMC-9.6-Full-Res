.class final LX96Twin$Frame;
.super Landroid/media/Image;
.source "X96Twin.java"


# annotations
.annotation system Ldalvik/annotation/EnclosingClass;
    value = LX96Twin;
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x18
    name = "Frame"
.end annotation


# instance fields
.field private at:J

.field private final high:I

.field private final p:[Landroid/media/Image$Plane;

.field private final size:J

.field private ts:J

.field private final w:I


# direct methods
.method constructor <init>(JJIIJ)V
    .locals 0

    invoke-direct {p0}, Landroid/media/Image;-><init>()V

    iput-wide p1, p0, LX96Twin$Frame;->at:J

    iput-wide p3, p0, LX96Twin$Frame;->size:J

    iput p5, p0, LX96Twin$Frame;->w:I

    iput p6, p0, LX96Twin$Frame;->high:I

    iput-wide p7, p0, LX96Twin$Frame;->ts:J

    const/4 p5, 0x1

    new-array p5, p5, [Landroid/media/Image$Plane;

    new-instance p6, LX96Twin$Rows;

    invoke-static {p1, p2, p3, p4}, LX96Twin;->-$$Nest$smwrap(JJ)Ljava/nio/ByteBuffer;

    move-result-object p1

    invoke-direct {p6, p1}, LX96Twin$Rows;-><init>(Ljava/nio/ByteBuffer;)V

    const/4 p1, 0x0

    aput-object p6, p5, p1

    iput-object p5, p0, LX96Twin$Frame;->p:[Landroid/media/Image$Plane;

    return-void
.end method


# virtual methods
.method public declared-synchronized close()V
    .locals 4

    monitor-enter p0

    :try_start_0
    iget-wide v0, p0, LX96Twin$Frame;->at:J

    const-wide/16 v2, 0x0

    iput-wide v2, p0, LX96Twin$Frame;->at:J

    cmp-long v2, v0, v2

    if-eqz v2, :cond_0

    iget-wide v2, p0, LX96Twin$Frame;->size:J

    invoke-static {v0, v1, v2, v3}, LX96Twin;->-$$Nest$smdrop(JJ)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :cond_0
    monitor-exit p0

    return-void

    :catchall_0
    move-exception v0

    :try_start_1
    monitor-exit p0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    throw v0
.end method

.method protected finalize()V
    .locals 0

    invoke-virtual {p0}, LX96Twin$Frame;->close()V

    return-void
.end method

.method public getCropRect()Landroid/graphics/Rect;
    .locals 3

    new-instance v0, Landroid/graphics/Rect;

    iget v1, p0, LX96Twin$Frame;->w:I

    iget p0, p0, LX96Twin$Frame;->high:I

    const/4 v2, 0x0

    invoke-direct {v0, v2, v2, v1, p0}, Landroid/graphics/Rect;-><init>(IIII)V

    return-object v0
.end method

.method public getFormat()I
    .locals 0

    const/16 p0, 0x20

    return p0
.end method

.method public getHardwareBuffer()Landroid/hardware/HardwareBuffer;
    .locals 0

    const/4 p0, 0x0

    return-object p0
.end method

.method public getHeight()I
    .locals 0

    iget p0, p0, LX96Twin$Frame;->high:I

    return p0
.end method

.method public getPlanes()[Landroid/media/Image$Plane;
    .locals 0

    iget-object p0, p0, LX96Twin$Frame;->p:[Landroid/media/Image$Plane;

    return-object p0
.end method

.method public getTimestamp()J
    .locals 2

    iget-wide v0, p0, LX96Twin$Frame;->ts:J

    return-wide v0
.end method

.method public getWidth()I
    .locals 0

    iget p0, p0, LX96Twin$Frame;->w:I

    return p0
.end method

.method public setTimestamp(J)V
    .locals 0

    iput-wide p1, p0, LX96Twin$Frame;->ts:J

    return-void
.end method
