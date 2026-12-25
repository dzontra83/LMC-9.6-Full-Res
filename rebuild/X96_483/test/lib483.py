#!/usr/bin/env python3
"""As ../../X96_479/test/lib479.py (the ARM library's own code in an emulator), for the merge text of 483. Usage: python3 -B lib483.py libx96cfa187.so libgcastartup.so"""
import sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent.parent; sys.dont_write_bytecode = True
sys.path.insert(0, str(R / 'X96_479' / 'test')); sys.path.insert(0, str(R / 'X96_483'))
import lib479, patch483
assert patch483.shader() != lib479.shader() and 'inversesqrt' in patch483.shader(); lib479.shader = patch483.shader
lib479.main()
