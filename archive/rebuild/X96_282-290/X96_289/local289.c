/* X96_289: per-frame, spatially varying Quad Bayer column balancing.
 * Only dispatched for 8192x6144 UW GR1 by the existing X96_283 JNI hook.
 * Four CFA groups, 128px tiles. Estimate pair contrast after removing local
 * horizontal gradient. No cross-colour averaging, temporal filtering or allocation.
 * Apply an antisymmetric transfer (preserves each same-colour pair sum exactly).
 */
#define NX 64
#define NY 48
#define T 128
#define Q 32768
static inline int ab(int a){return a<0?-a:a;}
static inline int mn(int a,int b){return a<b?a:b;}
static inline int mx(int a,int b){return a>b?a:b;}
static inline int clamp(int v,int a,int b){return mn(mx(v,a),b);}
static inline unsigned hash285(unsigned x){x^=x>>16;x*=0x7feb352du;x^=x>>15;x*=0x846ca68bu;return x^(x>>16);}
/* training_split=-1 full; 0 or 1 sample only one subrow of each same-CFA pair. */
__attribute__((visibility("default"))) int local285(unsigned short *base,int w,int h,int rs,int training_split){
 if(!base||w!=8192||h!=6144||rs!=16384)return -1;
 short field[NY][NX][4], smooth[NY][NX][4];
 unsigned char conf[NY][NX][4];
 int valid=0, mask=0;
 for(int ty=0;ty<NY;ty++)for(int tx=0;tx<NX;tx++){
  long long num[4]={0,0,0,0},den[4]={0,0,0,0};int count[4]={0,0,0,0};
  for(int y=ty*T;y<(ty+1)*T;y+=4)for(int dy=0;dy<4;dy++){
   if(training_split>=0&&(dy&1)!=training_split)continue;
   const unsigned short *r=base+(long long)(y+dy)*w;
   int x0=tx*T+(((y>>2)&1)*4);if(x0<4)x0+=8;
   for(int x=x0;x<(tx+1)*T&&x+7<w;x+=8)for(int dx=0;dx<4;dx+=2){
    int k=x+dx,a=r[k],b=r[k+1],l=r[k-4],l2=r[k-3],u=r[k+4],u2=r[k+5];
    if(a>=990||b>=990||l>=990||l2>=990||u>=990||u2>=990)continue;
    int s=a+b-128,ls=l+l2-128,us=u+u2-128;
    if(s<4||ls<0||us<0)continue;
    /* Reject high-contrast structure without rejecting ordinary shot/read noise. */
    if(ab(us-ls)>s/2+24||ab(ls+us-2*s)>s/3+24||ab(b-a)>s/3+24)continue;
    int p=(dy&2)+(dx>>1);
    num[p]+=16*(b-a)-(us-ls);den[p]+=16*s;count[p]++;
   }
  }
  for(int p=0;p<4;p++){
   int ok=count[p]>=80&&den[p]>=24000;
   int d=ok?(int)(num[p]*Q/den[p]):0;
   if(ab(d)>Q/5)ok=0;
   field[ty][tx][p]=(short)clamp(d,-Q/12,Q/12);
   conf[ty][tx][p]=ok?(unsigned char)mn(255,(int)(den[p]/2000)):0;
   valid+=ok;
  }
 }
 if(valid<64)return 0;
 /* Smooth only calibration estimates, never the RAW image. Confidence-weighted
  * 3x3 neighbourhood plus centre weight; weak/dark measurements borrow support. */
 for(int ty=0;ty<NY;ty++)for(int tx=0;tx<NX;tx++)for(int p=0;p<4;p++){
  int sum=0,wt=0;
  for(int j=mx(0,ty-1);j<=mn(NY-1,ty+1);j++)for(int i=mx(0,tx-1);i<=mn(NX-1,tx+1);i++){
   int weight=(i==tx?2:1)*(j==ty?2:1)*conf[j][i][p];sum+=weight*field[j][i][p];wt+=weight;
  }
  int d=wt>=20?sum/(wt+12):0; if(ab(d)<64)d=0;
  smooth[ty][tx][p]=(short)d;if(d)mask|=1<<p;
 }
 if(!mask)return 0;
 for(int y=0;y<h;y++){
  if(training_split>=0&&(y&1)==training_split)continue; /* held-out evaluation */
  unsigned short *r=base+(long long)y*w;
  int yy=y-64,iy=yy<0?0:yy>>7,fy=yy<0?0:yy&127;
  if(iy>=NY-1){iy=NY-1;fy=0;} int jy=mn(iy+1,NY-1),p=y&2;
  int vals[NX][2];
  for(int i=0;i<NX;i++)for(int c=0;c<2;c++)vals[i][c]=((128-fy)*smooth[iy][i][p+c]+fy*smooth[jy][i][p+c]+64)>>7;
  for(int x=0;x<w;x+=4){
   int xx=x-64,ix=xx<0?0:xx>>7,fx=xx<0?0:xx&127;
   if(ix>=NX-1){ix=NX-1;fx=0;}int jx=mn(ix+1,NX-1);
   for(int c=0;c<2;c++){
    int d=((128-fx)*vals[ix][c]+fx*vals[jx][c]+64)>>7;
    int k=x+2*c,a=r[k],b=r[k+1];
    if(!d||a<=64||b<=64||a>=1023||b>=1023)continue;
    int delta=d*(a+b-128),sign=delta<0?-1:1;
    /* Unbiased sub-code rounding. Seed with raw pair values so it varies with noise. */
    unsigned rand=hash285((unsigned)(y*w+k)^((unsigned)a<<12)^((unsigned)b<<22))&65535;
    int t=(int)((ab(delta)+rand)>>16)*sign;
    t=clamp(t,mx(64-a,b-1023),mn(1023-a,b-64));
    r[k]=(unsigned short)(a+t);r[k+1]=(unsigned short)(b-t);
   }
  }
 }
 return mask;
}

