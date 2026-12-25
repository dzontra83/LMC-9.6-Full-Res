# X96_468: new methods in acquire

# 35 mm in 50 MP: GCam's own exposure plan counts in the dark too (the viewfinder is then above ISO 3200, its plan longer than 50 ms)
.method public static plan468()Z
    .locals 2

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v1, "X96ID"

    invoke-interface {v0, v1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    const-string v1, "3"

    invoke-virtual {v1, v0}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :no

    const-string v0, "x96_plan468_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    xor-int/lit8 v0, v0, 0x1

    :no
    return v0
.end method

# longest frame of a normal shot (ZSL) that is still taken from GCam's plan: 100 ms on the 35 mm (its sensor limit for ZSL, 209), 50 ms elsewhere
.method public static etmax468()J
    .locals 2

    invoke-static {}, Lacquire;->plan468()Z

    move-result v0

    if-eqz v0, :old

    const-wide/32 v0, 0x5f5e100

    return-wide v0

    :old
    const-wide/32 v0, 0x2faf080

    return-wide v0
.end method

# HDR+ Enhanced, regular frames of the plan: the 50 MP stream stops at ISO 1600 on the 35 mm, so above that the same exposure with a longer shutter (209)
.method public static et468(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;
    .locals 4

    invoke-static {}, Lacquire;->plan468()Z

    move-result v0

    if-eqz v0, :same

    move-object v0, p0

    check-cast v0, Ljava/lang/Long;

    invoke-virtual {v0}, Ljava/lang/Long;->longValue()J

    move-result-wide v0

    check-cast p1, Ljava/lang/Integer;

    invoke-virtual {p1}, Ljava/lang/Integer;->intValue()I

    move-result v2

    const/4 v3, 0x1

    invoke-static {v0, v1, v2, v3}, Lacquire;->balET254(JII)J

    move-result-wide v0

    invoke-static {v0, v1}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object p0

    :same
    return-object p0
.end method

.method public static iso468(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;
    .locals 4

    invoke-static {}, Lacquire;->plan468()Z

    move-result v0

    if-eqz v0, :same

    check-cast p0, Ljava/lang/Long;

    invoke-virtual {p0}, Ljava/lang/Long;->longValue()J

    move-result-wide v0

    move-object v2, p1

    check-cast v2, Ljava/lang/Integer;

    invoke-virtual {v2}, Ljava/lang/Integer;->intValue()I

    move-result v2

    const/4 v3, 0x1

    invoke-static {v0, v1, v2, v3}, Lacquire;->balISO254(JII)I

    move-result v0

    invoke-static {v0}, Lacquire;->cap468(I)I

    move-result v0

    invoke-static {v0}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object p1

    :same
    return-object p1
.end method

# longest shutter reached and still above ISO 1600: the 50 MP stream of the 35 mm gives 1600 whatever is asked for, so ask for that
# (noise model and sharpness go by the number asked for)
.method public static cap468(I)I
    .locals 1

    const/16 v0, 0x640

    if-le p0, v0, :ok

    invoke-static {}, Lacquire;->plan468()Z

    move-result v0

    if-eqz v0, :ok

    const/16 p0, 0x640

    :ok
    return p0
.end method

# light in the viewfinder: exposure time (ns) * ISO of its last frame, 0 = not known
.method public static vt468()J
    .locals 4

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v1, "X96VET"

    invoke-interface {v0, v1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    instance-of v1, v2, Ljava/lang/Long;

    if-eqz v1, :unknown

    const-string v1, "X96VISO"

    invoke-interface {v0, v1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v3

    instance-of v1, v3, Ljava/lang/Integer;

    if-eqz v1, :unknown

    check-cast v2, Ljava/lang/Long;

    invoke-virtual {v2}, Ljava/lang/Long;->longValue()J

    move-result-wide v0

    check-cast v3, Ljava/lang/Integer;

    invoke-virtual {v3}, Ljava/lang/Integer;->intValue()I

    move-result v2

    int-to-long v2, v2

    mul-long/2addr v0, v2

    return-wide v0

    :unknown
    const-wide/16 v0, 0x0

    return-wide v0
.end method

# 35 mm in 50 MP, very dark: p0 = light in the viewfinder (ns * ISO), p2 = EV offset so far, p3 = EV slider -> EV offset of the photo
# up to 1e11 (lamp-lit room) as it was; then down to -1.3 EV at 2.2e11 (about 4 lux: the viewfinder is at its limit, darker scenes look the same to it)
# the slider moves the viewfinder by its full amount, so it is taken out of the light first (our offset does not move the viewfinder: log of 8 Dec)
.method public static dark468(JFLjava/lang/Object;)F
    .locals 8

    const-wide/16 v4, 0x0

    cmp-long v6, p0, v4

    if-lez v6, :same

    # v0 = log10(light / 1e11)
    long-to-double v0, p0

    invoke-static {v0, v1}, Ljava/lang/Math;->log10(D)D

    move-result-wide v0

    const-wide v2, 0x4026000000000000L

    sub-double/2addr v0, v2

    # v2 = the same without the slider
    move-wide v2, v0

    instance-of v6, p3, Ljava/lang/Float;

    if-eqz v6, :scene

    check-cast p3, Ljava/lang/Float;

    invoke-virtual {p3}, Ljava/lang/Float;->floatValue()F

    move-result v6

    float-to-double v6, v6

    # log10(2)
    const-wide v4, 0x3fd34413509f79ffL

    mul-double/2addr v6, v4

    sub-double/2addr v2, v6

    :scene
    const-wide/16 v4, 0x0

    cmpl-double v6, v0, v4

    if-gtz v6, :dark

    cmpl-double v6, v2, v4

    if-lez v6, :same

    :dark
    const-string v0, "x96_dark468_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    if-nez v0, :same

    # manual shutter: brightness as the user set it
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v1, "X96MANUALNS"

    invoke-interface {v0, v1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    if-nez v0, :same

    # v0 = how far on the way from 1e11 to 2.2e11, 0 to 1
    const-wide v4, 0x3fd5ea40d1e28fbaL

    div-double/2addr v2, v4

    double-to-float v0, v2

    const/4 v1, 0x0

    invoke-static {v0, v1}, Ljava/lang/Math;->max(FF)F

    move-result v0

    const/high16 v1, 0x3f800000

    invoke-static {v0, v1}, Ljava/lang/Math;->min(FF)F

    move-result v0

    # v3 = EV at the dark end: -1.3, with the "more" file -1.85
    const v3, -0x4059999a

    const-string v1, "x96_dark468_more.txt"

    invoke-static {v1}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v1

    if-eqz v1, :end

    const v3, -0x40133333

    # -0.3 at the start
    :end
    const v1, 0x3e99999a

    add-float/2addr v3, v1

    mul-float/2addr v3, v0

    sub-float/2addr v3, v1

    invoke-static {p2, v3}, Ljava/lang/Math;->min(FF)F

    move-result p2

    :same
    return p2
.end method

# first 50 MP photo since the app was started? Frames were lost only there, so 9 at once and the rest one by one, as before 467 (HDR+ Enhanced does that anyway)
.method public static first468()Z
    .locals 3

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v1, "X96FIRST468"

    invoke-interface {v0, v1, v1}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    const/4 v0, 0x0

    if-nez v2, :later

    invoke-static {}, Lacquire;->he()Z

    move-result v2

    if-nez v2, :later

    const-string v1, "x96_first468_off.txt"

    invoke-static {v1}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v2

    if-nez v2, :later

    const-string v1, "X96_468 first 50 MP photo after the app start: 9 frames at once, then one by one"

    invoke-static {v1}, Lacquire;->lg(Ljava/lang/String;)V

    const/4 v0, 0x1

    :later
    return v0
.end method
