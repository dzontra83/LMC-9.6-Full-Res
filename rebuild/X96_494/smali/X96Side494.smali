.class public final LX96Side494;
.super Ljava/lang/Object;
.source "X96Side494.java"


# annotations
.annotation system Ldalvik/annotation/MemberClasses;
    value = {
        LX96Side494$Own;
    }
.end annotation


# static fields
.field static final OFF:Ljava/lang/String; = "x96_side494_off.txt"

.field private static final listed:Ljava/lang/ThreadLocal;
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "Ljava/lang/ThreadLocal<",
            "Ljava/lang/Object;",
            ">;"
        }
    .end annotation
.end field

.field private static off:Ljava/lang/Boolean;

.field private static volatile opened:Ljava/lang/String;

.field private static final own:Ljava/lang/ThreadLocal;
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "Ljava/lang/ThreadLocal<",
            "LX96Side494$Own;",
            ">;"
        }
    .end annotation
.end field

.field private static final sides:Ljava/util/concurrent/ConcurrentHashMap;
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "Ljava/util/concurrent/ConcurrentHashMap<",
            "Ljava/lang/String;",
            "Ljava/lang/Integer;",
            ">;"
        }
    .end annotation
.end field


# direct methods
.method static constructor <clinit>()V
    .locals 1

    new-instance v0, Ljava/lang/ThreadLocal;

    invoke-direct {v0}, Ljava/lang/ThreadLocal;-><init>()V

    sput-object v0, LX96Side494;->own:Ljava/lang/ThreadLocal;

    new-instance v0, Ljava/lang/ThreadLocal;

    invoke-direct {v0}, Ljava/lang/ThreadLocal;-><init>()V

    sput-object v0, LX96Side494;->listed:Ljava/lang/ThreadLocal;

    new-instance v0, Ljava/util/concurrent/ConcurrentHashMap;

    invoke-direct {v0}, Ljava/util/concurrent/ConcurrentHashMap;-><init>()V

    sput-object v0, LX96Side494;->sides:Ljava/util/concurrent/ConcurrentHashMap;

    return-void
.end method

.method public constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method public static again()V
    .locals 1

    invoke-static {}, LX96Side494;->off()Z

    move-result v0

    if-nez v0, :cond_1

    sget-object v0, LX96Side494;->own:Ljava/lang/ThreadLocal;

    invoke-virtual {v0}, Ljava/lang/ThreadLocal;->get()Ljava/lang/Object;

    move-result-object v0

    if-eqz v0, :cond_0

    goto :goto_0

    :cond_0
    const-string v0, "camera keys"

    invoke-static {v0}, LX96Side494;->right(Ljava/lang/String;)V

    :cond_1
    :goto_0
    return-void
.end method

.method public static back()Ljava/lang/String;
    .locals 2

    sget-object v0, LX96Side494;->own:Ljava/lang/ThreadLocal;

    invoke-virtual {v0}, Ljava/lang/ThreadLocal;->get()Ljava/lang/Object;

    move-result-object v0

    check-cast v0, LX96Side494$Own;

    if-eqz v0, :cond_0

    iget-object v1, v0, LX96Side494$Own;->suffix:Ljava/lang/String;

    if-eqz v1, :cond_0

    iget-object v0, v0, LX96Side494$Own;->suffix:Ljava/lang/String;

    return-object v0

    :cond_0
    sget-object v0, Lmod/lens/LensValue;->suffix_back:Ljava/lang/String;

    return-object v0
.end method

.method public static begin(Lpnu;)V
    .locals 4

    invoke-static {}, LX96Side494;->off()Z

    move-result v0

    if-nez v0, :cond_0

    sget-object v0, LX96Side494;->own:Ljava/lang/ThreadLocal;

    new-instance v1, LX96Side494$Own;

    invoke-static {p0}, LX96Side494;->facing(Lpnu;)I

    move-result p0

    invoke-virtual {v0}, Ljava/lang/ThreadLocal;->get()Ljava/lang/Object;

    move-result-object v2

    check-cast v2, LX96Side494$Own;

    const/4 v3, 0x1

    invoke-direct {v1, p0, v3, v2}, LX96Side494$Own;-><init>(IZLX96Side494$Own;)V

    invoke-virtual {v0, v1}, Ljava/lang/ThreadLocal;->set(Ljava/lang/Object;)V

    :cond_0
    return-void
.end method

