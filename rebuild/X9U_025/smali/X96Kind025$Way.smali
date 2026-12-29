.class final LX96Kind025$Way;
.super Landroid/hardware/camera2/CameraCaptureSession$StateCallback;
.source "X96Kind025.java"


# annotations
.annotation system Ldalvik/annotation/EnclosingClass;
    value = LX96Kind025;
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x18
    name = "Way"
.end annotation


# instance fields
.field private final c:Landroid/hardware/camera2/params/SessionConfiguration;

.field private final cb:Landroid/hardware/camera2/CameraCaptureSession$StateCallback;

.field private final d:Landroid/hardware/camera2/CameraDevice;

.field private final k:Ljava/lang/String;

.field private state:I


# direct methods
.method static bridge synthetic -$$Nest$fgetc(LX96Kind025$Way;)Landroid/hardware/camera2/params/SessionConfiguration;
    .locals 0

    iget-object p0, p0, LX96Kind025$Way;->c:Landroid/hardware/camera2/params/SessionConfiguration;

    return-object p0
.end method

.method static bridge synthetic -$$Nest$fgetcb(LX96Kind025$Way;)Landroid/hardware/camera2/CameraCaptureSession$StateCallback;
    .locals 0

    iget-object p0, p0, LX96Kind025$Way;->cb:Landroid/hardware/camera2/CameraCaptureSession$StateCallback;

    return-object p0
.end method

.method constructor <init>(Landroid/hardware/camera2/CameraDevice;Landroid/hardware/camera2/params/SessionConfiguration;Ljava/lang/String;)V
    .locals 0

    invoke-direct {p0}, Landroid/hardware/camera2/CameraCaptureSession$StateCallback;-><init>()V

    iput-object p1, p0, LX96Kind025$Way;->d:Landroid/hardware/camera2/CameraDevice;

    iput-object p2, p0, LX96Kind025$Way;->c:Landroid/hardware/camera2/params/SessionConfiguration;

    iput-object p3, p0, LX96Kind025$Way;->k:Ljava/lang/String;

    invoke-virtual {p2}, Landroid/hardware/camera2/params/SessionConfiguration;->getStateCallback()Landroid/hardware/camera2/CameraCaptureSession$StateCallback;

    move-result-object p1

    iput-object p1, p0, LX96Kind025$Way;->cb:Landroid/hardware/camera2/CameraCaptureSession$StateCallback;

    return-void
.end method


