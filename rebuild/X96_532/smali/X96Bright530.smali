.class final LX96Bright530;
.super Ljava/lang/Object;


# X96_530: bright hair under lamps. Owner, 1 Jan 2027 07:56, the beard with 529: no hard edges any more, but too white. Two reasons:
#  stretch: 496 lifts the highlights when the brightest 0.1 % of a photo is under 240 of 255, up to 245. In the morning the TV was bright and it stayed off; an hour later the TV was dark and the beard went from 215 to 237 and
#     nearly to white. In a room under lamps (X96Calm528.lamp) it goes up to 215 only, and from there on nothing is done.
#  base, keep: 528 lays the photo on a regular frame when nothing in it is a lamp, glitter at most. What is over that frame's white (bright hair, 0.025 %) is burnt. Now it is laid on a frame with about half the light, which holds
#     it, and GCam plans the photo as it would on the regular one (native/ae530.c): as bright, the same white, no lamp's tone mapping.
# 532 (owner, 1 Jan 2027 09:03, "Yes" to the lift off under lamps): up to 200 instead of 215. His photo with the TV off had the brightest 0.1 % at 204; lifted to 216 the beard, which lies above that, went to white all the same. A
#     darker photo (180) keeps its lift: without it the white table would come out darker than it is.
# By day and with a lamp in the picture: 529. Off: x96_bright530_off.txt, both
# X96_531: in 530 half() could not call X96Base529.light, which was private: an error at every photo, caught, and the photo as in 529. And a few sparks may burn in the darker frame too: under 0.01 % of the picture, a third of what
# burns in the regular one at most (530: under 0.003 %).


# static fields
.field private static volatile up:F


# direct methods
.method private constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