.method public static data(Lpnu;)Z
    .locals 5

    sget-object v0, LX96Side494;->listed:Ljava/lang/ThreadLocal;

    invoke-virtual {v0}, Ljava/lang/ThreadLocal;->get()Ljava/lang/Object;

    move-result-object v1

    const/4 v2, 0x0

    const/4 v3, 0x1

    if-ne v1, p0, :cond_0

    move v1, v3

    goto :goto_0

    :cond_0
    move v1, v2

    :goto_0
    invoke-virtual {v0}, Ljava/lang/ThreadLocal;->remove()V

    invoke-static {}, LX96Side494;->off()Z

    move-result v0

    if-eqz v0, :cond_1

    return v3

    :cond_1
    invoke-static {p0}, LX96Side494;->facing(Lpnu;)I

    move-result p0

    if-eqz v1, :cond_3

    sget v0, Lmod/Fix/base;->sCam:I

    if-eq p0, v0, :cond_3

    if-nez p0, :cond_2

    const-string p0, "rear"

    goto :goto_1

    :cond_2
    const-string p0, "front"

    :goto_1
    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "start list: settings of the "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, " side left out, the other one is in use"

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Side494;->say(Ljava/lang/String;)V

    return v2

    :cond_3
    sget-object v0, LX96Side494;->own:Ljava/lang/ThreadLocal;

    new-instance v2, LX96Side494$Own;

    invoke-virtual {v0}, Ljava/lang/ThreadLocal;->get()Ljava/lang/Object;

    move-result-object v4

    check-cast v4, LX96Side494$Own;

    invoke-direct {v2, p0, v1, v4}, LX96Side494$Own;-><init>(IZLX96Side494$Own;)V

    invoke-virtual {v0, v2}, Ljava/lang/ThreadLocal;->set(Ljava/lang/Object;)V

    return v3
.end method

.method public static done()V
    .locals 3

    sget-object v0, LX96Side494;->own:Ljava/lang/ThreadLocal;

    invoke-virtual {v0}, Ljava/lang/ThreadLocal;->get()Ljava/lang/Object;

    move-result-object v1

    check-cast v1, LX96Side494$Own;

    if-nez v1, :cond_0

    goto :goto_0

    :cond_0
    invoke-static {}, LX96Side494;->end()V

    iget-boolean v2, v1, LX96Side494$Own;->list:Z

    if-nez v2, :cond_1

    invoke-virtual {v0}, Ljava/lang/ThreadLocal;->get()Ljava/lang/Object;

    move-result-object v0

    if-nez v0, :cond_1

    iget v0, v1, LX96Side494$Own;->side:I

    sput v0, Lmod/Fix/base;->sCam:I

    :cond_1
    :goto_0
    return-void
.end method

.method public static end()V
    .locals 3

    sget-object v0, LX96Side494;->own:Ljava/lang/ThreadLocal;

    invoke-virtual {v0}, Ljava/lang/ThreadLocal;->get()Ljava/lang/Object;

    move-result-object v1

    check-cast v1, LX96Side494$Own;

    if-nez v1, :cond_0

    return-void

    :cond_0
    iget-object v2, v1, LX96Side494$Own;->outer:LX96Side494$Own;

    if-nez v2, :cond_1

    invoke-virtual {v0}, Ljava/lang/ThreadLocal;->remove()V

    return-void

    :cond_1
    iget-object v1, v1, LX96Side494$Own;->outer:LX96Side494$Own;

    invoke-virtual {v0, v1}, Ljava/lang/ThreadLocal;->set(Ljava/lang/Object;)V

    return-void
.end method

.method private static facing(Lpnu;)I
    .locals 2

    sget-object v0, Landroid/hardware/camera2/CameraCharacteristics;->LENS_FACING:Landroid/hardware/camera2/CameraCharacteristics$Key;

    invoke-interface {p0, v0}, Lpnu;->o(Landroid/hardware/camera2/CameraCharacteristics$Key;)Ljava/lang/Object;

    move-result-object p0

    instance-of v0, p0, Ljava/lang/Integer;

    const/4 v1, 0x1

    if-eqz v0, :cond_0

    check-cast p0, Ljava/lang/Integer;

    invoke-virtual {p0}, Ljava/lang/Integer;->intValue()I

    move-result p0

    if-ne p0, v1, :cond_0

    const/4 p0, 0x0

    return p0

    :cond_0
    return v1
.end method

.method public static list(Ljava/lang/Object;)V
    .locals 1

    sget-object v0, LX96Side494;->listed:Ljava/lang/ThreadLocal;

    invoke-virtual {v0, p0}, Ljava/lang/ThreadLocal;->set(Ljava/lang/Object;)V

    return-void
.end method

.method private static off()Z
    .locals 1

    sget-object v0, LX96Side494;->off:Ljava/lang/Boolean;

    if-nez v0, :cond_0

    const-string v0, "x96_side494_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    invoke-static {v0}, Ljava/lang/Boolean;->valueOf(Z)Ljava/lang/Boolean;

    move-result-object v0

    sput-object v0, LX96Side494;->off:Ljava/lang/Boolean;

    :cond_0
    invoke-virtual {v0}, Ljava/lang/Boolean;->booleanValue()Z

    move-result v0

    return v0
.end method

