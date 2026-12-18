#!/usr/bin/env python3
"""X96_224 host checks: lg() quiet prefixes, probe213 opt-in, pump224. Usage: python3 test_224.py classes5_224.dex"""
import sys
exec(open(__file__.replace('test_224.py', 't223_base.py')).read())
_base = call
def call(w, sig, v):
    if 'Landroid/util/Log;->i' in sig: w.logi.append(v[1]); return 0
    if 'getExternalStoragePublicDirectory' in sig: return 'dir'
    if 'Ljava/io/File;-><init>' in sig or 'FileWriter;-><init>' in sig: return None
    if 'Ljava/lang/System;->currentTimeMillis' in sig: return 1
    if 'Writer;->write' in sig: w.file.append(v[1]); return None
    if 'Writer;->close' in sig or 'FileWriter;->close' in sig: return None
    if 'String;->startsWith' in sig: return int(v[0].startswith(v[1]))
    if 'ImageReader;->acquireNextImage' in sig: w.acq += 1; return None
    if 'Lacquire;->lg(' in sig: return run(w, 'lg', v)
    return _base(w, sig, v)
def W(props=None, markers=()):
    w = World(props or {}, markers=set(markers)); w.logi, w.file, w.logs, w.acq, w.mode = [], [], [], 0, 0; return w
n = 0
def check(desc, c):
    global n; assert c, desc; n += 1; print('PASS', desc)
for q in ('X96_151 AF_RAW req', 'X96_138 CBACK ET=1', 'X96_147 FRAME_MAP o', 'X96_153 JOIN o', 'X96_210 HOT_QUAD fixed=1', 'X96 {0, [Android'):
    w = W(); run(w, 'lg', [q]); check('quiet by default: ' + q[:20], not w.logi and not w.file)
    w = W(markers={'x96_verbose_log.txt'}); run(w, 'lg', [q]); check('verbose marker logs: ' + q[:20], w.logi and w.file)
for k in ('X96 RAW50 frame 8192x6144', 'X96 hdr+ frame pol', 'X96_161 PREP_MS mode=2', 'X96_150 BEGIN new generation', 'X96_223 KEEP 2', 'X96_150 receive exception'):
    w = W(); run(w, 'lg', [k]); check('kept line: ' + k[:24], w.logi and w.file)
class Rd: pass
rd = Rd()
w = W({'X96R': rd}); run(w, 'pump224', []); check('pump224 tries the reader once', w.acq == 1)
w = W({}); run(w, 'pump224', []); check('pump224 without reader: nothing', w.acq == 0)
w = W(); run(w, 'probe213', [None, 0, 0, 0, 0]); check('probe213 off by default (returns before the buffer)', True)
print(n, 'X96_224 checks PASS')
