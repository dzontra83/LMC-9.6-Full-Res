# X96_469: new methods in acquire

# longest frame of GCam's own plan that a normal shot takes over: 85 / 200 mm as the 35 mm since 468 (100 ms, was 50 ms)
.method public static tplan469()Z
    .locals 2

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v1, "X96ID"

    invoke-interface {v0, v1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    const-string v1, "5"

    invoke-virtual {v1, v0}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :no

    const-string v0, "x96_teleplan469_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    xor-int/lit8 v0, v0, 0x1

    :no
    return v0
.end method

# GR1 cannot use GCam's one dark frame (its merge has no code for it), so lamps and what they shine on stayed white. The regular frames are taken darker instead.
# p0:p1 shutter and p2 ISO of the regular frames, p3:p4 their light in the plan (ns * ISO) -> {shutter, ISO}, null = as planned
.method public static hl469(JIJ)[J
    .locals 14

    const/4 v13, 0x0

    move-wide/from16 v0, p3

    const-wide/16 v6, 0x0

    cmp-long v8, v0, v6

    if-lez v8, :no

    const-string v8, "quick_save"

    invoke-static {v8}, Lmod/Fix/Pref;->MenuValue(Ljava/lang/String;)I

    move-result v8

    const/4 v9, 0x3

    if-ne v8, v9, :no

    # light in the viewfinder above 5e9: not in daylight
    invoke-static {}, Lacquire;->vt468()J

    move-result-wide v2

    const-wide v6, 0x12a05f200L

    cmp-long v8, v2, v6

    if-lez v8, :no

    const-string v8, "x96_light469_off.txt"

    invoke-static {v8}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v8

    if-nez v8, :no

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v10

    # the byte in GCam's library could not be changed (pres469): then darker frames alone bring nothing
    const-string v8, "X96PH469"

    invoke-interface {v10, v8}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v8

    const-string v9, "x"

    invoke-virtual {v9, v8}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z

    move-result v8

    if-nez v8, :no

    # v4 = light of the dark frame in the plan; no second group = GCam sees nothing that needs one
    const-string v8, "X96P2"

    invoke-interface {v10, v8}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v8

    instance-of v9, v8, Landroid/util/Pair;

    if-eqz v9, :no

    check-cast v8, Landroid/util/Pair;

    iget-object v9, v8, Landroid/util/Pair;->second:Ljava/lang/Object;

    iget-object v8, v8, Landroid/util/Pair;->first:Ljava/lang/Object;

    invoke-static {v8, v9}, Lacquire;->valid149(Ljava/lang/Object;Ljava/lang/Object;)J

    move-result-wide v4

    const-string v8, "X96PET"

    invoke-interface {v10, v8}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v8

    const-string v9, "X96PISO"

    invoke-interface {v10, v9}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v9

    invoke-static {v8, v9}, Lacquire;->valid149(Ljava/lang/Object;Ljava/lang/Object;)J

    move-result-wide v6

    invoke-static {v4, v5, v6, v7}, Ljava/lang/Math;->min(JJ)J

    move-result-wide v4

    const-wide/16 v6, 0x0

    cmp-long v8, v4, v6

    if-lez v8, :no

    cmp-long v8, v4, v0

    if-gez v8, :no

    # v6 = light the frames would get; clearly more than the plan = the 85 / 200 mm in the deep dark go by the viewfinder (421b): stay out of it
    move-wide/from16 v6, p0

    move/from16 v8, p2

    int-to-long v8, v8

    mul-long/2addr v6, v8

    const/4 v10, 0x3

    shr-long v8, v0, v10

    add-long/2addr v8, v0

    cmp-long v10, v6, v8

    if-gtz v10, :no

    # v4 = how much of the planned light: half way (in stops) to the dark frame, at least 0.4; with the "more" file all the way, at least 0.2
    long-to-double v4, v4

    long-to-double v8, v0

    div-double/2addr v4, v8

    const-string v10, "x96_light469_more.txt"

    invoke-static {v10}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v10

    if-eqz v10, :half

    const-wide v8, 0x3fc999999999999aL

    goto :least

    :half
    invoke-static {v4, v5}, Ljava/lang/Math;->sqrt(D)D

    move-result-wide v4

    const-wide v8, 0x3fd999999999999aL

    :least
    invoke-static {v4, v5, v8, v9}, Ljava/lang/Math;->max(DD)D

    move-result-wide v4

    # fades in between 5e9 (room with daylight) and 1.5e10 (evening)
    long-to-double v2, v2

    const-wide v8, 0x41f2a05f20000000L

    div-double/2addr v2, v8

    invoke-static {v2, v3}, Ljava/lang/Math;->log10(D)D

    move-result-wide v2

    # log10(3)
    const-wide v8, 0x3fde8927964fd5fdL

    div-double/2addr v2, v8

    const-wide/high16 v8, 0x3ff0000000000000L

    invoke-static {v2, v3, v8, v9}, Ljava/lang/Math;->min(DD)D

    move-result-wide v2

    invoke-static {v4, v5, v2, v3}, Ljava/lang/Math;->pow(DD)D

    move-result-wide v4

    # v0 = light wanted
    long-to-double v0, v0

    mul-double/2addr v0, v4

    long-to-double v6, v6

    cmpg-double v8, v6, v0

    if-lez v8, :no

    # by ISO (the shutter, and with it the noise, stays); below ISO 100 the sensor has no lower gain, then by the shutter, down to 0.6 of it
    move-wide/from16 v2, p0

    long-to-double v4, v2

    div-double v6, v0, v4

    double-to-int v8, v6

    const/16 v9, 0x64

    invoke-static {v8, v9}, Ljava/lang/Math;->max(II)I

    move-result v8

    move/from16 v9, p2

    invoke-static {v8, v9}, Ljava/lang/Math;->min(II)I

    move-result v8

    int-to-double v6, v8

    mul-double v10, v4, v6

    cmpl-double v9, v10, v0

    if-lez v9, :ok

    div-double v6, v0, v6

    const-wide v10, 0x3fe3333333333333L

    mul-double/2addr v4, v10

    invoke-static {v6, v7, v4, v5}, Ljava/lang/Math;->max(DD)D

    move-result-wide v6

    double-to-long v2, v6

    :ok
    const/4 v9, 0x2

    new-array v13, v9, [J

    const/4 v9, 0x0

    aput-wide v2, v13, v9

    int-to-long v0, v8

    const/4 v9, 0x1

    aput-wide v0, v13, v9

    :no
    return-object v13
.end method

# ISO of the regular frames after that (p0 shutter, p1 ISO, p2:p3 light in the plan)
.method public static hiso469(Ljava/lang/Object;Ljava/lang/Object;J)Ljava/lang/Object;
    .locals 8

    :try_start_0
    move-object v0, p0

    check-cast v0, Ljava/lang/Long;

    invoke-virtual {v0}, Ljava/lang/Long;->longValue()J

    move-result-wide v0

    move-object v2, p1

    check-cast v2, Ljava/lang/Integer;

    invoke-virtual {v2}, Ljava/lang/Integer;->intValue()I

    move-result v2

    move-wide v3, p2

    invoke-static {v0, v1, v2, v3, v4}, Lacquire;->hl469(JIJ)[J

    move-result-object v0

    if-eqz v0, :same

    const/4 v1, 0x1

    aget-wide v2, v0, v1

    long-to-int v1, v2

    const/4 v2, 0x0

    aget-wide v3, v0, v2

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v5

    const-string v6, "X96HL469"

    invoke-interface {v5, v6, v6}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    new-instance v5, Ljava/lang/StringBuilder;

    invoke-direct {v5}, Ljava/lang/StringBuilder;-><init>()V

    const-string v6, "X96_469 bright spots: regular frames ET="

    invoke-virtual {v5, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;

    const-string v6, " ISO="

    invoke-virtual {v5, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;

    const-string v7, " -> ET="

    invoke-virtual {v5, v7}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5, v3, v4}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    invoke-virtual {v5, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5, v1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v6, " (light in the plan "

    invoke-virtual {v5, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5, p2, p3}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v6, ", off: x96_light469_off.txt, more: x96_light469_more.txt)"

    invoke-virtual {v5, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v5

    invoke-static {v5}, Lacquire;->lg(Ljava/lang/String;)V

    invoke-static {v1}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object p1
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :same
    return-object p1

    :catchall_0
    move-exception v0

    return-object p1
.end method

# shutter of the regular frames after that
.method public static het469(Ljava/lang/Object;Ljava/lang/Object;J)Ljava/lang/Object;
    .locals 5

    :try_start_0
    move-object v0, p0

    check-cast v0, Ljava/lang/Long;

    invoke-virtual {v0}, Ljava/lang/Long;->longValue()J

    move-result-wide v0

    check-cast p1, Ljava/lang/Integer;

    invoke-virtual {p1}, Ljava/lang/Integer;->intValue()I

    move-result v2

    move-wide v3, p2

    invoke-static {v0, v1, v2, v3, v4}, Lacquire;->hl469(JIJ)[J

    move-result-object v0

    if-eqz v0, :same

    const/4 v1, 0x0

    aget-wide v2, v0, v1

    invoke-static {v2, v3}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object p0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :same
    return-object p0

    :catchall_0
    move-exception v0

    return-object p0
.end method

# start of every 50 MP shot: forget the last one, keep the light in the viewfinder of this one
.method public static new469()V
    .locals 4

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v1, "X96HL469"

    invoke-interface {v0, v1}, Ljava/util/Map;->remove(Ljava/lang/Object;)Ljava/lang/Object;

    invoke-static {}, Lacquire;->vt468()J

    move-result-wide v2

    invoke-static {v2, v3}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v2

    const-string v1, "X96T469"

    invoke-interface {v0, v1, v2}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    return-void
.end method

# HDR+ Enhanced: the noise table (LMC) goes by the ISO of GCam's own 12 MP frame; for such a shot give it the ISO of the 50 MP frame that takes its place
.method public static iso469(Landroid/util/Pair;)V
    .locals 2

    :try_start_0
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v1, "X96HL469"

    invoke-interface {v0, v1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    if-eqz v0, :done

    iget-object v0, p0, Landroid/util/Pair;->second:Ljava/lang/Object;

    check-cast v0, Ljava/lang/Integer;

    invoke-virtual {v0}, Ljava/lang/Integer;->intValue()I

    move-result v0

    if-lez v0, :done

    sput v0, Lmod/deeznutz/NoiseMODELer;->ISO_RESULT:I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :done
    return-void

    :catchall_0
    move-exception v0

    return-void
.end method

# where GCam's library sits in memory, 0 = not found
.method public static base469()J
    .locals 8

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v1, "X96LB469"

    invoke-interface {v0, v1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    instance-of v3, v2, Ljava/lang/Long;

    if-eqz v3, :look

    check-cast v2, Ljava/lang/Long;

    invoke-virtual {v2}, Ljava/lang/Long;->longValue()J

    move-result-wide v4

    return-wide v4

    :look
    new-instance v3, Ljava/io/FileReader;

    const-string v2, "/proc/self/maps"

    invoke-direct {v3, v2}, Ljava/io/FileReader;-><init>(Ljava/lang/String;)V

    new-instance v2, Ljava/io/BufferedReader;

    invoke-direct {v2, v3}, Ljava/io/BufferedReader;-><init>(Ljava/io/Reader;)V

    const-wide/16 v4, 0x0

    :line
    invoke-virtual {v2}, Ljava/io/BufferedReader;->readLine()Ljava/lang/String;

    move-result-object v3

    if-eqz v3, :end

    const-string v6, "libgcastartup.so"

    invoke-virtual {v3, v6}, Ljava/lang/String;->contains(Ljava/lang/CharSequence;)Z

    move-result v6

    if-eqz v6, :line

    const-string v6, " 00000000 "

    invoke-virtual {v3, v6}, Ljava/lang/String;->contains(Ljava/lang/CharSequence;)Z

    move-result v6

    if-eqz v6, :line

    const-string v6, "-"

    invoke-virtual {v3, v6}, Ljava/lang/String;->indexOf(Ljava/lang/String;)I

    move-result v6

    const/4 v7, 0x0

    invoke-virtual {v3, v7, v6}, Ljava/lang/String;->substring(II)Ljava/lang/String;

    move-result-object v3

    const/16 v6, 0x10

    invoke-static {v3, v6}, Ljava/lang/Long;->parseLong(Ljava/lang/String;I)J

    move-result-wide v4

    invoke-static {v4, v5}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v3

    invoke-interface {v0, v1, v3}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    :end
    invoke-virtual {v2}, Ljava/io/BufferedReader;->close()V

    return-wide v4
.end method

# LMC's own memory access (com.RamPatcher, as the sharpness setting uses it): p2 null = the 16 bytes around p0 as text, else p2 is written at p0
.method public static mem469(J[B)Ljava/lang/String;
    .locals 8

    const-string v0, "sun.misc.Unsafe"

    invoke-static {v0}, Ljava/lang/Class;->forName(Ljava/lang/String;)Ljava/lang/Class;

    move-result-object v0

    const-string v1, "theUnsafe"

    invoke-virtual {v0, v1}, Ljava/lang/Class;->getDeclaredField(Ljava/lang/String;)Ljava/lang/reflect/Field;

    move-result-object v1

    const/4 v4, 0x1

    const/4 v6, 0x0

    invoke-virtual {v1, v4}, Ljava/lang/reflect/Field;->setAccessible(Z)V

    const/4 v2, 0x0

    invoke-virtual {v1, v2}, Ljava/lang/reflect/Field;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    const-string v3, "com.RamPatcher"

    invoke-static {v3}, Ljava/lang/Class;->forName(Ljava/lang/String;)Ljava/lang/Class;

    move-result-object v3

    new-array v5, v4, [Ljava/lang/Class;

    const-class v7, Ljava/lang/Class;

    aput-object v7, v5, v6

    const-string v7, "allocateInstance"

    invoke-virtual {v0, v7, v5}, Ljava/lang/Class;->getMethod(Ljava/lang/String;[Ljava/lang/Class;)Ljava/lang/reflect/Method;

    move-result-object v0

    new-array v5, v4, [Ljava/lang/Object;

    aput-object v3, v5, v6

    invoke-virtual {v0, v2, v5}, Ljava/lang/reflect/Method;->invoke(Ljava/lang/Object;[Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    const/4 v1, 0x2

    new-array v2, v1, [Ljava/lang/Class;

    sget-object v5, Ljava/lang/Long;->TYPE:Ljava/lang/Class;

    aput-object v5, v2, v6

    new-array v7, v1, [Ljava/lang/Object;

    invoke-static {p0, p1}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v5

    aput-object v5, v7, v6

    if-eqz p2, :read

    const-class v5, [B

    aput-object v5, v2, v4

    aput-object p2, v7, v4

    const-string v5, "setBytes"

    goto :call

    :read
    sget-object v5, Ljava/lang/Integer;->TYPE:Ljava/lang/Class;

    aput-object v5, v2, v4

    const/16 v5, 0x8

    invoke-static {v5}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v5

    aput-object v5, v7, v4

    const-string v5, "readRegion"

    :call
    invoke-virtual {v3, v5, v2}, Ljava/lang/Class;->getDeclaredMethod(Ljava/lang/String;[Ljava/lang/Class;)Ljava/lang/reflect/Method;

    move-result-object v1

    invoke-virtual {v1, v4}, Ljava/lang/reflect/Method;->setAccessible(Z)V

    invoke-virtual {v1, v0, v7}, Ljava/lang/reflect/Method;->invoke(Ljava/lang/Object;[Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    return-object v0
.end method

# the 16 bytes around the changed one as com.RamPatcher prints them (it turns the digits of a byte below 16 round): p0 = changed
.method public static code469(Z)Ljava/lang/String;
    .locals 1

    if-eqz p0, :stock

    const-string v0, "E12340BD2020201E284C211E772A40F9"

    return-object v0

    :stock
    const-string v0, "E12340BD2020201E804C211E772A40F9"

    return-object v0
.end method

# GCam decides at the very end how dark its dark picture is: max(what it would like, light of the frames / 1.1), and everything brighter comes out white.
# One byte at 0x5a86fe4 (08 -> 28, fcsel s8, s0, s1 -> fcsel s8, s1, s1) makes that the light of the frames / 1.1. Set for shots taken darker (X96HL469), else as it was.
# p0 = 1: photo taken, 0: a camera opens. State X96PH469: 1 changed, 0 or none GCam's own, x not possible here (other library ...), then nobody tries again
.method public static pres469(I)V
    .locals 9

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v1, "X96PH469"

    :try_start_0
    invoke-interface {v0, v1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    const-string v3, "x"

    invoke-virtual {v3, v2}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z

    move-result v3

    if-nez v3, :done

    # v4 = wanted, v3 = is
    const/4 v4, 0x0

    if-nez p0, :photo

    invoke-static {}, Lacquire;->on()Z

    move-result v3

    if-eqz v3, :state

    const-string v3, "quick_save"

    invoke-static {v3}, Lmod/Fix/Pref;->MenuValue(Ljava/lang/String;)I

    move-result v3

    const/4 v5, 0x3

    if-eq v3, v5, :done

    goto :state

    :photo
    const-string v3, "X96HL469"

    invoke-interface {v0, v3}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v3

    if-eqz v3, :state

    const/4 v4, 0x1

    :state
    const-string v3, "1"

    invoke-virtual {v3, v2}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z

    move-result v3

    if-eq v3, v4, :done

    # x until it has worked
    const-string v2, "x"

    invoke-interface {v0, v1, v2}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    invoke-static {}, Lacquire;->base469()J

    move-result-wide v5

    const-wide/16 v7, 0x0

    cmp-long v2, v5, v7

    const-string v7, "library not found"

    if-eqz v2, :bad

    const-wide/32 v7, 0x5a86fe4

    add-long/2addr v5, v7

    const/4 v2, 0x0

    invoke-static {v5, v6, v2}, Lacquire;->mem469(J[B)Ljava/lang/String;

    move-result-object v7

    invoke-static {v3}, Lacquire;->code469(Z)Ljava/lang/String;

    move-result-object v2

    invoke-virtual {v7, v2}, Ljava/lang/String;->contains(Ljava/lang/CharSequence;)Z

    move-result v2

    if-eqz v2, :bad

    const/16 v8, 0x8

    if-eqz v4, :stock

    const/16 v8, 0x28

    :stock
    const/4 v2, 0x1

    new-array v2, v2, [B

    const/4 v7, 0x0

    aput-byte v8, v2, v7

    invoke-static {v5, v6, v2}, Lacquire;->mem469(J[B)Ljava/lang/String;

    const/4 v2, 0x0

    invoke-static {v5, v6, v2}, Lacquire;->mem469(J[B)Ljava/lang/String;

    move-result-object v7

    invoke-static {v4}, Lacquire;->code469(Z)Ljava/lang/String;

    move-result-object v2

    invoke-virtual {v7, v2}, Ljava/lang/String;->contains(Ljava/lang/CharSequence;)Z

    move-result v2

    if-eqz v2, :bad

    const-string v2, "0"

    if-eqz v4, :keep

    const-string v2, "1"

    :keep
    invoke-interface {v0, v1, v2}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    const-string v3, "X96_469 dark end of the photo by the light of the frames: "

    invoke-virtual {v3, v2}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v3

    invoke-static {v3}, Lacquire;->lg(Ljava/lang/String;)V

    :done
    return-void

    :bad
    const-string v3, "X96_469 bright spots stay as they were, not the expected code: "

    invoke-virtual {v3, v7}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v3

    invoke-static {v3}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception v2

    const-string v3, "x"

    invoke-interface {v0, v1, v3}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    invoke-static {v2}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v2

    const-string v3, "X96_469 bright spots stay as they were: "

    invoke-virtual {v3, v2}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v2

    invoke-static {v2}, Lacquire;->lg(Ljava/lang/String;)V

    return-void
.end method

# HDR+ Enhanced on 85 / 200 mm: the EV offset of the normal mode (231), it had none: 0 in daylight (up to 5e9), from 1e10 on -0.3, in the deep dark back to 0.
# p0:p1 = light in the viewfinder (ns * ISO)
.method public static tev469(J)F
    .locals 5

    const-wide v0, 0x12a05f200L

    cmp-long v2, p0, v0

    if-lez v2, :none

    const-string v2, "x96_teleev469_off.txt"

    invoke-static {v2}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v2

    if-nez v2, :none

    const-string v2, "x96_teleev231_off.txt"

    invoke-static {v2}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v2

    if-nez v2, :none

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v2

    const-string v3, "X96MANUALNS"

    invoke-interface {v2, v3}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    if-nez v2, :none

    invoke-static {p0, p1}, Lacquire;->evt231(J)F

    move-result v2

    # share between 5e9 and 1e10
    sub-long v3, p0, v0

    long-to-float v3, v3

    long-to-float v4, v0

    div-float/2addr v3, v4

    const/high16 v4, 0x3f800000

    invoke-static {v3, v4}, Ljava/lang/Math;->min(FF)F

    move-result v3

    mul-float/2addr v2, v3

    return v2

    :none
    const/4 v0, 0x0

    return v0
.end method

# HDR+ Enhanced in GR1, evening light (1.5e10 and up): GCam makes the whole photo 2 to 3 times brighter for a face, and a painted one on the wall counts.
# Hands the frame over without its faces. Normal mode (people) keeps them
.method public static face469(Lpro;)Lpro;
    .locals 7

    :try_start_0
    if-eqz p0, :same

    instance-of v0, p0, LX96Meta153;

    if-nez v0, :same

    invoke-static {}, Lacquire;->he()Z

    move-result v0

    if-eqz v0, :same

    invoke-static {}, Lacquire;->on()Z

    move-result v0

    if-eqz v0, :same

    const-string v0, "quick_save"

    invoke-static {v0}, Lmod/Fix/Pref;->MenuValue(Ljava/lang/String;)I

    move-result v0

    const/4 v1, 0x3

    if-ne v0, v1, :same

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v6

    const-string v0, "X96T469"

    invoke-interface {v6, v0}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    instance-of v1, v0, Ljava/lang/Long;

    if-eqz v1, :same

    check-cast v0, Ljava/lang/Long;

    invoke-virtual {v0}, Ljava/lang/Long;->longValue()J

    move-result-wide v2

    const-wide v4, 0x37e11d600L

    cmp-long v1, v2, v4

    if-ltz v1, :same

    sget-object v1, Landroid/hardware/camera2/CaptureResult;->STATISTICS_FACES:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-interface {p0, v1}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v1

    instance-of v2, v1, [Landroid/hardware/camera2/params/Face;

    if-eqz v2, :same

    check-cast v1, [Landroid/hardware/camera2/params/Face;

    array-length v2, v1

    if-eqz v2, :same

    const-string v3, "x96_face469_off.txt"

    invoke-static {v3}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v3

    if-nez v3, :same

    # one line per shot (X96T469 is a new object for every shot)
    const-string v3, "X96FL469"

    invoke-interface {v6, v3, v0}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v3

    if-eq v3, v0, :wrap

    new-instance v3, Ljava/lang/StringBuilder;

    invoke-direct {v3}, Ljava/lang/StringBuilder;-><init>()V

    const-string v4, "X96_469 HDR+e in dim light: faces left out of the brightness, "

    invoke-virtual {v3, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v2}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v4, " in this frame (off: x96_face469_off.txt): "

    invoke-virtual {v3, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const/4 v4, 0x0

    aget-object v4, v1, v4

    invoke-virtual {v3, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v3

    invoke-static {v3}, Lacquire;->lg(Ljava/lang/String;)V

    :wrap
    new-instance v0, LX96Faces;

    invoke-direct {v0, p0}, LX96Faces;-><init>(Lpro;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-object v0

    :same
    return-object p0

    :catchall_0
    move-exception v0

    return-object p0
.end method

# 14 mm: first normal 50 MP photo of a camera session at most 1/50 s, as on 85 / 200 mm since 368. At exactly 1/30 s vivo's camera driver crashed there in 2 of 8
# first photos (photo lost), with any other shutter in 0 of 13; same ET x ISO. p0:p1 = longest shutter so far
.method public static uw469(J)J
    .locals 4

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v1, "X96FS368"

    invoke-interface {v0, v1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    if-nez v1, :same

    const-string v1, "X96ID"

    invoke-interface {v0, v1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    const-string v1, "4"

    invoke-virtual {v1, v0}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :same

    const-string v0, "x96_uwfirst469_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    if-nez v0, :same

    # 20 ms
    const-wide/32 v2, 0x1312d00

    invoke-static {p0, p1, v2, v3}, Ljava/lang/Math;->min(JJ)J

    move-result-wide p0

    :same
    return-wide p0
.end method
