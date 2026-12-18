"""Host check for X96_421: runs the new prefix of balET254 / balISO254 in a tiny interpreter.
Usage: python3 verify421.py classes5.dex (from XENIUS_X96_421_UNSIGNED.apk). '420' = falls through to the 420 code."""
import sys,re
from pathlib import Path; sys.path.insert(0,str(Path(__file__).resolve().parent))
from dex import Dex
d=Dex(sys.argv[1])
def run(mi, ET, ISO, hdre, props, flags=(), zslframes=0):
    lines=d.dis(mi).splitlines()[1:]
    prog={}
    for l in lines:
        m=re.match(r'\s*(\d+): (\S+)\s*(.*)',l)
        if m: prog[int(m.group(1))]=(m.group(2),m.group(3))
    order=sorted(prog); nxt={a:b for a,b in zip(order,order[1:])}
    r={12:ET,14:ISO,15:hdre}; pc=0; res=None
    def R(x): return int(x.strip().lstrip('v'))
    while True:
        op,arg=prog[pc]
        if 'balET212' in prog[pc][1]: return ('orig','420')
        regs=re.findall(r'v(\d+)',arg)
        tgt=re.search(r'-> (\d+)',arg)
        if op.startswith('if-'):
            a=r[int(regs[0])]; b=r[int(regs[1])] if len(regs)>1 else 0
            if op in('if-eqz','if-nez') and not isinstance(a,(int,bool)): a=0 if a is None else 1
            c={'eqz':a==0,'nez':a!=0,'lez':a<=0,'gez':a>=0,'gtz':a>0,'le':a<=b,'gt':a>b}[op.split('-')[1]]
            pc=int(tgt.group(1)) if c else nxt[pc]; continue
        if op.startswith('goto'): pc=int(tgt.group(1)); continue
        if op=='const-string': r[int(regs[0])]=re.search(r"'(.*)'",arg).group(1)
        elif op.startswith('const'): r[int(regs[0])]=int(arg.split(',')[1])
        elif op.startswith('invoke'):
            if 'getProperties' in arg: last='PROPS'
            elif 'Map;->get' in arg: last=props.get(r[int(regs[1])])
            elif 'equals' in arg: last=int(r[int(regs[0])]==r[int(regs[1])])
            elif 'flag154' in arg: last=int(r[int(regs[0])] in flags)
            elif 'setZSLFrames' in arg: last=zslframes
            elif 'intValue' in arg or 'longValue' in arg: last=r[int(regs[0])]
            elif 'StringBuilder' in arg or '->lg' in arg: last=None
            else: raise Exception(arg)
        elif op.startswith('move-result'): r[int(regs[0])]=last
        elif op=='instance-of': r[int(regs[0])]=int(r[int(regs[1])] is not None)
        elif op in('check-cast','new-instance'): pass
        elif op=='cmp-long': a,b=r[int(regs[1])],r[int(regs[2])]; r[int(regs[0])]=(a>b)-(a<b)
        elif op=='move-wide': r[int(regs[0])]=r[int(regs[1])]
        elif op in('int-to-long','long-to-int'): r[int(regs[0])]=r[int(regs[1])]
        elif op=='mul-long': r[int(regs[0])]=r[int(regs[1])]*r[int(regs[2])]
        elif op=='div-long': r[int(regs[0])]=r[int(regs[1])]//r[int(regs[2])]
        elif op=='return-wide': return ('ET',r[int(regs[0])])
        elif op=='return': return ('ISO',r[int(regs[0])])
        else: raise Exception(op)
        pc=nxt[pc]
ET5,IS5=[m for m in d.code if d.dis(m).startswith('# Lacquire;->balET254')][0],[m for m in d.code if d.dis(m).startswith('# Lacquire;->balISO254')][0]
def both(ET,ISO,props,**k): return run(ET5,ET,ISO,0,props,**k)[1],run(IS5,ET,ISO,0,props,**k)[1]
P=lambda id,vet,viso,**x: dict({'X96ID':id,'X96VET':vet,'X96VISO':viso},**x)
cases=[
 # name, 420 ET, 420 ISO (input to balET254), props, expected (ET, ISO)
 ('tele VF 1/15 12800 (red)', 50000000,3200,P('5',66666664,12800),(66666667,3200)),
 ('tele VF 1/16.7 9084',      50000000,3200,P('5',59999965,9084),(66666667,3200)),
 ('tele VF 1/30 6000',        33333333,3200,P('5',33333333,6000),(62499999,3200)),
 ('tele VF 1/15 4551',        50000000,3200,P('5',66666664,4551),(66666667,3200)),
 ('200mm VF 1/15 12800',      50000000,3200,P('9',66666664,12800),(66666667,3200)),
 ('tele VF 1/12.5 12800',     50000000,3200,P('5',79999940,12800),(66666667,3200)),
 ('main dark (as 420)',       50000000,3200,P('3',66666666,4551),('420','420')),
 ('UW dark',                  50000000,3200,P('4',66666666,12800),('420','420')),
 ('tele VF ISO 3200',         50000000,3200,P('5',66666664,3200),('420','420')),
 ('tele off marker',          50000000,3200,P('5',66666664,12800),('420','420')),
 ('manual',                   50000000,3200,P('5',66666664,12800,X96MANUALNS=1),('420','420')),
 ('motion 378',               50000000,3200,P('5',66666664,12800),('420','420')),
]
bad=0
for name,ET,ISO,pr,exp in cases:
    k={}
    if name=='tele off marker': k['flags']=('x96_zslvf421_tele_off.txt',)
    if name=='motion 378': k['zslframes']=3
    got=both(ET,ISO,pr,**k); ok=got==exp; bad+=not ok
    print('%-26s %-22s %s'%(name,got,'ok' if ok else 'EXPECTED %s'%(exp,)))
h=run(ET5,50000000,3200,1,P('5',66666664,12800)); print('HDR+e',h); bad+=h[0]!='orig'
assert not bad, bad
print('all cases passed')
