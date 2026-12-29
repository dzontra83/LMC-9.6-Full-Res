.class public final LX96Ev504;
.super Ljava/lang/Object;
.source "X96Ev504.java"

# interfaces
.implements Ljava/lang/Runnable;


# static fields
.field private static final BEGIN:I = 0x2

.field private static final END:I = 0x3

.field private static final LATE:I = 0x5

.field private static final NONE:I = 0x4

.field private static final OFF:Ljava/lang/String; = "x96_tapev504_off.txt"

.field private static final PRESS:I = 0x1

.field private static final SHOW:J = 0xfa0L

.field private static final TAP:I = 0x0

.field private static final TICK:I = 0x6

.field private static at:Ljava/lang/Object;

.field private static volatile bar:Ljsd;

.field private static first:Ljava/lang/Object;

.field private static last:J

.field private static volatile main:Landroid/os/Handler;

.field private static mode:Ljava/lang/Object;

.field private static on:Z

.field private static ours:Z

.field private static press:J

.field private static seen:Ljava/lang/Object;

.field private static shot:Ljava/lang/Object;

.field private static tap:J

.field private static ticks:Z

.field private static volatile ui:Ljava/lang/ref/WeakReference;
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "Ljava/lang/ref/WeakReference<",
            "Ljrw;",
            ">;"
        }
    .end annotation
.end field


# instance fields
.field private final arg:Ljava/lang/Object;

.field private final what:I


# direct methods
.method private constructor <init>(ILjava/lang/Object;)V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput p1, p0, LX96Ev504;->what:I

    iput-object p2, p0, LX96Ev504;->arg:Ljava/lang/Object;

    return-void
.end method

.method public static begin(Ljava/lang/Object;)V
    .locals 3

    :try_start_0
    sget-object v0, LX96Ev504;->bar:Ljsd;

    if-eqz v0, :cond_0

    const/4 v0, 0x2

    const-wide/16 v1, 0x0

    invoke-static {v0, p0, v1, v2}, LX96Ev504;->post(ILjava/lang/Object;J)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "X96_504 begin: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_0
    return-void
.end method

.method private static clock()V
    .locals 4

    sget-boolean v0, LX96Ev504;->ticks:Z

    if-nez v0, :cond_0

    const/4 v0, 0x1

    sput-boolean v0, LX96Ev504;->ticks:Z

    const/4 v0, 0x0

    const-wide/16 v1, 0x1f4

    const/4 v3, 0x6

    invoke-static {v3, v0, v1, v2}, LX96Ev504;->post(ILjava/lang/Object;J)V

    :cond_0
    return-void
.end method

