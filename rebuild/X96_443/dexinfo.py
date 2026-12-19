import struct as s
from pathlib import Path
b=Path(__file__).resolve().with_name('base.dex').read_bytes()
def u4(o):return s.unpack_from('<I',b,o)[0]
def u2(o):return s.unpack_from('<H',b,o)[0]
def leb(o):
 v=0;sh=0
 while True:
  x=b[o];o+=1;v|=(x&127)<<sh;sh+=7
  if x<128:return v,o
strings=[]
for i in range(u4(56)):
 o=u4(u4(60)+4*i);_,o=leb(o);strings.append(b[o:b.index(0,o)].decode('utf8','replace'))
types=[strings[u4(u4(68)+4*i)] for i in range(u4(64))]
methods=[]
for i in range(u4(88)):
 o=u4(92)+8*i;p=u4(76)+12*u2(o+2);a=u4(p+8);methods.append((types[u2(o)],strings[u4(o+4)],'('+''.join(types[u2(a+4+2*j)] for j in range(u4(a)))+')'+types[u4(p+4)] if a else '()'+types[u4(p+4)]))
codes={}
for j in range(u4(96)):
 o=u4(100)+32*j;p=u4(o+24)
 if not p:continue
 a=[]
 for _ in range(4):n,p=leb(p);a.append(n)
 for _ in range(a[0]+a[1]):_,p=leb(p);_,p=leb(p)
 for n in a[2:]:
  mi=0
  for _ in range(n):
   d,p=leb(p);mi+=d;_,p=leb(p);co,p=leb(p)
   if co:codes[mi]=co
# instruction lengths standard dex
lens={**{i:1 for i in range(256)},**{i:2 for i in [2,5,8,0x13,0x15,0x16,0x19,0x1a,0x1c,0x1f,0x20,0x22,0x23,0x29,*range(0x2d,0x3e),*range(0x44,0x6e),*range(0x90,0xb0),*range(0xd0,0xe3)]},**{i:3 for i in [3,6,9,0x14,0x17,0x1b,0x24,0x25,0x26,0x2a,0x2b,0x2c,*range(0x6e,0x73),*range(0x74,0x79)]},0x18:5}
def ins(w):
 i=0
 while i<len(w):
  n=lens[w[i]&255];yield i,w[i:i+n];i+=n
def desc(x):
 op=x[0]&255
 if op==0x1a:return strings[x[1]]
 if op in range(0x6e,0x73) or op in range(0x74,0x79):return str(methods[x[1]])
 if op==0x18:return str(s.unpack('<d',s.pack('<4H',*x[1:]))[0])
 return ''
if __name__=='__main__':
 for mi,co in codes.items():
  if methods[mi][1] in ('apply','stripe283','nzw267'):
   print(mi,methods[mi],hex(co),s.unpack_from('<HHHHII',b,co))
   w=list(s.unpack_from('<%dH'%u4(co+12),b,co+16))
   if methods[mi][1]=='apply':
    for i,x in ins(w):
     if x[0]&255==0x1a and strings[x[1]]=='noise':print('noise start',i)
    for i,x in ins(w):
     if 0x1a==x[0]&255 and 'HDR+e noise model' in strings[x[1]]:print('HDR log',i)
   elif methods[mi][1]=='stripe283':
    for i,x in ins(w):print(i, ' '.join(f'{v:04x}' for v in x),desc(x))

