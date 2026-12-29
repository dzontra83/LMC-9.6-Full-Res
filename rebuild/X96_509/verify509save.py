#!/usr/bin/env python3
"""python3 verify509save.py CLASSES2_507 CLASSES2_508 CLASSES5_509 photo.jpg ...: the test of ../X96_508/verify508save.py with the new X96Big508. GCam's report is read out of the photo after the file is written; here even the thread for it is
missing: nothing happens to the file"""
import runpy, sys
from pathlib import Path
sys.dont_write_bytecode = True; R = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(R / 'X96_467'))
import smalivm
real, seen = smalivm.VM.invoke, []


def invoke(s, kind, cls, sig, name, params, ret, v):
    if cls == 'LX96Big508;' and name == 'hand': seen.append(1); raise smalivm.JThrow('Ljava/lang/IllegalStateException;', 'no thread')
    return real(s, kind, cls, sig, name, params, ret, v)


smalivm.VM.invoke = invoke
try: runpy.run_path(str(R / 'X96_508/verify508save.py'), run_name='__main__')
finally: print('the report was asked for after %d photos' % len(seen)); assert seen
