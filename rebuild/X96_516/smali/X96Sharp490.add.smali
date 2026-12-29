.method private static dim()V
    .locals 4

    const-string v0, "x96_dimblur516_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    xor-int/lit8 v0, v0, 0x1

    const/16 v1, 0x492

    const-wide/16 v2, 0x18

    invoke-static {v1, v2, v3, v0}, LX96Cfa187;->d(IJI)I

    return-void
.end method

.method private static more(Ljava/lang/StringBuilder;)V
    .locals 2

    const/16 v0, 0x19

    invoke-static {v0}, LX96Sharp490;->state(I)I

    move-result v0

    if-lez v0, :cond_0

    const-string v1, " (little light: X96_516 looked at the frames themselves, "

    invoke-virtual {p0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const/16 v0, 0x1a

    invoke-static {v0}, LX96Sharp490;->state(I)I

    move-result v0

    div-int/lit16 v0, v0, 0x3e8

    invoke-virtual {p0, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " ms)"

    invoke-virtual {p0, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    return-void

    :cond_0
    if-eqz v0, :cond_1

    const-string v1, " (X96_516 did not look at the frames: "

    invoke-virtual {p0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, ")"

    invoke-virtual {p0, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    :cond_1
    return-void
.end method
