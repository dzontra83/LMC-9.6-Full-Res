#!/usr/bin/env python3
"""The X300 Ultra's LMC settings file for another phone: 50 MP only (no profile 2 = DCG), the phone's own lens ids, names and levels; all the rest (look, library, patches, frames) stays as it is.

Usage: python3 -I xml_port.py X300U.xml x200u|x9u OUT.xml       (settings files are never committed)
What is left out: every key of profile 2, what the X300 Ultra's app noted about its own cameras (LMC looks for the cameras itself then), keys that no build reads any more."""
import re, sys
import xml.etree.ElementTree as ET
EL = re.compile(r'[ \t]*<(?:string|boolean|int|long|float)\s+name="([^"]*)"[^>]*?/>\n?|[ \t]*<(string|set)\s+name="([^"]*)"\s*>.*?</\2>\n?', re.S)
P2 = re.compile(r'_p\d(?=$|_)')
GONE = re.compile(r'^(pref_getbackid_|pref_getfrontid_|pref_list_\w*camera_key$|pref_get_enable_camera_key$|pref_camera_dirty_lens_history|capture_indicator_thumbnail_uri$|pref_camera_picturesize_|tooltip_|'
                  r'x96_af39[789]_mode$|x96_portrait401_mode$|x96_smart402_mode$|x96x_|x96_front_prof446$|x96_front_res446$|x96_p1_|x96_jpg447_dcg$|pref_lib_profile_(name|icon)_[2-6]$|'
                  r'(black_level_(r|gr|gb|b)|pref_black_level)_key_2$)')          # the last: measured on the 14 mm of the X300 Ultra; without it the phone's own black level counts
ALL = {'quick_save': '3', 'pref_capture_resolution': '1', 'pref_lib_profile_selection_key': '0', 'pref_aux_key': '0', 'x96_jpg447_last': 'main', 'x96_log_level': '1', 'pref_sensor_bayer_pattern_key_3': '0',
       'pref_lens_name_key': '1', 'pref_visible_button_key_5': '0'}
PHONE = {
    # 35 mm, 14 mm, 85 mm; the fourth and the fifth place are not used: hidden, and the main camera's id, so that the app never asks for camera 8 or 9 (85 mm with the converter)
    'x200u': (lambda k: lens(k) in ('4', '5'),
              {'pref_manual_camera_id_key_main': '3', 'pref_manual_camera_id_key_2': '4', 'pref_manual_camera_id_key_3': '5', 'pref_manual_camera_id_key_4': '3', 'pref_manual_camera_id_key_5': '3',
               'pref_lens_name_key_1': '35', 'pref_lens_name_key_2': '14', 'pref_lens_name_key_3': '85', 'pref_visible_button_key_4': '0'}),
    # 23 mm, 14 mm, 70 mm, 230 mm; the 10x says 256 for its black level, its 50 MP frames have 64 (choice 4); half HDR strength was for the X300 Ultra's converter only.
    # GCam's own streams (RAW on Auto = RAW10, viewfinder format, camera level) as DB has them: that is what ran on this phone up to X9U_015. The patches of the front camera belong to its RAW16.
    # Noise reduction and edges of the viewfinder as DB has them too (3 = MINIMAL, 1 = FAST): the X300 Ultra's 0 / 0 = off went with a grey, flat viewfinder on 3x and 10x at ISO 12800 / 16000 (X9U_016)
    'x9u': (lambda k: k in ('lib_hdr_strength_key_4', 'lib_fix_raw_sensor_key_front') or bool(re.match(r'pref_lib_\w+_key[12]_front$', k)),
            {**{k + l: '0' for k in ('raw_key', 'pref_fix_resolution_key', 'pref_preview_key', 'pref_c2a_key') for l in ('', '_2', '_3', '_4', '_front')}, 'pref_specify_res_key_front': '0',
             'pref_manual_camera_id_key_main': '2', 'pref_manual_camera_id_key_2': '3', 'pref_manual_camera_id_key_3': '4', 'pref_manual_camera_id_key_4': '5', 'pref_manual_camera_id_key_5': '2',
             'pref_lens_name_key_1': '1x', 'pref_lens_name_key_2': '0.6x', 'pref_lens_name_key_3': '3x', 'pref_lens_name_key_4': '10x', 'pref_black_level_key_4': '4', 'pref_denoise_key': '3', 'pref_edge_key': '1'})}


def lens(k):
    """the lens place a key is for: '' main, '2' ... '5', 'front'. The points of a curve and the profiles have numbers of their own"""
    if re.match(r'pref_(tone|gamma)curve_point_\d+$|pref_lib_profile_(name|icon)_\d$', k): return ''
    m = re.search(r'_(front|[2-5])$', k); return m.group(1) if m else ''
def names(t): return [m.group(1) or m.group(3) for m in EL.finditer(t)]
def load(t): return {e.get('name'): (e.tag, e.get('value') if e.get('value') is not None else sorted(x.text or '' for x in e) if e.tag == 'set' else e.text or '') for e in ET.fromstring(t.encode())}
def port(t, phone):
    drop, new = PHONE[phone]; new = {**ALL, **new}
    def one(m):
        k = m.group(1) or m.group(3); return '' if P2.search(k) or GONE.match(k) or drop(k) or k in new else m.group(0)
    o = EL.sub(one, t); i = o.rindex('</map>'); return o[:i] + ''.join('    <string name="%s">%s</string>\n' % kv for kv in new.items()) + o[i:]


if __name__ == '__main__':
    t = open(sys.argv[1], encoding='utf-8', newline='').read(); a = load(t); assert len(names(t)) == len(set(names(t))) == len(a), 'a part of the file was not understood'
    o = port(t, sys.argv[2]); b = load(o); assert len(names(o)) == len(b); open(sys.argv[3], 'w', encoding='utf-8', newline='').write(o)
    gone = [k for k in a if k not in b]; ch = {k: (a.get(k, ('', '-'))[1], b[k][1]) for k in b if a.get(k) != b[k]}
    assert not [k for k in b if P2.search(k)] and all(a[k] == b[k] for k in b if k not in ch)
    print('%d of %d keys stay as they are, %d left out (%d of them profile 2), %d new or changed:' % (len(b) - len(ch), len(a), len(gone), sum(bool(P2.search(k)) for k in gone), len(ch)))
    for k in sorted(ch): print('  %-36s %s -> %s' % ((k,) + ch[k]))
    print('left out besides profile 2:', ', '.join(sorted(k for k in gone if not P2.search(k))))
