.class LX96Big508$Cue$1;
.super Ljava/lang/Object;
.source "X96Big508.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = LX96Big508$Cue;->onCaptureStarted(Landroid/hardware/camera2/CameraCaptureSession;Landroid/hardware/camera2/CaptureRequest;JJ)V
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x0
    name = null
.end annotation


# instance fields
.field final synthetic this$0:LX96Big508$Cue;


# direct methods
.method constructor <init>(LX96Big508$Cue;)V
    .locals 0
    .annotation system Ldalvik/annotation/MethodParameters;
        accessFlags = {
            0x8010
        }
        names = {
            null
        }
    .end annotation

    iput-object p1, p0, LX96Big508$Cue$1;->this$0:LX96Big508$Cue;

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method


# virtual methods
.method public run()V
    .locals 0

    iget-object p0, p0, LX96Big508$Cue$1;->this$0:LX96Big508$Cue;

    iget-object p0, p0, LX96Big508$Cue;->x:LX96Big508$Shot;

    invoke-static {p0}, LX96Big508;->-$$Nest$smcue(LX96Big508$Shot;)V

    return-void
.end method
