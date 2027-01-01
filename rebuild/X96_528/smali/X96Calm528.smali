.class final LX96Calm528;
.super Ljava/lang/Object;


# X96_528: rooms under lamps look calmer (50 MP, photo mode, SR, GR3 and GR1). Owner, 31 Dec 23:06: Ray's photo of the gnome looks more natural; 23:23: build it like number 2 of the picture (light left alone, no extra
# sharpening). lamp: how much of that this photo gets, 0 .. 100, found at the press of the shutter by the colour of the light (as in 526) and the distance in focus: a room, not the street at night.
#  1. glitter: GR1 lays the photo on a darker frame when more than 0.02 % of the picture is over white (483), and everything was evened out for it. Now only for a lamp: a lamp is many times over white, glitter and bright hair less than
#     twice. Then the white of the photo is GCam's own too (free: 469's switch stays off).
#  2. the room is planned at most 1.35 times over the white, but not more than 1.27 times darker, when no lamp is in the picture (native/ae528.c, x484.calm).
#  3. 85 mm: no extra sharpening (native/fin528.c).
# By day, outdoors, and with a lamp in the picture: 527. Off: x96_calm528_off.txt


# static fields
.field private static armed:Z

.field static volatile free:Z

.field static volatile lamp:I


# direct methods
.method private constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

# what lens() gave, without it: 1 the 85 mm, 0 the 14 mm, -1 none
.method static back(I)I
    .locals 1

    if-ltz p0, :cond_0

    and-int/lit16 p0, p0, 0xff

    :cond_0
    return p0
.end method

# X96Dark483.few: GCam plans a dark frame itself, but hardly anything is blown in the viewfinder
.method static few()V
    .locals 2

    sget v0, LX96Calm528;->lamp:I

    const/16 v1, 0x32

    if-lt v0, v1, :cond_0

    const/4 v0, 0x1

    sput-boolean v0, LX96Calm528;->free:Z

    :cond_0
    return-void
.end method

