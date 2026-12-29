.class LX96Big508$Frame$1;
.super Ljava/lang/Object;
.source "X96Big508.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = LX96Big508$Frame;->close()V
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x0
    name = null
.end annotation


# instance fields
.field final synthetic this$0:LX96Big508$Frame;

.field final synthetic val$s:LX96Big508$Shot;


# direct methods
.method constructor <init>(LX96Big508$Frame;LX96Big508$Shot;)V
    .locals 0
    .annotation system Ldalvik/annotation/MethodParameters;
        accessFlags = {
            0x8010,
            0x1010
        }
        names = {
            null,
            null
        }
    .end annotation

    .annotation system Ldalvik/annotation/Signature;
        value = {
            "()V"
        }
    .end annotation

    iput-object p1, p0, LX96Big508$Frame$1;->this$0:LX96Big508$Frame;

    iput-object p2, p0, LX96Big508$Frame$1;->val$s:LX96Big508$Shot;

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method


# virtual methods
.method public run()V
    .locals 5

    iget-object v0, p0, LX96Big508$Frame$1;->val$s:LX96Big508$Shot;

    iget v0, v0, LX96Big508$Shot;->back:I

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v1

    iget-object v3, p0, LX96Big508$Frame$1;->val$s:LX96Big508$Shot;

    iget-wide v3, v3, LX96Big508$Shot;->t0:J

    sub-long/2addr v1, v3

    new-instance v3, Ljava/lang/StringBuilder;

    const-string v4, "GCam gave back "

    invoke-direct {v3, v4}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " frame(s) after "

    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v1, v2}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v0, " ms"

    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->-$$Nest$smsay(Ljava/lang/String;)V

    iget-object p0, p0, LX96Big508$Frame$1;->val$s:LX96Big508$Shot;

    invoke-static {p0}, LX96Big508;->-$$Nest$smtidy(LX96Big508$Shot;)V

    return-void
.end method
