.class final LX96Face519;
.super Ljava/lang/Object;


# X96_519: people outdoors by day. GCam may plan the frames much darker than the viewfinder because of a strip of bright sky (30 Dec 12:05:10: 1.9 ms where the viewfinder had 5.6; the people came out grainy and smeared, and GCam
# itself wanted 4.8 ms when it saw the frames). The other five photos by day in that log got 1.0 to 1.6 times the viewfinder's light. With faces in the picture (and no tap) the frames get 0.85 of it now, but not more than 8 times the light of
# the dark frame that GCam takes for the sky: that is what it is in street photos (6 to 9). Without such a frame not more than 2.5 times what was planned. The frames only: how bright the photo gets is up to GCam, as before.
# Normal mode; HDR+ Enhanced takes long frames anyway. Off: x96_dayface519_off.txt

# acquire.zsl186: light (ns x ISO) of GCam's plan and of the viewfinder; shutter and ISO of the plan -> {shutter, ISO}


# direct methods
.method static light(JJLjava/lang/Object;Ljava/lang/Object;)[Ljava/lang/Object;
    .locals 15

    move-object/from16 v0, p4

    move-object/from16 v1, p5

    filled-new-array {v0, v1}, [Ljava/lang/Object;

    move-result-object v14

    :try_start_0
    sget v0, LX96Tap500;->faces:I

    if-lez v0, :cond_5

    sget-boolean v1, LX96Tap500;->tapped:Z

    if-nez v1, :cond_5

    # photo, or opened by another app (as in X96Tap500)
    sget v1, Lmod/what_now;->GetMode:I

    if-eqz v1, :cond_0

    const/4 v2, 0x1

    if-eq v1, v2, :cond_0

    const/4 v2, 0x7

    if-ne v1, v2, :cond_5

    :cond_0
    move-wide/from16 v2, p2

    invoke-static {v2, v3}, LX96Sky505;->outside(J)Z

    move-result v1

    if-eqz v1, :cond_5

    const-string v1, "x96_dayface519_off.txt"

    invoke-static {v1}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v1

    if-nez v1, :cond_5

    # v2: what they should get, 0.85 of the viewfinder
    const-wide/16 v4, 0x55

    mul-long/2addr v2, v4

    const-wide/16 v4, 0x64

    div-long/2addr v2, v4

    # v4: the dark frame; v6: the plan; v8: the limit
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v4

    const-string v5, "X96PET"

    invoke-virtual {v4, v5}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v5

    const-string v6, "X96PISO"

    invoke-virtual {v4, v6}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v6

    invoke-static {v5, v6}, Lacquire;->valid149(Ljava/lang/Object;Ljava/lang/Object;)J

    move-result-wide v4

    move-wide/from16 v6, p0

    const-wide/16 v8, 0x0

    cmp-long v1, v4, v8

    if-lez v1, :cond_1

    cmp-long v1, v4, v6

    if-gez v1, :cond_1

    const-wide/16 v8, 0x8

    mul-long/2addr v8, v4

    goto :goto_0

    :cond_1
    const-wide/16 v4, 0x0

    const-wide/16 v8, 0x5

    mul-long/2addr v8, v6

    const-wide/16 v10, 0x2

    div-long/2addr v8, v10

    :goto_0
    invoke-static {v2, v3, v8, v9}, Ljava/lang/Math;->min(JJ)J

    move-result-wide v2

    # under 5 % more: as it is
    const-wide/16 v8, 0x64

    mul-long/2addr v8, v2

    const-wide/16 v10, 0x69

    mul-long/2addr v10, v6

    cmp-long v1, v8, v10

    if-lez v1, :cond_4

    # with a longer shutter, up to 20 ms; what is missing then with ISO
    move-object/from16 v1, p5

    check-cast v1, Ljava/lang/Integer;

    invoke-virtual {v1}, Ljava/lang/Integer;->intValue()I

    move-result v1

    int-to-long v8, v1

    div-long v8, v2, v8

    const-wide/32 v10, 0x1312d00

    cmp-long v12, v8, v10

    if-lez v12, :cond_2

    move-object/from16 v8, p4

    check-cast v8, Ljava/lang/Long;

    invoke-virtual {v8}, Ljava/lang/Long;->longValue()J

    move-result-wide v8

    invoke-static {v8, v9, v10, v11}, Ljava/lang/Math;->max(JJ)J

    move-result-wide v8

    div-long v10, v2, v8

    long-to-int v1, v10

    :cond_2
    invoke-static {v8, v9}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v8

    invoke-static {v1}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v9

    filled-new-array {v8, v9}, [Ljava/lang/Object;

    move-result-object v13

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v8, "X96_519 by day, faces: "

    invoke-direct {v1, v8}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, "; the frames get "

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-static {v2, v3}, LX96Face519;->ms(J)Ljava/lang/String;

    move-result-object v0

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, " instead of "

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-static {v6, v7}, LX96Face519;->ms(J)Ljava/lang/String;

    move-result-object v0

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    :goto_1
    const-string v0, " (viewfinder "

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    move-wide/from16 v2, p2

    invoke-static {v2, v3}, LX96Face519;->ms(J)Ljava/lang/String;

    move-result-object v0

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-wide/16 v8, 0x0

    cmp-long v0, v4, v8

    if-lez v0, :cond_3

    const-string v0, ", dark frame "

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-static {v4, v5}, LX96Face519;->ms(J)Ljava/lang/String;

    move-result-object v0

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    :cond_3
    const-string v0, "; ms at ISO 50; off: x96_dayface519_off.txt)"

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    return-object v13

    :cond_4
    move-object v13, v14

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v8, "X96_519 by day, faces: "

    invoke-direct {v1, v8}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, "; the frames stay as planned, "

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-static {v6, v7}, LX96Face519;->ms(J)Ljava/lang/String;

    move-result-object v0

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    goto :goto_1

    :catchall_0
    move-exception v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    const-string v1, "X96_519 faces by day, frames as planned: "

    invoke-virtual {v1, v0}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_5
    return-object v14
.end method

# for the log: light in ms at ISO 50, two decimals
.method private static ms(J)Ljava/lang/String;
    .locals 4

    long-to-double v0, p0

    const-wide v2, 0x4187d78400000000L    # 5.0E7

    div-double/2addr v0, v2

    invoke-static {v0, v1}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v0

    filled-new-array {v0}, [Ljava/lang/Object;

    move-result-object v0

    sget-object v1, Ljava/util/Locale;->US:Ljava/util/Locale;

    const-string v2, "%.2f"

    invoke-static {v1, v2, v0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    return-object v0
.end method
