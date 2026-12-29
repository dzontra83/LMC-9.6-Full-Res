.class public final LX96Mode516;
.super Ljava/lang/Object;
.source "X96Mode516.java"


# direct methods
.method private constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

# the 50 MP mode: 1 SR, 2 GR3, 3 GR1. ER (0) is gone: whoever still has it, or nothing, gets GR1, and it is written down so. A setting that can't be read just now is left alone
.method public static get(Ljava/lang/String;)I
    .locals 4

    const/4 v3, 0x3

    invoke-static {p0}, Lmod/Fix/Pref;->MenuValue(Ljava/lang/String;)I

    move-result v0

    if-lez v0, :cond_0

    if-gt v0, v3, :cond_0

    return v0

    :cond_0
    :try_start_0
    invoke-static {}, Lmod/Fix/Pref;->getSafeSharedPreferences()Landroid/content/SharedPreferences;

    move-result-object v0

    if-eqz v0, :cond_4

    const/4 v1, 0x0

    invoke-interface {v0, p0, v1}, Landroid/content/SharedPreferences;->getString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;

    move-result-object v1

    const-string v2, "1"

    invoke-virtual {v2, v1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v2

    if-eqz v2, :cond_1

    const/4 v0, 0x1

    return v0

    :cond_1
    const-string v2, "2"

    invoke-virtual {v2, v1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v2

    if-eqz v2, :cond_2

    const/4 v0, 0x2

    return v0

    :cond_2
    const-string v2, "3"

    invoke-virtual {v2, v1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v1

    if-nez v1, :cond_4

    invoke-interface {v0}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;

    move-result-object v0

    invoke-interface {v0, p0, v2}, Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;

    move-result-object v0

    invoke-interface {v0}, Landroid/content/SharedPreferences$Editor;->apply()V

    const-string v0, "X96_516 ER and 200 MP are gone: the 50 MP mode is GR1 now"

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    goto :goto_0

    :catchall_0
    move-exception v0

    :cond_4
    :goto_0
    return v3
.end method
