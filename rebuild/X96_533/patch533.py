"""X96_533 on 532's classes5 and classes4, with tools/dex/pysmali.py (no apktool, no D8).
patch5(D)   X96Look533, X96Panel533 and X96Back533 are new. X96Lut492, the GPU step of the viewfinder: its shader knows the sliders; next: it also runs for them alone; draw: their numbers; still: the small still gets them too.
            acquire: press and the finished photo, both right behind X96Haze519; start line
patch4(D)   LMC's AuxButtonsLayout.onLayout: the lens buttons got their place, the button for the sliders comes beside them"""
import re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; R = HERE.parent
sys.path[:0] = [str(R.parent / 'tools/dex'), str(R / 'X96_467'), str(R / 'X9U_016')]
OLD = 'X96_532 rooms under lamps: bright highlights are not lifted'
NEW = 'X96_533 sliders for contrast, shadows, saturation, vibrance and tint, in the viewfinder and in the photo (off: x96_look533_off.txt); ' + OLD
LOOK, LUT = 'LX96Look533;->', 'LX96Lut492;->'
TAB = '    sget-object v4, %stab:Ljava/nio/ByteBuffer;\n\n' % LUT
ALONE = '''    invoke-static {}, LX96Look533;->on()Z

    move-result v0

    if-eqz v0, :look_0

    sget-boolean v0, LX96Lut492;->dead:Z

    if-nez v0, :cond_6

    invoke-static {}, LX96Lut492;->photo()Z

    move-result v0

    if-eqz v0, :cond_6

    if-eqz v4, :look_1

    sget-object v0, LX96Lut492;->name:Ljava/lang/String;

    invoke-virtual {v0}, Ljava/lang/String;->length()I

    move-result v0

    if-eqz v0, :look_1

    sget-object v0, LX96Lut492;->name:Ljava/lang/String;

    sget-object v2, LX96Lut492;->tabFor:Ljava/lang/String;

    invoke-virtual {v0, v2}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-nez v0, :cond_3

    :look_1
    invoke-static {}, LX96Look533;->plain()Ljava/nio/ByteBuffer;

    move-result-object v4

    goto :cond_3

    :look_0
'''


def method(t, name, f):
    """one method of a class' text, changed by f"""
    i = [m.start() for m in re.finditer(r'^\.method [^\n]*\b%s\(' % re.escape(name), t, re.M)]; assert len(i) == 1, (name, len(i)); j = t.index('.end method', i[0]); return t[:i[0]] + f(t[i[0]:j]) + t[j:]
def put(m, at, before='', after=''): assert m.count(at) == 1, (at, m.count(at)); return m.replace(at, before + at + after)
def shader():
    """X96Look533.FS, as it stands in the smali"""
    t = (HERE / 'smali/X96Look533.smali').read_text(); return re.search(r'^\.field static final FS:Ljava/lang/String; = ("[^\n]*")$', t, re.M)[1]


def patch5(D):
    for n in ('X96Back533', 'X96Look533', 'X96Panel533'): D.new((HERE / ('smali/%s.smali' % n)).read_text())
    t = D.text('Lacquire;'); assert 'Look533' not in t; t = put(t, OLD).replace(OLD, NEW)
    t = method(t, 'apply', lambda m: put(m, '    invoke-static {}, LX96Haze519;->press()V\n\n', after='    invoke-static {}, %spress()V\n\n' % LOOK)); t = method(t, 'rg', lambda m: put(m, '    invoke-static/range {v3 .. v10}, LX96Haze519;->go(JIIIIII)V\n\n', after='    invoke-static/range {v3 .. v10}, %sgo(JIIIIII)V\n\n' % LOOK)); D.take('Lacquire;', t)
    t = D.text('LX96Lut492;'); fs = re.findall(r'    const-string v4, "#version 300 es\\n#extension GL_OES_EGL_image_external_essl3[^\n]*"\n', t); assert len(fs) == 1
    t = t.replace(fs[0], '    const-string v4, %s\n' % shader())
    t = method(t, 'next', lambda m: put(put(m, TAB, after=ALONE), '    sget v5, %samount:F\n\n' % LUT, after='    invoke-static {v4, v5}, %smuch(Ljava/nio/ByteBuffer;F)F\n\n    move-result v5\n\n' % LOOK))
    t = method(t, 'draw', lambda m: put(m, '    iget v0, v0, %sua:I\n\n' % LUT, before='    iget v1, v0, %sprog:I\n\n    invoke-static {v1}, %sdraw(I)V\n\n' % (LUT, LOOK)))
    t = method(t, 'still', lambda m: put(m, '    .locals 13\n\n', after='    invoke-static {p0}, %sstill(Landroid/graphics/Bitmap;)V\n\n' % LOOK)); D.take('LX96Lut492;', t)
def patch4(D):
    c = 'Lmod/lens/mdmitriev/AuxButtonsLayout;'; t = D.text(c); D.take(c, method(t, 'onLayout', lambda m: put(m, '    invoke-virtual {p0}, %s->initButtons()V\n\n' % c, after='    invoke-static {p0}, LX96Panel533;->at(Landroid/view/View;)V\n\n')))
