.class public final LX96Dump;
.super Ljava/lang/Object;

# interfaces
.implements Ljava/lang/Runnable;

# the system log of this app when it is left, from a thread of its own: leaving / coming back never waits for it (X96_467)

.field private final why:Ljava/lang/String;


.method private constructor <init>(Ljava/lang/String;)V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput-object p1, p0, LX96Dump;->why:Ljava/lang/String;

    return-void
.end method

.method public static start(Ljava/lang/String;)V
    .locals 3

    invoke-static {}, Lacquire;->lvl225()I

    move-result v0

    if-eqz v0, :off

    new-instance v0, LX96Dump;

    invoke-direct {v0, p0}, LX96Dump;-><init>(Ljava/lang/String;)V

    new-instance v1, Ljava/lang/Thread;

    const-string v2, "x96dump"

    invoke-direct {v1, v0, v2}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;Ljava/lang/String;)V

    invoke-virtual {v1}, Ljava/lang/Thread;->start()V

    :off
    return-void
.end method


.method public run()V
    .locals 2

    iget-object v0, p0, LX96Dump;->why:Ljava/lang/String;

    const/4 v1, 0x0

    invoke-static {v0, v1}, Lacquire;->dump258(Ljava/lang/String;Z)V

    return-void
.end method
