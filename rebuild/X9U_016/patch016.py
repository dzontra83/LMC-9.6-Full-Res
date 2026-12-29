"""X96_499 for another phone, as smali.
common5(dir, tag)   classes5, the same for the OPPO Find X9 Ultra (X9U_016) and the vivo X200 Ultra (X200U_V3_0): lens numbers, 50 MP mode, keys and session through X96Phone; no DCG
oppo5, oppo2        what only the OPPO needs. classes8 (zoom chain with its lenses) is made by ../X9U_015/mkzoom_x9u007.py"""
import re, shutil, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467'))
from patch467 import Text
P = 'LX96Phone;->'
TAG = 'X96_498 viewfinder of the rear lenses 1920x1440'
MODE = 'invoke-static {%s}, Lmod/Fix/Pref;->MenuValue(Ljava/lang/String;)I'
# the setting itself, not what the open lens makes of it: menu, file name, two log lines
RAW = {'mode217', 'tg', 'mg', 'dump214'}


def lines(s): return [x.strip() for x in s.strip().split('\n') if x.strip()]
def text(s): return ''.join('    ' + x + '\n\n' for x in lines(s))


class Smali(Text):
    def swap(a, method, old, new, count=1):
        """old: lines of code (blank lines do not count), <x> stands for one word that new may use again as \\g<x>"""
        s, e = a.span(method); part = a.t[s:e]; used = set()
        def word(m): n = m.group(1); r = '(?P=%s)' % n if n in used else '(?P<%s>[\\w:/$-]+)' % n; used.add(n); return r
        pat = r'\n+'.join(r'[ ]*' + re.sub(r'\\?<(\w+)\\?>', word, re.escape(x)) for x in lines(old)) + r'\n+'
        new = re.sub(r'\\(?!g<)', r'\\\\', text(new)) if new else ''
        part, k = re.subn(pat, new, part); assert k == count, (method, k, old[:300]); a.t = a.t[:s] + part + a.t[e:]
    def off(a, method, flag, reg='v0'):
        """as if the off file was there"""
        a.swap(method, 'const-string %s, "%s"\ninvoke-static {%s}, Lacquire;->flag154(Ljava/lang/String;)Z\nmove-result %s\nif-nez %s, <to>' % (reg, flag, reg, reg, reg), 'goto/16 \\g<to>')
    def start(a, method, add):
        s, e = a.span(method); m = re.match(r'\.method[^\n]*\n(?:    \.locals \d+\n)\n*', a.t[s:e]); assert m, method; a.t = a.t[:s] + m.group(0) + text(add) + a.t[s + m.end():]
    def locals(a, method, n):
        s, e = a.span(method); part, k = re.subn(r'\.locals \d+', '.locals %d' % n, a.t[s:e], count=1); assert k == 1; a.t = a.t[:s] + part + a.t[e:]


def methods(t): return [(m.group(1), m.start(), m.end()) for m in re.finditer(r'^\.method [^\n]*? ?([\w$<>]+)\(.*?^\.end method\n', t, re.S | re.M)]


def modes(a, skip=()):
    """quick_save, the 50 MP mode, is asked per lens"""
    out, at, n = [], 0, 0
    for name, s, e in methods(a.t):
        part = a.t[s:e]
        if name not in skip:
            part, k = re.subn(r'(const-string (\w+), "quick_save"\n+\s*invoke-static \{\2\}, )Lmod/Fix/Pref;->MenuValue\(', r'\1' + P + 'mode(', part); n += k
        out += [a.t[at:s], part]; at = e
    a.t = ''.join(out) + a.t[at:]; return n


