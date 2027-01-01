.class final LX96Back533;
.super Ljava/lang/Object;
.implements Landroid/window/OnBackInvokedCallback;
.field private d:Landroid/window/OnBackInvokedDispatcher;
.method constructor <init>()V
    .locals 9
    move-object/from16 v6, p0
    move-object/from16 v7, v6
    invoke-direct/range {v7 .. v7}, Ljava/lang/Object;-><init>()V
    return-void
.end method
.method public onBackInvoked()V
    .locals 8
    move-object/from16 v6, p0
    invoke-static {}, LX96Panel533;->close()V
    return-void
.end method
.method static on(Landroid/view/View;)LX96Back533;
    .locals 12
    move-object/from16 v6, p0
    sget v8, Landroid/os/Build$VERSION;->SDK_INT:I
    const/16 v9, 0x21
    move/from16 v0, v8
    move/from16 v1, v9
    if-ge v0, v1, :l_a
    const/16 v8, 0x0
    return-object v8
    :l_a
    new-instance v8, LX96Back533;
    move-object/from16 v9, v8
    invoke-direct/range {v9 .. v9}, LX96Back533;-><init>()V
    move-object/from16 v7, v8
    move-object/from16 v8, v7
    move-object/from16 v9, v6
    invoke-virtual/range {v9 .. v9}, Landroid/view/View;->findOnBackInvokedDispatcher()Landroid/window/OnBackInvokedDispatcher;
    move-result-object v9
    move-object/from16 v0, v8
    move-object/from16 v2, v9
    iput-object v2, v0, LX96Back533;->d:Landroid/window/OnBackInvokedDispatcher;
    move-object/from16 v8, v7
    move-object/from16 v0, v8
    iget-object v2, v0, LX96Back533;->d:Landroid/window/OnBackInvokedDispatcher;
    move-object/from16 v8, v2
    if-nez v8, :l_23
    const/16 v8, 0x0
    return-object v8
    :l_23
    move-object/from16 v8, v7
    move-object/from16 v0, v8
    iget-object v2, v0, LX96Back533;->d:Landroid/window/OnBackInvokedDispatcher;
    move-object/from16 v8, v2
    const v9, 0xf4240
    move-object/from16 v10, v7
    invoke-interface/range {v8 .. v10}, Landroid/window/OnBackInvokedDispatcher;->registerOnBackInvokedCallback(ILandroid/window/OnBackInvokedCallback;)V
    move-object/from16 v8, v7
    return-object v8
.end method
.method off()V
    .locals 10
    move-object/from16 v6, p0
    move-object/from16 v7, v6
    move-object/from16 v0, v7
    iget-object v2, v0, LX96Back533;->d:Landroid/window/OnBackInvokedDispatcher;
    move-object/from16 v7, v2
    if-eqz v7, :l_11
    move-object/from16 v7, v6
    move-object/from16 v0, v7
    iget-object v2, v0, LX96Back533;->d:Landroid/window/OnBackInvokedDispatcher;
    move-object/from16 v7, v2
    move-object/from16 v8, v6
    invoke-interface/range {v7 .. v8}, Landroid/window/OnBackInvokedDispatcher;->unregisterOnBackInvokedCallback(Landroid/window/OnBackInvokedCallback;)V
    :l_11
    move-object/from16 v7, v6
    const/16 v8, 0x0
    move-object/from16 v0, v7
    move-object/from16 v2, v8
    iput-object v2, v0, LX96Back533;->d:Landroid/window/OnBackInvokedDispatcher;
    return-void
.end method
