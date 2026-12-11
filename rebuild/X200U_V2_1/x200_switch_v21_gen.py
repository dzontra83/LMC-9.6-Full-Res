"""X200U integration gate, original implementation using the local Probe v11 findings.
V2: detach RAW frames, restore GCam, then replay shutter into HDR+.
V2.1: check-cast v5 ShutterButton in click() before storing it (V2 was rejected by ART: VerifyError at 0x4E).
Original capture results are retained by physical timestamp.
"""
from dexgen_base import A

def add(g):
 M,S,T,F=g.M,g.S,g.T,g.Fd
 O='Ljava/lang/Object;'; ST='Ljava/lang/String;'; MAP='Ljava/util/Map;'; INT='Ljava/lang/Integer;'; LONG='Ljava/lang/Long;'; CLS='Ljava/lang/Class;'; FL='Ljava/lang/Float;'; TH='Ljava/lang/Thread;'; EX='Ljava/util/concurrent/Executor;'; ES='Ljava/util/concurrent/ExecutorService;'; Q='Ljava/util/concurrent/LinkedBlockingQueue;'; TU='Ljava/util/concurrent/TimeUnit;'; L='Ljava/util/List;'; COL='Ljava/util/Collections;'; AL='Ljava/util/ArrayList;'; H='Landroid/os/Handler;'; CR='Landroid/hardware/camera2/CaptureRequest;'; CB='Landroid/hardware/camera2/CaptureRequest$Builder;'; K='Landroid/hardware/camera2/CaptureRequest$Key;'; RES='Landroid/hardware/camera2/TotalCaptureResult;'; R='Landroid/hardware/camera2/CaptureResult;'; RK='Landroid/hardware/camera2/CaptureResult$Key;'; D='Landroid/hardware/camera2/CameraDevice;'; SE='Landroid/hardware/camera2/CameraCaptureSession;'; SC='Landroid/hardware/camera2/params/SessionConfiguration;'; SCallback='Landroid/hardware/camera2/CameraCaptureSession$StateCallback;'; CCallback='Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;'; OC='Landroid/hardware/camera2/params/OutputConfiguration;'; IC='Landroid/hardware/camera2/params/InputConfiguration;'; IR='Landroid/media/ImageReader;'; IM='Landroid/media/Image;'; PL='Landroid/media/Image$Plane;'; BB='Ljava/nio/ByteBuffer;'; BUF='Ljava/nio/Buffer;'; SU='Landroid/view/Surface;'; PMW='Lpmw;'; PRJ='Lprj;'; PLL='Lpll;'; AC='Lacquire;'; SW='LX2Switch;'; STC='LX2State;'; CAP='LX2Cap;'; RUN='Ljava/lang/Runnable;'; B='Ljava/lang/Boolean;'; SH='Lcom/google/android/apps/camera/ui/shutterbutton/ShutterButton;'
 log=M(AC,'lg','('+ST+')V'); props=M('Ljava/lang/System;','getProperties','()Ljava/util/Properties;'); get=M(MAP,'get','('+O+')'+O); put=M(MAP,'put','('+O+O+')'+O); rem=M(MAP,'remove','('+O+')'+O); box=M(INT,'valueOf','(I)'+INT); lbox=M(LONG,'valueOf','(J)'+LONG); eq=M(O,'equals','('+O+')Z'); ival=M(INT,'intValue','()I'); sleep=M('Landroid/os/SystemClock;','sleep','(J)V'); clock=M('Landroid/os/SystemClock;','elapsedRealtime','()J'); objinit=M(O,'<init>','()V'); wrapper=F(PMW,'a',SE)
 sf=[('dev',D),('config',SC),('wrap',PMW),('req',PRJ),('callback',PLL),('handler',H),('old',SE),('photo',SE),('reader',IR),('executor',ES),('result',RES),('et',LONG),('iso',INT),('fd',FL),('w','I'),('mode','I'),('closed','I'),('restored','I'),('shutter',SH),('count','I'),('queue','Ljava/util/concurrent/ConcurrentLinkedQueue;'),('meta','LX96C;')]; fields={n:F(SW,n,t) for n,t in sf}
 def ig(a,d,o,n): a.raw((0x52 if dict(sf)[n]=='I' else 0x54)|d<<8|o<<12,fields[n])
 def ip(a,s,o,n): a.raw((0x59 if dict(sf)[n]=='I' else 0x5b)|s<<8|o<<12,fields[n])
 def msg(a,s,r=0): a.cs(r,S('X200U V2 '+s));a.inv(0x71,log,[r])
 def pget(a,p,k,out,t=None,tmp=1): a.cs(tmp,S(k));a.inv(0x72,get,[p,tmp]);a.mro(out);a.t21(0x1f,out,T(t)) if t else None
 def pput(a,p,k,v,tmp=1): a.cs(tmp,S(k));a.inv(0x72,put,[p,tmp,v])
 def prm(a,p,k,tmp=1): a.cs(tmp,S(k));a.inv(0x72,rem,[p,tmp])
 def mov(a,d,s): a.raw(0x07|d<<8|s<<12)
 def ret(a,r=None): a.raw(0xe if r is None else 0x11|r<<8)
 def sl(a,ms,r=0): a.raw(0x16|r<<8,ms);a.inv(0x71,sleep,[r,r+1])
 def code(a,regs,ins,outs,catch=False):
  w=a.done();return (regs,ins,outs,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])]) if catch else (regs,ins,outs,w)
 def err(a,r=0): a.inv(0x6e,M(O,'toString','()'+ST),[r]);a.mro(r);a.inv(0x71,log,[r])
 def throw(a,s,r=0): a.t21(0x22,r,T('Ljava/lang/IllegalStateException;'));a.cs(r+1,S(s));a.inv(0x70,M('Ljava/lang/IllegalStateException;','<init>','('+ST+')V'),[r,r+1]);a.raw(0x27|r<<8)
 def supported(a,reg,tmp,fail,ok):
  for x in ('3','4','5'):
   a.cs(tmp,S(x));a.inv(0x6e,eq,[tmp,reg]);a.mr(tmp);a.b21(0x39,tmp,ok)
  a.go(fail);a.L(ok)
 # vendor keys: deliberately independent of X300's high-res request keys.
 a=A(); a.cs(0,S('android.hardware.vivocamera.VivoCameraManager'));a.inv(0x71,M(CLS,'forName','('+ST+')'+CLS),[0]);a.mro(0)
 a.c4(1,0);a.raw(0x23|2<<8|1<<12,T('['+CLS));a.cs(3,S('getInstance'));a.inv(0x6e,M(CLS,'getMethod','('+ST+'['+CLS+')Ljava/lang/reflect/Method;'),[0,3,2]);a.mro(3)
 a.raw(0x23|2<<8|1<<12,T('['+O));a.inv(0x6e,M('Ljava/lang/reflect/Method;','invoke','('+O+'['+O+')'+O),[3,1,2]);a.mro(4)
 a.c4(1,2);a.raw(0x23|2<<8|1<<12,T('['+CLS));a.raw(0x62|3<<8,F(INT,'TYPE',CLS));a.c4(1,0);a.raw(0x4d|3<<8,2|1<<8);a.c4(1,1);a.raw(0x4d|3<<8,2|1<<8)
 a.cs(3,S('setValue'));a.inv(0x6e,M(CLS,'getMethod','('+ST+'['+CLS+')Ljava/lang/reflect/Method;'),[0,3,2]);a.mro(5)
 a.c4(1,2);a.raw(0x23|2<<8|1<<12,T('['+O))
 for k,v in [(1,1),(33,2),(40,1)]:
  a.c16(1,k);a.inv(0x71,box,[1]);a.mro(3);a.c4(1,0);a.raw(0x4d|3<<8,2|1<<8);a.c4(1,v);a.inv(0x71,box,[1]);a.mro(3);a.c4(1,1);a.raw(0x4d|3<<8,2|1<<8);a.inv(0x6e,M('Ljava/lang/reflect/Method;','invoke','('+O+'['+O+')'+O),[5,4,2])
 msg(a,'keys set: 1=1, 33=2, 40=1');ret(a);keys=code(a,6,0,3)
 # observe GCam session descriptor and repeating call. No blocking here.
 a=A();a.L('t0');a.inv(0x71,props,[]);a.mro(0)
 a.iof(1,6,T(D));a.b21(0x38,1,'wrap');a.iof(1,7,T(SC));a.b21(0x38,1,'wrap');a.t21(0x1f,6,T(D));a.inv(0x6e,M(D,'getId','()'+ST),[6]);a.mro(2);supported(a,2,1,'r','cfg')
 pput(a,0,'X2dev',6);pput(a,0,'X2config',7)
 for k in ('X2wrap','X2req','X2cb','X2handler','X2result'): prm(a,0,k)
 a.inv(0x71,M(SW,'clearReady','()V'),[]);msg(a,'recorded original GCam SessionConfiguration');a.go('r')
 a.L('wrap');a.iof(1,6,T(PMW));a.b21(0x38,1,'cb');a.iof(1,7,T(PRJ));a.b21(0x38,1,'r');pput(a,0,'X2wrap',6);pput(a,0,'X2req',7);a.go('r')
 a.L('cb');a.iof(1,6,T(PLL));a.b21(0x38,1,'result');a.iof(1,7,T(H));a.b21(0x38,1,'r');pput(a,0,'X2cb',6);pput(a,0,'X2handler',7);a.go('r')
 a.L('result');a.iof(1,6,T(CR));a.b21(0x38,1,'r');a.iof(1,7,T(RES));a.b21(0x38,1,'r');pget(a,0,'X2req',2);a.b21(0x38,2,'r');a.t21(0x1f,2,T(PRJ));a.inv(0x71,M('Lpuq;','bp','(Lprd;)'+O),[2]);a.mro(2);a.b22(0x33,2,6,'r');pput(a,0,'X2result',7)
 a.L('r');a.L('t1');ret(a);a.L('h');a.raw(0x0d);ret(a);observe=code(a,8,2,3,True)
 # Suppress only the closure of the session that the worker deliberately replaced.
 a=A();a.inv(0x71,props,[]);a.mro(0);pget(a,0,'X2internalClose',2);a.b22(0x33,2,3,'normal');a.c4(2,0);ret(a,2);a.L('normal');ret(a,3);closed=code(a,4,1,2)
 # Start from real shutter button, only when selected 50MP on supported physical lens.
 a=A();a.L('t0');a.inv(0x71,M(AC,'pf','()Z'),[]);a.mr(0);a.b21(0x38,0,'normal');a.inv(0x71,props,[]);a.mro(0);pget(a,0,'X96CAM',2);a.b21(0x38,2,'normal');supported(a,2,1,'normal','rear')
 pget(a,0,'X2replay',2);a.b22(0x33,2,5,'checkbusy');prm(a,0,'X2replay');a.go('normal');a.L('checkbusy');pget(a,0,'X2busy',2);a.b21(0x39,2,'busy');a.t21(0x22,3,T(SW));a.inv(0x70,M(SW,'<init>','()V'),[3]);a.inv(0x6e,M(SW,'snapshot','()Z'),[3]);a.mr(2);a.b21(0x38,2,'notready')
 a.t21(0x1f,5,T(SH));ip(a,5,3,'shutter');a.inv(0x71,M(SW,'clearReady','()V'),[])  # V2.1: check-cast before iput (ART VerifyError 0x4E);pput(a,0,'X2busy',3);a.t21(0x22,2,T(TH));a.inv(0x70,M(TH,'<init>','('+RUN+')V'),[2,3]);a.inv(0x6e,M(TH,'start','()V'),[2]);msg(a,'shutter accepted; capturing real HDR+ inputs');a.go('consume')
 a.L('notready');msg(a,'NOT READY: no matching regular session/repeating request; do not use old mixed-stream path');a.go('consume')
 a.L('busy');msg(a,'ignored shutter while session switch active');a.L('consume');a.c4(0,0);ret(a,0)
 a.L('normal');a.L('t1');ret(a,5);a.L('h');a.raw(0x0d);err(a);a.c4(0,0);ret(a,0);click=code(a,6,1,3,True)
 a=A();a.inv(0x70,objinit,[0]);ret(a);init=code(a,1,1,1)
 # Snapshot immutable references while still on original preview. Validate wrapper and exact device.
 a=A();a.L('t0');a.inv(0x71,M(AC,'memv260','()I'),[]);a.mr(1);a.c16(2,3000);a.b22(0x35,1,2,'memok');msg(a,'memory below 3000 MB; refusing capture');a.go('no');a.L('memok');a.inv(0x71,props,[]);a.mro(0)
 for n,k,t in [('dev','X2dev',D),('config','X2config',SC),('wrap','X2wrap',PMW),('req','X2req',PRJ),('callback','X2cb',PLL),('handler','X2handler',H)]:
  pget(a,0,k,2,t);a.b21(0x38,2,'no');ip(a,2,7,n)
 pget(a,0,'X2result',2,RES);ip(a,2,7,'result');pget(a,0,'X96VET',2,LONG);ip(a,2,7,'et');pget(a,0,'X96VISO',2,INT);ip(a,2,7,'iso');pget(a,0,'X96FD',2,FL);ip(a,2,7,'fd');ig(a,2,7,'wrap');a.raw(0x54|3<<8|2<<12,wrapper);a.b21(0x38,3,'no');ip(a,3,7,'old')
 pget(a,0,'X96S',2);a.b22(0x33,2,3,'no');a.inv(0x6e,M(SE,'getDevice','()'+D),[3]);a.mro(2);ig(a,4,7,'dev');a.b22(0x33,2,4,'no');ig(a,2,7,'config');a.inv(0x6e,M(SC,'getSessionType','()I'),[2]);a.mr(2);a.b21(0x39,2,'no')
 a.inv(0x6e,M(D,'getId','()'+ST),[4]);a.mro(2);a.c16(4,8192);a.c4(5,4);a.cs(3,S('5'));a.inv(0x6e,eq,[3,2]);a.mr(3);a.b21(0x38,3,'nottele');a.c16(4,8160);a.c4(5,1);a.go('set');a.L('nottele');a.cs(3,S('4'));a.inv(0x6e,eq,[3,2]);a.mr(3);a.b21(0x38,3,'set');a.c4(5,0);a.L('set');ip(a,4,7,'w');ip(a,5,7,'mode');a.c4(0,1);a.raw(0xf);a.L('no');a.L('t1');a.c4(0,0);a.raw(0xf);a.L('h');a.raw(0x0d);err(a);a.c4(0,0);a.raw(0xf);snap=code(a,8,1,2,True)
 # StateCallback with independent bounded queue; restored preview forwards later lifecycle callbacks.
 qf=F(STC,'q',Q); df=F(STC,'delegate',SCallback); rf=F(STC,'ready','I')
 a=A();a.inv(0x70,M(SCallback,'<init>','()V'),[0]);a.raw(0x5b|1<<8,qf);a.raw(0x5b|2<<8,df);ret(a);si=code(a,3,3,1)
 virt=[]
 for nm in ('onConfigured','onConfigureFailed'):
  a=A();a.raw(0x54|0<<8|2<<12,qf);a.inv(0x6e,M(Q,'offer','('+O+')Z'),[0,3] if nm=='onConfigured' else [0,1]) if nm=='onConfigured' else None
  if nm!='onConfigured': a.cs(1,S('configure failed'));a.inv(0x6e,M(Q,'offer','('+O+')Z'),[0,1])
  ret(a);virt.append((nm,'('+SE+')V',1,code(a,4,2,2)))
 for nm in ('onClosed','onReady','onActive','onCaptureQueueEmpty'):
  a=A();a.raw(0x52|0<<8|2<<12,rf);a.b21(0x38,0,'r');a.raw(0x54|0<<8|2<<12,df);a.b21(0x38,0,'r');a.inv(0x6e,M(SCallback,nm,'('+SE+')V'),[0,3]);a.L('r');ret(a);virt.append((nm,'('+SE+')V',1,code(a,4,2,2)))
 a=A();a.raw(0x52|0<<8|2<<12,rf);a.b21(0x38,0,'r');a.raw(0x54|0<<8|2<<12,df);a.b21(0x38,0,'r');a.inv(0x6e,M(SCallback,'onSurfacePrepared','('+SE+SU+')V'),[0,3,4]);a.L('r');ret(a);virt.append(('onSurfacePrepared','('+SE+SU+')V',1,code(a,5,3,3)))
 g.cls(STC,SCallback,1,[('<init>','('+Q+SCallback+')V',0x10001,si)],virt,[],[('q',Q),('delegate',SCallback),('ready','I')])
 # Store exact sensor result by timestamp in the existing 281 metadata maps.
 CHM='Ljava/util/concurrent/ConcurrentHashMap;'; CC='LX96C;'; PA='Landroid/util/Pair;'; PNG='Lpng;'; PRW='Lprw;'; CQ='Ljava/util/concurrent/ConcurrentLinkedQueue;'; N='LTemporalBinning$N;'; V='Landroid/view/View;'; CP='LX2CopiedImage;'; PP='LX2CopiedPlane;'; RE='LX2Replay;'
 mf=F(CAP,'meta',CC)
 a=A();a.inv(0x70,M(CCallback,'<init>','()V'),[0]);a.raw(0x5b|1<<8,mf);ret(a);ci=code(a,2,2,1)
 a=A();msg(a,'HAL capture failure');ret(a);cf=code(a,5,4,1)
 a=A();a.raw(0x54|0<<8|5<<12,mf)
 for k,r in [('SENSOR_TIMESTAMP',1),('SENSOR_EXPOSURE_TIME',2),('SENSOR_SENSITIVITY',3)]:
  a.raw(0x62|4<<8,F(R,k,RK));a.inv(0x6e,M(R,'get','('+RK+')'+O),[8,4]);a.mro(r);a.b21(0x38,r,'r')
 a.t21(0x22,4,T(PA));a.inv(0x70,M(PA,'<init>','('+O+O+')V'),[4,2,3]);a.raw(0x54|2<<8|0<<12,F(CC,'meta',CHM));a.inv(0x72,put,[2,1,4]);a.raw(0x54|2<<8|0<<12,F(CC,'full153',CHM));a.inv(0x72,put,[2,1,8]);a.L('r');ret(a);cc=code(a,9,4,3)
 g.cls(CAP,CCallback,1,[('<init>','('+CC+')V',0x10001,ci)],[('onCaptureFailed','('+SE+CR+'Landroid/hardware/camera2/CaptureFailure;)V',1,cf),('onCaptureCompleted','('+SE+CR+RES+')V',1,cc)],[],[('meta',CC)])
 # Wait on the independent worker only. Returns exact configured session, or throws.
 a=A();a.raw(0x16|0<<8,8000);a.raw(0x62|2<<8,F(TU,'MILLISECONDS',TU));a.inv(0x6e,M(Q,'poll','(J'+TU+')'+O),[4,0,1,2]);a.mro(0);a.iof(1,0,T(SE));a.b21(0x38,1,'bad');a.t21(0x1f,0,T(SE));ret(a,0);a.L('bad');throw(a,'X200U session configuration failed or timed out');wait=code(a,5,1,4)
 # set verified scalar mode on builder (session params and still request).
 a=A();a.t21(0x22,0,T(K));a.cs(1,S('vivo.control.forceSensorMode'));a.t21(0x1c,2,T(INT));a.inv(0x70,M(K,'<init>','('+ST+CLS+')V'),[0,1,2]);a.inv(0x71,box,[4]);a.mro(1);a.inv(0x6e,M(CB,'set','('+K+O+')V'),[3,0,1]);ret(a);sensor=code(a,5,2,3)
 def setint(a,b,key,val):
  a.raw(0x62|2<<8,F(CR,key,K));a.c16(3,val);a.inv(0x71,box,[3]);a.mro(3);a.inv(0x6e,M(CB,'set','('+K+O+')V'),[b,2,3])
 def setlong(a,b,key,val):
  a.raw(0x62|2<<8,F(CR,key,K));a.raw(0x17|3<<8,val&65535,val>>16);a.inv(0x71,lbox,[3,4]);a.mro(3);a.inv(0x6e,M(CB,'set','('+K+O+')V'),[b,2,3])
 # Detached buffer: wrap a copied direct plane in an Image-compatible object, then the original GCam Lpng.
 # No HAL Image or HardwareBuffer survives the copy. 281's normal image close owns the detached plane.
 bfield=F(PP,'buffer',BB)
 a=A();a.inv(0x70,M(PL,'<init>','()V'),[0]);a.raw(0x5b|1<<8,bfield);ret(a);pi=code(a,2,2,1)
 a=A();a.raw(0x54|0<<8|1<<12,bfield);ret(a,0);pb=code(a,2,1,0)
 def cint(v):
  a=A();a.c16(0,v);a.raw(0xf);return code(a,2,1,0)
 g.cls(PP,PL,1,[('<init>','('+BB+')V',0x10001,pi)],[('getBuffer','()'+BB,1,pb),('getRowStride','()I',1,cint(16384)),('getPixelStride','()I',1,cint(2))],[],[('buffer',BB)])
 pf=F(CP,'plane',PP);tf=F(CP,'ts','J'); rect='Landroid/graphics/Rect;'
 a=A();a.inv(0x70,M(IM,'<init>','()V'),[0]);a.raw(0x5b|1<<8,pf);a.raw(0x5a|2<<8,tf);ret(a);ii=code(a,4,4,1)
 a=A();a.raw(0x53|0<<8|2<<12,tf);a.raw(0x10);its=code(a,3,1,0)
 a=A();a.raw(0x5a|1<<8,tf);ret(a);itsset=code(a,3,3,0)
 a=A();a.c4(0,1);a.raw(0x23|0<<8|0<<12,T('['+PL));a.raw(0x54|1<<8|2<<12,pf);a.c4(2,0);a.raw(0x4d|1<<8,0|2<<8);ret(a,0);ipl=code(a,3,1,0)
 a=A();a.c4(0,0);ret(a,0);null=code(a,2,1,0)
 a=A();a.t21(0x22,0,T(rect));a.c4(1,0);a.c4(2,0);a.c16(3,8192);a.c16(4,6144);a.inv(0x70,M(rect,'<init>','(IIII)V'),[0,1,2,3,4]);ret(a,0);icrop=code(a,6,1,5)
 a=A();a.raw(0x54|0<<8|2<<12,pf);a.b21(0x38,0,'r');a.c4(1,0);a.raw(0x5b|1<<8|2<<12,pf);a.raw(0x54|0<<8,bfield);a.inv(0x71,M(N,'x2release','('+BB+')V'),[0]);a.L('r');ret(a);iclose=code(a,3,1,1)
 g.cls(CP,IM,1,[('<init>','('+PP+'J)V',0x10001,ii)],[('getWidth','()I',1,cint(8192)),('getHeight','()I',1,cint(6144)),('getFormat','()I',1,cint(32)),('getTimestamp','()J',1,its),('setTimestamp','(J)V',1,itsset),('getPlanes','()['+PL,1,ipl),('getHardwareBuffer','()Landroid/hardware/HardwareBuffer;',1,null),('getCropRect','()'+rect,1,icrop),('close','()V',0x20001,iclose)],[],[('plane',PP),('ts','J')])
 # Copy each image row into an independently owned direct buffer. Native copy verifies size and stride and pads tele by CFA phase.
 a=A();a.c4(9,0);a.L('t0');a.inv(0x6e,M(IM,'getPlanes','()['+PL),[10]);a.mro(0);a.c4(1,0);a.raw(0x46,0|1<<8);a.t21(0x1f,0,T(PL));a.inv(0x6e,M(PL,'getRowStride','()I'),[0]);a.mr(1);a.inv(0x6e,M(PL,'getBuffer','()'+BB),[0]);a.mro(0);a.inv(0x6e,M(IM,'getWidth','()I'),[10]);a.mr(2);a.inv(0x6e,M(IM,'getHeight','()I'),[10]);a.mr(3);a.inv(0x71,M(N,'x2copy','('+BB+'III)'+BB),[0,1,2,3]);a.mro(9);mov(a,4,9);a.b21(0x39,4,'ok');throw(a,'X200U V2 RAW copy rejected',5);a.L('ok');a.inv(0x6e,M(IM,'getTimestamp','()J'),[10]);a.mrw(6);a.t21(0x22,5,T(PP));a.inv(0x70,M(PP,'<init>','('+BB+')V'),[5,4]);a.t21(0x22,8,T(CP));a.inv(0x70,M(CP,'<init>','('+PP+'J)V'),[8,5,6,7]);a.t21(0x22,4,T(PNG));a.inv(0x70,M(PNG,'<init>','('+IM+')V'),[4,8]);a.L('t1');a.inv(0x6e,M(IM,'close','()V'),[10]);ret(a,4);a.L('h');a.raw(0x0d|0<<8);a.inv(0x71,M(N,'x2release','('+BB+')V'),[9]);a.inv(0x6e,M(IM,'close','()V'),[10]);a.raw(0x27);copy=code(a,11,1,5,True)
 # Use the real 281 meter, not diagnostic ISO100 / 10 ms. Fail if no actual preview exposure exists.
 a=A();ig(a,1,8,'result');a.b21(0x38,1,'fallback');a.raw(0x62|0<<8,F(R,'SENSOR_EXPOSURE_TIME',RK));a.inv(0x6e,M(R,'get','('+RK+')'+O),[1,0]);a.mro(2);a.raw(0x62|0<<8,F(R,'SENSOR_SENSITIVITY',RK));a.inv(0x6e,M(R,'get','('+RK+')'+O),[1,0]);a.mro(6);a.b21(0x38,2,'fallback');a.b21(0x38,6,'fallback');a.go('apply');a.L('fallback');ig(a,2,8,'et');ig(a,6,8,'iso');a.L('apply');a.b21(0x38,2,'bad');a.b21(0x38,6,'bad');a.t21(0x1f,2,T(LONG));a.raw(0x62|0<<8,F(CR,'SENSOR_EXPOSURE_TIME',K));a.inv(0x6e,M(CB,'set','('+K+O+')V'),[7,0,2]);a.inv(0x6e,M(LONG,'longValue','()J'),[2]);a.mrw(2);a.raw(0x17|4<<8,33333333&65535,33333333>>16);a.inv(0x71,M('Ljava/lang/Math;','max','(JJ)J'),[2,3,4,5]);a.mrw(2);a.inv(0x71,lbox,[2,3]);a.mro(2);a.raw(0x62|0<<8,F(CR,'SENSOR_FRAME_DURATION',K));a.inv(0x6e,M(CB,'set','('+K+O+')V'),[7,0,2]);a.raw(0x62|0<<8,F(CR,'SENSOR_SENSITIVITY',K));a.inv(0x6e,M(CB,'set','('+K+O+')V'),[7,0,6]);msg(a,'using actual GCam viewfinder exposure and ISO');ret(a);a.L('bad');throw(a,'No GCam exposure available');exposure=code(a,9,2,4)
 # Independent queue and metadata survive 281 boundary/reset hooks during replay.
 a=A();a.b21(0x38,2,'r');a.L('loop');a.inv(0x6e,M(CQ,'poll','()'+O),[2]);a.mro(0);a.b21(0x38,0,'r');a.t21(0x1f,0,T(PNG));a.inv(0x6e,M(PNG,'close','()V'),[0]);a.go('loop');a.L('r');ret(a);discard=code(a,3,1,1)
 a=A();a.inv(0x71,props,[]);a.mro(0);a.cs(1,S('X2ready'));a.inv(0x72,rem,[0,1]);a.mro(2);a.t21(0x1f,2,T(CQ));a.inv(0x71,M(SW,'discard','('+CQ+')V'),[2]);prm(a,0,'X2meta');prm(a,0,'X2replay');ret(a);clearready=code(a,3,0,2)
 a=A();a.inv(0x71,props,[]);a.mro(0);pget(a,0,'X2ready',2,CQ);a.b21(0x38,2,'none');pget(a,0,'X2meta',3,CC);a.b21(0x38,3,'none');a.inv(0x6e,M(CQ,'poll','()'+O),[2]);a.mro(4);a.b21(0x38,4,'none');a.t21(0x1f,4,T(PNG));pput(a,0,'X96CB148',3);a.inv(0x71,M(AC,'map148','('+PRW+PNG+')V'),[5,4]);msg(a,'real copied RAW50 handed to GCam HDR+');ret(a,4);a.L('none');msg(a,'no real copied RAW50 left (281 emergency stand-in path)');a.c4(4,0);ret(a,4);take=code(a,6,1,3)
 # Replay actual user click on UI thread only after original viewfinder is restored and data is ready.
 shf=F(RE,'shutter',SH)
 a=A();a.inv(0x70,objinit,[0]);a.raw(0x5b|1<<8,shf);ret(a);ri=code(a,2,2,1)
 a=A();a.raw(0x54|0<<8|3<<12,shf);a.inv(0x71,props,[]);a.mro(1);pput(a,1,'X2replay',0,tmp=2);a.inv(0x6e,M(SH,'performClick','()Z'),[0]);prm(a,1,'X2replay',2);ret(a);rr=code(a,4,1,3)
 g.cls(RE,O,1,[('<init>','('+SH+')V',0x10001,ri)],[('run','()V',1,rr)],[RUN],[('shutter',SH)])
 # Capture worker. Only one output configuration is constructed for the fullres session.
 a=A();ig(a,0,15,'old');a.inv(0x71,props,[]);a.mro(1);pput(a,1,'X2internalClose',0,tmp=2);a.c4(2,1);ip(a,2,15,'closed');a.inv(0x6e,M(SE,'close','()V'),[0]);msg(a,'viewfinder session closed');sl(a,300);a.inv(0x71,M(SW,'keys','()V'),[])
 ig(a,0,15,'w');a.c16(1,6144);a.c16(2,32);a.c4(3,4);a.raw(0x17|4<<8,0,0x100);a.invr(0x77,M(IR,'newInstance','(IIIIJ)'+IR),0,6);a.mro(6);ip(a,6,15,'reader');a.inv(0x6e,M(IR,'getSurface','()'+SU),[6]);a.mro(7)
 a.t21(0x22,0,T(OC));a.inv(0x70,M(OC,'<init>','('+SU+')V'),[0,7]);a.inv(0x71,M(COL,'singletonList','('+O+')'+L),[0]);a.mro(2)
 a.t21(0x22,8,T(Q));a.inv(0x70,M(Q,'<init>','()V'),[8]);a.t21(0x22,4,T(STC));a.c4(5,0);a.inv(0x70,M(STC,'<init>','('+Q+SCallback+')V'),[4,8,5]);a.inv(0x71,M('Ljava/util/concurrent/Executors;','newSingleThreadExecutor','()'+ES),[]);a.mro(3);ip(a,3,15,'executor');a.t21(0x22,0,T(SC));a.c4(1,0);a.inv(0x70,M(SC,'<init>','(I'+L+EX+SCallback+')V'),[0,1,2,3,4]);mov(a,9,0)
 ig(a,10,15,'dev');a.c4(1,1);a.inv(0x6e,M(D,'createCaptureRequest','(I)'+CB),[10,1]);a.mro(1);ig(a,2,15,'mode');a.inv(0x71,M(SW,'sensor','('+CB+'I)V'),[1,2]);a.inv(0x6e,M(CB,'build','()'+CR),[1]);a.mro(1);a.inv(0x6e,M(SC,'setSessionParameters','('+CR+')V'),[9,1]);a.inv(0x6e,M(D,'createCaptureSession','('+SC+')V'),[10,9]);msg(a,'requested 50MP session with exactly one RAW16 output');a.inv(0x71,M(SW,'waitSession','('+Q+')'+SE),[8]);a.mro(11);ip(a,11,15,'photo');msg(a,'RAW-only session configured')
 a.c4(1,2);a.inv(0x6e,M(D,'createCaptureRequest','(I)'+CB),[10,1]);a.mro(1);a.inv(0x6e,M(CB,'addTarget','('+SU+')V'),[1,7]);ig(a,2,15,'mode');a.inv(0x71,M(SW,'sensor','('+CB+'I)V'),[1,2]);setint(a,1,'CONTROL_AE_MODE',0);a.inv(0x71,M(SW,'exposure','('+CB+SW+')V'),[1,15])
 # Freeze focus to actual viewfinder distance when present. Keep validated probe exposure for integration test.
 ig(a,5,15,'result');a.b21(0x38,5,'fdfallback');a.raw(0x62|2<<8,F(R,'LENS_FOCUS_DISTANCE',RK));a.inv(0x6e,M(R,'get','('+RK+')'+O),[5,2]);a.mro(5);a.b21(0x39,5,'fdapply');a.L('fdfallback');ig(a,5,15,'fd');a.L('fdapply');a.b21(0x38,5,'nofocus');setint(a,1,'CONTROL_AF_MODE',0);a.raw(0x62|2<<8,F(CR,'LENS_FOCUS_DISTANCE',K));a.inv(0x6e,M(CB,'set','('+K+O+')V'),[1,2,5]);a.L('nofocus');a.inv(0x6e,M(CB,'build','()'+CR),[1]);a.mro(1);a.c16(2,17);a.inv(0x71,M(COL,'nCopies','(I'+O+')'+L),[2,1]);a.mro(2);ig(a,3,15,'executor');a.t21(0x22,5,T(CC));a.inv(0x70,M(CC,'<init>','()V'),[5]);ip(a,5,15,'meta');a.t21(0x22,4,T(CAP));a.inv(0x70,M(CAP,'<init>','('+CC+')V'),[4,5]);a.t21(0x22,5,T(CQ));a.inv(0x70,M(CQ,'<init>','()V'),[5]);ip(a,5,15,'queue');a.inv(0x6e,M(SE,'captureBurstRequests','('+L+EX+CCallback+')I'),[11,2,3,4]);msg(a,'submitted 17-frame metered RAW16 burst')
 a.inv(0x71,clock,[]);a.mrw(8);a.c4(12,0);a.L('poll');ig(a,6,15,'reader');a.inv(0x6e,M(IR,'acquireNextImage','()'+IM),[6]);a.mro(7);a.b21(0x38,7,'check');a.inv(0x71,M(SW,'copy','('+IM+')'+PNG),[7]);a.mro(7);ig(a,6,15,'queue');a.inv(0x6e,M(CQ,'offer','('+O+')Z'),[6,7]);a.raw(0xd8|12<<8,12|1<<8);a.c16(0,17);a.b22(0x35,12,0,'done');a.go('poll');a.L('check');a.inv(0x71,clock,[]);a.mrw(0);a.raw(0xbc|0<<8|8<<12);a.raw(0x16|2<<8,8000);a.raw(0x31|4<<8,0|2<<8);a.b21(0x3b,4,'done');sl(a,10);a.go('poll');a.L('done');ip(a,12,15,'count');a.inv(0x71,M(ST,'valueOf','(I)'+ST),[12]);a.mro(0);a.cs(1,S('X200U V2 RAW frames copied /17: '));a.inv(0x6e,M(ST,'concat','('+ST+')'+ST),[1,0]);a.mro(0);a.inv(0x71,log,[0]);ret(a);capture=code(a,16,1,6)
 # Cleanup photo resources. Re-create original GCam viewfinder config; replace original wrapper's mutable field.
 a=A();ig(a,0,10,'photo');a.b21(0x38,0,'reader');a.inv(0x6e,M(SE,'close','()V'),[0]);sl(a,300,1);a.L('reader');ig(a,0,10,'reader');a.b21(0x38,0,'executor');a.inv(0x6e,M(IR,'close','()V'),[0]);a.L('executor');ig(a,0,10,'executor');a.b21(0x38,0,'closed');a.inv(0x72,M(ES,'shutdown','()V'),[0]);a.L('closed');ig(a,0,10,'closed');a.b21(0x38,0,'r');sl(a,300);a.inv(0x71,M(SW,'keys','()V'),[])
 ig(a,6,10,'config');a.t21(0x22,7,T(Q));a.inv(0x70,M(Q,'<init>','()V'),[7]);a.t21(0x22,4,T(STC));a.inv(0x6e,M(SC,'getStateCallback','()'+SCallback),[6]);a.mro(5);a.inv(0x70,M(STC,'<init>','('+Q+SCallback+')V'),[4,7,5]);a.t21(0x22,0,T(SC));a.inv(0x6e,M(SC,'getSessionType','()I'),[6]);a.mr(1);a.inv(0x6e,M(SC,'getOutputConfigurations','()'+L),[6]);a.mro(2);a.inv(0x6e,M(SC,'getExecutor','()'+EX),[6]);a.mro(3);a.inv(0x70,M(SC,'<init>','(I'+L+EX+SCallback+')V'),[0,1,2,3,4]);mov(a,8,0)
 a.inv(0x6e,M(SC,'getSessionParameters','()'+CR),[6]);a.mro(1);a.b21(0x38,1,'input');a.inv(0x6e,M(SC,'setSessionParameters','('+CR+')V'),[8,1]);a.L('input');a.inv(0x6e,M(SC,'getInputConfiguration','()'+IC),[6]);a.mro(1);a.b21(0x38,1,'create');a.inv(0x6e,M(SC,'setInputConfiguration','('+IC+')V'),[8,1]);a.L('create');ig(a,9,10,'dev');a.inv(0x6e,M(D,'createCaptureSession','('+SC+')V'),[9,8]);a.inv(0x71,M(SW,'waitSession','('+Q+')'+SE),[7]);a.mro(7)
 ig(a,0,10,'wrap');a.raw(0x5b|7<<8|0<<12,wrapper);a.inv(0x71,props,[]);a.mro(1);pput(a,1,'X96S',7,tmp=2);a.c4(1,1);a.raw(0x59|1<<8|4<<12,rf);ig(a,1,10,'req');ig(a,2,10,'callback');ig(a,3,10,'handler');a.inv(0x6e,M(PMW,'h','('+PRJ+PLL+H+')I'),[0,1,2,3]);a.c4(0,1);ip(a,0,10,'restored');msg(a,'RESTORED original GCam viewfinder and repeating request');a.L('r');ret(a);restore=code(a,11,1,5)
 # Worker catch regions separated so capture errors still restore, and restoration failure is explicitly logged.
 a=A();a.L('t0');a.inv(0x6e,M(SW,'capture','()V'),[3]);a.L('t1');a.go('restore');a.L('h');a.raw(0x0d);msg(a,'capture failed; restoring viewfinder',1);err(a);a.L('restore');a.L('t2');a.inv(0x6e,M(SW,'restore','()V'),[3]);a.L('t3');a.go('finish');a.L('h2');a.raw(0x0d);msg(a,'RESTORE FAILED: close and reopen app before retry',1);err(a);a.L('finish');ig(a,0,3,'restored');a.b21(0x38,0,'cleanup');ig(a,0,3,'count');a.c16(1,17);a.b22(0x33,0,1,'cleanup');a.L('t4');a.inv(0x6e,M(SW,'publish','()V'),[3]);a.L('t5');a.go('cleanup');a.L('h3');a.raw(0x0d);err(a);a.inv(0x71,M(SW,'clearReady','()V'),[]);a.L('cleanup');a.inv(0x71,props,[]);a.mro(0);pget(a,0,'X2ready',2);ig(a,1,3,'queue');a.b22(0x32,1,2,'done');a.inv(0x71,M(SW,'discard','('+CQ+')V'),[1]);a.L('done');prm(a,0,'X2busy');ret(a);w=a.done();run=(4,1,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h']),(a.lab['t2'],a.lab['t3']-a.lab['t2'],a.lab['h2']),(a.lab['t4'],a.lab['t5']-a.lab['t4'],a.lab['h3'])])
 # Validate results exist for every copied frame before exposing queue to GCam.
 a=A();ig(a,0,7,'queue');ig(a,1,7,'meta');a.raw(0x54|2<<8|1<<12,F(CC,'full153',CHM));a.inv(0x6e,M(CQ,'iterator','()Ljava/util/Iterator;'),[0]);a.mro(3);a.L('loop');a.inv(0x72,M('Ljava/util/Iterator;','hasNext','()Z'),[3]);a.mr(4);a.b21(0x38,4,'ok');a.inv(0x72,M('Ljava/util/Iterator;','next','()'+O),[3]);a.mro(4);a.t21(0x1f,4,T(PNG));a.inv(0x6e,M(PNG,'d','()J'),[4]);a.mrw(4);a.inv(0x71,lbox,[4,5]);a.mro(4);a.inv(0x72,get,[2,4]);a.mro(4);a.b21(0x38,4,'bad');a.go('loop');a.L('ok');a.inv(0x71,props,[]);a.mro(2);pput(a,2,'X2ready',0,tmp=3);pput(a,2,'X2meta',1,tmp=3);ig(a,4,7,'shutter');a.t21(0x22,5,T(RE));a.inv(0x70,M(RE,'<init>','('+SH+')V'),[5,4]);a.inv(0x6e,M(V,'post','('+RUN+')Z'),[4,5]);a.mr(6);a.b21(0x38,6,'bad');msg(a,'all 17 copied RAW frames and exact results ready, replaying GCam shutter');ret(a);a.L('bad');a.inv(0x71,M(SW,'clearReady','()V'),[]);msg(a,'missing metadata or replay rejected; no JPEG submitted');ret(a);publish=code(a,8,1,3)
 g.cls(SW,O,1,[('<init>','()V',0x10001,init),('keys','()V',9,keys),('observe','('+O+O+')V',9,observe),('closed','('+O+')'+O,9,closed),('click','('+O+')'+O,9,click),('waitSession','('+Q+')'+SE,9,wait),('sensor','('+CB+'I)V',9,sensor),('copy','('+IM+')'+PNG,9,copy),('exposure','('+CB+SW+')V',9,exposure),('clearReady','()V',9,clearready),('discard','('+CQ+')V',9,discard),('take','('+PRW+')'+PNG,9,take)],[('snapshot','()Z',1,snap),('capture','()V',1,capture),('restore','()V',1,restore),('publish','()V',1,publish),('run','()V',1,run)],[RUN],sf)
 return {'click':M(SW,'click','('+O+')'+O),'observe':M(SW,'observe','('+O+O+')V'),'closed':M(SW,'closed','('+O+')'+O),'keys':M(SW,'keys','()V'),'shutter':T(SH),'config':T(SC),'take':M(SW,'take','('+PRW+')'+PNG)}
