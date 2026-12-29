.class LX96Big508$6;
.super Ljava/lang/Object;
.source "X96Big508.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = LX96Big508;->rgb(JIIIIII)Z
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x0
    name = null
.end annotation


# instance fields
.field final synthetic val$x:LX96Big508$Shot;


# direct methods
.method constructor <init>(LX96Big508$Shot;)V
    .locals 0
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "()V"
        }
    .end annotation

    iput-object p1, p0, LX96Big508$6;->val$x:LX96Big508$Shot;

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method


# virtual methods
.method public run()V
    .locals 5

    iget-object v0, p0, LX96Big508$6;->val$x:LX96Big508$Shot;

    iget v0, v0, LX96Big508$Shot;->given:I

    iget-object v1, p0, LX96Big508$6;->val$x:LX96Big508$Shot;

    iget v1, v1, LX96Big508$Shot;->good:I

    iget-object v2, p0, LX96Big508$6;->val$x:LX96Big508$Shot;

    iget v2, v2, LX96Big508$Shot;->back:I

    new-instance v3, Ljava/lang/StringBuilder;

    const-string v4, "GCam took "

    invoke-direct {v3, v4}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " of "

    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " frame(s), "

    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v2}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " came back"

    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->-$$Nest$smsay(Ljava/lang/String;)V

    iget-object p0, p0, LX96Big508$6;->val$x:LX96Big508$Shot;

    invoke-static {p0}, LX96Big508;->-$$Nest$smtidy(LX96Big508$Shot;)V

    return-void
.end method
