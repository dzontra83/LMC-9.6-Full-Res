"""X96_508 as smali.
patch2   classes2.dex  pox.a: GCam's picture readers are shown to X96Big508
patch5   classes5.dex  X96Big508 (new); acquire: in the slot ER the 35 and the 85 mm go their own way at the places where size, keys, streams, burst and frames are made; X96Hold, X96Mem489, X96Saved495, X96View498, X96Meta153, X96Pro471: one or two questions each"""
import shutil, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467')); sys.path.insert(0, str(HERE.parent / 'X9U_016'))
from patch016 import Smali
CHANGED = {'classes2.dex': {'Lpox;->a', 'Llwo;->run', 'Lpuq;->aY'}, 'classes5.dex': {'Lacquire;->' + m for m in ('run', 'apply', 'equals', 'fire150', 'next150', 'accept150', 'mg160', 'rg', 'exif162', 'tg', 'mode217', 'onClick')}
           | {'LX96Hold;->begin', 'LX96Mem489;->counts', 'LX96Mem489;->leave', 'LX96Saved495;->ready', 'LX96Meta153;->a', 'LX96Meta153;->j', 'LX96Pro471;->a', 'LX96Pro471;->j', 'LX96View498;->ask', 'LX96View498;->failed', 'LX96View498;->error'}}
OLD = 'X96_507 more detail on the 85 and 14 mm (off: x96_detail507_off.txt)'
NEW = 'X96_508 test: ER takes 200 MP on the 35 and 85 mm (off: x96_200mp508_off.txt; merge 3: x96_200merge3_on.txt); ' + OLD
B = 'LX96Big508;->'


def patch2(d):
    # ---- saving: only the head of a very large JPEG goes through GCam's copies
    a = Smali(Path(d) / 'lwo.smali'); c = 'invoke-virtual {v1, v3}, Llwp;->L([B)[B\nmove-result-object v1\nmove-object v2, v0'
    a.swap('run', c + '\ncheck-cast v2, Llwf;\ninvoke-virtual {v2}, Llwf;->e()J', c.rsplit('\n', 1)[0] + '\nmove-object v2, v4\ncheck-cast v2, Lrss;\ninvoke-virtual {v2}, Lrss;->f()Ljava/lang/Object;\nmove-result-object v2\ninvoke-static {v1, v2}, ' + B + 'cut([BLjava/lang/Object;)[B\nmove-result-object v1\nmove-object v2, v0\ncheck-cast v2, Llwf;\ninvoke-virtual {v2}, Llwf;->e()J'); a.save()
    a = Smali(Path(d) / 'puq.smali'); a.swap('aY', 'invoke-virtual {v0, p0}, Ljava/io/OutputStream;->write([B)V', 'invoke-static {v0, p0}, ' + B + 'write(Ljava/io/OutputStream;[B)V'); a.save()
    a = Smali(Path(d) / 'pox.smali'); a.swap('a', ':goto_1\nnew-instance v0, Lpni;', ':goto_1\ninvoke-static {p0}, ' + B + 'seen(Ljava/lang/Object;)V\nnew-instance v0, Lpni;'); a.save()