def common5(d, note):
    d = Path(d); a = Smali(d / 'acquire.smali')
    n = modes(a, RAW); assert n == 31, n
    for c, k in (('X96Dark483', 2), ('X96Merge478', 1)): b = Smali(d / (c + '.smali')); m = modes(b); assert m == k, (c, m); b.save()
    get = 'invoke-virtual {%s}, Landroid/hardware/camera2/CameraDevice;->getId()Ljava/lang/String;\nmove-result-object %s\n'; map3 = 'Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;'; put = P + 'put(Ljava/util/Map;Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;'
    role = 'invoke-static {%s}, ' + P + 'role(Ljava/lang/String;)Ljava/lang/String;\nmove-result-object %s\n'

    a.swap('hashCode', 'const-string v0, "quick_save"\ninvoke-static {v0}, ' + P + 'mode(Ljava/lang/String;)I', 'const-string v0, "quick_save"\ninvoke-static {v0}, ' + P + 'sheet(Ljava/lang/String;)I')
    a.start('whole467', 'invoke-static {}, ' + P + 'whole()Z\nmove-result p0\nreturn p0')

    # ---- the camera and its lens. The camera itself is opened with its own number
    a.swap('apply', 'const-string v1, "X96CAM"\ninvoke-interface {v3, v1, p2}, ' + map3, 'const-string v1, "X96CAM"\ninvoke-static {v3, v1, p2}, ' + put)
    a.swap('apply', 'const-string v6, "X96SM"\ninvoke-interface {v5, v6, v2}, ' + map3, 'const-string v6, "X96SM"\ninvoke-static {v5, v6, v2}, ' + put)
    eq = 'const-string v0, "%s"\ninvoke-virtual {v0, v2}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z\nmove-result v0\nif-eqz v0, %s\nconst-string v4, "%s"\ngoto/16 <use>\n%s\n'          # 448d: LMC's settings of this camera
    a.swap('apply', eq % ('3', '<b>', '', '<b>') + eq % ('4', '<c>', '_2', '<c>') + eq % ('5', '<d>', '_3', '<d>') + eq % ('9', '<e>', '_4', '<e>') + 'goto/16 <no>',
           'invoke-static {v2}, ' + P + 'suffix(Ljava/lang/String;)Ljava/lang/String;\nmove-result-object v4\nif-nez v4, \\g<use>\ngoto/16 \\g<no>')
    a.swap('apply', 'const-string v6, "X96_388 onConfigured device="\ninvoke-virtual {v7, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;\ninvoke-virtual {v7, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;',
           'const-string v6, "X96_388 onConfigured device="\ninvoke-virtual {v7, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;\ninvoke-virtual {v7, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;\n' + role % ('v1', 'v1'))
    a.swap('apply', get % ('p1', 'v0') + 'invoke-virtual {v11, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;',
           get % ('p1', 'v0') + 'invoke-virtual {v11, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;\n' + role % ('v0', 'v0'))
    a.swap('fire150', get % ('v14', 'v3') + 'const-string v0, "3"', get % ('v14', 'v3') + role % ('v3', 'v3') + 'const-string v0, "3"')
    a.swap('fire150', get % ('v14', 'v3') + 'invoke-virtual {v3, v4}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z', get % ('v14', 'v3') + role % ('v3', 'v3') + 'invoke-virtual {v3, v4}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z')
    a.swap('fire150', get % ('v14', 'v0') + 'const-string v1, "5"', get % ('v14', 'v0') + role % ('v0', 'v0') + 'const-string v1, "5"')

    # ---- keys: none of the X300 Ultra's, on the viewfinder or on the burst; the sensor mode of the 50 MP frames comes from X96Phone.burst
    a.swap('apply', 'check-cast p2, Lpic;\nconst-string v1, "3"\ninvoke-virtual {v1, v0}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z\nmove-result v1\nif-eqz v1, <a>\nconst-string v1, "x96_probe388_off.txt"',
           'check-cast p2, Lpic;\ngoto/16 :keys016\nconst-string v1, "3"\ninvoke-virtual {v1, v0}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z\nmove-result v1\nif-eqz v1, \\g<a>\nconst-string v1, "x96_probe388_off.txt"')
    a.swap('apply', 'invoke-static {p1, p2}, Lacquire;->fi(Ljava/lang/Object;Ljava/lang/Object;)V', ':keys016\ninvoke-static {p1, p2}, Lacquire;->fi(Ljava/lang/Object;Ljava/lang/Object;)V\ngoto/16 :done016')
    a.swap('apply', 'invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V\n<b>\n<c>\nreturn-object p2\n<d>\ninvoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;\nmove-result-object v9\nconst-string v1, "X96Setup396"',
           'invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V\n\\g<b>\n\\g<c>\n:done016\nreturn-object p2\n\\g<d>\ninvoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;\nmove-result-object v9\nconst-string v1, "X96Setup396"')
    key = 'new-instance v2, Landroid/hardware/camera2/CaptureRequest$Key;\nconst-string v3, "%s"\n'
    a.swap('fire150', 'move-result-object v12\n' + key % 'vivo.control.ai_highresolution', 'move-result-object v12\ngoto/16 :keys016\n' + key % 'vivo.control.ai_highresolution')
    a.swap('fire150', 'const/4 v6, 0x0\n<a>\nconst-string v0, "X96PT"', ':keys016\nconst/4 v6, 0x0\n\\g<a>\nconst-string v0, "X96PT"')
    a.swap('fire150', key % 'vivo.control.forceSensorMode', 'invoke-static {v14, v12}, ' + P + 'burst(Landroid/hardware/camera2/CameraDevice;Landroid/hardware/camera2/CaptureRequest$Builder;)V\ngoto/16 :burst016\n' + key % 'vivo.control.forceSensorMode')
    a.swap('fire150', 'invoke-virtual {v12, v2, v3}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V\n<a>\nconst-string v0, "X96MANUALNS"',
           'invoke-virtual {v12, v2, v3}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V\n\\g<a>\n:burst016\nconst-string v0, "X96MANUALNS"')

    # ---- the 50 MP stream of the session: its size; no companion for the X300 Ultra's decision frame (413), which so is not sent either (418c)
    a.swap('apply', 'const/16 v1, 0x2000\nconst/16 v2, 0x1800\nconst/16 v3, 0x20\nconst/16 v4, 0x20',
           'invoke-static {v0}, ' + P + 'wide(Ljava/lang/String;)I\nmove-result v1\ninvoke-static {v0}, ' + P + 'high(Ljava/lang/String;)I\nmove-result v2\nconst/16 v3, 0x20\nconst/16 v4, 0x20')
    a.off('apply', 'x96_yuv413_off.txt', 'v1'); a.off('fire150', 'x96_dec418_off.txt', 'v3')
    # frames: all of them at once, as many as GCam needs (a lost one is asked for again)
    a.swap('fire150', 'const/16 v4, 0x1c\n<a>\nif-ge v5, v4, <b>', 'const/16 v4, 0x20\nmove v5, v6\n\\g<a>\nif-ge v5, v4, \\g<b>')

    # ---- front camera: the cut of 135 (4096 x 3072 -> 4080 x 3064) only where the camera's own area is that of the X300 Ultra
    a.swap('apply', 'const/16 v2, 0xc00\nif-ne v1, v2, <no>\nnew-instance v10, LX96K;', 'const/16 v2, 0xc00\nif-ne v1, v2, \\g<no>\ninvoke-static {}, ' + P + 'front()Z\nmove-result v1\nif-eqz v1, \\g<no>\nnew-instance v10, LX96K;')

    # ---- no DCG: the second profile is one more set of settings for 50 MP, not 12 MP DCG (426); nothing of ours for DCG requests (pv) and its photo info (466). The AF temperature (404) is the X300 Ultra's
    s, e = a.span('pf'); k = 'const-string v1, "pref_lib_profile_selection_key"'; assert a.t.count(k, s, e) == 2; i = a.t.index(k, s); a.t = a.t[:i] + 'const-string v1, "x96_none016"' + a.t[i + len(k):]          # front camera: the profile stays (446 took it off DCG)
    a.swap('pf', 'const-string v2, "1"\ninvoke-virtual {v2, v1}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z\nmove-result v1\nif-eqz v1, <no>\nconst-string v1, "x96_p2dcg426_off.txt"', 'goto/16 \\g<no>\nconst-string v1, "x96_p2dcg426_off.txt"')
    a.off('exif162', 'x96_dcgiso466_off.txt')
    v = Smali(d / 'X96V.smali'); s, e = v.span('pv'); part, k = re.subn(r'invoke-static \{\}, Lacquire;->on\(\)Z\n+\s*move-result (\w+)\n', r'const/4 \1, 0x1\n', v.t[s:e]); assert k == 2, k; v.t = v.t[:s] + part + v.t[e:]
    v.start('ztemp404', 'return-void'); v.save()

    # ---- menu of the 50 MP modes
    s, e = a.span('mode217'); part = a.t[s:e]; i = part.index('    const/4 v2, 0x4\n'); j = part.index('    new-instance v6, Lacquire;'); a.t = a.t[:s] + part[:i] + text('''
        invoke-static {}, ''' + P + '''names()[Ljava/lang/CharSequence;
        move-result-object v3
        const-string v4, "quick_save"
        invoke-static {v4}, Lmod/Fix/Pref;->MenuValue(Ljava/lang/String;)I
        move-result v4
        invoke-static {v4}, ''' + P + '''line(I)I
        move-result v4''') + part[j:] + a.t[e:]
    a.swap('onClick', 'const-string v0, "quick_save"\ninvoke-static {p2}, Ljava/lang/String;->valueOf(I)Ljava/lang/String;', 'invoke-static {p2}, ' + P + 'chosen(I)I\nmove-result p2\nconst-string v0, "quick_save"\ninvoke-static {p2}, Ljava/lang/String;->valueOf(I)Ljava/lang/String;')

    assert a.t.count(TAG) == 1; a.t = a.t.replace(TAG, note + TAG); a.save()


