"""the text that stands in libx96cfa187.so: exactly as long as the one it replaces"""
from pathlib import Path
from mini import mini
def text(size):
    t = mini((Path(__file__).resolve().parent / 'merge474.glsl').read_text()).encode('ascii'); assert len(t) <= size, (len(t), size)
    return t + b'\n' * (size - len(t))
