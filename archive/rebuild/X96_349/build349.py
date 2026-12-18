#!/usr/bin/env python3
"""X96_349. Exact parent: X96_348. Only classes4 changes (ModeButton.applyConfigFromPath).

Owner 2026-12-13 11:32: "when I load xml, it switches the lenses". 343/344 keep the stream (quick_save) and HDR mode
(pref_camera_hdr_plus_key) across an XML load; the selected lens (LMC `pref_aux_key`, read by LensValue.CurrentLens /
AuxButtonsLayout) still came from the XML. 349 keeps it too:
- before the copy (old 154, prefs still the current ones in memory): v2 = sp.getString("pref_aux_key", null)
- the reload/commit block also runs when only the lens has a value (old 175: if-nez v2 -> 179)
- before commit (old 238): if v2 != null, putString("pref_aux_key", v2).
All strings and method ids already in classes4. 348 (post-RAW boost request) is unchanged (the driver ignores it).

Usage: python3 build349.py XENIUS_X96_348_UNSIGNED.apk XENIUS_X96_349_UNSIGNED.apk
"""
import struct as s, hashlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '785bc25052ffb1ebf94054eacdba639bbacb9a26b169ba2471b1d6e9883fed11', 'parent is not exact X96_348'
z = zipfile.ZipFile(BASE)
C4 = z.read('classes4.dex')
assert hashlib.sha256(C4).hexdigest() == '8b203785bb3c79a54dfa1685e8de9cc3d5659a81e8ac41babf77cc7c04e5ff5a'
sys.path.insert(0, str(D.parent.parent / 'tools' / 'dex'))
import dex as dx, dexpatch as dp     # noqa: E402
tmp = D / 'base4.dex'; tmp.write_bytes(C4)
X = dx.Dex(str(tmp))
def MI(full):
    r = [i for i in range(len(X.methods)) if X.mname(i) == full]; assert len(r) == 1, full; return r[0]
SI = {v: i for i, v in enumerate(X.strings)}
APPLY = MI('Lmod/custom/ModeButton;->applyConfigFromPath(Ljava/lang/String;)V')
GETS = MI('Landroid/content/SharedPreferences;->getString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;')
PUTS = MI('Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;')
COMMIT = MI('Landroid/content/SharedPreferences$Editor;->commit()Z')
KEY = 'pref_aux_key'; assert KEY in SI
code = dp.Code(X.b, X.code[APPLY])
w0 = list(code.w); oc = {pc: w0[pc:pc + ln] for pc, ln, pay in dp.walk(w0) if not pay}
assert oc[154] == [0x0713, 1024] and oc[151][0] == 0x2070
assert oc[175] == [0x0b39, 4] and oc[177] == [0x0c38, 64] and oc[179] == [0x0e1a, SI['acquire']]
assert oc[233] == [0x0c38, 5] and oc[235] == [0x3072, PUTS, 0x0cad] and oc[238] == [0x1072, COMMIT, 0x000d]
assert oc[241] == [0x011a, SI['settings']] and oc[243] == [0x0212]
assert oc[84][1] == MI('Landroid/preference/PreferenceManager;->getDefaultSharedPreferences(Landroid/content/Context;)Landroid/content/SharedPreferences;') and oc[87] == [0x0d0c]
def iv(op, mid, *r): return [op | len(r) << 12, mid, sum(x << (4 * k) for k, x in enumerate(r))]
def cs(r, st): return [0x1a | r << 8, SI[st]]
# v13 = default prefs (in memory, before the copy) from 84 to 218; v2 free from 141 to 243; v14 temp
L3 = dp.insert(code, 238, lambda base, na: [0x0238, 7] + cs(14, KEY) + iv(0x72, PUTS, 13, 14, 2))
L2 = dp.insert(code, 175, lambda base, na: [0x0239, na(179) - base])
L1 = dp.insert(code, 154, lambda base, na: cs(14, KEY) + [0x0212] + iv(0x72, GETS, 13, 14, 2) + [0x020c])
dp.check(code)
new4 = dp.relocate(X.b, {APPLY: code.build()})
assert new4[12:32] == hashlib.sha1(new4[32:]).digest()
(D / 'classes4.dex').write_bytes(new4)
Y = dx.Dex(str(D / 'classes4.dex'))
assert Y.methods == X.methods and Y.strings == X.strings
for mi in X.code:
    if mi != APPLY: assert X.insns(mi) == Y.insns(mi), mi
assert list(Y.insns(APPLY)[1]) == code.w
print('PASS classes4: only applyConfigFromPath changed (+%d +%d +%d)' % (L1, L2, L3), code.tries)
tmp.unlink()

exec('def header(z,i):' + (D / 'build_x96_284.py').read_text().split('def header(z,i):', 1)[1].split('with zipfile.ZipFile(BASE) as a:', 1)[0])
NEW = {'classes4.dex': new4}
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
print('APK SHA256', hashlib.file_digest(OUT.open('rb'), 'sha256').hexdigest())
