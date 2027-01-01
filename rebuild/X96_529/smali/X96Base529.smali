.class final LX96Base529;
.super Ljava/lang/Object;


# X96_529: the light of the room changed during the burst (a TV, a lamp), 1 Jan 2027 06:37: the five frames before had 0.82 of the light of the sixth. GR1 counts what is over white in its darkest frames (X96Dark483): 0.053 %,
# "glitter at most", and laid the photo on the sixth, where it was five times as much: flat patches with hard edges in the beard. Owner: "Just 2" (beard fixed, colours as they are).
#  base: of two regular frames the one with less light is the reference when the other one burns and the light changed by more than 5 %.
#  shares: when the regular frames have all more light than the dark ones, what is over white is what the regular frames say themselves.
#  soft: the light step (native/light529.h) ends a little lower for things only a little over white, in the evening and indoors.
# Nothing of it by day. Same light in all frames (44 of 48 bursts in the logs): 528. Off: x96_burnt529_off.txt


# direct methods
.method private constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

# X96Dark483.release, after choose: p0 the log, p1 what is in the frames (kind, light, mean, contrast, 1 / light, noise, shares), p2 the one that was chosen, p3 by day -> which one
.method static base(Ljava/lang/StringBuilder;Ljava/util/ArrayList;IZ)I
    .locals 12

    if-ltz p2, :cond_0

    if-nez p3, :cond_0

    :try_start_0
    invoke-virtual {p1, p2}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object v0

    check-cast v0, [D

    if-eqz v0, :cond_0

    const/4 v2, 0x0

    aget-wide v4, v0, v2

    const-wide/16 v6, 0x0

    cmpl-double v3, v4, v6

    if-nez v3, :cond_0

    const/4 v2, 0x6

    aget-wide v4, v0, v2

    const-wide v6, 0x3f2a36e2eb1c432dL    # 2.0E-4

    cmpl-double v3, v4, v6

    if-lez v3, :cond_0

    invoke-static {}, LX96Base529;->off()Z

    move-result v3

    if-nez v3, :cond_0

    const/4 v3, 0x0

    invoke-static {p1, v3}, LX96Base529;->least(Ljava/util/ArrayList;I)I

    move-result p3

    if-ltz p3, :cond_0

    if-eq p3, p2, :cond_0

    invoke-virtual {p1, p3}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object v1

    check-cast v1, [D

    aget-wide v6, v1, v2

    add-double/2addr v6, v6

    cmpg-double v3, v6, v4

    if-gez v3, :cond_0

    invoke-static {v0}, LX96Base529;->light([D)D

    move-result-wide v4

    invoke-static {v1}, LX96Base529;->light([D)D

    move-result-wide v6

    div-double/2addr v4, v6

    const-wide v6, 0x3ff0cccccccccccdL    # 1.05

    cmpl-double v3, v4, v6

    if-lez v3, :cond_0

    const/4 v2, 0x3

    aget-wide v6, v0, v2

    const/4 v3, 0x5

    aget-wide v8, v0, v3

    const-wide/high16 v10, 0x4008000000000000L    # 3.0

    mul-double/2addr v8, v10

    cmpl-double v3, v6, v8

    if-lez v3, :cond_1

    const-wide v8, 0x3fe3333333333333L    # 0.6

    mul-double/2addr v6, v8

    aget-wide v8, v1, v2

    mul-double/2addr v8, v4

    mul-double/2addr v8, v4

    cmpg-double v3, v8, v6

    if-gez v3, :cond_1

    :cond_0
    return p2

    :cond_1
    sget-object v2, Ljava/util/Locale;->US:Ljava/util/Locale;

    invoke-static {v4, v5}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v4

    add-int/lit8 v5, p3, 0x1

    invoke-static {v5}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v5

    invoke-static {v1}, LX96Base529;->percent([D)Ljava/lang/Double;

    move-result-object v6

    invoke-static {v0}, LX96Base529;->percent([D)Ljava/lang/Double;

    move-result-object v7

    filled-new-array {v4, v5, v6, v7}, [Ljava/lang/Object;

    move-result-object v4

    const-string v5, "; X96_529 the light changed %.2f times during the burst: number %d has %.3f %% over its white, not %.3f %%"

    invoke-static {v2, v5, v4}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v2

    invoke-virtual {p0, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return p3

    :catchall_0
    move-exception v0

    invoke-static {v0}, LX96Base529;->lost(Ljava/lang/Throwable;)V

    return p2
.end method

# the frame of a kind (0 regular) with the least light; -1: there is none
.method private static least(Ljava/util/ArrayList;I)I
    .locals 9

    const/4 v0, -0x1

    const/4 v1, 0x0

    const-wide/16 v2, 0x0

    :goto_0
    invoke-virtual {p0}, Ljava/util/ArrayList;->size()I

    move-result v4

    if-ge v1, v4, :cond_2

    invoke-virtual {p0, v1}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object v4

    check-cast v4, [D

    if-eqz v4, :cond_1

    const/4 v5, 0x0

    aget-wide v5, v4, v5

    int-to-double v7, p1

    cmpl-double v5, v5, v7

    if-nez v5, :cond_1

    invoke-static {v4}, LX96Base529;->light([D)D

    move-result-wide v5

    if-ltz v0, :cond_0

    cmpg-double v7, v5, v2

    if-gez v7, :cond_1

    :cond_0
    move v0, v1

    move-wide v2, v5

    :cond_1
    add-int/lit8 v1, v1, 0x1

    goto :goto_0

    :cond_2
    return v0
.end method

# the light that came in, as if every frame had been exposed the same
.method private static light([D)D
    .locals 4

    const/4 v0, 0x2

    aget-wide v0, p0, v0

    const/4 v2, 0x4

    aget-wide v2, p0, v2

    mul-double/2addr v0, v2

    return-wide v0
.end method

.method private static lost(Ljava/lang/Throwable;)V
    .locals 2

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    const-string v1, "X96_529 photo as in 528: "

    invoke-virtual {v1, v0}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    return-void
.end method

.method private static off()Z
    .locals 1

    const-string v0, "x96_burnt529_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    return v0
.end method

.method private static percent([D)Ljava/lang/Double;
    .locals 4

    const/4 v0, 0x6

    aget-wide v0, p0, v0

    const-wide/high16 v2, 0x4059000000000000L    # 100

    mul-double/2addr v0, v2

    invoke-static {v0, v1}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v0

    return-object v0
.end method

# X96Dark483.choose, before it is asked what is a lamp: p0 what is in the frames, p1 the shares over the white of 1/1, about 1/2, .. of the light, counted in the darkest kind, summed over p2 frames; p3 that kind; p4 by day
.method static shares(Ljava/util/ArrayList;[DIIZ)V
    .locals 11

    if-nez p4, :cond_2

    if-lez p2, :cond_2

    if-lez p3, :cond_2

    :try_start_0
    invoke-static {}, LX96Base529;->off()Z

    move-result v0

    if-nez v0, :cond_2

    invoke-static {p0, p3}, LX96Base529;->least(Ljava/util/ArrayList;I)I

    move-result v0

    if-ltz v0, :cond_2

    invoke-virtual {p0, v0}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object v0

    check-cast v0, [D

    invoke-static {v0}, LX96Base529;->light([D)D

    move-result-wide v1

    const-wide v3, 0x3ff0cccccccccccdL    # 1.05

    mul-double/2addr v1, v3

    const-wide/16 v3, 0x0

    cmpl-double v0, v1, v3

    if-lez v0, :cond_2

    const/4 v0, 0x0

    :goto_0
    if-ge v0, p3, :cond_2

    invoke-static {p0, v0}, LX96Base529;->least(Ljava/util/ArrayList;I)I

    move-result v3

    if-ltz v3, :cond_1

    invoke-virtual {p0, v3}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object v3

    check-cast v3, [D

    invoke-static {v3}, LX96Base529;->light([D)D

    move-result-wide v4

    cmpl-double v6, v4, v1

    if-lez v6, :cond_1

    add-int/lit8 v4, v0, 0x6

    aget-wide v4, v3, v4

    int-to-double v6, p2

    mul-double/2addr v4, v6

    aget-wide v8, p1, v0

    cmpl-double v10, v4, v8

    if-lez v10, :cond_1

    aput-wide v4, p1, v0

    if-nez v0, :cond_1

    sget-object v10, Ljava/util/Locale;->US:Ljava/util/Locale;

    invoke-static {v3}, LX96Base529;->percent([D)Ljava/lang/Double;

    move-result-object v3

    div-double/2addr v8, v6

    const-wide/high16 v4, 0x4059000000000000L    # 100

    mul-double/2addr v8, v4

    invoke-static {v8, v9}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v4

    filled-new-array {v3, v4}, [Ljava/lang/Object;

    move-result-object v3

    const-string v4, "X96_529 the light changed between the dark and the regular frames: %.3f %% is over white, not %.3f %%"

    invoke-static {v10, v4, v3}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v3

    invoke-static {v3}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_1
    add-int/lit8 v0, v0, 0x1

    goto :goto_0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :catchall_0
    move-exception v0

    invoke-static {v0}, LX96Base529;->lost(Ljava/lang/Throwable;)V

    :cond_2
    return-void
.end method

# X96Light521.press: what the light step is asked to do (1 the light, 2 the dark places, 4 evening or indoors); 8: a softer end
.method static soft(I)I
    .locals 1

    and-int/lit8 v0, p0, 0x4

    if-eqz v0, :cond_0

    invoke-static {}, LX96Base529;->off()Z

    move-result v0

    if-nez v0, :cond_0

    or-int/lit8 p0, p0, 0x8

    :cond_0
    return p0
.end method
