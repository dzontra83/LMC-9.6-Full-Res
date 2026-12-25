# X96_467: whole methods that replace the ones of the same name in acquire

.method public static gate()Ljava/lang/Object;
    .locals 2

    const/4 v0, 0x1

    const/4 v1, 0x1

    invoke-static {v0, v1}, LX96Key;->set(IZ)Ljava/lang/Object;

    move-result-object v0

    return-object v0
.end method

.method public static gate0()Ljava/lang/Object;
    .locals 2

    const/4 v0, 0x0

    const/4 v1, 0x1

    invoke-static {v0, v1}, LX96Key;->set(IZ)Ljava/lang/Object;

    move-result-object v0

    return-object v0
.end method

# 1 = log on, 0 = off. Setting x96_log_level: 1 = on, everything else = off.
.method public static lvl225()I
    .locals 4

    :try_start_0
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v1, "X96LOG224"

    invoke-interface {v0, v1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    if-eqz v2, :read

    check-cast v2, Ljava/lang/Integer;

    invoke-virtual {v2}, Ljava/lang/Integer;->intValue()I

    move-result v3

    return v3

    :read
    const-string v2, "x96_log_level"

    invoke-static {v2}, Lmod/Fix/Pref;->MenuValue(Ljava/lang/String;)I

    move-result v3

    const/4 v2, 0x1

    if-eq v3, v2, :keep

    const/4 v3, 0x0

    # settings not readable yet (process just started): off for now, ask again next time
    invoke-static {}, Landroid/app/ActivityThread;->currentApplication()Landroid/app/Application;

    move-result-object v2

    if-nez v2, :keep

    return v3

    :keep
    invoke-static {v3}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v2

    invoke-interface {v0, v1, v2}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :failed

    return v3

    :failed
    move-exception v0

    const/4 v0, 0x0

    return v0
.end method

# the Log button: on <-> off, at once
.method public static log225(Landroid/content/DialogInterface;)V
    .locals 5

    :try_start_0
    invoke-static {}, Lacquire;->lvl225()I

    move-result v0

    xor-int/lit8 v0, v0, 0x1

    const-string v1, "X96 log: Off"

    if-eqz v0, :text

    const-string v1, "X96 log: On (Download/x96.txt)"

    # switching off: this is the last line; switching on: not written yet
    :text
    invoke-static {v1}, Lacquire;->lg(Ljava/lang/String;)V

    const-string v2, "x96_log_level"

    invoke-static {v0}, Ljava/lang/String;->valueOf(I)Ljava/lang/String;

    move-result-object v3

    invoke-static {v2, v3}, Lmod/Fix/Pref;->setKeyStringSync(Ljava/lang/String;Ljava/lang/String;)V

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v2

    const-string v3, "X96LOG224"

    invoke-static {v0}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v4

    invoke-interface {v2, v3, v4}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    if-eqz v0, :toast

    # the next camera start writes the version line again
    const-string v3, "x96g"

    invoke-interface {v2, v3}, Ljava/util/Map;->remove(Ljava/lang/Object;)Ljava/lang/Object;

    invoke-static {v1}, Lacquire;->lg(Ljava/lang/String;)V

    :toast
    instance-of v0, p0, Landroid/app/Dialog;

    if-eqz v0, :done

    check-cast p0, Landroid/app/Dialog;

    invoke-virtual {p0}, Landroid/app/Dialog;->getContext()Landroid/content/Context;

    move-result-object v0

    const/4 v2, 0x0

    invoke-static {v0, v1, v2}, Landroid/widget/Toast;->makeText(Landroid/content/Context;Ljava/lang/CharSequence;I)Landroid/widget/Toast;

    move-result-object v0

    invoke-virtual {v0}, Landroid/widget/Toast;->show()V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :failed

    :done
    return-void

    :failed
    move-exception v0

    return-void
.end method

.method public static lg(Ljava/lang/String;)V
    .locals 6

    :try_start_0
    invoke-static {}, Lacquire;->lvl225()I

    move-result v0

    if-eqz v0, :off

    const-string v0, "X96"

    invoke-static {v0, p0}, Landroid/util/Log;->i(Ljava/lang/String;Ljava/lang/String;)I

    new-instance v0, Ljava/io/File;

    const-string v1, "Download"

    invoke-static {v1}, Landroid/os/Environment;->getExternalStoragePublicDirectory(Ljava/lang/String;)Ljava/io/File;

    move-result-object v1

    const-string v2, "x96.txt"

    invoke-direct {v0, v1, v2}, Ljava/io/File;-><init>(Ljava/io/File;Ljava/lang/String;)V

    new-instance v1, Ljava/io/FileWriter;

    const/4 v2, 0x1

    invoke-direct {v1, v0, v2}, Ljava/io/FileWriter;-><init>(Ljava/io/File;Z)V

    new-instance v0, Ljava/lang/StringBuilder;

    invoke-direct {v0}, Ljava/lang/StringBuilder;-><init>()V

    invoke-static {}, Ljava/lang/System;->currentTimeMillis()J

    move-result-wide v2

    invoke-virtual {v0, v2, v3}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v2, " "

    invoke-virtual {v0, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v2, "\n"

    invoke-virtual {v0, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-virtual {v1, v0}, Ljava/io/Writer;->write(Ljava/lang/String;)V

    invoke-virtual {v1}, Ljava/io/Writer;->close()V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :failed

    :off
    return-void

    :failed
    move-exception v0

    return-void
.end method

# a switch is on when the empty file of that name lies in Download (no menu settings any more)
.method public static marker153(Ljava/lang/String;)Z
    .locals 2

    :try_start_0
    const-string v0, "Download"

    invoke-static {v0}, Landroid/os/Environment;->getExternalStoragePublicDirectory(Ljava/lang/String;)Ljava/io/File;

    move-result-object v0

    new-instance v1, Ljava/io/File;

    invoke-direct {v1, v0, p0}, Ljava/io/File;-><init>(Ljava/io/File;Ljava/lang/String;)V

    invoke-virtual {v1}, Ljava/io/File;->exists()Z

    move-result v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :failed

    return v0

    :failed
    move-exception v0

    const/4 v0, 0x0

    return v0
.end method

# called for every 50 MP frame: the last one GCam needs is in -> "you can move the phone" now, not when GCam has picked it up
.method public static in467()V
    .locals 8

    :try_start_0
    invoke-static {}, Lacquire;->he()Z

    move-result v0

    if-nez v0, :done

    const-string v0, "x96_burst467_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    if-nez v0, :done

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v1, "X96M358"

    invoke-interface {v0, v1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    instance-of v2, v1, Ljava/lang/Integer;

    if-eqz v2, :done

    check-cast v1, Ljava/lang/Integer;

    invoke-virtual {v1}, Ljava/lang/Integer;->intValue()I

    move-result v1

    const-string v2, "X96GEN150"

    invoke-interface {v0, v2}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    if-eqz v2, :done

    # X96IN467 = {shot, its frames so far}
    const/4 v5, 0x0

    const-string v3, "X96IN467"

    invoke-interface {v0, v3}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v4

    if-eqz v4, :count

    check-cast v4, [Ljava/lang/Object;

    const/4 v6, 0x0

    aget-object v7, v4, v6

    if-ne v7, v2, :count

    const/4 v6, 0x1

    aget-object v7, v4, v6

    check-cast v7, Ljava/lang/Integer;

    invoke-virtual {v7}, Ljava/lang/Integer;->intValue()I

    move-result v5

    :count
    add-int/lit8 v5, v5, 0x1

    invoke-static {v5}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v6

    filled-new-array {v2, v6}, [Ljava/lang/Object;

    move-result-object v4

    invoke-interface {v0, v3, v4}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    if-ne v5, v1, :done

    const-string v3, "x96_donetoast365_off.txt"

    invoke-static {v3}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v3

    if-nez v3, :done

    # X96Sent392 = this shot: next150 does not show the message a second time
    const-string v3, "X96Sent392"

    invoke-interface {v0, v3}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v4

    if-eq v4, v2, :done

    invoke-interface {v0, v3, v2}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    const-string v3, "X96TOAST365"

    const-string v4, "Captured - you can move the phone"

    invoke-interface {v0, v3, v4}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    new-instance v3, Landroid/os/Handler;

    invoke-static {}, Landroid/os/Looper;->getMainLooper()Landroid/os/Looper;

    move-result-object v4

    invoke-direct {v3, v4}, Landroid/os/Handler;-><init>(Landroid/os/Looper;)V

    new-instance v4, Lacquire;

    invoke-direct {v4}, Lacquire;-><init>()V

    invoke-virtual {v3, v4}, Landroid/os/Handler;->post(Ljava/lang/Runnable;)Z

    const-string v3, "X96_467 all planned 50 MP frames are in: done toast"

    invoke-static {v3}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :failed

    :done
    return-void

    :failed
    move-exception v0

    return-void
.end method

# may the whole 50 MP burst of this shot go out at once? (X96_467) p0 = camera session
# no: HDR+ Enhanced, off file, a frame was lost on this lens in this app run. 35 / 85 mm: yes (418 goes in front of the first burst of a session);
# 14 / 200 mm have no 418 and lost 2 of 170 frames on first shots: first shot after opening as before, later shots yes.
.method public static whole467(Ljava/lang/Object;)Z
    .locals 5

    const/4 v4, 0x0

    invoke-static {}, Lacquire;->he()Z

    move-result v0

    if-nez v0, :no

    const-string v0, "x96_burst467_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    if-nez v0, :no

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v1, "X96CAM"

    invoke-interface {v0, v1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    invoke-static {v2}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v2

    const-string v1, "X96LOSS467_"

    invoke-virtual {v1, v2}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v1

    invoke-interface {v0, v1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v3

    if-eqz v3, :clean

    const-string v0, "X96_467 a frame was lost on this lens in this app run: 9 at once again"

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :no
    return v4

    :clean
    const/4 v4, 0x1

    const-string v1, "3"

    invoke-virtual {v1, v2}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z

    move-result v3

    if-nez v3, :yes

    const-string v1, "5"

    invoke-virtual {v1, v2}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z

    move-result v3

    if-nez v3, :yes

    const-string v1, "X96W411"

    invoke-interface {v0, v1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v3

    if-eq v3, p0, :yes

    const/4 v4, 0x0

    :yes
    return v4
.end method

# a 50 MP frame came back lost or failed: remembered per lens until the app restarts (X96_467)
.method public static loss467()V
    .locals 3

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v1, "X96CAM"

    invoke-interface {v0, v1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    invoke-static {v1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v1

    const-string v2, "X96LOSS467_"

    invoke-virtual {v2, v1}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v1

    invoke-interface {v0, v1, v1}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    return-void
.end method
