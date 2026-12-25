"""shader text without comments and spare blanks"""
import re
def mini(t):
    out = []
    for l in re.sub(r'\\\n\s*', '', re.sub(r'//[^\n]*', '', t)).split('\n'):
        l = re.sub(r'\s+', ' ', l.strip())
        if l and l[0] != '#': l = re.sub(r' ?([-+*/=<>(){},;:?&|!^]+) ?', r'\1', l); l = re.sub(r'\b0\.(\d)', r'.\1', l); l = re.sub(r'(\d)\.0\b', r'\1.', l)
        elif l.startswith('#define X96') and '{' in l or l.startswith('#define X96Q'): i = l.index(')') + 1; l = l[:i] + ' ' + re.sub(r' ?([-+*/=<>(){},;:?&|!^]+) ?', r'\1', l[i:].strip())
        if l: out.append(l)
    # whole lines may stand on one line except the # ones
    r = ''
    for l in out: r += ('' if not r or r[-1] == '\n' else '\n') + l + '\n' if l[0] == '#' else l
    return r + ('' if r[-1] == '\n' else '\n')
if __name__ == '__main__': import sys; sys.stdout.write(mini(open(sys.argv[1]).read()))
