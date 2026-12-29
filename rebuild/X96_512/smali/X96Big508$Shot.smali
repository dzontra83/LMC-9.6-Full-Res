.class final LX96Big508$Shot;
.super Ljava/lang/Object;
.source "X96Big508.java"


# annotations
.annotation system Ldalvik/annotation/EnclosingClass;
    value = LX96Big508;
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x18
    name = "Shot"
.end annotation


# instance fields
.field volatile alive:J

.field volatile at:J

.field b:Landroid/hardware/camera2/CaptureRequest$Builder;

.field volatile back:I

.field volatile bad:I

.field both:I

.field cam:Ljava/lang/String;

.field cb:Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;

.field volatile cued:Z

.field et:J

.field volatile full:Z

.field gen:Ljava/lang/Object;

.field volatile given:I

.field volatile good:I

.field h:I

.field hd:Landroid/os/Handler;

.field iso:I

.field l:Ljava/util/List;
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "Ljava/util/List<",
            "Landroid/hardware/camera2/CaptureRequest;",
            ">;"
        }
    .end annotation
.end field

.field volatile last:J

.field light:D

.field lines:I

.field volatile loud:F

.field volatile made:Z

.field mem:J

.field volatile phase:I

.field r:Landroid/media/ImageReader;

.field recipe:I

.field rim:I

.field s:Landroid/hardware/camera2/CameraCaptureSession;

.field volatile sent:J

.field final t0:J

.field test:LX96Raw512;

.field volatile twice:Z

.field w:I

.field want:I


# direct methods
.method constructor <init>()V
    .locals 4

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v0

    iput-wide v0, p0, LX96Big508$Shot;->t0:J

    const-wide/high16 v2, 0x3ff0000000000000L    # 1.0

    iput-wide v2, p0, LX96Big508$Shot;->light:D

    const/4 v2, -0x1

    iput v2, p0, LX96Big508$Shot;->rim:I

    const/4 v2, 0x1

    iput v2, p0, LX96Big508$Shot;->phase:I

    iput-wide v0, p0, LX96Big508$Shot;->at:J

    iput-wide v0, p0, LX96Big508$Shot;->alive:J

    const-wide/16 v0, -0x1

    iput-wide v0, p0, LX96Big508$Shot;->mem:J

    return-void
.end method


# virtual methods
.method declared-synchronized back()Z
    .locals 3

    monitor-enter p0

    :try_start_0
    iget v0, p0, LX96Big508$Shot;->back:I

    const/4 v1, 0x1

    add-int/2addr v0, v1

    iput v0, p0, LX96Big508$Shot;->back:I

    iget-boolean v0, p0, LX96Big508$Shot;->full:Z

    if-eqz v0, :cond_0

    iget v0, p0, LX96Big508$Shot;->given:I

    iget v2, p0, LX96Big508$Shot;->good:I

    if-lt v0, v2, :cond_0

    iget v0, p0, LX96Big508$Shot;->back:I

    iget v2, p0, LX96Big508$Shot;->given:I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    if-lt v0, v2, :cond_0

    goto :goto_0

    :cond_0
    const/4 v1, 0x0

    :goto_0
    monitor-exit p0

    return v1

    :catchall_0
    move-exception v0

    :try_start_1
    monitor-exit p0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    throw v0
.end method

.method declared-synchronized given()V
    .locals 1

    monitor-enter p0

    :try_start_0
    iget v0, p0, LX96Big508$Shot;->given:I

    add-int/lit8 v0, v0, 0x1

    iput v0, p0, LX96Big508$Shot;->given:I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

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

.method declared-synchronized tick()J
    .locals 7

    const-string v0, "the app stood still for "

    monitor-enter p0

    :try_start_0
    invoke-static {}, LX96Big508;->now()J

    move-result-wide v1

    iget-wide v3, p0, LX96Big508$Shot;->alive:J

    sub-long v3, v1, v3

    iput-wide v1, p0, LX96Big508$Shot;->alive:J

    const-wide/16 v5, 0x7d0

    cmp-long v5, v3, v5

    if-lez v5, :cond_0

    iget-wide v5, p0, LX96Big508$Shot;->at:J

    add-long/2addr v5, v3

    iput-wide v5, p0, LX96Big508$Shot;->at:J

    iget-wide v5, p0, LX96Big508$Shot;->last:J

    add-long/2addr v5, v3

    iput-wide v5, p0, LX96Big508$Shot;->last:J

    new-instance v5, Ljava/lang/StringBuilder;

    invoke-direct {v5, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v5, v3, v4}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v0, " ms"

    invoke-virtual {v5, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :cond_0
    monitor-exit p0

    return-wide v1

    :catchall_0
    move-exception v0

    :try_start_1
    monitor-exit p0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    throw v0
.end method
