/* X96_290: only the Android loader's real libgcastartup.so is eligible.
 * Temporary RTLD_NOLOAD reference across all native GCam memory transactions.
 * /proc/self/maps is consulted ONLY for readable-range coverage, never library discovery.
 * No permanent pin, no raw probing of arbitrary mappings. */
typedef unsigned long U; typedef unsigned int I; typedef unsigned short H;
typedef struct { I type,flags; U off,va,pa,filesz,memsz,align; } Ph;
typedef struct { U base; const char *name; const Ph *ph; H n; U adds,subs; } Info;
typedef struct { unsigned char ident[16]; H type,machine; I version; U entry,phoff,shoff; I flags; H ehsize,phentsize,phnum,shentsize,shnum,shstrndx; } Eh;
typedef struct { U lo,hi,next; } Range;
typedef struct { U base,ph,build,subs; U *shader_slot,*egl_slot; U shader_value,egl_value; int busy; U active; void *handle; } State;
#ifdef HOST_TEST
#include <unistd.h>
#include <fcntl.h>
#include <dlfcn.h>
#include <string.h>
static State state290;
static int st0,st21,st31; static U sharp_base,sharp_tab,gpu_base; static unsigned char sharp_have;
static int old_s(void*a,void*b,int m){(void)a;(void)b;(void)m;st0=1;return 1;}
static int old_w(void*a,void*b,int m){(void)a;(void)b;(void)m;st21=1;return 1;}
static int old_t(void*a,void*b,int on,int milli){(void)a;(void)b;(void)on;(void)milli;sharp_tab=1;return 1;}
static U *old_slot(U b,const char*n){(void)b;(void)n;return 0;}
static int old_er(const unsigned short*a,int b,int c,int d,int e,const float*f,const int*g,unsigned short*h,int i){return 42;}
static int old_nr(unsigned char*a,int b,int c,int d,int e,int f,int g,int h,int i,int j,int k){return 42;}
extern int dl_iterate_phdr(int(*)(Info*,U,void*),void*);
static long sc(long n,long a,long b,long c){if(n==56)return open((char*)b,c);if(n==63)return read(a,(void*)b,c);if(n==57)return close(a);return -1;}
#define api_iter dl_iterate_phdr
#define api_open dlopen
#define api_close dlclose
#else
#define HID __attribute__((visibility("hidden")))
extern HID State state290;
extern HID int st0,st21,st31; extern HID U sharp_base,sharp_tab,gpu_base; extern HID unsigned char sharp_have;
extern HID int old_s(void*,void*,int),old_w(void*,void*,int),old_t(void*,void*,int,int);
extern HID U *old_slot(U,const char*);
extern HID int old_er(const unsigned short*,int,int,int,int,const float*,const int*,unsigned short*,int);
extern HID int old_nr(unsigned char*,int,int,int,int,int,int,int,int,int,int);
extern HID int api_iter(int(*)(Info*,U,void*),void*); extern HID void *api_open(const char*,int); extern HID int api_close(void*);
static long sc(long n,long a,long b,long c){register long x8 __asm__("x8")=n;register long x0 __asm__("x0")=a;register long x1 __asm__("x1")=b;register long x2 __asm__("x2")=c;register long x3 __asm__("x3")=0; __asm__ volatile("svc #0":"+r"(x0):"r"(x8),"r"(x1),"r"(x2),"r"(x3):"memory");return x0;}
#endif
static int eq(const char*a,const char*b){while(*a&&*a==*b){++a;++b;}return *a==*b;}
static int gcname(const char*n){const char*p=n;if(!n)return 0;for(;*n;n++)if(*n=='/')p=n+1;return eq(p,"libgcastartup.so");}
typedef struct { U base,subs; const Ph *ph; H n; int count; char name[1536]; } Pick;
static int choose(Info*i,U size,void*data){Pick*p=data;if(size<26||!gcname(i->name)||!i->base||!i->ph||!i->n||i->n>128)return 0;
 if(++p->count!=1)return 1;int j=0;for(;j<1535&&i->name[j];j++)p->name[j]=i->name[j];if(i->name[j]){p->count=2;return 1;}p->name[j]=0;p->base=i->base;p->ph=i->ph;p->n=i->n;p->subs=size>=48?i->subs:0;return 0;}
