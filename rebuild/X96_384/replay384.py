#!/usr/bin/env python3
"""Compare autofocus decisions on X96_383 AF_REQ and AF_FRAME telemetry.

The hardware measurements and callback order stay fixed. This exercises request
logic only. It cannot predict how the lens would move in response to 384.
"""
from collections import Counter
import argparse
import hashlib
from pathlib import Path
import re
import sys
from zipfile import ZipFile
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from test384 import VM, Dex, V, I, F, AF, FD, TR, AE, AB, INTENT, REG, AEREG, region

TRACE = 'c4520d69db216beffbdc5c929e4ed5ec5b1c567168917a2039c477d6d42c4daa'


def read_dex(p,tmp):
    if p.suffix == '.dex':
        return Dex(p)
    with ZipFile(p) as z:
        tmp.write_bytes(z.read('classes5.dex'))
    return Dex(tmp)


def num(fields,k,kind=int):
    try:
        return kind(fields[k])
    except (ValueError, KeyError):
        return None


def areas(s,k):
    part = re.search(r'\b'+k+r'=\[(.*?)\]',s)
    if not part:
        return []
    return [region(*map(int,g)) for g in
            re.findall(r'\(x:(\d+), y:(\d+), w:(\d+), h:(\d+), wt:(\d+)\)',part[1])]


def replay(lines,d):
    enabled = False
    vm = None
    counts = Counter()
    decisions, taps, resumes = [], [], []
    for line in lines:
        if not re.match(r'^\d{13} X96',line):
            continue
        t=int(line[:13])
        if 'X96_305 exact' in line:
            enabled = 'X96_383 ' in line and 'X96_384 ' not in line
            vm = None
            continue
        if not enabled:
            continue
        m=re.search(r'X96_090 open camera (\d+)',line)
        if m:
            vm=VM(d, m[1])
            vm.now=t
            vm.v['tt']=t
            vm.v['exp152']=int(vm.cam=='3')
            vm.live_sm=True
            vm.v['ro'][0]=I(4)
            reqs={}
            counts['opens']+=1
        if vm is None:
            continue
        vm.now=t
        k=dict(re.findall(r'\b(\w+)=([^ ,]+)',line))
        tag=num(k,'tag')
        if 'X96_152 AF_REQ ' in line:
            b={INTENT:I(num(k,INTENT)), AF:I(num(k,AF)), TR:I(num(k,TR)), REG:areas(line,REG),
               AEREG:areas(line,AEREG), AE:I(1), AB:I(3),
               'CONTROL_AE_PRECAPTURE_TRIGGER':I(num(k,'CONTROL_AE_PRECAPTURE_TRIGGER'))}
            crop=re.search(r'SCALER_CROP_REGION=Rect\((\d+), (\d+) - (\d+), (\d+)\)',line)
            if crop:
                b['SCALER_CROP_REGION']=dict(zip(('left','top','right','bottom'),map(int,crop.groups())))
            before=list(b[AEREG])
            # Real builder hook and trigger handling; preview/ZSL requests only.
            original_af=b[REG]
            original_ae=b[AEREG]
            vm.run(V, 'pv', start=1364, init={6:b,13:vm.v,14:{'a':b},15:tag})
            if num(k,AF)==1: assert b[AEREG]==before
            if num(k,TR)==1 and b[REG]:
                taps.append(b[REG][0])
            if num(k,INTENT) in (1,5):
                reqs[tag]=b
                if num(k,TR)==0:
                    vm.v['rl']={'a':b}
                    vm.v['ro']=vm.v.get('po',[I(num(k,AF)),None,original_af,original_ae])
                    if num(k,AF)==4 and tag==16:
                        resumes.append(b[AF].value)
        elif 'X96_152 AF_FRAME ' in line:
            counts['frames']+=1
            old=vm.v.get('m',0)
            dist=num(k,FD,float)
            vm.frame(dist=dist, lens=num(k,'LENS_STATE'), af=num(k,'CONTROL_AF_STATE'),
                     iso=num(k,'SENSOR_SENSITIVITY'), et=num(k,'SENSOR_EXPOSURE_TIME'),
                     delta=0, ts=num(k,'SENSOR_TIMESTAMP'), mode=num(k,'req_'+AF),
                     trigger=num(k,'req_'+TR), ae=num(k,'CONTROL_AE_STATE'),
                     regions=reqs.get(tag,{}).get(REG,[]))
            if vm.cam=='3' and vm.v.get('m')==2 and old!=2:
                counts['dark_holds']+=1
            if dist is not None and dist<=.01 and vm.v.get('af383Shot'):
                counts['far_snapshots']+=1
        elif 'X96_383 AF_STABLE ' in line:
            b=vm.burst()
            decisions.append((vm.cam,b[AF].value,b[FD].value if FD in b else None))
            print('Shutter',vm.cam,[x for x in vm.log[-2:] if 'AF_STABLE' in x])
    print('Open events',counts['opens'],'preview results',counts['frames'],
          'main dark holds',counts['dark_holds'],'snapshots at far stop',counts['far_snapshots'])
    print('Tap boxes',taps,'post-cancel tag 16 modes',resumes)
    return counts,decisions,taps,resumes


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path,help='383 APK or classes5.dex')
    p.add_argument('target',type=Path,help='384 APK or classes5.dex')
    p.add_argument('log',type=Path,help='383 x96.txt')
    args=p.parse_args()
    raw=args.log.read_bytes()
    lines=raw.decode(errors='replace').splitlines()
    with TemporaryDirectory() as tmp:
        out=[]
        for build,path in ((383,args.source),(384,args.target)):
            print('Build',build)
            d=read_dex(path,Path(tmp)/f'{build}.dex')
            out.append(replay(lines,d))
        if hashlib.sha256(raw).hexdigest()==TRACE:
            (a,ad,at,ar),(b,bd,bt,br)=out
            assert a['opens']==b['opens']==5 and a['frames']==b['frames']==1375
            assert a['dark_holds']==3 and b['dark_holds']==0
            assert a['far_snapshots']>0 and b['far_snapshots']==0
            assert ad==[('5',3,None)] and bd==[('5',0,.39661556)]
            assert at==[region()] and bt==[region(3133,1332,188,188,1000)]
            assert br==[3]
            print('PASS for 16 December 383 trace')


if __name__=='__main__':
    main()
