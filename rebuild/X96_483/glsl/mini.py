"""shader text without comments and spare blanks; own local names shortened"""
import re
SHORT = {'accum_intensities': 'ai', 'accum_weights': 'aw', 'sampl_uv': 'uv', 'covariance': 'cv', 'rbmin': 'r1', 'rbmax': 'r2', 'gmin': 'g1', 'gmax': 'g2', 'grad': 'gd', 'cell': 'ce', 'X96QuadCov': 'X96J', 'X96Chan': 'X96C0'}
def ops(l):
    l = re.sub(r' ?([-+*/=<>(){},;:?&|!^]+) ?', r'\1', l); l = re.sub(r'\b0\.(\d)', r'.\1', l); return re.sub(r'(\d)\.0\b', r'\1.', l)
def mini(t, short=SHORT):
    out = []; t = re.sub(r'\\\n\s*', '', re.sub(r'//[^\n]*', '', t))
    for a, b in short.items(): assert not re.search(r'\b%s\b' % b, t), b; t = re.sub(r'\b%s\b' % a, b, t)
    for l in t.split('\n'):
        l = re.sub(r'\s+', ' ', l.strip())
        if l and l[0] != '#': l = ops(l)
        elif l.startswith('#define '):
            m = re.match(r'(#define \w+(?:\([^)]*\))?) (.*)', l)
            if m: l = m[1].replace(', ', ',') + ' ' + ops(m[2])
        elif l.startswith(('#if ', '#elif ')): l = re.sub(r' ?(&&|==|<) ?', r'\1', l)
        if l: out.append(l)
    r = ''                                             # only the # lines need lines of their own
    for l in out: r += ('' if not r or r[-1] == '\n' else '\n') + l + '\n' if l[0] == '#' else l
    return r + ('' if r[-1] == '\n' else '\n')
if __name__ == '__main__': import sys; sys.stdout.write(mini(open(sys.argv[1]).read()))