static int select_gc(Pick*p){p->count=0;api_iter(choose,p);return p->count==1;}
static int hex(char c){return c>='0'&&c<='9'?c-'0':c>='a'&&c<='f'?c-'a'+10:-1;}
static U hx(const char**s){U v=0;int d;while((d=hex(**s))>=0){v=(v<<4)|(U)d;(*s)++;}return v;}
static void cover(const char*s,Range*r,int n){U lo=hx(&s);if(*s++!='-')return;U hi=hx(&s);while(*s==' ')s++;if(*s!='r'||hi<=lo)return;
 for(int j=0;j<n;j++)if(lo<=r[j].next&&hi>r[j].next)r[j].next=hi<r[j].hi?hi:r[j].hi;}
static int readable(Range*r,int n){long fd=sc(56,-100,(long)"/proc/self/maps",0);if(fd<0)return 0;char buf[4096],line[96];int k=0;long m;while((m=sc(63,fd,(long)buf,sizeof(buf)))>0){for(long j=0;j<m;j++){char c=buf[j];if(c=='\n'){line[k]=0;cover(line,r,n);k=0;}else if(k<95)line[k++]=c;}}
 sc(57,fd,0,0);if(m<0)return 0;for(int j=0;j<n;j++)if(r[j].next<r[j].hi)return 0;return 1;}
static int addrange(Range*r,int*n,U a,U z){if(!z||a+z<a||*n>=24)return 0;r[*n]=(Range){a,a+z,a};++*n;return 1;}
static int inrange(const Range*r,int n,U a,U z){if(!z||a+z<a)return 0;for(int j=0;j<n;j++)if(a>=r[j].lo&&a+z<=r[j].hi)return 1;return 0;}
/* The program headers are linker-provided, not found by scanning memory. The
 * first LOAD and every readable non-executable LOAD cover old header/PLT/table accesses.
 * The old code only reads GOT metadata and the first LOAD (Sabre table). */
static int inspect(const Pick*p,U*build){Range r[24];int n=0;U b=p->base;
 if(!addrange(r,&n,b,sizeof(Eh))||!addrange(r,&n,(U)p->ph,(U)p->n*sizeof(Ph)))return 0;
 if(!readable(r,n))return 0;
 const Eh*e=(const Eh*)b;if(e->ident[0]!=0x7f||e->ident[1]!='E'||e->ident[2]!='L'||e->ident[3]!='F'||e->ident[4]!=2||e->ident[5]!=1||e->type!=3||e->phentsize!=sizeof(Ph)||e->phnum!=p->n||b+e->phoff!=(U)p->ph)return 0;
 int first=1,has=0;for(int j=0;j<p->n;j++){const Ph*q=&p->ph[j];if(q->type!=1)continue;if(q->va+b<b)return 0;
 if(first){if(q->va!=0||!(q->flags&4)||!addrange(r,&n,b,q->filesz))return 0;first=0;}
 if((q->flags&4)&&!(q->flags&1)&&q->memsz){if(!addrange(r,&n,b+q->va,q->memsz))return 0;has=1;}}
 if(first||!has||!readable(r,n))return 0;
 U h=1469598103934665603UL;int found=0;
 for(int j=0;j<p->n;j++){const Ph*q=&p->ph[j];if(q->type!=4||q->filesz>65536||!inrange(r,n,b+q->va,q->filesz))continue;U pos=0;const unsigned char*m=(const unsigned char*)(b+q->va);while(pos+12<=q->filesz){const I*a=(const I*)(m+pos);U ns=a[0],ds=a[1],type=a[2],np=(ns+3)&~3UL,dp=(ds+3)&~3UL;if(np>q->filesz-pos-12||dp>q->filesz-pos-12-np)break;
 if(type==3&&ns==4&&m[pos+12]=='G'&&m[pos+13]=='N'&&m[pos+14]=='U'&&m[pos+15]==0&&ds>0&&ds<=64){for(U k=0;k<ds;k++){h^=m[pos+12+np+k];h*=1099511628211UL;}h^=ds;found=1;break;}pos+=12+np+dp;}if(found)break;}
 /* No build-id: conservative key uses loader generation, not an arbitrary page scan. */
 *build=found?h:0;return 1;}
