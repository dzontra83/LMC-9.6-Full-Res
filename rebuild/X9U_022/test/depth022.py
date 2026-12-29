"""python3 -I depth022.py libgcastartup.so      GCam's step that unpacks a frame for the merge (its text is read from the library, nothing of it is kept here), run with Mesa: 10-bit frames into the 16-bit and the 10-bit version. Needs gcc, libEGL, libGLESv2"""
import re, subprocess, sys, tempfile
from pathlib import Path
d = open(sys.argv[1], 'rb').read()
def part(name):
    m = re.search(rb'RELOAD_BEGIN ' + name + rb'\n', d); i = d.rfind(b'\0', 0, m.start()) + 1; return d[i:d.find(b'\0', i)].decode()
body = '\n'.join(part(n) for n in (b'kExtractBayerUniforms', b'kExtractBayerFunctions', b'kExtractBayerEntryPoint'))
head = '#version 320 es\nprecision highp float; precision highp int; precision highp sampler2D; precision highp usampler2D;\n%suniform vec4 tex_size; in vec2 tex_coord; out vec4 o_frag_color;\n'
if not re.search(r'uniform\s+vec4\s+tex_size', body): pass
else: head = head.replace('uniform vec4 tex_size; ', '')
with tempfile.TemporaryDirectory() as t:
    t = Path(t); (t / 'a').write_text(head % '#define COPY_16BIT_EXTRACTED_BAYER_TEX\n' + body); (t / 'b').write_text(head % '#define ZEROCOPY_TEXTURE\n' + body)
    subprocess.run(['gcc', '-O2', '-o', t / 'x', Path(__file__).with_name('depth022.c'), '-lEGL', '-lGLESv2', '-lm'], check=True)
    r = [subprocess.run([t / 'x', t / 'a', t / 'b', str(w), str(s)]).returncode for w, s in ((4096, 5120), (4080, 5120), (4080, 5100))]
print('ALL OK' if not any(r) else 'WRONG'); sys.exit(any(r))
