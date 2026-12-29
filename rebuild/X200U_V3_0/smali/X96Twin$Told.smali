.class final LX96Twin$Told;
.super Ljava/lang/Object;
.source "X96Twin.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/EnclosingClass;
    value = LX96Twin;
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x1a
    name = "Told"
.end annotation


# instance fields
.field private final c:Landroid/hardware/camera2/CameraCaptureSession$StateCallback;

.field private final s:Landroid/hardware/camera2/CameraCaptureSession;


# direct methods
.method constructor <init>(Landroid/hardware/camera2/CameraCaptureSession$StateCallback;Landroid/hardware/camera2/CameraCaptureSession;)V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput-object p1, p0, LX96Twin$Told;->c:Landroid/hardware/camera2/CameraCaptureSession$StateCallback;

    iput-object p2, p0, LX96Twin$Told;->s:Landroid/hardware/camera2/CameraCaptureSession;

    return-void
.end method


# virtual methods
.method public run()V
    .locals 1

    iget-object v0, p0, LX96Twin$Told;->c:Landroid/hardware/camera2/CameraCaptureSession$StateCallback;

    iget-object p0, p0, LX96Twin$Told;->s:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {v0, p0}, Landroid/hardware/camera2/CameraCaptureSession$StateCallback;->onClosed(Landroid/hardware/camera2/CameraCaptureSession;)V

    return-void
.end method
