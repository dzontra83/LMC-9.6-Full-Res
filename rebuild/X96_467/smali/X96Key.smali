.class public final LX96Key;
.super Ljava/lang/Object;

# vivo key 40 of VivoCameraManager: 1 = the camera hands out the full-size RAW (50 MP), 0 = 12 MP / DCG. (X96_467)
# After a real change the camera needs 200 ms before the next open / session. If the value is already right there is nothing to wait for.

# elapsedRealtime of our last change
.field private static volatile changed:J

# our last value in this process, -1 = none yet. A value read back right after a change can still be the old one (X96_001).
.field private static volatile last:I = -0x1

# elapsedRealtime when the camera activity was stopped last
.field private static volatile left:J


.method public constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

# the activity stops: GCam closes the camera in the background, 40-66 ms in the logs of 23 / 24 Dec
.method public static stopped()V
    .locals 2

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v0

    sput-wide v0, LX96Key;->left:J

    return-void
.end method

# set(value, wait): camera threads wait for the rest of the 200 ms, the main thread does not (its caller opens nothing itself).
# Returns the value read back, or the exception (other phones have no VivoCameraManager).
.method public static set(IZ)Ljava/lang/Object;
    .locals 14

    :try_start_0
    const-string v0, "android.hardware.vivocamera.VivoCameraManager"

    invoke-static {v0}, Ljava/lang/Class;->forName(Ljava/lang/String;)Ljava/lang/Class;

    move-result-object v0

    const/4 v9, 0x0

    new-array v1, v9, [Ljava/lang/Class;

    const-string v2, "getInstance"

    invoke-virtual {v0, v2, v1}, Ljava/lang/Class;->getMethod(Ljava/lang/String;[Ljava/lang/Class;)Ljava/lang/reflect/Method;

    move-result-object v1

    new-array v2, v9, [Ljava/lang/Object;

    const/4 v3, 0x0

    invoke-virtual {v1, v3, v2}, Ljava/lang/reflect/Method;->invoke(Ljava/lang/Object;[Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    sget-object v2, Ljava/lang/Integer;->TYPE:Ljava/lang/Class;

    filled-new-array {v2}, [Ljava/lang/Class;

    move-result-object v3

    const-string v4, "getInfo"

    invoke-virtual {v0, v4, v3}, Ljava/lang/Class;->getMethod(Ljava/lang/String;[Ljava/lang/Class;)Ljava/lang/reflect/Method;

    move-result-object v3

    const/16 v4, 0x28

    invoke-static {v4}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v4

    filled-new-array {v4}, [Ljava/lang/Object;

    move-result-object v5

    invoke-static {p0}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v8

    # off file: always write and always wait, as before 467
    const-string v6, "x96_wait467_off.txt"

    invoke-static {v6}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v6

    if-nez v6, :write

    sget v7, LX96Key;->last:I

    if-ltz v7, :look

    if-ne v7, p0, :write

    :look
    invoke-virtual {v3, v1, v5}, Ljava/lang/reflect/Method;->invoke(Ljava/lang/Object;[Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v7

    invoke-virtual {v8, v7}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z

    move-result v7

    if-nez v7, :right

    # the time first: a second thread that already reads the new value then waits for the rest
    :write
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v10

    sput-wide v10, LX96Key;->changed:J

    sput p0, LX96Key;->last:I

    filled-new-array {v2, v2}, [Ljava/lang/Class;

    move-result-object v9

    const-string v7, "setValue"

    invoke-virtual {v0, v7, v9}, Ljava/lang/Class;->getMethod(Ljava/lang/String;[Ljava/lang/Class;)Ljava/lang/reflect/Method;

    move-result-object v9

    filled-new-array {v4, v8}, [Ljava/lang/Object;

    move-result-object v7

    invoke-virtual {v9, v1, v7}, Ljava/lang/reflect/Method;->invoke(Ljava/lang/Object;[Ljava/lang/Object;)Ljava/lang/Object;

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v10

    sput-wide v10, LX96Key;->changed:J

    :right
    or-int v7, v6, p1

    if-eqz v7, :read

    # what is left of the 200 ms since our last change
    sget-wide v10, LX96Key;->changed:J

    const-wide/16 v12, 0xc8

    add-long/2addr v10, v12

    # and not before 150 ms after the last stop: the previous camera has to be closed first (lens switch, quick return)
    sget-wide v12, LX96Key;->left:J

    const-wide/16 v8, 0x96

    add-long/2addr v12, v8

    cmp-long v7, v12, v10

    if-lez v7, :rest

    move-wide v10, v12

    :rest
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v12

    sub-long/2addr v10, v12

    const-wide/16 v12, 0x0

    cmp-long v7, v10, v12

    if-lez v7, :read

    invoke-static {v10, v11}, Ljava/lang/Thread;->sleep(J)V

    :read
    invoke-virtual {v3, v1, v5}, Ljava/lang/reflect/Method;->invoke(Ljava/lang/Object;[Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :failed

    return-object v0

    :failed
    move-exception v0

    return-object v0
.end method