def oppo5(d):
    d = Path(d); a = Smali(d / 'acquire.smali')
    # exposure: ISO 12800 where the vivo's 50 MP stream stops at 3200
    a.swap('valid149', 'const/16 v3, 0xc80', 'const/16 v3, 0x3200'); a.swap('fire150', 'const/16 v8, 0xc80', 'const/16 v8, 0x3200', 2); a.swap('fire150', 'const/16 v4, 0xc80', 'const/16 v4, 0x3200')
    for m in 'balET254', 'balISO254':
        a.swap(m, 'const/16 v2, 0xc80\nif-le v8, v2, <a>', 'const/16 v2, 0x3200\nif-le v8, v2, \\g<a>'); a.swap(m, 'const-wide/16 v10, 0xc80', 'const-wide/16 v10, 0x3200')
        a.swap(m, 'const-string v2, "X96MANUALNS"\ninvoke-interface {v0, v2}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;\nmove-result-object v1', 'invoke-static {}, ' + P + 'longest()J\nmove-result-wide v6\nconst-string v2, "X96MANUALNS"\ninvoke-interface {v0, v2}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;\nmove-result-object v1')
        a.swap(m, 'invoke-static {v10, v11}, Lacquire;->uw469(J)J', 'invoke-static {v10, v11}, ' + P + 'longest(J)J')
    b = Smali(d / 'X96Plan475.smali'); b.swap('both', 'const/16 v3, 0xc80', 'const/16 v3, 0x3200'); b.swap('both', 'const-wide/16 v8, 0xc80', 'const-wide/16 v8, 0x3200'); b.save()
    for m in 'balET209', 'balISO209': a.off(m, 'x96_iso_cap209_off.txt')
    a.start('cap468', 'return p0')
    a.off('cap158', 'x96_teleiso367_off.txt', 'v1'); a.swap('clamp159', 'if-eqz v0, <a>\ninstance-of v0, p0, Ljava/lang/Integer;', 'goto/16 \\g<a>\ninstance-of v0, p0, Ljava/lang/Integer;')
    a.off('apply', 'x96_tele50379_off.txt', 'v1')
    ob = 'Ljava/lang/Object;'; v149 = 'invoke-static {%s, %s}, Lacquire;->valid149(' + ob + ob + ')J'
    for e, i in ('v8', 'v9'), ('v6', 'v7'):          # GCam's frames over 200 ms: 200 ms and more ISO; first the long frame of two, then the only one
        new = 'invoke-static {%s, %s}, %splanIso(%s%s)%s\nmove-result-object %s\ninvoke-static {%s}, %splanEt(%s)%s\nmove-result-object %s\n' % (e, i, P, ob, ob, ob, i, e, P, ob, ob, e) + v149 % (e, i)
        a.swap('bracket149', v149 % (e, i) + '\nmove-result-wide v4', new + '\nmove-result-wide v4')
    a.swap('bracket149', 'const-wide/16 v10, 0x2\nmul-long/2addr v10, v2', 'const-wide/16 v10, 0x8\nmul-long/2addr v10, v2'); a.swap('bracket149', 'const/16 v10, 0x640', 'const/16 v10, 0x3200')
    # frames with the lens on its way
    a.swap('accept150', 'invoke-static {v6, v7, v0}, LX96Dark483;->offer(Ljava/util/Queue;Lpng;Landroid/media/Image;)V', 'invoke-static {v7}, ' + P + 'moving(Lpng;)Z\nmove-result v8\nif-eqz v8, :stay016\nreturn-void\n:stay016\ninvoke-static {v6, v7, v0}, LX96Dark483;->offer(Ljava/util/Queue;Lpng;Landroid/media/Image;)V')
    # steps made for the vivo's lenses and sensors: 14 mm lens correction and colour edges (445, 497) off, stripe fix (283) only with x9u_stripe283_on.txt
    a.off('rg', 'x96_uwldc445_off.txt')
    a.swap('stripe283', 'const-string v0, "x96_stripe283_off.txt"\ninvoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z\nmove-result v0\nif-nez v0, <a>', 'const-string v0, "x9u_stripe283_on.txt"\ninvoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z\nmove-result v0\nif-eqz v0, \\g<a>')
    a.swap('run', 'const-string v1, "9"\ninvoke-static {v14, v1}, Lacquire;->sz(Ljava/lang/StringBuilder;Ljava/lang/String;)V', 'const-string v1, "2"\ninvoke-static {v14, v1}, Lacquire;->sz(Ljava/lang/StringBuilder;Ljava/lang/String;)V')
    a.swap('apply', 'const-string v2, "X96CAM"\ninvoke-interface {v1, v2}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;\nmove-result-object v2\ncheck-cast v2, Ljava/lang/String;\ninvoke-static {v2}, Lacquire;->startGyro205(Ljava/lang/String;)V',
           'const-string v2, "X96_388_device"\ninvoke-interface {v1, v2}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;\nmove-result-object v2\ncheck-cast v2, Ljava/lang/String;\ninvoke-static {v2}, Lacquire;->startGyro205(Ljava/lang/String;)V')
    # GCam's small frames in RAW10 (RAW on Auto): X96Raw10 reads them for 187, 483 and 490
    a.swap('apply', 'invoke-static {p2}, LX96Dark483;->look(Ljava/lang/Object;)V\ninvoke-static {p2}, LX96Move490;->look(Ljava/lang/Object;)V', 'invoke-static {p2}, LX96Raw10;->look(Ljava/lang/Object;)V')
    a.swap('meter187', 'const-string v1, "X96_187 GR_METER skipped: metering frame not RAW_SENSOR"\ninvoke-static {v1}, Lacquire;->lg(Ljava/lang/String;)V', 'invoke-static {v11}, LX96Raw10;->quad(Lprw;)V')
    # noise of the 70 mm, photo info of camera 2 (9 is a vivo number)
    a.swap('apply', '<a>\nreturn-object v3\n<b>\nnew-instance v0, Ljava/lang/StringBuilder;', '\\g<a>\ninvoke-static {v3}, ' + P + 'noise(' + ob + ')' + ob + '\nmove-result-object v3\nreturn-object v3\n\\g<b>\nnew-instance v0, Ljava/lang/StringBuilder;')
    for m, r in ('exif163', 'v6'), ('remember163', 'v0'): a.swap(m, 'const-string %s, "9"' % r, 'const-string %s, "2"' % r)
    a.save()
    v = Smali(d / 'X96V.smali'); s, e = v.span('pv'); i = v.t.index('LX96V;->req152(', s); assert i < e; m = re.compile(r'    sget-object (\w+), Landroid/hardware/camera2/CaptureRequest;->CONTROL_AF_TRIGGER:').search(v.t, i, e)
    b = re.compile(r'invoke-virtual \{(\w+), \w+\}, Landroid/hardware/camera2/CaptureRequest\$Builder;->get\(').search(v.t, m.end(), e).group(1)
    v.t = v.t[:m.start()] + text('invoke-static {%s}, %sview(Landroid/hardware/camera2/CaptureRequest$Builder;)V' % (b, P)) + v.t[m.start():]; v.save()


def oppo2(d):
    """pmz.d, GCam's session: OPPO's kind of session and its two keys (012, 013, 015)"""
    a = Smali(Path(d) / 'pmz.smali'); s = 'Landroid/hardware/camera2/params/SessionConfiguration;'
    a.swap('d', 'iget v1, p1, Lprr;->a:I', 'iget v1, p1, Lprr;->a:I\ninvoke-static {v1}, ' + P + 'type(I)I\nmove-result v1')
    a.swap('d', '<a>\niget-object v1, p1, Lprr;->e:Lrss;\ninvoke-virtual {v1}, Lrss;->h()Z', '\\g<a>\niget-object v1, p0, Lpmz;->a:Landroid/hardware/camera2/CameraDevice;\ninvoke-static {v0, v1}, ' + P + 'session(' + s + 'Landroid/hardware/camera2/CameraDevice;)V\niget-object v1, p1, Lprr;->e:Lrss;\ninvoke-virtual {v1}, Lrss;->h()Z')
    a.save()


def add(d, *names, new=True):
    for n in names: assert (Path(d) / (n + '.smali')).exists() != new, n; shutil.copy(HERE / 'smali' / (n + '.smali'), Path(d) / (n + '.smali'))