static void clear_generation(void){st0=0;st21=0;st31=0;sharp_base=0;sharp_tab=0;sharp_have=0;gpu_base=0;state290.shader_slot=0;state290.egl_slot=0;}
static int same_pick(const Pick*a,const Pick*b){return a->base==b->base&&a->ph==b->ph&&a->n==b->n&&eq(a->name,b->name);}
static int ptr_read(U*p){Range r[1]={{(U)p,(U)p+sizeof(U),(U)p}};return p&&readable(r,1);}
/* On reload at identical address/build-id, verify the installed GOT sentinel.
 * Only reset caches if the library changed or the installed sentinel vanished. */
static int acquire290(void){State*s=&state290;int zero=0;if(!__atomic_compare_exchange_n(&s->busy,&zero,1,0,__ATOMIC_ACQ_REL,__ATOMIC_ACQUIRE))return -290;
 Pick a,b;int err=-2;void*h=0;U id=0;if(!select_gc(&a))goto fail;
 h=api_open(a.name,6 /* RTLD_NOW | RTLD_NOLOAD */);if(!h)h=api_open("libgcastartup.so",6);if(!h){err=-291;goto fail;}
 if(!select_gc(&b)||!same_pick(&a,&b)){err=-292;goto fail;}
 if(!inspect(&b,&id)){err=-293;goto fail;}
 int reset=s->base!=b.base||s->ph!=(U)b.ph||s->build!=id;
 if(!reset&&s->subs!=b.subs){int sentinel=0;
  if(s->shader_slot){if(!ptr_read(s->shader_slot)||*s->shader_slot!=s->shader_value)reset=1;else sentinel=1;}
  if(s->egl_slot){if(!ptr_read(s->egl_slot)||*s->egl_slot!=s->egl_value)reset=1;else sentinel=1;}
  if(!sentinel)reset=1;
 }
 if(reset)clear_generation();
 s->base=b.base;s->ph=(U)b.ph;s->build=id;s->subs=b.subs;s->active=b.base;s->handle=h;gpu_base=b.base;return 0;
fail:if(h)api_close(h);s->active=0;s->handle=0;__atomic_store_n(&s->busy,0,__ATOMIC_RELEASE);return err;}
static void release290(void){State*s=&state290;void*h=s->handle;s->active=0;s->handle=0;if(h)api_close(h);__atomic_store_n(&s->busy,0,__ATOMIC_RELEASE);}
U base290(void){return state290.active;}
int guard_s(void*a,void*b,int mode){int r=acquire290();if(r)return r;r=old_s(a,b,mode);if((mode&1)&&r==1&&!state290.shader_slot){U*p=old_slot(state290.active,"glShaderSource");if(ptr_read(p)){state290.shader_slot=p;state290.shader_value=*p;}}release290();return r;}
int guard_w(void*a,void*b,int mode){int r=acquire290();if(r)return r;r=old_w(a,b,mode);if((mode&1)&&r==1&&!state290.egl_slot){U*p=old_slot(state290.active,"eglCreateContext");if(ptr_read(p)){state290.egl_slot=p;state290.egl_value=*p;}}release290();return r;}
/* on bit 1 is reserved for the per-shot sh219 caller (not camera-open sq217).
 * Initial raw-table search is deferred until a real GR1 shot, never on open.
 * Unity does not need discovery if no boost has ever been applied. */
int guard_t(void*a,void*b,int on,int milli){int r=acquire290();if(r)return r;int shot=on&2;on&=1;
 if(!sharp_tab&&(!shot||!on||milli==1000)){release290();return 0;}
 r=old_t(a,b,on,milli);release290();return r;}
int guard_er(const unsigned short*a,int b,int c,int d,int e,const float*f,const int*g,unsigned short*h,int i){int r=acquire290();if(r)return r;r=old_er(a,b,c,d,e,f,g,h,i);release290();return r;}
int guard_nr(unsigned char*a,int b,int c,int d,int e,int f,int g,int h,int i,int j,int k){int r=acquire290();if(r)return r;r=old_nr(a,b,c,d,e,f,g,h,i,j,k);release290();return r;}
#ifdef HOST_TEST
int test_acquire(void){return acquire290();}void test_release(void){release290();}U test_build(void){return state290.build;}int test_cached(void){return st0;}U test_tab(void){return sharp_tab;}
#endif
