#!/usr/bin/env python3
"""X96_225 host checks: log level (lvl225 / lg / log225 / onClick neutral / probe). Usage: python3 test_225.py classes5_225.dex"""
import sys
exec(open(__file__.replace('test_225.py', 't223_base.py')).read())
class Prw: pass
class Long(int): pass
_base = call
PREF = {}
def call(w, sig, v):
    if 'Landroid/util/Log;->i' in sig: w.logi.append(v[1]); return 0
    if 'getExternalStoragePublicDirectory' in sig: return 'dir'
    if 'Ljava/io/File;-><init>' in sig or 'FileWriter;-><init>' in sig: return None
    if 'Ljava/lang/System;->currentTimeMillis' in sig: return 1
    if 'Writer;->write' in sig: w.file.append(v[1]); return None
    if 'Writer;->close' in sig: return None
    if 'String;->startsWith' in sig: return int(v[0].startswith(v[1]))
    if 'String;->valueOf(I)' in sig: return str(v[0])
    if 'Pref;->MenuValue' in sig: return int(PREF.get(v[0], '0'))
    if 'Pref;->setKeyStringSync' in sig: PREF[v[0]] = v[1]; return None
    if 'Ljava/lang/Integer;->valueOf' in sig: return Integer(v[0])
    if 'Ljava/lang/Integer;->intValue' in sig: return int(v[0])
    if 'Dialog;->getContext' in sig: return 'ctx'
    if 'Toast;->makeText' in sig: w.toasts.append(v[1]); return 'toast'
    if 'Toast;->show' in sig: return None
    if 'Lacquire;->lg(' in sig: return run(w, 'lg', v)
    return _base(w, sig, v)
_run = run
def run(w, m, args):
    return _run(w, m, args)
def W(props=None, markers=()):
    w = World(props or {}, markers=set(markers)); w.logi, w.file, w.logs, w.toasts = [], [], [], []; return w
n = 0
def check(desc, c):
    global n; assert c, desc; n += 1; print('PASS', desc)
PREF.clear(); w = W()
check('unset pref -> Light (0), cached', run(w, 'lvl225', []) == 0 and int(w.props['X96LOG224']) == 0)
PREF['x96_log_level'] = '7'; w = W(); check('bad pref -> Light', run(w, 'lvl225', []) == 0)
for lvl, q, k in ((0, False, True), (1, True, True), (2, False, False)):
    w = W({'X96LOG224': Integer(lvl)}); run(w, 'lg', ['X96_151 AF_RAW req']); qa = bool(w.file)
    w = W({'X96LOG224': Integer(lvl)}); run(w, 'lg', ['X96 RAW50 frame 8192']); ka = bool(w.file) and bool(w.logi)
    check('level %d: per-frame trace %s, shot line %s' % (lvl, q, k), qa == q and ka == k)
w = W({'X96LOG224': Integer(2)}); run(w, 'lg', ['X96_150 BEGIN']); check('Off: no logcat either', not w.logi)
w = W({'X96LOG224': Integer(0)}, markers={'x96_verbose_log.txt'}); run(w, 'lg', ['X96_138 CBACK x']); check('Light + verbose marker still logs traces', bool(w.file))
# cycle via onClick(dialog, BUTTON_NEUTRAL)
class Dlg: pass
class Prw: pass
PREF.clear(); seq = []
props = {}
for _ in range(4):
    w = W(props); w.markers = set()
    METHODS  # noqa
    run(w, 'onClick', [None, Dlg(), -3]) if 'onClick' in METHODS else run(w, 'log225', [Dlg()])
    seq.append(PREF.get('x96_log_level')); props = w.props
check('neutral button cycles Light -> Full -> Off -> Light', seq == ['1', '2', '0', '1'])
PREF.clear()
w = W({'X96LOG224': Integer(0)}); run(w, 'log225', [None]); 
check('log225 without dialog: pref set, no toast, no crash', PREF['x96_log_level'] == '1' and not w.toasts)
print(n, 'X96_225 checks PASS')
