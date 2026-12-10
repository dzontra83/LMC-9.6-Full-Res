#!/usr/bin/env python3
"""Host interpreter checks on emitted 282 DEX, not ART/HAL validation."""
from pathlib import Path
src=Path(__file__).with_name('t223_base.py').read_text()
src=src.replace("        elif op == 'check-cast': pass", "        elif op == 'new-array': R[r[0]] = [None]*R[r[1]]\n        elif op == 'aput': R[r[1]][R[r[2]]] = R[r[0]]\n        elif op == 'check-cast': pass")
exec(src)
_base=call
class Session:
    def __init__(self,cid): self.cid=cid
class FileMock: pass
# The interpreter gives opaque object() instances to java.io.File and Key; retain
# path and key name by object identity, and persist a mock disk across worlds.
def call(w,sig,v):
    if 'ActivityThread;->currentApplication' in sig: return 'application'
    if 'Context;->getCacheDir' in sig: return 'cache'
    if 'String;->concat' in sig: return v[0]+v[1]
    if 'File;-><init>' in sig: w.files[v[0]]=v[2]; return None
    if 'File;->lastModified' in sig: return w.disk.get(w.files[v[0]],0)
    if 'File;->exists' in sig: return int(w.files[v[0]] in w.disk)
    if 'File;->createNewFile' in sig: w.disk[w.files[v[0]]]=w.now; return 1
    if 'File;->setLastModified' in sig: w.disk[w.files[v[0]]]=v[1]; return 1
    if 'CameraCaptureSession;->getDevice' in sig: return v[0]
    if 'CameraDevice;->getId' in sig: return v[0].cid
    if 'CameraDevice;->createCaptureRequest' in sig: assert v[1]==2; return Builder()
    if 'CaptureRequest$Key;-><init>' in sig: w.keys[v[0]]=v[1]; return None
    if 'CaptureRequest$Builder;->set' in sig: v[0].vals[w.keys.get(v[1],v[1])]=v[2]; return None
    if 'ImageReader;->getSurface' in sig: return 'RAW16'
    if 'CaptureRequest$Builder;->addTarget' in sig: v[0].vals.setdefault('targets',[]).append(v[1]); return None
    if 'CameraCaptureSession;->capture(' in sig:
        assert v[2:]==[0,0], 'must not feed real callback'; w.requests.append(v[1].vals); return 1
    return _base(w,sig,v)
def world(cid='3',mode=0,disk=None,now=100000):
    s=Session(cid); r=object(); w=World({'X96S':s,'X96WS282':s,'X96R':r,'X96WR282':r,'X96CAM':cid},now=now)
    w.on50=True; w.mode=mode; w.files={}; w.keys={}; w.requests=[]; w.disk={} if disk is None else disk; return w
def tick(w,n=4):
    for _ in range(n): run(w,'warm282',[])
checks=0
def ck(c,reason):
    global checks; assert c,reason; checks+=1
w=world(); tick(w,2); ck(not w.requests,'third metered result'); tick(w,1); ck(len(w.requests)==1,'once after third'); tick(w,9); ck(len(w.requests)==1,'once per session')
r=w.requests[0]; ck(r['targets']==['RAW16'],'one raw target'); ck(r['vivo.control.forceSensorMode']==[3],'main mode'); ck(r['SENSOR_EXPOSURE_TIME']==10000000 and r['SENSOR_SENSITIVITY']==100 and r['SENSOR_FRAME_DURATION']==33333333,'hidden exposure')
for cid,mode,want in [('5',0,[1]),('4',2,[4]),('9',2,[1]),('3',1,None)]:
    w=world(cid,mode); tick(w); ck(len(w.requests)==1 and w.requests[0].get('vivo.control.forceSensorMode')==want,'mode '+cid); 
    if cid=='9': ck(w.requests[0]['vivo.control.extLensInfo']==[1,200,2],'teleconverter')
for prop in ('X96STOP282','X96T','X96CB148'):
    w=world(); w.props[prop]='blocked'; tick(w); ck(not w.requests,prop)
for prop in ('X96WS282','X96WR282'):
    w=world(); w.props[prop]=object(); tick(w); ck(not w.requests,'stale '+prop)
w=world(); w.on50=False; tick(w); ck(not w.requests,'12MP')
w=world(); w.markers.add('x96_warm282_off.txt'); tick(w); ck(not w.requests,'off marker')
w=world('1'); tick(w); ck(not w.requests,'front')
w=world(); w.props['X96CAM']='5'; tick(w); ck(not w.requests,'old camera')
disk={}; w=world(disk=disk,now=100000); tick(w); ck(len(w.requests)==1,'initial stamp'); w=world(disk=disk,now=110000); tick(w); ck(not w.requests and any('cooldown' in l for l in w.logs),'rapid restart'); w=world(disk=disk,now=130000); tick(w); ck(len(w.requests)==1,'after cooldown'); w=world('5',disk=disk,now=130000); tick(w); ck(len(w.requests)==1,'lens-specific cooldown')
print('test_282:',checks,'checks PASS')