# X96Dark483.release, after 529: p0 the log, p1 what is in the frames (kind, light, mean, contrast, 1 / light, noise, shares over the white of each kind), p2 the one that was chosen, p3 by day, p4 the room in GCam's plan, 0: not
# known -> which one
.method static base(Ljava/lang/StringBuilder;Ljava/util/ArrayList;IZF)I
    .locals 11

    const/4 v0, 0x0

    sput v0, LX96Bright530;->up:F

    if-ltz p2, :cond_0

    if-nez p3, :cond_0

    cmpl-float v1, p4, v0

    if-lez v1, :cond_0

    :try_start_0
    sget-boolean v1, LX96Calm528;->free:Z

    if-eqz v1, :cond_0

    invoke-virtual {p1, p2}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object v0

    check-cast v0, [D

    if-eqz v0, :cond_0

    const/4 v1, 0x0

    aget-wide v2, v0, v1

    const-wide/16 v4, 0x0

    cmpl-double v1, v2, v4

    if-nez v1, :cond_0

    const/4 v1, 0x6

    aget-wide v2, v0, v1

    const-wide v4, 0x3f1a36e2eb1c432dL    # 1.0E-4

    cmpl-double v1, v2, v4

    if-lez v1, :cond_0

    invoke-static {}, LX96Bright530;->off()Z

    move-result v1

    if-nez v1, :cond_0

    invoke-static {p1, v0}, LX96Bright530;->half(Ljava/util/ArrayList;[D)I

    move-result v1

    if-gez v1, :cond_1

    :cond_0
    return p2

    :cond_1
    invoke-virtual {p1, v1}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object p1

    check-cast p1, [D

    const/4 v4, 0x1

    aget-wide v5, v0, v4

    aget-wide v7, p1, v4

    div-double/2addr v5, v7

    double-to-float v5, v5

    const-wide/high16 v6, 0x4059000000000000L    # 100

    mul-double/2addr v2, v6

    invoke-static {v2, v3}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v0

    add-int/lit8 v2, v1, 0x1

    invoke-static {v2}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v2

    add-int/lit8 v3, p2, 0x1

    invoke-static {v3}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v3

    filled-new-array {v0, v2, v3}, [Ljava/lang/Object;

    move-result-object v0

    const-string v2, "; X96_530 %.3f %% over white, bright hair or the like: laid on number %d, as bright as on number %d (off: x96_bright530_off.txt)"

    sget-object v3, Ljava/util/Locale;->US:Ljava/util/Locale;

    invoke-static {v3, v2, v0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    invoke-virtual {p0, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    sput v5, LX96Bright530;->up:F
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return v1

    :catchall_0
    move-exception v0

    invoke-static {v0}, LX96Bright530;->lost(Ljava/lang/Throwable;)V

    return p2
.end method

# the sharpest frame of the second kind (about half the light of the regular one p1) that holds the light and is not blurred; -1: there is none
.method private static half(Ljava/util/ArrayList;[D)I
    .locals 14

    const/4 v0, -0x1

    const-wide/16 v1, 0x0

    const/4 v3, 0x0

    const/4 v4, 0x3

    aget-wide v5, p1, v4

    const/4 v7, 0x5

    aget-wide v7, p1, v7

    const-wide/high16 v9, 0x4008000000000000L    # 3.0

    mul-double/2addr v7, v9

    cmpl-double v7, v5, v7

    if-lez v7, :cond_0

    const-wide v7, 0x3fe3333333333333L    # 0.6

    mul-double/2addr v5, v7

    goto :goto_0

    :cond_0
    move-wide v5, v1

    :goto_0
    invoke-virtual {p0}, Ljava/util/ArrayList;->size()I

    move-result v7

    if-ge v3, v7, :cond_3

    invoke-virtual {p0, v3}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object v7

    check-cast v7, [D

    if-eqz v7, :cond_2

    const/4 v8, 0x0

    aget-wide v8, v7, v8

    const-wide/high16 v10, 0x3ff0000000000000L    # 1.0

    cmpl-double v8, v8, v10

    if-nez v8, :cond_2

    const/4 v8, 0x7

    aget-wide v8, v7, v8

    const-wide v10, 0x3f1a36e2eb1c432dL    # 1.0E-4

    cmpl-double v10, v8, v10

    if-gtz v10, :cond_2

    const-wide/high16 v10, 0x4008000000000000L    # 3.0

    mul-double/2addr v8, v10

    const/4 v10, 0x6

    aget-wide v10, p1, v10

    cmpl-double v8, v8, v10

    if-gtz v8, :cond_2

    const/4 v8, 0x4

    aget-wide v9, v7, v8

    aget-wide v11, p1, v8

    div-double/2addr v9, v11

    const-wide v11, 0x3ff4cccccccccccdL    # 1.3

    cmpg-double v11, v9, v11

    if-ltz v11, :cond_2

    const-wide v11, 0x400599999999999aL    # 2.7

    cmpl-double v11, v9, v11

    if-gtz v11, :cond_2

    invoke-static {p1}, LX96Base529;->light([D)D

    move-result-wide v8

    invoke-static {v7}, LX96Base529;->light([D)D

    move-result-wide v10

    div-double/2addr v8, v10

    aget-wide v10, v7, v4

    mul-double/2addr v10, v8

    mul-double/2addr v10, v8

    cmpg-double v12, v10, v5

    if-ltz v12, :cond_2

    if-ltz v0, :cond_1

    cmpl-double v12, v10, v1

    if-lez v12, :cond_2

    :cond_1
    move v0, v3

    move-wide v1, v10

    :cond_2
    add-int/lit8 v3, v3, 0x1

    goto :goto_0

    :cond_3
    return v0
.end method

# X96Dark483.release, after GCam's finish of the exposure was told about the reference frame: with less than nothing for "most" it plans the photo as if the frame had had so many times the light; the room not under 500's limit (faces)
.method static keep()V
    .locals 3

    sget v0, LX96Bright530;->up:F

    const/4 v1, 0x0

    sput v1, LX96Bright530;->up:F

    cmpl-float v2, v0, v1

    if-lez v2, :cond_0

    sget v1, LX96Tap500;->floor:F

    const/4 v2, 0x2

    invoke-static {v2, v1}, LX96Bright530;->put(IF)V

    neg-float v0, v0

    const/16 v2, 0x1c

    invoke-static {v2, v0}, LX96Bright530;->put(IF)V

    :cond_0
    return-void
.end method

.method private static lost(Ljava/lang/Throwable;)V
    .locals 2

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    const-string v1, "X96_530 photo as in 529: "

    invoke-virtual {v1, v0}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    return-void
.end method

.method private static off()Z
    .locals 1

    const-string v0, "x96_bright530_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    return v0
.end method

# a number of the native part (native/ae530.c, struct state)
.method private static put(IF)V
    .locals 3

    invoke-static {p1}, Ljava/lang/Float;->floatToRawIntBits(F)I

    move-result p1

    int-to-long v0, p0

    const/16 v2, 0x486

    invoke-static {v2, v0, v1, p1}, LX96Cfa187;->d(IJI)I

    return-void
.end method

# X96Soft496.y: p0 the level of the brightest 0.1 % -> what 496 is told (a higher one: it lifts less), -1: nothing to do. 496 lifts v by g x (v - 152) from 176 on, g = (245 - level) / (level - 152), 0.35 at most
.method static stretch(I)I
    .locals 6

    :try_start_0
    sget v0, LX96Calm528;->lamp:I

    if-lez v0, :cond_2

    invoke-static {}, LX96Bright530;->off()Z

    move-result v1

    if-nez v1, :cond_2

    const-string v2, "x96_lift532_off.txt"

    invoke-static {v2}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v2

    const/16 v1, 0xef

    if-eqz v2, :cond_4

    const/16 v2, 0xd7    # up to 215, as in 530

    goto :goto_2

    :cond_4
    const/16 v2, 0xc8    # 532: up to 200

    :goto_2
    if-lt p0, v2, :cond_0

    const/16 v2, 0x64

    if-lt v0, v2, :cond_1

    const/4 v1, -0x1

    goto :goto_0

    :cond_0
    const/16 v3, 0x98

    if-le p0, v3, :cond_2

    sub-int/2addr v2, p0

    int-to-float v2, v2

    sub-int v3, p0, v3

    int-to-float v3, v3

    div-float/2addr v2, v3

    const v3, 0x3eb33333    # 0.35f

    cmpl-float v3, v2, v3

    if-gez v3, :cond_2

    const/high16 v3, 0x43180000    # 152.0f

    mul-float/2addr v3, v2

    const/high16 v4, 0x43750000    # 245.0f

    add-float/2addr v3, v4

    const/high16 v4, 0x3f800000    # 1.0f

    add-float/2addr v2, v4

    div-float/2addr v3, v2

    const/high16 v4, 0x3f000000    # 0.5f

    add-float/2addr v3, v4

    float-to-int v2, v3

    invoke-static {v1, v2}, Ljava/lang/Math;->min(II)I

    move-result v1

    invoke-static {v1, p0}, Ljava/lang/Math;->max(II)I

    move-result v1

    :cond_1
    sub-int/2addr v1, p0

    mul-int/2addr v1, v0

    div-int/lit8 v1, v1, 0x64

    add-int/2addr v1, p0

    :goto_0
    sget-object v2, Ljava/util/Locale;->US:Ljava/util/Locale;

    invoke-static {p0}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v3

    filled-new-array {v3}, [Ljava/lang/Object;

    move-result-object v3

    if-gez v1, :cond_3

    const-string v4, "X96_532 a room under lamps: highlights (brightest 0.1 %% at %d of 255) are not lifted (off: x96_lift532_off.txt)"

    goto :goto_1

    :cond_3
    const-string v4, "X96_532 a room under lamps: highlights (brightest 0.1 %% at %d of 255) are lifted less (off: x96_lift532_off.txt)"

    :goto_1
    invoke-static {v2, v4, v3}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v2

    invoke-static {v2}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return v1

    :catchall_0
    move-exception v0

    invoke-static {v0}, LX96Bright530;->lost(Ljava/lang/Throwable;)V

    :cond_2
    return p0
.end method
