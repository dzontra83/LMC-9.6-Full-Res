.class LX96Big508$2;
.super Ljava/lang/Object;
.source "X96Big508.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = LX96Big508;->ready(Ljava/lang/Object;)V
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x0
    name = null
.end annotation


# instance fields
.field final synthetic val$s:Ljava/lang/Object;

.field final synthetic val$t:J


# direct methods
.method constructor <init>(Ljava/lang/Object;J)V
    .locals 0
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "()V"
        }
    .end annotation

    iput-object p1, p0, LX96Big508$2;->val$s:Ljava/lang/Object;

    iput-wide p2, p0, LX96Big508$2;->val$t:J

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method


# virtual methods
.method public run()V
    .locals 4

    invoke-static {}, LX96Big508;->p()Ljava/util/Map;

    move-result-object v0

    const-string v1, "X96HB366"

    invoke-interface {v0, v1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    invoke-static {}, LX96Big508;->p()Ljava/util/Map;

    move-result-object v1

    const-string v2, "X96S"

    invoke-interface {v1, v2}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    iget-object v2, p0, LX96Big508$2;->val$s:Ljava/lang/Object;

    if-ne v1, v2, :cond_3

    invoke-static {}, LX96Big508;->p()Ljava/util/Map;

    move-result-object v1

    const-string v2, "X96STOP282"

    invoke-interface {v1, v2}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    if-nez v1, :cond_3

    invoke-static {}, LX96Big508;->-$$Nest$sfgetshot()LX96Big508$Shot;

    move-result-object v1

    if-eqz v1, :cond_0

    goto :goto_0

    :cond_0
    instance-of v1, v0, Ljava/lang/Long;

    if-eqz v1, :cond_1

    check-cast v0, Ljava/lang/Long;

    invoke-virtual {v0}, Ljava/lang/Long;->longValue()J

    move-result-wide v0

    iget-wide v2, p0, LX96Big508$2;->val$t:J

    cmp-long p0, v0, v2

    if-ltz p0, :cond_1

    const-string p0, "viewfinder runs"

    invoke-static {p0}, LX96Big508;->say(Ljava/lang/String;)V

    return-void

    :cond_1
    sget-boolean p0, LX96Big508;->raw:Z

    const-string v0, "no picture in the viewfinder for 6 s"

    if-eqz p0, :cond_2

    invoke-static {v0}, LX96Big508;->-$$Nest$smunraw(Ljava/lang/String;)V

    return-void

    :cond_2
    invoke-static {v0}, LX96Big508;->-$$Nest$smrefused(Ljava/lang/String;)V

    :cond_3
    :goto_0
    return-void
.end method
