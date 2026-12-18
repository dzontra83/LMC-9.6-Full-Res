#!/usr/bin/env python3
"""X96_343. Exact parent: X96_342. Changes classes4 (ModeButton.applyConfigFromPath) and classes5 (gpu235 + marker).

1) Keep the shooting state when an LMC XML is loaded (owner 2026-12-13): the viewfinder XML switcher copies the XML
   file over the default shared_prefs file and restarts, so the XML's saved stream (quick_save: 0 ER, 2 GR3, 3 GR1)
   and HDR+ / HDR+e (pref_camera_hdr_plus_key: auto / on) replaced the current ones.
   classes4 ModeButton.applyConfigFromPath:
   - before the copy: read the current quick_save and pref_camera_hdr_plus_key (default prefs, in memory).
     The HDR key string is not in classes4; it is built from existing strings
     ("pref_ark_camera_id_key"[0:5] + [9:16] + "max_hdr_plus_burst_frame_count"[4:13] + "key").
   - after the copy: getSharedPreferences(<default name>, MODE_MULTI_PROCESS) reloads the copied XML from disk,
     then edit().putString(...) for the two keys (only those that had a value) and commit(). Every other XML
     preference is kept as loaded. Then the stock restart.
2) 235 (GCam GL contexts LOW priority) and 239 (GPU draw split) OFF by default (owner: GR1 is faster without them).
   gpu235(): x96_gpulow235_off.txt -> x96_gpulow235_on.txt, x96_gpusplit239_off.txt -> x96_gpusplit239_on.txt,
   branches inverted. 240 (sabre cap) unchanged.

Usage: python3 build343.py XENIUS_X96_342_UNSIGNED.apk XENIUS_X96_343_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'f5750175d478ae91a485e062ae2d3b372ea8c661105e3d89e8ea7cc1e021a580', 'parent is not exact X96_342'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
C4 = z.read('classes4.dex')
sys.path.insert(0, str(D))
sys.path.insert(0, str(D.parent.parent / 'tools' / 'dex'))
import dexinfo as d, reloc306 as p   # noqa: E402
import dex as dx, dexpatch as dp     # noqa: E402

# ---------------------------------------------------------------- classes5: 235 / 239 default off
assert hashlib.sha256(d.b).hexdigest() == '4bac8039a50e714888f98c35335282c194fa8ebe780548607a3a184d2229a713'
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
FLAG, GPU = M('Lacquire;', 'flag154'), M('Lacquire;', 'gpu235')
def code_of(mi): co = d.codes[mi]; return list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))
OLDMSG = {d.strings[x[1]] for mi in d.codes for j, x in d.ins(code_of(mi))
          if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
assert len(OLDMSG) == 1 and 'X96_342' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_343 XML load keeps stream + HDR mode, 235/239 off by default (x96_gpulow235_on.txt, x96_gpusplit239_on.txt); NO WARMUP')
O235, N235, O239, N239 = 'x96_gpulow235_off.txt', 'x96_gpulow235_on.txt', 'x96_gpusplit239_off.txt', 'x96_gpusplit239_on.txt'
assert NEWMSG != OLDMSG
p.strings = sorted(set(d.strings + [NEWMSG, N235, N239])); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]
for a, b in ((OLDMSG, NEWMSG), (O235, N235), (O239, N239)): p.remap[d.strings.index(a)] = p.SI[b]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
def code_of(mi): co = d.codes[mi]; return list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))
S = d.strings.index
o = dict(d.ins(code_of(GPU)))
assert o[0] == [0x1112] and o[1] == [0x001a, S(O235)] and o[3] == [0x1071, FLAG, 0] and o[6] == [0x000a]
assert o[7] == [0x0038, 0x0003] and o[9] == [0x0112]
assert o[10] == [0x001a, S(O239)] and o[12] == [0x1071, FLAG, 0] and o[15] == [0x000a] and o[16] == [0x0039, 0x0008]
for k in (O235, O239):
    assert sum(1 for mi in d.codes for j, x in d.ins(code_of(mi)) if x[0] & 255 == 0x1a and x[1] == S(k)) == 1, k
p.REPL = {GPU: {7: [0x0039, 0x0003],      # 235: mode bit stays 1 only when x96_gpulow235_on.txt exists
                16: [0x0038, 0x0008]}}    # 239: split only when x96_gpusplit239_on.txt exists
users = {mi for mi in d.codes for j, x in d.ins(code_of(mi)) if x[0] & 255 == 0x1a and x[1] == S(OLDMSG)}
assert len(users) == 1
CHANGED = {GPU} | users
helper = bytes(p.build())
assert helper[12:32] == hashlib.sha1(helper[32:]).digest() and s.unpack_from('<I', helper, 8)[0] == zlib.adler32(helper[12:]) & 0xffffffff
(D / 'classes5.dex').write_bytes(helper)

hctx = {'data': helper, '__name__': 'scan'}
exec((D / 'dexinfo.py').read_text().replace("Path(__file__).resolve().with_name('base.dex').read_bytes()", 'data')
     .split("if __name__=='__main__':")[0], hctx)
assert hctx['methods'] == d.methods
for i, oo in hctx['codes'].items():
    n = s.unpack_from('<I', helper, oo + 12)[0]; ww = list(s.unpack_from('<%dH' % n, helper, oo + 16))
    if i in CHANGED: continue
    mapped = []
    for j, x in d.ins(code_of(i)):
        x = list(x)
        if x[0] & 255 == 0x1a: x[1] = p.remap[x[1]]
        elif x[0] & 255 == 0x1b: st = p.remap[x[1] | x[2] << 16]; x[1] = st & 65535; x[2] = st >> 16
        mapped += x
    assert ww == mapped, hex(i)
ng = dict(hctx['ins'](list(s.unpack_from('<%dH' % s.unpack_from('<I', helper, hctx['codes'][GPU] + 12)[0], helper, hctx['codes'][GPU] + 16))))
assert hctx['strings'][ng[1][1]] == N235 and hctx['strings'][ng[10][1]] == N239 and ng[7] == [0x0039, 3] and ng[16] == [0x0038, 8]
print('PASS classes5: only gpu235 (+ marker user) changed; 235/239 strings and branches flipped')

# ---------------------------------------------------------------- classes4: keep stream + HDR mode on XML load
assert hashlib.sha256(C4).hexdigest() == hashlib.sha256(z.read('classes4.dex')).hexdigest()
tmp4 = D / 'base4.dex'; tmp4.write_bytes(C4)
X = dx.Dex(str(tmp4))
def MI(full):
    r = [i for i in range(len(X.methods)) if X.mname(i) == full]; assert len(r) == 1, full; return r[0]
SI4 = {v: i for i, v in enumerate(X.strings)}
APPLY = MI('Lmod/custom/ModeButton;->applyConfigFromPath(Ljava/lang/String;)V')
GDSP = MI('Landroid/preference/PreferenceManager;->getDefaultSharedPreferences(Landroid/content/Context;)Landroid/content/SharedPreferences;')
SUB = MI('Ljava/lang/String;->substring(II)Ljava/lang/String;')
CAT = MI('Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;')
GETS = MI('Landroid/content/SharedPreferences;->getString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;')
EDIT = MI('Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;')
PUTS = MI('Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;')
COMMIT = MI('Landroid/content/SharedPreferences$Editor;->commit()Z')
CGSP = MI('Landroid/content/Context;->getSharedPreferences(Ljava/lang/String;I)Landroid/content/SharedPreferences;')
GDSPN = MI('Landroid/preference/PreferenceManager;->getDefaultSharedPreferencesName(Landroid/content/Context;)Ljava/lang/String;')
for k in ('pref_ark_camera_id_key', 'max_hdr_plus_burst_frame_count', 'key', 'quick_save', 'settings'): assert k in SI4, k
assert 'pref_ark_camera_id_key'[0:5] + 'pref_ark_camera_id_key'[9:16] + 'max_hdr_plus_burst_frame_count'[4:13] + 'key' == 'pref_camera_hdr_plus_key'
code = dp.Code(X.b, X.code[APPLY])
assert (code.regs, code.ins, code.outs) == (16, 2, 4) and code.tries == [[17, 149, 0]]
w0 = list(code.w)
oc = dict(dp_ins for dp_ins in [(pc, w0[pc:pc + ln]) for pc, ln, pay in dp.walk(w0) if not pay])
# v0 = context (iget-object v0, this), v4 = default prefs name, v2 = target path; copy loop 88..116 uses v1,v2,v4..v9
assert oc[0][0] == 0xe054
assert oc[50] == [0x1071, GDSPN, 0x0000] and oc[53] == [0x040c]
assert oc[83] == [0x0422, oc[83][1]] and oc[116] == [0x106e, oc[116][1], 0x0006]
assert oc[119] == [0x011a, SI4['settings']] and oc[122][1] == CGSP
for pc, ins in oc.items():                    # v3 / v10..v14 are not used at or after 83 in the stock code
    if pc >= 83:
        op = ins[0] & 255
        regs = set()
        if 0x6e <= op <= 0x72:
            a = ins[0] >> 12; g = ins[2]; regs = {(g >> (4 * k)) & 15 for k in range(min(a, 4))} | ({(ins[0] >> 8) & 15} if a == 5 else set())
        elif op in (0x0c, 0x0a, 0x0d, 0x12, 0x1a, 0x22, 0x1c, 0x14, 0x15, 0x13, 0x23):
            regs = {(ins[0] >> 8) & (15 if op == 0x12 else 255)}
        elif op in (0x38, 0x39): regs = {(ins[0] >> 8) & 255}
        elif op == 0x3d: regs = {(ins[0] >> 8) & 255}
        elif op == 0x23: regs = {(ins[0] >> 8) & 15, ins[0] >> 12}
        assert not regs & {3, 10, 11, 12, 13, 14}, (pc, ins)

def i35(mid, *r):
    return [0x0071 | 0 | len(r) << 12, mid, sum(x << (4 * k) for k, x in enumerate(r))]
def iv(op, mid, *r): return [op | len(r) << 12, mid, sum(x << (4 * k) for k, x in enumerate(r))]
def cs(r, st): return [0x1a | r << 8, SI4[st]]
def c4(r, v): return [0x12 | r << 8 | (v & 15) << 12]
def c16(r, v): return [0x13 | r << 8, v & 0xffff]
def mr(r): return [0x0c | r << 8]

def blockA(base, na):
    a = [0x07 | 3 << 8 | 4 << 12]
    a += iv(0x71, GDSP, 0) + mr(13)
    a += cs(14, 'pref_ark_camera_id_key') + c4(11, 0) + c4(12, 5) + iv(0x6e, SUB, 14, 11, 12) + mr(10)
    a += c16(11, 9) + c16(12, 16) + iv(0x6e, SUB, 14, 11, 12) + mr(11) + iv(0x6e, CAT, 10, 11) + mr(10)
    a += cs(14, 'max_hdr_plus_burst_frame_count') + c4(11, 4) + c16(12, 13) + iv(0x6e, SUB, 14, 11, 12) + mr(11)
    a += iv(0x6e, CAT, 10, 11) + mr(10)
    a += cs(11, 'key') + iv(0x6e, CAT, 10, 11) + mr(10)
    a += cs(14, 'quick_save') + c4(12, 0) + iv(0x72, GETS, 13, 14, 12) + mr(11)
    a += iv(0x72, GETS, 13, 10, 12) + mr(12)
    return a

def blockB(base, na):
    # if (v11 != null || v12 != null) { sp = ctx.getSharedPreferences(name, 4); e = sp.edit(); put...; commit }
    body = []
    put_q = cs(14, 'quick_save') + iv(0x72, PUTS, 13, 14, 11)
    put_h = iv(0x72, PUTS, 13, 10, 12)
    head = c4(14, 4) + iv(0x6e, CGSP, 0, 3, 14) + mr(13) + iv(0x72, EDIT, 13) + mr(13)
    # layout: [if-nez v11 ->G] [if-eqz v12 ->END] G: head [if-eqz v11 ->H] put_q H: [if-eqz v12 ->C] put_h C: commit END:
    seg_head = head
    L1 = 2; L2 = 2
    G = L1 + L2
    H = G + len(seg_head) + 2 + len(put_q)
    Cp = H + 2 + len(put_h)
    END = Cp + 3
    out = [0x39 | 11 << 8, G - 0] + [0x38 | 12 << 8, END - 2]
    out += seg_head
    pcq = len(out); out += [0x38 | 11 << 8, H - pcq] + put_q
    pch = len(out); out += [0x38 | 12 << 8, Cp - pch] + put_h
    assert len(out) == Cp
    out += iv(0x72, COMMIT, 13)
    assert len(out) == END
    return out

LB = dp.insert(code, 119, blockB)
LA = dp.insert(code, 83, blockA)
dp.check(code)
new4 = dp.relocate(X.b, {APPLY: code.build()})
assert new4[12:32] == hashlib.sha1(new4[32:]).digest()
(D / 'classes4.dex').write_bytes(new4)
Y = dx.Dex(str(D / 'classes4.dex'))
assert Y.methods == X.methods and Y.strings == X.strings
for mi in X.code:
    if mi != APPLY: assert X.insns(mi) == Y.insns(mi), mi
hdr, nw = Y.insns(APPLY)
assert hdr == (16, 2, 4, 1) and list(nw) == code.w
print('PASS classes4: only applyConfigFromPath changed (+%d +%d code units), strings/methods unchanged' % (LA, LB))
tmp4.unlink()

exec('def header(z,i):' + (D / 'build_x96_284.py').read_text().split('def header(z,i):', 1)[1].split('with zipfile.ZipFile(BASE) as a:', 1)[0])
NEW = {'classes5.dex': helper, 'classes4.dex': new4}
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT, 'w', allowZip64=False, compresslevel=6) as dst:
    for entry in src.infolist():
        i = copy.copy(entry); i._compresslevel = 6
        if i.filename in NEW: header(dst, i); dst.writestr(i, NEW[i.filename])
        else: copyraw(dst, src, i, entry)
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT) as dst, OUT.open('rb') as f:
    assert dst.testzip() is None and src.namelist() == dst.namelist()
    for i in dst.infolist():
        assert dst.read(i.filename) == NEW.get(i.filename, src.read(i.filename)), i.filename
        if i.compress_type == 0:
            f.seek(i.header_offset + 26); nn, e = s.unpack('<HH', f.read(4))
            assert (i.header_offset + 30 + nn + e) % (16384 if i.filename.startswith('lib/') else 4) == 0, i.filename
    print('APK CRC, byte equality, alignment PASS', len(dst.infolist()))
print('classes4 SHA256', hashlib.sha256(new4).hexdigest())
print('classes5 SHA256', hashlib.sha256(helper).hexdigest())
print('APK SHA256', hashlib.file_digest(OUT.open('rb'), 'sha256').hexdigest())
