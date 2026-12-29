.class final LX96Big508$Open;
.super Ljava/lang/Object;
.source "X96Big508.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/EnclosingClass;
    value = LX96Big508;
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x18
    name = "Open"
.end annotation


# instance fields
.field final x:LX96Big508$Shot;


# direct methods
.method constructor <init>(LX96Big508$Shot;)V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput-object p1, p0, LX96Big508$Open;->x:LX96Big508$Shot;

    return-void
.end method


# virtual methods
.method public run()V
    .locals 3

    invoke-static {}, LX96Big508;->-$$Nest$sfgetshot()LX96Big508$Shot;

    move-result-object v0

    iget-object v1, p0, LX96Big508$Open;->x:LX96Big508$Shot;

    if-ne v0, v1, :cond_0

    invoke-static {}, LX96Big508;->-$$Nest$smkeep()Landroid/content/SharedPreferences;

    move-result-object v0

    invoke-interface {v0}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;

    move-result-object v0

    const-string v1, "open"

    const-string v2, "GCam made the 200 MP photo"

    invoke-interface {v0, v1, v2}, Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;

    move-result-object v0

    iget-object p0, p0, LX96Big508$Open;->x:LX96Big508$Shot;

    iget p0, p0, LX96Big508$Shot;->recipe:I

    const-string v1, "recipe"

    invoke-interface {v0, v1, p0}, Landroid/content/SharedPreferences$Editor;->putInt(Ljava/lang/String;I)Landroid/content/SharedPreferences$Editor;

    move-result-object p0

    invoke-interface {p0}, Landroid/content/SharedPreferences$Editor;->commit()Z

    :cond_0
    return-void
.end method