#define RX 48
#define RY 64
/* training_split=-1 full; 0 or 1 sample only one subrow of each same-CFA pair. */
__attribute__((visibility("default"))) int row289(unsigned short *base,int w,int h,int rs,int training_split){
 if(!base||w!=6144||h!=8192||rs!=16384)return -1;
 short field[RY][RX][4], smooth[RY][RX][4];
 unsigned char conf[RY][RX][4];
 int valid=0, mask=0;
 for(int ty=0;ty<RY;ty++)for(int tx=0;tx<RX;tx++){
  long long num[4]={0,0,0,0},den[4]={0,0,0,0};int count[4]={0,0,0,0};
  for(int y=ty*T;y<(ty+1)*T;y+=4)for(int dy=0;dy<4;dy++){
   if(training_split>=0&&(dy&1)!=training_split)continue;
   const unsigned short *r=base+y+dy;
   int x0=tx*T+(((y>>2)&1)*4);if(x0<4)x0+=8;
   for(int x=x0;x<(tx+1)*T&&x+7<w;x+=8)for(int dx=0;dx<4;dx+=2){
    int k=x+dx,a=r[(long long)(k)*8192],b=r[(long long)(k+1)*8192],l=r[(long long)(k-4)*8192],l2=r[(long long)(k-3)*8192],u=r[(long long)(k+4)*8192],u2=r[(long long)(k+5)*8192];
    if(a>=990||b>=990||l>=990||l2>=990||u>=990||u2>=990)continue;
    int s=a+b-128,ls=l+l2-128,us=u+u2-128;
    if(s<4||ls<0||us<0)continue;
    /* Reject high-contrast structure without rejecting ordinary shot/read noise. */
    if(ab(us-ls)>s/2+24||ab(ls+us-2*s)>s/3+24||ab(b-a)>s/3+24)continue;
    int p=(dy&2)+(dx>>1);
    num[p]+=16*(b-a)-(us-ls);den[p]+=16*s;count[p]++;
   }
  }
  for(int p=0;p<4;p++){
   int ok=count[p]>=80&&den[p]>=24000;
   int d=ok?(int)(num[p]*Q/den[p]):0;
   if(ab(d)>Q/5)ok=0;
   field[ty][tx][p]=(short)clamp(d,-Q/12,Q/12);
   conf[ty][tx][p]=ok?(unsigned char)mn(255,(int)(den[p]/2000)):0;
   valid+=ok;
  }
 }
 if(valid<64)return 0;
 /* Smooth only calibration estimates, never the RAW image. Confidence-weighted
  * 3x3 neighbourhood plus centre weight; weak/dark measurements borrow support. */
 for(int ty=0;ty<RY;ty++)for(int tx=0;tx<RX;tx++)for(int p=0;p<4;p++){
  int sum=0,wt=0;
  for(int j=mx(0,ty-1);j<=mn(RY-1,ty+1);j++)for(int i=mx(0,tx-1);i<=mn(RX-1,tx+1);i++){
   int weight=(i==tx?2:1)*(j==ty?2:1)*conf[j][i][p];sum+=weight*field[j][i][p];wt+=weight;
  }
  int d=wt>=20?sum/(wt+12):0; if(ab(d)<64)d=0;
  smooth[ty][tx][p]=(short)d;if(d)mask|=1<<p;
 }
 if(!mask)return 0;
 /* Apply row balancing in physical row-major order.  The estimator and
  * rounding are identical to the transposed reference, without a transpose or
  * large temporary image. First interpolate physical x, then physical y. */
 for(int x=0;x<w;x+=4){
  int xx=x-64,ix=xx<0?0:xx>>7,fx=xx<0?0:xx&127;
  if(ix>=RX-1){ix=RX-1;fx=0;}int jx=mn(ix+1,RX-1);
  for(int c=0;c<2;c++){
   int k=x+2*c;unsigned short *r0=base+(long long)k*8192,*r1=r0+8192;
   for(int y=0;y<h;y++){
    if(training_split>=0&&(y&1)==training_split)continue;
    int yy=y-64,iy=yy<0?0:yy>>7,fy=yy<0?0:yy&127;
    if(iy>=RY-1){iy=RY-1;fy=0;}int jy=mn(iy+1,RY-1),p=(y&2)+c;
    int v0=((128-fy)*smooth[iy][ix][p]+fy*smooth[jy][ix][p]+64)>>7;
    int v1=((128-fy)*smooth[iy][jx][p]+fy*smooth[jy][jx][p]+64)>>7;
    int d=((128-fx)*v0+fx*v1+64)>>7;
    int a=r0[y],b=r1[y];
    if(!d||a<=64||b<=64||a>=1023||b>=1023)continue;
    int delta=d*(a+b-128),sign=delta<0?-1:1;
    unsigned rand=hash285((unsigned)(y*w+k)^((unsigned)a<<12)^((unsigned)b<<22))&65535;
    int t=(int)((ab(delta)+rand)>>16)*sign;
    t=clamp(t,mx(64-a,b-1023),mn(1023-a,b-64));
    r0[y]=(unsigned short)(a+t);r1[y]=(unsigned short)(b-t);
   }
  }
 }
 return mask;
}

__attribute__((visibility("default"))) int combined289(unsigned short *base,int w,int h,int rs,int split){
 if(!base||w!=8192||h!=6144||rs!=16384)return -1;
 int c=local285(base,w,h,rs,split);if(c<0)return c;
 int r=row289(base,h,w,rs,split);if(r<0)return r;
 return c|(r<<4);
}
#ifdef __aarch64__
extern int old_z(void*,void*,long long,int,int,int);
__attribute__((visibility("default"),section(".text.entry"))) int dispatch289(void *e,void *c,long long a,int w,int h,int rs){
 if(rs<0){rs=-rs;if(w==8192&&h==6144)return combined289((unsigned short *)(__UINTPTR_TYPE__)a,w,h,rs,-1);}
 return old_z(e,c,a,w,h,rs);
}
#endif