# virtual methods
.method back(Ljava/lang/String;)Z
    .locals 6

    monitor-enter p0

    :try_start_0
    iget v0, p0, LX96Kind025$Way;->state:I

    const/4 v1, 0x1

    const/4 v2, 0x0

    const/4 v3, 0x2

    if-eqz v0, :cond_1

    if-ne v0, v3, :cond_0

    goto :goto_0

    :cond_0
    move v1, v2

    :goto_0
    monitor-exit p0

    return v1

    :cond_1
    iput v3, p0, LX96Kind025$Way;->state:I

    monitor-exit p0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_2

    const v0, 0x8009

    invoke-static {v0}, LX96Phone;->kind(I)V

    :try_start_1
    iget-object v3, p0, LX96Kind025$Way;->d:Landroid/hardware/camera2/CameraDevice;

    iget-object v4, p0, LX96Kind025$Way;->c:Landroid/hardware/camera2/params/SessionConfiguration;

    iget-object v5, p0, LX96Kind025$Way;->cb:Landroid/hardware/camera2/CameraCaptureSession$StateCallback;

    invoke-static {v4, v0, v5}, LX96Kind025;->-$$Nest$smlike(Landroid/hardware/camera2/params/SessionConfiguration;ILandroid/hardware/camera2/CameraCaptureSession$StateCallback;)Landroid/hardware/camera2/params/SessionConfiguration;

    move-result-object v0

    invoke-virtual {v3, v0}, Landroid/hardware/camera2/CameraDevice;->createCaptureSession(Landroid/hardware/camera2/params/SessionConfiguration;)V
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    iget-object p0, p0, LX96Kind025$Way;->k:Ljava/lang/String;

    invoke-static {p0, p1}, LX96Kind025;->-$$Nest$smrefused(Ljava/lang/String;Ljava/lang/String;)V

    return v1

    :catchall_0
    move-exception p1

    monitor-enter p0

    const/4 v0, 0x3

    :try_start_2
    iput v0, p0, LX96Kind025$Way;->state:I

    monitor-exit p0
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    iget-object p0, p0, LX96Kind025$Way;->k:Ljava/lang/String;

    invoke-static {p0}, LX96Kind025;->-$$Nest$smname(Ljava/lang/String;)Ljava/lang/String;

    move-result-object p0

    invoke-static {p1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p1

    new-instance v0, Ljava/lang/StringBuilder;

    invoke-direct {v0}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, ": no session at all: "

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Kind025;->-$$Nest$smsay(Ljava/lang/String;)V

    return v2

    :catchall_1
    move-exception p1

    :try_start_3
    monitor-exit p0
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_1

    throw p1

    :catchall_2
    move-exception p1

    :try_start_4
    monitor-exit p0
    :try_end_4
    .catchall {:try_start_4 .. :try_end_4} :catchall_2

    throw p1
.end method

.method public onActive(Landroid/hardware/camera2/CameraCaptureSession;)V
    .locals 0

    iget-object p0, p0, LX96Kind025$Way;->cb:Landroid/hardware/camera2/CameraCaptureSession$StateCallback;

    invoke-virtual {p0, p1}, Landroid/hardware/camera2/CameraCaptureSession$StateCallback;->onActive(Landroid/hardware/camera2/CameraCaptureSession;)V

    return-void
.end method

.method public onCaptureQueueEmpty(Landroid/hardware/camera2/CameraCaptureSession;)V
    .locals 0

    iget-object p0, p0, LX96Kind025$Way;->cb:Landroid/hardware/camera2/CameraCaptureSession$StateCallback;

    invoke-virtual {p0, p1}, Landroid/hardware/camera2/CameraCaptureSession$StateCallback;->onCaptureQueueEmpty(Landroid/hardware/camera2/CameraCaptureSession;)V

    return-void
.end method

.method public onClosed(Landroid/hardware/camera2/CameraCaptureSession;)V
    .locals 0

    invoke-static {p1}, LX96Kind025;->closed(Landroid/hardware/camera2/CameraCaptureSession;)V

    iget-object p0, p0, LX96Kind025$Way;->cb:Landroid/hardware/camera2/CameraCaptureSession$StateCallback;

    invoke-virtual {p0, p1}, Landroid/hardware/camera2/CameraCaptureSession$StateCallback;->onClosed(Landroid/hardware/camera2/CameraCaptureSession;)V

    return-void
.end method

.method public onConfigureFailed(Landroid/hardware/camera2/CameraCaptureSession;)V
    .locals 1

    new-instance v0, LX96Kind025$Way$1;

    invoke-direct {v0, p0, p1}, LX96Kind025$Way$1;-><init>(LX96Kind025$Way;Landroid/hardware/camera2/CameraCaptureSession;)V

    const-wide/16 p0, 0x0

    invoke-static {v0, p0, p1}, LX96Kind025;->-$$Nest$smlater(Ljava/lang/Runnable;J)V

    return-void
.end method

.method public onConfigured(Landroid/hardware/camera2/CameraCaptureSession;)V
    .locals 1

    monitor-enter p0

    :try_start_0
    iget v0, p0, LX96Kind025$Way;->state:I

    if-nez v0, :cond_0

    const/4 v0, 0x1

    iput v0, p0, LX96Kind025$Way;->state:I

    :cond_0
    monitor-exit p0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    iget-object v0, p0, LX96Kind025$Way;->k:Ljava/lang/String;

    invoke-static {p1, v0}, LX96Kind025;->opened(Landroid/hardware/camera2/CameraCaptureSession;Ljava/lang/String;)V

    iget-object p0, p0, LX96Kind025$Way;->cb:Landroid/hardware/camera2/CameraCaptureSession$StateCallback;

    invoke-virtual {p0, p1}, Landroid/hardware/camera2/CameraCaptureSession$StateCallback;->onConfigured(Landroid/hardware/camera2/CameraCaptureSession;)V

    return-void

    :catchall_0
    move-exception p1

    :try_start_1
    monitor-exit p0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    throw p1
.end method

.method public onReady(Landroid/hardware/camera2/CameraCaptureSession;)V
    .locals 0

    iget-object p0, p0, LX96Kind025$Way;->cb:Landroid/hardware/camera2/CameraCaptureSession$StateCallback;

    invoke-virtual {p0, p1}, Landroid/hardware/camera2/CameraCaptureSession$StateCallback;->onReady(Landroid/hardware/camera2/CameraCaptureSession;)V

    return-void
.end method

.method public onSurfacePrepared(Landroid/hardware/camera2/CameraCaptureSession;Landroid/view/Surface;)V
    .locals 0

    iget-object p0, p0, LX96Kind025$Way;->cb:Landroid/hardware/camera2/CameraCaptureSession$StateCallback;

    invoke-virtual {p0, p1, p2}, Landroid/hardware/camera2/CameraCaptureSession$StateCallback;->onSurfacePrepared(Landroid/hardware/camera2/CameraCaptureSession;Landroid/view/Surface;)V

    return-void
.end method