def patch5(d):
    d = Path(d); s = sorted((HERE / 'smali').glob('*.smali')); assert s and all(p.stem.split('$')[0] == 'X96Big508' and not (d / p.name).exists() for p in s)
    for p in s: shutil.copy(p, d / p.name)
    a = Smali(d / 'acquire.smali')
    # ---- apply: press; size; keys; streams; session ready; HDR+ Enhanced; settings of the photo; black level
    a.swap('apply', 'invoke-static {}, LX96V;->g()LX96V;\nmove-result-object v4\niget v0, v4, LX96V;->sm400Enabled:I\nif-eqz v0, <x>\ninvoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J\nmove-result-wide v0\nconst-wide/16 v2, 0xbb8',
           'invoke-static {}, ' + B + 'busy()Z\nmove-result v0\nif-nez v0, :goto_5\ninvoke-static {}, LX96V;->g()LX96V;\nmove-result-object v4\niget v0, v4, LX96V;->sm400Enabled:I\nif-eqz v0, \\g<x>\ninvoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J\nmove-result-wide v0\nconst-wide/16 v2, 0xbb8')
    a.swap('apply', ':goto_1c\nconst/4 v4, 0x0\ninvoke-virtual {p2, v2}, Lcom/google/googlex/gcam/StaticMetadata;->q(I)V',
           ':goto_1c\ninvoke-static {v7, v2}, ' + B + 'wide(Ljava/lang/Object;I)I\nmove-result v2\ninvoke-static {v7, v3}, ' + B + 'high(Ljava/lang/Object;I)I\nmove-result v3\nconst/4 v4, 0x0\ninvoke-virtual {p2, v2}, Lcom/google/googlex/gcam/StaticMetadata;->q(I)V')
    a.swap('apply', ':cond_aa\ncheck-cast p2, Lpic;', ':cond_aa\ncheck-cast p2, Lpic;\ninvoke-static {v0, p2}, ' + B + 'view(Ljava/lang/Object;Ljava/lang/Object;)Z\nmove-result v1\nif-eqz v1, :x508\ngoto/16 :cond_b6\n:x508')
    a.swap('apply', 'const/16 v1, 0x2000\nconst/16 v2, 0x1800\nconst/16 v3, 0x20\nconst/16 v4, 0x20\nconst-wide v5, 0x1000000\ninvoke-static/range {v1 .. v6}, Landroid/media/ImageReader;->newInstance(IIIIJ)Landroid/media/ImageReader;\nmove-result-object v7',
           'invoke-static {v0}, ' + B + 'reader(Ljava/lang/Object;)Landroid/media/ImageReader;\nmove-result-object v7\nif-nez v7, :x508r\nconst/16 v1, 0x2000\nconst/16 v2, 0x1800\nconst/16 v3, 0x20\nconst/16 v4, 0x20\nconst-wide v5, 0x1000000\n'
           'invoke-static/range {v1 .. v6}, Landroid/media/ImageReader;->newInstance(IIIIJ)Landroid/media/ImageReader;\nmove-result-object v7\n:x508r')
    a.swap('apply', 'const-string v2, " +RAW16 8192x6144"\ninvoke-virtual {v11, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;\ninvoke-virtual {v11}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;\nmove-result-object v0',
           'invoke-static {v0}, ' + B + 'cam(Ljava/lang/Object;)Z\nmove-result v3\nconst-string v2, " +RAW16 8192x6144"\nif-eqz v3, :x508s\nconst-string v2, " +RAW16 200 MP"\n:x508s\ninvoke-virtual {v11, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;\n'
           'invoke-virtual {v11}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;\nmove-result-object v0')
    a.swap('apply', 'move-result v1\nif-nez v1, :cond_be\ninvoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;', 'move-result v1\nif-nez v1, :cond_be\nif-nez v3, :cond_be\ninvoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;')     # no warm-up of the ER engine
    put = 'const-string v6, "X96WS282"\ninvoke-interface {v5, v6, p2}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;'; a.swap('apply', put, put + '\ninvoke-static {p2}, ' + B + 'ready(Ljava/lang/Object;)V')
    he = 'const-string v0, " -> 50 MP HDR+e: "'; a.swap('apply', he, 'invoke-static {p2}, ' + B + 'enhanced(Ljava/lang/Object;)Ljava/lang/Object;\nmove-result-object p2\n' + he)
    sp = 'invoke-static {p1}, LX96Sharp490;->shot(Ljava/lang/Object;)V'; a.swap('apply', sp, sp + '\ninvoke-static {p1}, ' + B + 'merge(Ljava/lang/Object;)V')
    a.swap('apply', ':cond_e\nreturn-object p2\n:cond_f\n', ':cond_e\ninvoke-static {p1, p2}, ' + B + 'black(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;\nmove-result-object p2\nreturn-object p2\n:cond_f\n')     # black level
    # ---- merge 3 with LMC's settings for it
    a.swap('equals', 'const-string v0, "quick_save"', 'invoke-static {}, ' + B + 'three()Z\nmove-result v0\nif-nez v0, :cond_3\nconst-string v0, "quick_save"')
    # ---- fire150: keys and burst
    c = 'const/4 v8, 0x2\ninvoke-virtual {v14, v8}, Landroid/hardware/camera2/CameraDevice;->createCaptureRequest(I)Landroid/hardware/camera2/CaptureRequest$Builder;\nmove-result-object v12'
    a.swap('fire150', c, c + '\ninvoke-static {}, ' + B + 'on()Z\nmove-result v2\nif-nez v2, :x508')                                              # not ai_highresolution 1 and ultra_highresolution 0, the first two keys
    c = 'new-instance v2, Landroid/hardware/camera2/CaptureRequest$Key;\nconst-string v3, "vivo.control.is_ProRaw_on"'; a.swap('fire150', c, ':x508\n' + c)
    a.swap('fire150', 'aput v4, v3, v5\nconst-string v5, "quick_save"', 'aput v4, v3, v5\ninvoke-static {v12}, ' + B + 'still(Ljava/lang/Object;)Z\nmove-result v5\nif-nez v5, :goto_f\nconst-string v5, "quick_save"')
    dec = 'const-string v3, "x96_dec418_off.txt"'; a.swap('fire150', dec, 'invoke-static {}, ' + B + 'on()Z\nmove-result v3\nif-eqz v3, :x508b\ninvoke-static {v10, v0, v5}, ' + B + 'go(Ljava/lang/Object;Ljava/lang/Object;Ljava/lang/Object;)V\ngoto/16 :goto_1c\n:x508b\n' + dec)
    # ---- frames
    a.start('accept150', 'invoke-static {p0}, ' + B + 'bad(Landroid/media/Image;)Z\nmove-result v0\nif-eqz v0, :x508\nreturn-void\n:x508')
    a.swap('next150', 'invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J\nmove-result-wide v3\n:goto_0', 'invoke-static {}, ' + B + 'on()Z\nmove-result v1\nif-eqz v1, :x508\ninvoke-static {v2, p0}, ' + B + 'next(Ljava/lang/Object;Lprw;)Lpng;\nmove-result-object v1\nreturn-object v1\n:x508\n'
           'invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J\nmove-result-wide v3\n:goto_0')
    a.start('mg160', 'invoke-static {p0}, ' + B + 'wrap(Ljava/lang/Object;)Ljava/lang/Object;\nmove-result-object v0\nif-eqz v0, :x508\nreturn-object v0\n:x508')
    # ---- the picture
    a.swap('rg', 'move-result v10\nconst/16 p0, 0x0', 'move-result v10\ninvoke-static/range {v3 .. v10}, ' + B + 'rgb(JIIIIII)Z\nmove-result v0\nif-eqz v0, :x508\nreturn-void\n:x508\nconst/16 p0, 0x0')
    t = 'invoke-static {}, LX96Timer475;->done()V'; a.swap('exif162', t, t + '\ninvoke-static {}, ' + B + 'jpeg()V')
    # ---- names
    a.swap('tg', ':goto_0\ninvoke-virtual {v1, v3}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;', ':goto_0\ninvoke-static {v3}, ' + B + 'name(Ljava/lang/String;)Ljava/lang/String;\nmove-result-object v3\ninvoke-virtual {v1, v3}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;')
    er = 'const-string v5, "ER (Ed remosaic, merge 1)"'; a.swap('mode217', er, er + '\ninvoke-static {v5}, ' + B + 'menu(Ljava/lang/String;)Ljava/lang/String;\nmove-result-object v5')
    k = 'invoke-static {v0, v1}, Lmod/Fix/Pref;->setKeyStringSync(Ljava/lang/String;Ljava/lang/String;)V'; a.swap('onClick', k, k + '\ninvoke-static {p2}, ' + B + 'chosen(I)V')
    a.sub(OLD, NEW); a.save()
    a = Smali(d / 'X96Hold.smali'); a.swap('begin', 'mul-long/2addr v13, v11\niput-wide v13, v1, LX96Hold;->slow:J', 'mul-long/2addr v13, v11\ninvoke-static {v13, v14}, ' + B + 'slow(J)J\nmove-result-wide v13\niput-wide v13, v1, LX96Hold;->slow:J'); a.save()
    a = Smali(d / 'X96Mem489.smali'); m = 'const/16 v4, 0x1a\ninvoke-static {v3, v4}, Ljava/lang/Math;->min(II)I\nmove-result v4'; a.swap('counts', m, m + '\ninvoke-static {v4}, ' + B + 'few(I)I\nmove-result v4')
    a.start('leave', 'invoke-static {p0}, ' + B + 'leave(Lprw;)Z\nmove-result v0\nif-eqz v0, :x508\nreturn v0\n:x508'); a.save()
    # ---- a frame's figures: X96Meta153, X96Pro471
    G = '->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;'; N = 'invoke-static {v0, p1}, ' + B + 'said(Landroid/hardware/camera2/CaptureResult;Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;'
    W = ', ' + B + 'whole(Ljava/lang/Object;Lpro;)Ljava/lang/Object;\nmove-result-object '
    a = Smali(d / 'X96Meta153.smali'); g = 'invoke-virtual {v0, p1}, Landroid/hardware/camera2/CaptureResult;' + G; a.swap('a', g + '\nmove-result-object v0\nif-eqz v0, :cond_9', N + '\nmove-result-object v0\nif-eqz v0, :cond_9')
    c = 'if-eqz v1, :cond_0\nnew-instance v2, Lpic;'; a.swap('j', c, 'if-eqz v1, :cond_0\niget-object v2, p0, LX96Meta153;->orig:Lpro;\ninvoke-static {v1, v2}' + W + 'v1\ncheck-cast v1, Landroid/hardware/camera2/TotalCaptureResult;\nnew-instance v2, Lpic;'); a.save()
    a = Smali(d / 'X96Pro471.smali'); a.swap('a', 'invoke-virtual {v0, p1}, Landroid/hardware/camera2/TotalCaptureResult;' + G, N)
    r = 'p0, LX96Pro471;->r:Landroid/hardware/camera2/TotalCaptureResult;'; a.swap('j', 'iget-object p0, ' + r, 'iget-object v1, ' + r + '\niget-object p0, p0, LX96Pro471;->o:Lpro;\ninvoke-static {v1, p0}' + W + 'p0')
    a.locals('j', 2); a.save()
    a = Smali(d / 'X96Saved495.smali'); a.swap('ready', 'if-lez v4, :cond_0', 'if-lez v4, :cond_0\ninvoke-virtual {v0}, Ljava/io/File;->getPath()Ljava/lang/String;\nmove-result-object p0\ninvoke-static {p0}, ' + B + 'large(Ljava/lang/String;)Z\nmove-result p0\nif-eqz p0, :x508\nconst/4 p0, 0x0\nreturn p0\n:x508')
    a.save()
    a = Smali(d / 'X96View498.smali'); a.swap('ask', 'iget-object p2, p4, Lpnx;->a:Ljava/lang/String;\nif-eqz p2, :cond_1', 'iget-object p2, p4, Lpnx;->a:Ljava/lang/String;\nif-eqz p2, :cond_1\ninvoke-static {p2}, ' + B + 'cam(Ljava/lang/Object;)Z\nmove-result p2\nif-nez p2, :cond_1')
    a.start('failed', 'invoke-static {p0}, ' + B + 'failed(Ljava/lang/Object;)V'); a.start('error', 'invoke-static {p0, p1}, ' + B + 'error(Ljava/lang/Object;I)V'); a.save()
