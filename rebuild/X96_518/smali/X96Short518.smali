.class final LX96Short518;
.super Ljava/lang/Object;


# X96_518, a test, only with x96_bento10ms518_on.txt: the one dark frame that GR3 takes for the lamps (189) gets a whole flicker of the mains light, 10 ms, and less ISO: the same light. GCam plans 8 ms, four fifths of a
# flicker, so under lamps that flicker it can be darker than expected by up to a quarter, depending on the row; and where it is darker than the regular frames say, GCam's mask leaves the burnt ones in.
# {shutter, ISO} -> {shutter, ISO}; unchanged when the shutter is 10 ms or more, or when ISO 50 would make the frame more than 15 % brighter


# direct methods
.method static plan(Ljava/lang/Object;Ljava/lang/Object;)[Ljava/lang/Object;
    .locals 10

    filled-new-array {p0, p1}, [Ljava/lang/Object;

    move-result-object v0

    :try_start_0
    const-string v1, "x96_bento10ms518_on.txt"

    invoke-static {v1}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v1

    if-eqz v1, :cond_0

    invoke-static {}, Lacquire;->m3()Z

    move-result v1

    if-eqz v1, :cond_0

    move-object v1, p0

    check-cast v1, Ljava/lang/Long;

    invoke-virtual {v1}, Ljava/lang/Long;->longValue()J

    move-result-wide v1

    move-object v3, p1

    check-cast v3, Ljava/lang/Integer;

    invoke-virtual {v3}, Ljava/lang/Integer;->intValue()I

    move-result v3

    const-wide/32 v4, 0x989680

    cmp-long v6, v1, v4

    if-gez v6, :cond_0

    const-wide/32 v6, 0x4c4b40

    cmp-long v8, v1, v6

    if-ltz v8, :cond_0

    int-to-long v8, v3

    mul-long/2addr v1, v8

    add-long/2addr v6, v1

    div-long/2addr v6, v4

    const-wide/16 v8, 0x32

    invoke-static {v6, v7, v8, v9}, Ljava/lang/Math;->max(JJ)J

    move-result-wide v6

    mul-long v8, v6, v4

    const-wide/16 v4, 0x64

    mul-long/2addr v8, v4

    const-wide/16 v4, 0x73

    mul-long/2addr v1, v4

    cmp-long v1, v8, v1

    if-gtz v1, :cond_0

    long-to-int v1, v6

    invoke-static {v1}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v1

    const-wide/32 v4, 0x989680

    invoke-static {v4, v5}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v2

    new-instance v3, Ljava/lang/StringBuilder;

    const-string v4, "X96_518 dark frame of GR3 for a whole flicker of the lamps: "

    invoke-direct {v3, v4}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v3, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;

    const-string v4, " ns ISO "

    invoke-virtual {v3, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;

    const-string v5, " -> "

    invoke-virtual {v3, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v3

    invoke-static {v3}, Lacquire;->lg(Ljava/lang/String;)V

    filled-new-array {v2, v1}, [Ljava/lang/Object;

    move-result-object v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :cond_0
    return-object v0

    :catchall_0
    move-exception v1

    return-object v0
.end method
