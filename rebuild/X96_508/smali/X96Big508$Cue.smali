.class final LX96Big508$Cue;
.super Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;
.source "X96Big508.java"


# annotations
.annotation system Ldalvik/annotation/EnclosingClass;
    value = LX96Big508;
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x18
    name = "Cue"
.end annotation


# instance fields
.field private n:I

.field final x:LX96Big508$Shot;


# direct methods
.method constructor <init>(LX96Big508$Shot;)V
    .locals 0

    invoke-direct {p0}, Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;-><init>()V

    iput-object p1, p0, LX96Big508$Cue;->x:LX96Big508$Shot;

    return-void
.end method


# virtual methods
.method public onCaptureBufferLost(Landroid/hardware/camera2/CameraCaptureSession;Landroid/hardware/camera2/CaptureRequest;Landroid/view/Surface;J)V
    .locals 6

    :try_start_0
    iget-object v0, p0, LX96Big508$Cue;->x:LX96Big508$Shot;

    iget-object v0, v0, LX96Big508$Shot;->r:Landroid/media/ImageReader;

    if-eqz v0, :cond_0

    iget-object v0, p0, LX96Big508$Cue;->x:LX96Big508$Shot;

    iget-object v0, v0, LX96Big508$Shot;->r:Landroid/media/ImageReader;

    invoke-virtual {v0}, Landroid/media/ImageReader;->getSurface()Landroid/view/Surface;

    move-result-object v0

    if-eq p3, v0, :cond_0

    const-string v0, "GCam\'s small stream lost a picture, never mind"

    invoke-static {v0}, LX96Big508;->-$$Nest$smsay(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    :cond_0
    iget-object p0, p0, LX96Big508$Cue;->x:LX96Big508$Shot;

    iget-object v0, p0, LX96Big508$Shot;->cb:Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;

    move-object v1, p1

    move-object v2, p2

    move-object v3, p3

    move-wide v4, p4

    invoke-virtual/range {v0 .. v5}, Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;->onCaptureBufferLost(Landroid/hardware/camera2/CameraCaptureSession;Landroid/hardware/camera2/CaptureRequest;Landroid/view/Surface;J)V

    return-void
.end method

.method public onCaptureCompleted(Landroid/hardware/camera2/CameraCaptureSession;Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/TotalCaptureResult;)V
    .locals 0

    iget-object p0, p0, LX96Big508$Cue;->x:LX96Big508$Shot;

    iget-object p0, p0, LX96Big508$Shot;->cb:Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;

    invoke-virtual {p0, p1, p2, p3}, Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;->onCaptureCompleted(Landroid/hardware/camera2/CameraCaptureSession;Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/TotalCaptureResult;)V

    return-void
.end method

.method public onCaptureFailed(Landroid/hardware/camera2/CameraCaptureSession;Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/CaptureFailure;)V
    .locals 0

    iget-object p0, p0, LX96Big508$Cue;->x:LX96Big508$Shot;

    iget-object p0, p0, LX96Big508$Shot;->cb:Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;

    invoke-virtual {p0, p1, p2, p3}, Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;->onCaptureFailed(Landroid/hardware/camera2/CameraCaptureSession;Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/CaptureFailure;)V

    return-void
.end method

.method public onCaptureSequenceAborted(Landroid/hardware/camera2/CameraCaptureSession;I)V
    .locals 0

    iget-object p0, p0, LX96Big508$Cue;->x:LX96Big508$Shot;

    iget-object p0, p0, LX96Big508$Shot;->cb:Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;

    invoke-virtual {p0, p1, p2}, Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;->onCaptureSequenceAborted(Landroid/hardware/camera2/CameraCaptureSession;I)V

    return-void
.end method

.method public onCaptureSequenceCompleted(Landroid/hardware/camera2/CameraCaptureSession;IJ)V
    .locals 0

    iget-object p0, p0, LX96Big508$Cue;->x:LX96Big508$Shot;

    iget-object p0, p0, LX96Big508$Shot;->cb:Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;

    invoke-virtual {p0, p1, p2, p3, p4}, Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;->onCaptureSequenceCompleted(Landroid/hardware/camera2/CameraCaptureSession;IJ)V

    return-void
.end method

.method public onCaptureStarted(Landroid/hardware/camera2/CameraCaptureSession;Landroid/hardware/camera2/CaptureRequest;JJ)V
    .locals 6

    const-string p1, "frame "

    :try_start_0
    sget-object p5, Landroid/hardware/camera2/CaptureRequest;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-virtual {p2, p5}, Landroid/hardware/camera2/CaptureRequest;->get(Landroid/hardware/camera2/CaptureRequest$Key;)Ljava/lang/Object;

    move-result-object p2

    check-cast p2, Ljava/lang/Long;

    invoke-static {}, LX96Big508;->now()J

    move-result-wide p5

    const-wide/32 v0, 0xf4240

    div-long/2addr p3, v0

    const-wide/16 v2, 0x1388

    sub-long v4, p5, v2

    cmp-long v4, p3, v4

    if-lez v4, :cond_0

    add-long/2addr v2, p5

    cmp-long v2, p3, v2

    if-gez v2, :cond_0

    move-wide v2, p3

    goto :goto_0

    :cond_0
    move-wide v2, p5

    :goto_0
    if-nez p2, :cond_1

    const-wide/16 v0, 0x0

    goto :goto_1

    :cond_1
    invoke-virtual {p2}, Ljava/lang/Long;->longValue()J

    move-result-wide v4

    div-long v0, v4, v0

    :goto_1
    add-long/2addr v2, v0

    const-wide/16 v0, 0x12c

    add-long/2addr v2, v0

    invoke-static {p5, p6, v2, v3}, Ljava/lang/Math;->max(JJ)J

    move-result-wide v0

    iget p2, p0, LX96Big508$Cue;->n:I

    add-int/lit8 p2, p2, 0x1

    iput p2, p0, LX96Big508$Cue;->n:I

    iget-object v2, p0, LX96Big508$Cue;->x:LX96Big508$Shot;

    iget-wide v2, v2, LX96Big508$Shot;->t0:J

    sub-long/2addr p3, v2

    iget-object v2, p0, LX96Big508$Cue;->x:LX96Big508$Shot;

    iget-wide v2, v2, LX96Big508$Shot;->t0:J

    sub-long v2, p5, v2

    new-instance v4, Ljava/lang/StringBuilder;

    invoke-direct {v4, p1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v4, p2}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p1, " exposed from "

    invoke-virtual {v4, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, p3, p4}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string p1, " ms after the press (told at "

    invoke-virtual {v4, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v2, v3}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string p1, ")"

    invoke-virtual {v4, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-static {p1}, LX96Big508;->-$$Nest$smsay(Ljava/lang/String;)V

    iget p1, p0, LX96Big508$Cue;->n:I

    iget-object p2, p0, LX96Big508$Cue;->x:LX96Big508$Shot;

    iget-object p2, p2, LX96Big508$Shot;->l:Ljava/util/List;

    invoke-interface {p2}, Ljava/util/List;->size()I

    move-result p2

    if-ne p1, p2, :cond_2

    invoke-static {}, LX96Big508;->-$$Nest$smhand()Landroid/os/Handler;

    move-result-object p1

    new-instance p2, LX96Big508$Cue$1;

    invoke-direct {p2, p0}, LX96Big508$Cue$1;-><init>(LX96Big508$Cue;)V

    sub-long/2addr v0, p5

    invoke-virtual {p1, p2, v0, v1}, Landroid/os/Handler;->postDelayed(Ljava/lang/Runnable;J)Z
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance p1, Ljava/lang/StringBuilder;

    const-string p2, "cue: "

    invoke-direct {p1, p2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->-$$Nest$smonce(Ljava/lang/String;)V

    :cond_2
    return-void
.end method