.method public static open(Ljava/lang/Object;)V
    .locals 1

    invoke-static {}, LX96Side494;->off()Z

    move-result v0

    if-eqz v0, :cond_0

    return-void

    :cond_0
    if-nez p0, :cond_1

    const/4 p0, 0x0

    goto :goto_0

    :cond_1
    invoke-virtual {p0}, Ljava/lang/Object;->toString()Ljava/lang/String;

    move-result-object p0

    :goto_0
    sput-object p0, LX96Side494;->opened:Ljava/lang/String;

    const-string p0, "opens"

    invoke-static {p0}, LX96Side494;->right(Ljava/lang/String;)V

    return-void
.end method

.method private static right(Ljava/lang/String;)V
    .locals 4

    sget-object v0, LX96Side494;->opened:Ljava/lang/String;

    if-nez v0, :cond_0

    const/4 v1, 0x0

    goto :goto_0

    :cond_0
    sget-object v1, LX96Side494;->sides:Ljava/util/concurrent/ConcurrentHashMap;

    invoke-virtual {v1, v0}, Ljava/util/concurrent/ConcurrentHashMap;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    check-cast v1, Ljava/lang/Integer;

    :goto_0
    if-eqz v1, :cond_3

    invoke-virtual {v1}, Ljava/lang/Integer;->intValue()I

    move-result v2

    sget v3, Lmod/Fix/base;->sCam:I

    if-ne v2, v3, :cond_1

    goto :goto_2

    :cond_1
    invoke-virtual {v1}, Ljava/lang/Integer;->intValue()I

    move-result v2

    sput v2, Lmod/Fix/base;->sCam:I

    invoke-virtual {v1}, Ljava/lang/Integer;->intValue()I

    move-result v1

    if-nez v1, :cond_2

    const-string v1, "front"

    goto :goto_1

    :cond_2
    const-string v1, "rear"

    :goto_1
    new-instance v2, Ljava/lang/StringBuilder;

    const-string v3, "camera "

    invoke-direct {v2, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, ", "

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, ": switch stood on "

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, ", put right"

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Side494;->say(Ljava/lang/String;)V

    :cond_3
    :goto_2
    return-void
.end method

.method private static say(Ljava/lang/String;)V
    .locals 2

    const-string v0, "X96_494 "

    :try_start_0
    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :catchall_0
    return-void
.end method

.method public static set(Ljava/lang/Object;I)V
    .locals 2

    instance-of v0, p0, Lpnt;

    if-eqz v0, :cond_0

    check-cast p0, Lpnt;

    iget-object p0, p0, Lpnt;->a:Lpnx;

    if-eqz p0, :cond_0

    iget-object v0, p0, Lpnx;->a:Ljava/lang/String;

    if-eqz v0, :cond_0

    sget-object v0, LX96Side494;->sides:Ljava/util/concurrent/ConcurrentHashMap;

    iget-object p0, p0, Lpnx;->a:Ljava/lang/String;

    invoke-static {p1}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v1

    invoke-virtual {v0, p0, v1}, Ljava/util/concurrent/ConcurrentHashMap;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    :cond_0
    sget-object p0, LX96Side494;->own:Ljava/lang/ThreadLocal;

    invoke-virtual {p0}, Ljava/lang/ThreadLocal;->get()Ljava/lang/Object;

    move-result-object p0

    if-nez p0, :cond_1

    sput p1, Lmod/Fix/base;->sCam:I

    :cond_1
    return-void
.end method

.method public static side()I
    .locals 1

    sget-object v0, LX96Side494;->own:Ljava/lang/ThreadLocal;

    invoke-virtual {v0}, Ljava/lang/ThreadLocal;->get()Ljava/lang/Object;

    move-result-object v0

    check-cast v0, LX96Side494$Own;

    if-eqz v0, :cond_0

    iget v0, v0, LX96Side494$Own;->side:I

    return v0

    :cond_0
    sget v0, Lmod/Fix/base;->sCam:I

    return v0
.end method

.method public static suffix(Ljava/lang/String;)V
    .locals 3

    sget-object v0, LX96Side494;->own:Ljava/lang/ThreadLocal;

    invoke-virtual {v0}, Ljava/lang/ThreadLocal;->get()Ljava/lang/Object;

    move-result-object v0

    check-cast v0, LX96Side494$Own;

    if-eqz v0, :cond_0

    iput-object p0, v0, LX96Side494$Own;->suffix:Ljava/lang/String;

    return-void

    :cond_0
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v1, "X96SB448D"

    invoke-virtual {v0, v1}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    if-nez v2, :cond_2

    sget-object v2, Lmod/lens/LensValue;->suffix_back:Ljava/lang/String;

    if-nez v2, :cond_1

    const-string v2, "X96NULL448D"

    goto :goto_0

    :cond_1
    sget-object v2, Lmod/lens/LensValue;->suffix_back:Ljava/lang/String;

    :goto_0
    invoke-virtual {v0, v1, v2}, Ljava/util/Properties;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    :cond_2
    sput-object p0, Lmod/lens/LensValue;->suffix_back:Ljava/lang/String;

    return-void
.end method
