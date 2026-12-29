.class final LX96Big508$Step;
.super Ljava/lang/Object;
.source "X96Big508.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/EnclosingClass;
    value = LX96Big508;
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x18
    name = "Step"
.end annotation


# instance fields
.field final at:J

.field final what:I

.field final x:LX96Big508$Shot;


# direct methods
.method constructor <init>(LX96Big508$Shot;I)V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput-object p1, p0, LX96Big508$Step;->x:LX96Big508$Shot;

    iput p2, p0, LX96Big508$Step;->what:I

    iget-wide p1, p1, LX96Big508$Shot;->at:J

    iput-wide p1, p0, LX96Big508$Step;->at:J

    return-void
.end method


# virtual methods
.method public run()V
    .locals 5

    :try_start_0
    iget v0, p0, LX96Big508$Step;->what:I

    if-nez v0, :cond_0

    sget-boolean v0, LX96Big508;->raw:Z

    if-eqz v0, :cond_0

    invoke-static {}, LX96Big508;->hand()Landroid/os/Handler;

    move-result-object v0

    new-instance v1, LX96Big508$Step;

    iget-object v2, p0, LX96Big508$Step;->x:LX96Big508$Shot;

    const/4 v3, 0x2

    invoke-direct {v1, v2, v3}, LX96Big508$Step;-><init>(LX96Big508$Shot;I)V

    const-wide/16 v2, 0xc8

    invoke-virtual {v0, v1, v2, v3}, Landroid/os/Handler;->postDelayed(Ljava/lang/Runnable;J)Z

    iget-object v0, p0, LX96Big508$Step;->x:LX96Big508$Shot;

    :goto_0
    invoke-static {v0}, LX96Big508;->-$$Nest$smburst(LX96Big508$Shot;)V

    return-void

    :cond_0
    iget v0, p0, LX96Big508$Step;->what:I

    if-nez v0, :cond_1

    iget-object v0, p0, LX96Big508$Step;->x:LX96Big508$Shot;

    invoke-static {v0}, LX96Big508;->choose(LX96Big508$Shot;)V

    return-void

    :cond_1
    const/4 v1, 0x1

    if-ne v0, v1, :cond_2

    iget-object v0, p0, LX96Big508$Step;->x:LX96Big508$Shot;

    iget v0, v0, LX96Big508$Shot;->phase:I

    if-ne v0, v1, :cond_3

    iget-object v0, p0, LX96Big508$Step;->x:LX96Big508$Shot;

    iget-wide v0, v0, LX96Big508$Shot;->at:J

    iget-wide v2, p0, LX96Big508$Step;->at:J

    cmp-long v0, v0, v2

    if-nez v0, :cond_3

    const-string v0, "no decision frame for 2000 ms, the stills go anyway"

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V

    iget-object v0, p0, LX96Big508$Step;->x:LX96Big508$Shot;

    goto :goto_0

    :cond_2
    iget-object v0, p0, LX96Big508$Step;->x:LX96Big508$Shot;

    invoke-static {v0}, LX96Big508;->-$$Nest$smwatch(LX96Big508$Shot;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception v0

    iget v1, p0, LX96Big508$Step;->what:I

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v2

    new-instance v3, Ljava/lang/StringBuilder;

    const-string v4, "step "

    invoke-direct {v3, v4}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v3, v1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v1, ": "

    invoke-virtual {v3, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    invoke-static {v1}, LX96Big508;->say(Ljava/lang/String;)V

    iget-object p0, p0, LX96Big508$Step;->x:LX96Big508$Shot;

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    invoke-static {p0, v0}, LX96Big508;->over(LX96Big508$Shot;Ljava/lang/String;)V

    :cond_3
    return-void
.end method