.method private static done(Ljrw;JLjava/lang/String;)V
    .locals 7

    sget-wide v0, LX96Ev504;->press:J

    const-wide/16 v2, 0x0

    sput-wide v2, LX96Ev504;->press:J

    const/4 v2, 0x0

    sput-object v2, LX96Ev504;->shot:Ljava/lang/Object;

    sget-object v3, LX96Ev504;->bar:Ljsd;

    if-eqz v3, :cond_0

    sget-boolean v3, LX96Ev504;->ours:Z

    if-eqz v3, :cond_0

    sget-object v3, LX96Ev504;->bar:Ljsd;

    invoke-static {v3}, LX96Ev504;->value(Ljsd;)Ljava/lang/Object;

    move-result-object v3

    sget-object v4, LX96Ev504;->at:Ljava/lang/Object;

    invoke-static {v3, v4}, Ljava/util/Objects;->equals(Ljava/lang/Object;Ljava/lang/Object;)Z

    move-result v3

    if-eqz v3, :cond_0

    sget-object v3, LX96Ev504;->bar:Ljsd;

    iget-object v3, v3, Ljsd;->e:Ljse;

    invoke-interface {v3}, Ljse;->f()V

    const/4 v3, 0x0

    sput-boolean v3, LX96Ev504;->ours:Z

    sget-object v3, LX96Ev504;->bar:Ljsd;

    invoke-static {v3}, LX96Ev504;->value(Ljsd;)Ljava/lang/Object;

    move-result-object v3

    sput-object v3, LX96Ev504;->seen:Ljava/lang/Object;

    sput-object v3, LX96Ev504;->first:Ljava/lang/Object;

    sub-long v3, p1, v0

    new-instance v5, Ljava/lang/StringBuilder;

    const-string v6, "X96_504 "

    invoke-direct {v5, v6}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v5, p3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p3, ", "

    invoke-virtual {v5, p3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5, v3, v4}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string p3, " ms after the press: exposure back to 0"

    invoke-virtual {v5, p3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p3

    invoke-static {p3}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_0
    sget-boolean p3, LX96Ev504;->on:Z

    if-eqz p3, :cond_1

    sget-wide v3, LX96Ev504;->tap:J

    cmp-long p3, v3, v0

    if-gtz p3, :cond_1

    sget-object p3, LX96Ev504;->bar:Ljsd;

    invoke-static {p3}, LX96Ev504;->value(Ljsd;)Ljava/lang/Object;

    move-result-object p3

    invoke-static {p3}, LX96Ev504;->some(Ljava/lang/Object;)Z

    move-result p3

    if-nez p3, :cond_1

    invoke-static {p0}, LX96Ev504;->hide(Ljrw;)V

    goto :goto_0

    :cond_1
    sput-wide p1, LX96Ev504;->last:J

    :goto_0
    sput-object v2, LX96Ev504;->at:Ljava/lang/Object;

    sget-boolean p0, LX96Ev504;->on:Z

    if-nez p0, :cond_2

    sget-boolean p0, LX96Ev504;->ours:Z

    if-nez p0, :cond_2

    sput-object v2, LX96Ev504;->bar:Ljsd;

    :cond_2
    return-void
.end method

.method public static end(Ljava/lang/Object;)V
    .locals 3

    :try_start_0
    sget-object v0, LX96Ev504;->bar:Ljsd;

    if-eqz v0, :cond_0

    const/4 v0, 0x3

    const-wide/16 v1, 0x0

    invoke-static {v0, p0, v1, v2}, LX96Ev504;->post(ILjava/lang/Object;J)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "X96_504 end: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_0
    return-void
.end method

.method private static find(Ljrw;)Ljsd;
    .locals 5

    iget-object v0, p0, Ljrw;->n:Ljst;

    iget-object v0, v0, Ljst;->e:Ljtd;

    const/4 v1, 0x0

    if-nez v0, :cond_0

    return-object v1

    :cond_0
    iget-object p0, p0, Ljrw;->d:Lryb;

    check-cast p0, Ljava/util/List;

    invoke-interface {p0}, Ljava/util/List;->iterator()Ljava/util/Iterator;

    move-result-object p0

    :cond_1
    invoke-interface {p0}, Ljava/util/Iterator;->hasNext()Z

    move-result v2

    if-eqz v2, :cond_4

    invoke-interface {p0}, Ljava/util/Iterator;->next()Ljava/lang/Object;

    move-result-object v2

    check-cast v2, Ljsd;

    invoke-virtual {v2}, Ljsd;->c()Ljsc;

    move-result-object v3

    invoke-virtual {v3}, Ljsc;->name()Ljava/lang/String;

    move-result-object v3

    const-string v4, "EXPOSURE"

    invoke-virtual {v3, v4}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v4

    if-eqz v4, :cond_2

    iget-object v4, v2, Ljsd;->e:Ljse;

    instance-of v4, v4, Ljsl;

    if-nez v4, :cond_3

    :cond_2
    const-string v4, "BRIGHTNESS"

    invoke-virtual {v3, v4}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v3

    if-eqz v3, :cond_1

    iget-object v3, v2, Ljsd;->e:Ljse;

    instance-of v3, v3, Ljsi;

    if-eqz v3, :cond_1

    :cond_3
    iget-object v3, v0, Ljtd;->d:Ljava/util/Set;

    invoke-virtual {v2}, Ljsd;->b()Ljsb;

    move-result-object v4

    invoke-interface {v3, v4}, Ljava/util/Set;->contains(Ljava/lang/Object;)Z

    move-result v3

    if-eqz v3, :cond_1

    return-object v2

    :cond_4
    return-object v1
.end method

.method private static hide(Ljrw;)V
    .locals 2

    const/4 v0, 0x0

    sput-boolean v0, LX96Ev504;->on:Z

    iget-object v0, p0, Ljrw;->i:Loyn;

    invoke-interface {v0}, Loyn;->cM()Ljava/lang/Object;

    move-result-object v0

    check-cast v0, Lj$/util/Optional;

    invoke-virtual {v0}, Lj$/util/Optional;->isPresent()Z

    move-result v1

    if-eqz v1, :cond_0

    invoke-virtual {v0}, Lj$/util/Optional;->get()Ljava/lang/Object;

    move-result-object v0

    sget-object v1, LX96Ev504;->bar:Ljsd;

    invoke-virtual {v1}, Ljsd;->c()Ljsc;

    move-result-object v1

    if-ne v0, v1, :cond_0

    invoke-virtual {p0}, Ljrw;->p()V

    :cond_0
    return-void
.end method

.method public static panel(Ljrw;)V
    .locals 2

    :try_start_0
    sget-boolean v0, LX96Ev504;->on:Z

    if-eqz v0, :cond_0

    invoke-static {}, LX96Ev504;->set()V

    invoke-static {p0}, LX96Ev504;->hide(Ljrw;)V

    :cond_0
    sget-boolean p0, LX96Ev504;->ours:Z

    if-nez p0, :cond_1

    const/4 p0, 0x0

    sput-object p0, LX96Ev504;->bar:Ljsd;
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p0

    const/4 v0, 0x0

    sput-boolean v0, LX96Ev504;->on:Z

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "X96_504 panel: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_1
    return-void
.end method

.method private static photo(Ljava/lang/Object;)Z
    .locals 1

    instance-of v0, p0, Ljava/lang/Enum;

    if-eqz v0, :cond_0

    check-cast p0, Ljava/lang/Enum;

    invoke-virtual {p0}, Ljava/lang/Enum;->name()Ljava/lang/String;

    move-result-object p0

    goto :goto_0

    :cond_0
    const-string p0, ""

    :goto_0
    const-string v0, "PHOTO"

    invoke-virtual {p0, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-nez v0, :cond_2

    const-string v0, "PORTRAIT"

    invoke-virtual {p0, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-nez v0, :cond_2

    const-string v0, "NIGHT_SIGHT"

    invoke-virtual {p0, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-nez v0, :cond_2

    const-string v0, "IMAGE_INTENT"

    invoke-virtual {p0, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-nez v0, :cond_2

    const-string v0, "LANDSCAPE"

    invoke-virtual {p0, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result p0

    if-eqz p0, :cond_1

    goto :goto_1

    :cond_1
    const/4 p0, 0x0

    return p0

    :cond_2
    :goto_1
    const/4 p0, 0x1

    return p0
.end method

.method private static post(ILjava/lang/Object;J)V
    .locals 2

    sget-object v0, LX96Ev504;->main:Landroid/os/Handler;

    if-nez v0, :cond_0

    new-instance v0, Landroid/os/Handler;

    invoke-static {}, Landroid/os/Looper;->getMainLooper()Landroid/os/Looper;

    move-result-object v1

    invoke-direct {v0, v1}, Landroid/os/Handler;-><init>(Landroid/os/Looper;)V

    sput-object v0, LX96Ev504;->main:Landroid/os/Handler;

    :cond_0
    new-instance v1, LX96Ev504;

    invoke-direct {v1, p0, p1}, LX96Ev504;-><init>(ILjava/lang/Object;)V

    invoke-virtual {v0, v1, p2, p3}, Landroid/os/Handler;->postDelayed(Ljava/lang/Runnable;J)Z

    return-void
.end method

.method static press()V
    .locals 4

    :try_start_0
    sget-object v0, LX96Ev504;->bar:Ljsd;

    if-eqz v0, :cond_0

    const/4 v0, 0x0

    const-wide/16 v1, 0x0

    const/4 v3, 0x1

    invoke-static {v3, v0, v1, v2}, LX96Ev504;->post(ILjava/lang/Object;J)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "X96_504 press: "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_0
    return-void
.end method

.method private static set()V
    .locals 2

    sget-object v0, LX96Ev504;->bar:Ljsd;

    invoke-static {v0}, LX96Ev504;->value(Ljsd;)Ljava/lang/Object;

    move-result-object v0

    if-eqz v0, :cond_1

    sget-boolean v1, LX96Ev504;->ours:Z

    if-nez v1, :cond_0

    sget-object v1, LX96Ev504;->first:Ljava/lang/Object;

    invoke-static {v0, v1}, Ljava/util/Objects;->equals(Ljava/lang/Object;Ljava/lang/Object;)Z

    move-result v0

    if-nez v0, :cond_1

    :cond_0
    const/4 v0, 0x1

    goto :goto_0

    :cond_1
    const/4 v0, 0x0

    :goto_0
    sput-boolean v0, LX96Ev504;->ours:Z

    return-void
.end method

.method private static some(Ljava/lang/Object;)Z
    .locals 3

    instance-of v0, p0, Ljava/lang/Integer;

    const/4 v1, 0x1

    const/4 v2, 0x0

    if-eqz v0, :cond_1

    check-cast p0, Ljava/lang/Integer;

    invoke-virtual {p0}, Ljava/lang/Integer;->intValue()I

    move-result p0

    if-eqz p0, :cond_0

    return v1

    :cond_0
    return v2

    :cond_1
    if-eqz p0, :cond_2

    return v1

    :cond_2
    return v2
.end method

.method private static state(Ljsd;)Ljry;
    .locals 1

    iget-object v0, p0, Ljsd;->e:Ljse;

    instance-of v0, v0, Ljsl;

    iget-object p0, p0, Ljsd;->e:Ljse;

    if-eqz v0, :cond_0

    check-cast p0, Ljsl;

    iget-object p0, p0, Ljsl;->i:Loyn;

    goto :goto_0

    :cond_0
    check-cast p0, Ljsi;

    iget-object p0, p0, Ljsi;->k:Loyn;

    :goto_0
    invoke-interface {p0}, Loyn;->cM()Ljava/lang/Object;

    move-result-object p0

    check-cast p0, Ljry;

    return-object p0
.end method

.method public static tap()V
    .locals 4

    :try_start_0
    const-string v0, "x96_tapev504_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    if-nez v0, :cond_0

    const/4 v0, 0x0

    const-wide/16 v1, 0x0

    const/4 v3, 0x0

    invoke-static {v3, v0, v1, v2}, LX96Ev504;->post(ILjava/lang/Object;J)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "X96_504 tap: "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_0
    return-void
.end method

.method private static tapped(Ljrw;J)V
    .locals 4

    invoke-virtual {p0}, Ljrw;->D()Z

    move-result v0

    if-nez v0, :cond_6

    invoke-virtual {p0}, Ljrw;->C()Z

    move-result v0

    if-nez v0, :cond_0

    goto/16 :goto_0

    :cond_0
    iget-object v0, p0, Ljrw;->i:Loyn;

    invoke-interface {v0}, Loyn;->cM()Ljava/lang/Object;

    move-result-object v0

    check-cast v0, Lj$/util/Optional;

    invoke-virtual {v0}, Lj$/util/Optional;->isPresent()Z

    move-result v1

    if-eqz v1, :cond_1

    sget-boolean p0, LX96Ev504;->on:Z

    if-eqz p0, :cond_6

    invoke-virtual {v0}, Lj$/util/Optional;->get()Ljava/lang/Object;

    move-result-object p0

    sget-object v0, LX96Ev504;->bar:Ljsd;

    invoke-virtual {v0}, Ljsd;->c()Ljsc;

    move-result-object v0

    if-ne p0, v0, :cond_6

    sput-wide p1, LX96Ev504;->tap:J

    sput-wide p1, LX96Ev504;->last:J

    return-void

    :cond_1
    invoke-static {p0}, LX96Ev504;->find(Ljrw;)Ljsd;

    move-result-object v0

    if-nez v0, :cond_2

    goto/16 :goto_0

    :cond_2
    invoke-static {v0}, LX96Ev504;->state(Ljsd;)Ljry;

    move-result-object v1

    iget-object v2, v1, Ljry;->d:Lj$/util/Optional;

    invoke-virtual {v2}, Lj$/util/Optional;->isPresent()Z

    move-result v2

    if-eqz v2, :cond_3

    iget-object v1, v1, Ljry;->e:Lj$/util/Optional;

    invoke-virtual {v1}, Lj$/util/Optional;->isPresent()Z

    move-result v1

    if-eqz v1, :cond_3

    goto :goto_0

    :cond_3
    sget-object v1, LX96Ev504;->bar:Ljsd;

    if-eqz v1, :cond_4

    invoke-static {}, LX96Ev504;->set()V

    :cond_4
    sget-boolean v1, LX96Ev504;->ours:Z

    iget-object v2, v0, Ljsd;->e:Ljse;

    invoke-interface {v2}, Ljse;->g()V

    iget-object v2, p0, Ljrw;->i:Loyn;

    invoke-virtual {v0}, Ljsd;->c()Ljsc;

    move-result-object v3

    invoke-static {v3}, Lj$/util/Optional;->of(Ljava/lang/Object;)Lj$/util/Optional;

    move-result-object v3

    invoke-interface {v2, v3}, Loyn;->a(Ljava/lang/Object;)V

    const/4 v2, 0x0

    iput-boolean v2, p0, Ljrw;->o:Z

    invoke-virtual {p0, v2}, Ljrw;->x(Z)V

    sput-object v0, LX96Ev504;->bar:Ljsd;

    const/4 v2, 0x1

    sput-boolean v2, LX96Ev504;->on:Z

    sput-wide p1, LX96Ev504;->tap:J

    sput-wide p1, LX96Ev504;->last:J

    iget-object p0, p0, Ljrw;->b:Loyd;

    invoke-interface {p0}, Loyd;->cM()Ljava/lang/Object;

    move-result-object p0

    sput-object p0, LX96Ev504;->mode:Ljava/lang/Object;

    invoke-static {v0}, LX96Ev504;->value(Ljsd;)Ljava/lang/Object;

    move-result-object p0

    sput-object p0, LX96Ev504;->seen:Ljava/lang/Object;

    if-nez v1, :cond_5

    sput-object p0, LX96Ev504;->first:Ljava/lang/Object;

    :cond_5
    invoke-virtual {v0}, Ljsd;->c()Ljsc;

    move-result-object p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    sget-object p1, LX96Ev504;->seen:Ljava/lang/Object;

    invoke-static {p1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p1

    new-instance p2, Ljava/lang/StringBuilder;

    const-string v0, "X96_504 tap: "

    invoke-direct {p2, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, " on the viewfinder, now "

    invoke-virtual {p2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p2, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    invoke-static {}, LX96Ev504;->clock()V

    :cond_6
    :goto_0
    return-void
.end method

.method private static tick(Ljrw;J)V
    .locals 6

    sget-boolean v0, LX96Ev504;->on:Z

    if-nez v0, :cond_0

    return-void

    :cond_0
    iget-object v0, p0, Ljrw;->i:Loyn;

    invoke-interface {v0}, Loyn;->cM()Ljava/lang/Object;

    move-result-object v0

    check-cast v0, Lj$/util/Optional;

    invoke-virtual {p0}, Ljrw;->D()Z

    move-result v1

    if-nez v1, :cond_5

    invoke-virtual {v0}, Lj$/util/Optional;->isPresent()Z

    move-result v1

    if-eqz v1, :cond_5

    invoke-virtual {v0}, Lj$/util/Optional;->get()Ljava/lang/Object;

    move-result-object v0

    sget-object v1, LX96Ev504;->bar:Ljsd;

    invoke-virtual {v1}, Ljsd;->c()Ljsc;

    move-result-object v1

    if-eq v0, v1, :cond_1

    goto :goto_1

    :cond_1
    sget-object v0, LX96Ev504;->bar:Ljsd;

    invoke-static {v0}, LX96Ev504;->value(Ljsd;)Ljava/lang/Object;

    move-result-object v0

    sget-object v1, LX96Ev504;->seen:Ljava/lang/Object;

    invoke-static {v0, v1}, Ljava/util/Objects;->equals(Ljava/lang/Object;Ljava/lang/Object;)Z

    move-result v1

    if-nez v1, :cond_2

    sput-object v0, LX96Ev504;->seen:Ljava/lang/Object;

    sput-wide p1, LX96Ev504;->last:J

    invoke-static {}, LX96Ev504;->set()V

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v1

    invoke-static {}, Lacquire;->vt468()J

    move-result-wide v2

    new-instance v4, Ljava/lang/StringBuilder;

    const-string v5, "X96_504 exposure "

    invoke-direct {v4, v5}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v4, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v1, ", viewfinder "

    invoke-virtual {v4, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v2, v3}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v1, " ns x ISO"

    invoke-virtual {v4, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    invoke-static {v1}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_2
    iget-object v1, p0, Ljrw;->b:Loyd;

    invoke-interface {v1}, Loyd;->cM()Ljava/lang/Object;

    move-result-object v1

    sget-object v2, LX96Ev504;->mode:Ljava/lang/Object;

    if-ne v1, v2, :cond_4

    sget-wide v1, LX96Ev504;->last:J

    sub-long/2addr p1, v1

    const-wide/16 v1, 0xfa0

    cmp-long p1, p1, v1

    if-ltz p1, :cond_3

    invoke-static {v0}, LX96Ev504;->some(Ljava/lang/Object;)Z

    move-result p1

    if-eqz p1, :cond_4

    sget-object p1, LX96Ev504;->mode:Ljava/lang/Object;

    invoke-static {p1}, LX96Ev504;->photo(Ljava/lang/Object;)Z

    move-result p1

    if-nez p1, :cond_3

    goto :goto_0

    :cond_3
    invoke-static {}, LX96Ev504;->clock()V

    return-void

    :cond_4
    :goto_0
    invoke-static {}, LX96Ev504;->set()V

    invoke-static {p0}, LX96Ev504;->hide(Ljrw;)V

    return-void

    :cond_5
    :goto_1
    invoke-static {}, LX96Ev504;->set()V

    const/4 p0, 0x0

    sput-boolean p0, LX96Ev504;->on:Z

    return-void
.end method

.method public static ui(Ljrw;)V
    .locals 2

    new-instance v0, Ljava/lang/ref/WeakReference;

    invoke-direct {v0, p0}, Ljava/lang/ref/WeakReference;-><init>(Ljava/lang/Object;)V

    sput-object v0, LX96Ev504;->ui:Ljava/lang/ref/WeakReference;

    const/4 p0, 0x0

    sput-object p0, LX96Ev504;->bar:Ljsd;

    const/4 v0, 0x0

    sput-boolean v0, LX96Ev504;->ours:Z

    sput-boolean v0, LX96Ev504;->on:Z

    sput-object p0, LX96Ev504;->shot:Ljava/lang/Object;

    sput-object p0, LX96Ev504;->at:Ljava/lang/Object;

    sput-object p0, LX96Ev504;->seen:Ljava/lang/Object;

    sput-object p0, LX96Ev504;->first:Ljava/lang/Object;

    sput-object p0, LX96Ev504;->mode:Ljava/lang/Object;

    const-wide/16 v0, 0x0

    sput-wide v0, LX96Ev504;->press:J

    return-void
.end method

.method private static value(Ljsd;)Ljava/lang/Object;
    .locals 1

    invoke-static {p0}, LX96Ev504;->state(Ljsd;)Ljry;

    move-result-object v0

    iget-object p0, p0, Ljsd;->e:Ljse;

    instance-of p0, p0, Ljsl;

    if-eqz p0, :cond_0

    iget-object p0, v0, Ljry;->g:Lj$/util/Optional;

    goto :goto_0

    :cond_0
    iget-object p0, v0, Ljry;->b:Lj$/util/Optional;

    :goto_0
    const/4 v0, 0x0

    invoke-virtual {p0, v0}, Lj$/util/Optional;->orElse(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object p0

    return-object p0
.end method


# virtual methods
.method public run()V
    .locals 12

    const-string v0, "X96_504 photo with exposure "

    const/4 v1, 0x0

    const/4 v2, 0x0

    const-wide/16 v3, 0x0

    :try_start_0
    sget-object v5, LX96Ev504;->ui:Ljava/lang/ref/WeakReference;

    if-nez v5, :cond_0

    move-object v5, v2

    goto :goto_0

    :cond_0
    invoke-virtual {v5}, Ljava/lang/ref/WeakReference;->get()Ljava/lang/Object;

    move-result-object v5

    check-cast v5, Ljrw;

    :goto_0
    if-nez v5, :cond_1

    goto/16 :goto_1

    :cond_1
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v6

    iget v8, p0, LX96Ev504;->what:I

    packed-switch v8, :pswitch_data_0

    goto/16 :goto_1

    :pswitch_0
    sput-boolean v1, LX96Ev504;->ticks:Z

    invoke-static {v5, v6, v7}, LX96Ev504;->tick(Ljrw;J)V

    return-void

    :pswitch_1
    sget-wide v8, LX96Ev504;->press:J

    iget-object v0, p0, LX96Ev504;->arg:Ljava/lang/Object;

    check-cast v0, Ljava/lang/Long;

    invoke-virtual {v0}, Ljava/lang/Long;->longValue()J

    move-result-wide v10

    cmp-long v0, v8, v10

    if-nez v0, :cond_4

    const-string v0, "no end of the photo seen"

    invoke-static {v5, v6, v7, v0}, LX96Ev504;->done(Ljrw;JLjava/lang/String;)V

    return-void

    :pswitch_2
    sget-wide v8, LX96Ev504;->press:J

    iget-object v0, p0, LX96Ev504;->arg:Ljava/lang/Object;

    check-cast v0, Ljava/lang/Long;

    invoke-virtual {v0}, Ljava/lang/Long;->longValue()J

    move-result-wide v10

    cmp-long v0, v8, v10

    if-nez v0, :cond_4

    sget-object v0, LX96Ev504;->shot:Ljava/lang/Object;

    if-nez v0, :cond_4

    const-string v0, "a photo without HDR+"

    invoke-static {v5, v6, v7, v0}, LX96Ev504;->done(Ljrw;JLjava/lang/String;)V

    return-void

    :pswitch_3
    sget-wide v8, LX96Ev504;->press:J

    cmp-long v0, v8, v3

    if-eqz v0, :cond_4

    sget-object v0, LX96Ev504;->shot:Ljava/lang/Object;

    iget-object v8, p0, LX96Ev504;->arg:Ljava/lang/Object;

    if-ne v0, v8, :cond_4

    const-string v0, "all frames are in"

    invoke-static {v5, v6, v7, v0}, LX96Ev504;->done(Ljrw;JLjava/lang/String;)V

    return-void

    :pswitch_4
    sget-wide v5, LX96Ev504;->press:J

    cmp-long v0, v5, v3

    if-eqz v0, :cond_4

    sget-object v0, LX96Ev504;->shot:Ljava/lang/Object;

    if-nez v0, :cond_4

    iget-object v0, p0, LX96Ev504;->arg:Ljava/lang/Object;

    sput-object v0, LX96Ev504;->shot:Ljava/lang/Object;

    return-void

    :pswitch_5
    sget-object v5, LX96Ev504;->bar:Ljsd;

    if-nez v5, :cond_2

    goto :goto_1

    :cond_2
    invoke-static {}, LX96Ev504;->set()V

    sget-boolean v5, LX96Ev504;->on:Z

    if-nez v5, :cond_3

    sget-boolean v5, LX96Ev504;->ours:Z

    if-nez v5, :cond_3

    goto :goto_1

    :cond_3
    sput-wide v6, LX96Ev504;->press:J

    sget-object v5, LX96Ev504;->bar:Ljsd;

    invoke-static {v5}, LX96Ev504;->value(Ljsd;)Ljava/lang/Object;

    move-result-object v5

    sput-object v5, LX96Ev504;->at:Ljava/lang/Object;

    sput-object v2, LX96Ev504;->shot:Ljava/lang/Object;

    invoke-static {v6, v7}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v5

    const-wide/16 v8, 0xbb8

    const/4 v10, 0x4

    invoke-static {v10, v5, v8, v9}, LX96Ev504;->post(ILjava/lang/Object;J)V

    invoke-static {v6, v7}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v5

    const-wide/32 v6, 0xea60

    const/4 v8, 0x5

    invoke-static {v8, v5, v6, v7}, LX96Ev504;->post(ILjava/lang/Object;J)V

    sget-boolean v5, LX96Ev504;->ours:Z

    if-eqz v5, :cond_4

    sget-object v5, LX96Ev504;->at:Ljava/lang/Object;

    invoke-static {v5}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v5

    new-instance v6, Ljava/lang/StringBuilder;

    invoke-direct {v6, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v6, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, ", back to 0 after it (off: x96_tapev504_off.txt)"

    invoke-virtual {v6, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    return-void

    :pswitch_6
    invoke-static {v5, v6, v7}, LX96Ev504;->tapped(Ljrw;J)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception v0

    sput-boolean v1, LX96Ev504;->on:Z

    sput-wide v3, LX96Ev504;->press:J

    sput-object v2, LX96Ev504;->shot:Ljava/lang/Object;

    iget p0, p0, LX96Ev504;->what:I

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "X96_504 step "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, ": "

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_4
    :goto_1
    return-void

    :pswitch_data_0
    .packed-switch 0x0
        :pswitch_6
        :pswitch_5
        :pswitch_4
        :pswitch_3
        :pswitch_2
        :pswitch_1
        :pswitch_0
    .end packed-switch
.end method
