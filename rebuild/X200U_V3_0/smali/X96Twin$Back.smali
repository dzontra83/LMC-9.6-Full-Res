.class final LX96Twin$Back;
.super Landroid/hardware/camera2/CameraCaptureSession$StateCallback;
.source "X96Twin.java"


# annotations
.annotation system Ldalvik/annotation/EnclosingClass;
    value = LX96Twin;
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x1a
    name = "Back"
.end annotation


# instance fields
.field private final g:Landroid/hardware/camera2/CameraCaptureSession$StateCallback;

.field volatile on:Z

.field volatile refused:Z

.field volatile s:Landroid/hardware/camera2/CameraCaptureSession;


# direct methods
.method constructor <init>(Landroid/hardware/camera2/CameraCaptureSession$StateCallback;)V
    .locals 0

    invoke-direct {p0}, Landroid/hardware/camera2/CameraCaptureSession$StateCallback;-><init>()V

    iput-object p1, p0, LX96Twin$Back;->g:Landroid/hardware/camera2/CameraCaptureSession$StateCallback;

    return-void
.end method


# virtual methods
.method public onActive(Landroid/hardware/camera2/CameraCaptureSession;)V
    .locals 1

    iget-boolean v0, p0, LX96Twin$Back;->on:Z

    if-eqz v0, :cond_0

    iget-object p0, p0, LX96Twin$Back;->g:Landroid/hardware/camera2/CameraCaptureSession$StateCallback;

    invoke-virtual {p0, p1}, Landroid/hardware/camera2/CameraCaptureSession$StateCallback;->onActive(Landroid/hardware/camera2/CameraCaptureSession;)V

    :cond_0
    return-void
.end method

.method public onCaptureQueueEmpty(Landroid/hardware/camera2/CameraCaptureSession;)V
    .locals 1

    iget-boolean v0, p0, LX96Twin$Back;->on:Z

    if-eqz v0, :cond_0

    iget-object p0, p0, LX96Twin$Back;->g:Landroid/hardware/camera2/CameraCaptureSession$StateCallback;

    invoke-virtual {p0, p1}, Landroid/hardware/camera2/CameraCaptureSession$StateCallback;->onCaptureQueueEmpty(Landroid/hardware/camera2/CameraCaptureSession;)V

    :cond_0
    return-void
.end method

.method public onClosed(Landroid/hardware/camera2/CameraCaptureSession;)V
    .locals 1

    iget-boolean v0, p0, LX96Twin$Back;->on:Z

    if-eqz v0, :cond_0

    iget-object p0, p0, LX96Twin$Back;->g:Landroid/hardware/camera2/CameraCaptureSession$StateCallback;

    invoke-virtual {p0, p1}, Landroid/hardware/camera2/CameraCaptureSession$StateCallback;->onClosed(Landroid/hardware/camera2/CameraCaptureSession;)V

    :cond_0
    return-void
.end method

.method public onConfigureFailed(Landroid/hardware/camera2/CameraCaptureSession;)V
    .locals 0

    const/4 p1, 0x1

    iput-boolean p1, p0, LX96Twin$Back;->refused:Z

    invoke-static {}, LX96Twin;->-$$Nest$smwake()V

    return-void
.end method

.method public onConfigured(Landroid/hardware/camera2/CameraCaptureSession;)V
    .locals 0

    iput-object p1, p0, LX96Twin$Back;->s:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-static {}, LX96Twin;->-$$Nest$smwake()V

    return-void
.end method

.method public onReady(Landroid/hardware/camera2/CameraCaptureSession;)V
    .locals 1

    iget-boolean v0, p0, LX96Twin$Back;->on:Z

    if-eqz v0, :cond_0

    iget-object p0, p0, LX96Twin$Back;->g:Landroid/hardware/camera2/CameraCaptureSession$StateCallback;

    invoke-virtual {p0, p1}, Landroid/hardware/camera2/CameraCaptureSession$StateCallback;->onReady(Landroid/hardware/camera2/CameraCaptureSession;)V

    :cond_0
    return-void
.end method

.method public onSurfacePrepared(Landroid/hardware/camera2/CameraCaptureSession;Landroid/view/Surface;)V
    .locals 1

    iget-boolean v0, p0, LX96Twin$Back;->on:Z

    if-eqz v0, :cond_0

    iget-object p0, p0, LX96Twin$Back;->g:Landroid/hardware/camera2/CameraCaptureSession$StateCallback;

    invoke-virtual {p0, p1, p2}, Landroid/hardware/camera2/CameraCaptureSession$StateCallback;->onSurfacePrepared(Landroid/hardware/camera2/CameraCaptureSession;Landroid/view/Surface;)V

    :cond_0
    return-void
.end method
