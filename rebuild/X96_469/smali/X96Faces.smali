.class public LX96Faces;
.super Ljava/lang/Object;

# interfaces
.implements Lpro;


# instance fields
.field public orig:Lpro;


# a frame's data without its faces (X96_469, face469); everything else as it is
.method public constructor <init>(Lpro;)V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput-object p1, p0, LX96Faces;->orig:Lpro;

    return-void
.end method

.method public a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;
    .locals 2

    sget-object v0, Landroid/hardware/camera2/CaptureResult;->STATISTICS_FACES:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {v0, p1}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :orig

    const/4 v0, 0x0

    new-array v0, v0, [Landroid/hardware/camera2/params/Face;

    return-object v0

    :orig
    iget-object v0, p0, LX96Faces;->orig:Lpro;

    invoke-interface {v0, p1}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v0

    return-object v0
.end method

.method public b()Ljava/lang/String;
    .locals 1

    iget-object v0, p0, LX96Faces;->orig:Lpro;

    invoke-interface {v0}, Lpro;->b()Ljava/lang/String;

    move-result-object v0

    return-object v0
.end method

.method public d()I
    .locals 1

    iget-object v0, p0, LX96Faces;->orig:Lpro;

    invoke-interface {v0}, Lpro;->d()I

    move-result v0

    return v0
.end method

.method public dy(Ljava/lang/Class;)Ljava/lang/Object;
    .locals 1

    iget-object v0, p0, LX96Faces;->orig:Lpro;

    invoke-interface {v0, p1}, Lpro;->dy(Ljava/lang/Class;)Ljava/lang/Object;

    move-result-object v0

    return-object v0
.end method

.method public e()J
    .locals 2

    iget-object v0, p0, LX96Faces;->orig:Lpro;

    invoke-interface {v0}, Lpro;->e()J

    move-result-wide v0

    return-wide v0
.end method

.method public f()Lprj;
    .locals 1

    iget-object v0, p0, LX96Faces;->orig:Lpro;

    invoke-interface {v0}, Lpro;->f()Lprj;

    move-result-object v0

    return-object v0
.end method

.method public g()Ljava/util/List;
    .locals 1

    iget-object v0, p0, LX96Faces;->orig:Lpro;

    invoke-interface {v0}, Lpro;->g()Ljava/util/List;

    move-result-object v0

    return-object v0
.end method

.method public h()Ljava/util/Map;
    .locals 1

    iget-object v0, p0, LX96Faces;->orig:Lpro;

    invoke-interface {v0}, Lpro;->h()Ljava/util/Map;

    move-result-object v0

    return-object v0
.end method

# data of the single lenses: GCam takes the entry of its lens from here if there is one, so those lose their faces too
.method public i()Ljava/util/Map;
    .locals 6

    iget-object v0, p0, LX96Faces;->orig:Lpro;

    invoke-interface {v0}, Lpro;->i()Ljava/util/Map;

    move-result-object v0

    if-eqz v0, :same

    invoke-interface {v0}, Ljava/util/Map;->isEmpty()Z

    move-result v1

    if-nez v1, :same

    new-instance v1, Ljava/util/HashMap;

    invoke-direct {v1}, Ljava/util/HashMap;-><init>()V

    invoke-interface {v0}, Ljava/util/Map;->entrySet()Ljava/util/Set;

    move-result-object v0

    invoke-interface {v0}, Ljava/util/Set;->iterator()Ljava/util/Iterator;

    move-result-object v0

    :next
    invoke-interface {v0}, Ljava/util/Iterator;->hasNext()Z

    move-result v2

    if-eqz v2, :end

    invoke-interface {v0}, Ljava/util/Iterator;->next()Ljava/lang/Object;

    move-result-object v2

    check-cast v2, Ljava/util/Map$Entry;

    invoke-interface {v2}, Ljava/util/Map$Entry;->getKey()Ljava/lang/Object;

    move-result-object v3

    invoke-interface {v2}, Ljava/util/Map$Entry;->getValue()Ljava/lang/Object;

    move-result-object v2

    instance-of v4, v2, Lpro;

    if-eqz v4, :put

    check-cast v2, Lpro;

    new-instance v4, LX96Faces;

    invoke-direct {v4, v2}, LX96Faces;-><init>(Lpro;)V

    move-object v2, v4

    :put
    invoke-interface {v1, v3, v2}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    goto :next

    :end
    return-object v1

    :same
    return-object v0
.end method

.method public j()Lpic;
    .locals 1

    iget-object v0, p0, LX96Faces;->orig:Lpro;

    invoke-interface {v0}, Lpro;->j()Lpic;

    move-result-object v0

    return-object v0
.end method
