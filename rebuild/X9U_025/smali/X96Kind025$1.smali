.class LX96Kind025$1;
.super Ljava/lang/Object;
.source "X96Kind025.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = LX96Kind025;->opened(Landroid/hardware/camera2/CameraCaptureSession;Ljava/lang/String;)V
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x0
    name = null
.end annotation


# instance fields
.field final synthetic val$i:I


# direct methods
.method constructor <init>(I)V
    .locals 0
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "()V"
        }
    .end annotation

    iput p1, p0, LX96Kind025$1;->val$i:I

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method


# virtual methods
.method public run()V
    .locals 0

    iget p0, p0, LX96Kind025$1;->val$i:I

    invoke-static {p0}, LX96Kind025;->-$$Nest$smlate(I)V

    return-void
.end method