# X96Dark483.choose: p1 the shares over the white of 1/1, about 1/2, .. of the light, summed over p2 frames; p3 the darkest kind there is; p4 outdoors by day. true: nothing there is a lamp, a regular frame is the reference
.method static glitter(Ljava/lang/StringBuilder;[DIIZ)Z
    .locals 6

    const/4 v0, 0x0

    sput-boolean v0, LX96Calm528;->free:Z

    if-nez p4, :cond_0

    if-lez p2, :cond_0

    if-lez p3, :cond_0

    sget v1, LX96Calm528;->lamp:I

    const/16 v2, 0x32

    if-lt v1, v2, :cond_0

    int-to-double v1, p2

    const-wide v3, 0x3f50624dd2f1a9fcL    # 0.001

    mul-double/2addr v3, v1

    aget-wide p3, p1, v0

    cmpg-double v5, p3, v3

    if-gtz v5, :cond_0

    const/4 v5, 0x1

    aget-wide v3, p1, v5

    const-wide p1, 0x3eff75104d551d69L    # 3.0E-5

    mul-double/2addr p1, v1

    cmpg-double v0, v3, p1

    if-gtz v0, :cond_1

    sput-boolean v5, LX96Calm528;->free:Z

    const-string p1, "; X96_528 no lamp in it, glitter at most"

    invoke-virtual {p0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    return v5

    :cond_0
    return v0

    :cond_1
    const/4 v0, 0x0

    return v0
.end method

# X96Fine507.go: the lens for the detail step, from bit 8 on how much less of it
.method static lens(I)I
    .locals 2

    const/4 v0, 0x1

    if-ne p0, v0, :cond_0

    sget v0, LX96Calm528;->lamp:I

    if-lez v0, :cond_0

    shl-int/lit8 v1, v0, 0x8

    or-int/2addr p0, v1

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1}, Ljava/lang/StringBuilder;-><init>()V

    const-string v0, "X96_528 85 mm, a room under lamps: that much less extra sharpening: "

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    shr-int/lit8 v0, p0, 0x8

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " %"

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_0
    return p0
.end method

# p0: red / blue of the light, 0 not known: lamps under 0.80, none over 0.92. p2: 1 / distance in m, -1 not known: a room up to 7 m, none from 11 m on
.method static much(DD)I
    .locals 6

    const-wide v0, 0x3fed70a3d70a3d71L    # 0.92

    sub-double/2addr v0, p0

    const-wide v2, 0x3fbeb851eb851eb8L    # 0.12

    div-double/2addr v0, v2

    invoke-static {v0, v1}, LX96Calm528;->part(D)D

    move-result-wide v0

    const-wide/16 v2, 0x0

    cmpl-double v4, p0, v2

    if-lez v4, :cond_0

    const-wide v4, 0x3fb745d1745d1746L    # 1 / 11

    sub-double/2addr p2, v4

    const-wide v4, 0x3faa98ef606a63bcL    # 1 / 7 - 1 / 11

    div-double/2addr p2, v4

    invoke-static {p2, p3}, LX96Calm528;->part(D)D

    move-result-wide v2

    :cond_0
    mul-double/2addr v0, v2

    const-wide/high16 v2, 0x4059000000000000L    # 100

    mul-double/2addr v0, v2

    invoke-static {v0, v1}, Ljava/lang/Math;->round(D)J

    move-result-wide v0

    long-to-int v0, v0

    return v0
.end method

.method private static part(D)D
    .locals 2

    const-wide/high16 v0, 0x3ff0000000000000L

    invoke-static {v0, v1, p0, p1}, Ljava/lang/Math;->min(DD)D

    move-result-wide p0

    const-wide/16 v0, 0x0

    invoke-static {v0, v1, p0, p1}, Ljava/lang/Math;->max(DD)D

    move-result-wide p0

    return-wide p0
.end method

# acquire.apply("acquire"): the shutter was pressed
.method static press()V
    .locals 10

    const/4 v0, 0x0

    sput-boolean v0, LX96Calm528;->free:Z

    move v1, v0

    :try_start_0
    invoke-static {}, Lacquire;->on()Z

    move-result v2

    if-eqz v2, :cond_2

    sget v2, Lmod/what_now;->GetMode:I

    const/4 v3, 0x1

    if-eqz v2, :cond_0

    if-eq v2, v3, :cond_0

    const/4 v3, 0x7

    if-ne v2, v3, :cond_2

    :cond_0
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v2

    const-string v3, "X96MANUALNS"

    invoke-virtual {v2, v3}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    if-nez v2, :cond_2

    invoke-static {}, Lacquire;->vt468()J

    move-result-wide v2

    const-wide/32 v4, 0x59682f00    # over 1.5 ms x ISO 1000 it is no daylight, as in X96Dark483

    cmp-long v2, v2, v4

    if-lez v2, :cond_2

    const-string v2, "x96_calm528_off.txt"

    invoke-static {v2}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v2

    if-nez v2, :cond_2

    invoke-static {}, LX96Sky505;->ratio()D

    move-result-wide v2

    invoke-static {}, LX96Corner502;->lens()Ljava/lang/String;

    move-result-object v4

    invoke-static {v4}, LX96Sky505;->focus(Ljava/lang/String;)D

    move-result-wide v4

    invoke-static {v2, v3, v4, v5}, LX96Calm528;->much(DD)I

    move-result v1

    if-lez v1, :cond_2

    sget-object v6, Ljava/util/Locale;->US:Ljava/util/Locale;

    invoke-static {v2, v3}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v7

    invoke-static {v4, v5}, LX96Corner502;->far(D)Ljava/lang/String;

    move-result-object v8

    invoke-static {v1}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v9

    filled-new-array {v7, v8, v9}, [Ljava/lang/Object;

    move-result-object v7

    const-string v8, "X96_528 a room under lamps (red / blue %.2f, focus %s): calmer look %d %% (off: x96_calm528_off.txt)"

    invoke-static {v6, v8, v7}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v6

    invoke-static {v6}, Lacquire;->lg(Ljava/lang/String;)V

    invoke-static {}, LX96Dark483;->hook()Z

    move-result v2

    if-eqz v2, :cond_3

    :cond_1
    int-to-float v2, v1

    const v3, 0x3c23d70a    # 0.01f

    mul-float/2addr v2, v3

    const/16 v3, 0x19

    invoke-static {v3, v2}, LX96Calm528;->put(IF)V

    if-lez v1, :cond_4

    const/4 v0, 0x1

    :cond_4
    sput-boolean v0, LX96Calm528;->armed:Z

    goto :goto_0

    :cond_2
    move v1, v0

    sget-boolean v2, LX96Calm528;->armed:Z

    if-nez v2, :cond_1
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :cond_3
    :goto_0
    sput v1, LX96Calm528;->lamp:I

    return-void

    :catchall_0
    move-exception v2

    const/4 v1, 0x0

    sput v1, LX96Calm528;->lamp:I

    invoke-static {v2}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v2

    const-string v0, "X96_528 photo as in 527: "

    invoke-virtual {v0, v2}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    return-void
.end method

# a number of the native part (native/ae528.c, struct state)
.method private static put(IF)V
    .locals 3

    invoke-static {p1}, Ljava/lang/Float;->floatToRawIntBits(F)I

    move-result p1

    int-to-long v0, p0

    const/16 v2, 0x486

    invoke-static {v2, v0, v1, p1}, LX96Cfa187;->d(IJI)I

    return-void
.end method

.method private static state(I)F
    .locals 4

    int-to-long v0, p0

    const/16 v2, 0x485

    const/4 v3, 0x0

    invoke-static {v2, v0, v1, v3}, LX96Cfa187;->d(IJI)I

    move-result v0

    invoke-static {v0}, Ljava/lang/Float;->intBitsToFloat(I)F

    move-result v0

    return v0
.end method

# X96Soft496.y: a photo is finished. Was its room planned darker?
.method static tell()V
    .locals 6

    :try_start_0
    const/16 v0, 0x1e

    invoke-static {v0}, LX96Calm528;->state(I)F

    move-result v1

    const/4 v2, 0x0

    cmpg-float v3, v1, v2

    if-gez v3, :cond_0

    invoke-static {v0, v2}, LX96Calm528;->put(IF)V

    const/16 v0, 0x1f

    invoke-static {v0}, LX96Calm528;->state(I)F

    move-result v3

    neg-float v1, v1

    mul-float v4, v1, v3

    sget-object v0, Ljava/util/Locale;->US:Ljava/util/Locale;

    invoke-static {v1}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v1

    invoke-static {v3}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v2

    invoke-static {v4}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v3

    filled-new-array {v1, v2, v3}, [Ljava/lang/Object;

    move-result-object v1

    const-string v2, "X96_528 no lamp in the picture: room planned %.2f times darker, %.2f times the white of the photo instead of %.2f"

    invoke-static {v0, v2, v1}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :catchall_0
    :cond_0
    return-void
.end method
