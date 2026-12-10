/* X96_283: original per-frame Quad Bayer odd/even column gain estimate.
 * Four 2x2 CFA phases (two greens independent), no cross-colour averaging.
 * Estimate the residual after subtracting a local linear horizontal gradient,
 * independently in 16 spatial tiles; reject inconsistent or weak evidence.
 * No allocation/global state. Black=64, white=1023. A clipped sample is not recovered.
 */
#ifndef X96_STRIPE283_H
#define X96_STRIPE283_H
static int st283_abs(int x) { return x<0 ? -x : x; }
static int st283_good(int x) { return x>=104 && x<=939; }
static int stripe283(unsigned short *base,int w,int h,int rs) {
    if(!base || w<256 || h<256 || w>8192 || h>6144 || (w&3) || (h&3) || rs<2*w || (rs&1) || rs>16384) return -1;
    int val[4][16], n[4]={0,0,0,0}, gain[4][2], mask=0;
    for(int ty=0;ty<4;ty++) for(int tx=0;tx<4;tx++) {
        long long num[4]={0,0,0,0}, den[4]={0,0,0,0}; int ct[4]={0,0,0,0};
        int y0=(h*ty/4+3)&~3, ye=h*(ty+1)/4;
        int x0=(w*tx/4+7)&~3, xe=w*(tx+1)/4;
        /* Sample both subrows, both colour columns; vary x sample phase across y to reduce grid aliasing. */
        for(int y=y0;y+3<ye;y+=8) for(int dy=0;dy<4;dy++) {
            const unsigned short *r=(const unsigned short*)((const unsigned char*)base+(long long)(y+dy)*rs);
            for(int x=x0+(((y/8)&1)?4:0);x+7<xe;x+=16) for(int dx=0;dx<4;dx+=2) {
                int k=x+dx, a=r[k], b=r[k+1], l=r[k-4], l2=r[k-3], u=r[k+4], u2=r[k+5];
                if(!st283_good(a)||!st283_good(b)||!st283_good(l)||!st283_good(l2)||!st283_good(u)||!st283_good(u2)) continue;
                int s=a+b-128, ls=l+l2-128, us=u+u2-128;
                /* reject strong gradients, curvature, and outlier pair differences */
                if(st283_abs(us-ls)>s/4+8 || st283_abs(ls+us-2*s)>s/12+6 || st283_abs(b-a)>s/8+4) continue;
                int p=(dy>>1)*2+(dx>>1);
                num[p]+=16*(b-a)-(us-ls); den[p]+=16*s; ct[p]++;
            }
        }
        for(int p=0;p<4;p++) if(ct[p]>=32 && den[p]>0) val[p][n[p]++]=(int)(num[p]*1000000/den[p]);
    }
    for(int p=0;p<4;p++) {
        gain[p][0]=gain[p][1]=32768;
        if(n[p]<12) continue;
        for(int j=1;j<n[p];j++){int v=val[p][j], k=j;while(k>0 && val[p][k-1]>v){val[p][k]=val[p][k-1];k--;}val[p][k]=v;}
        int d=(val[p][(n[p]-1)/2]+val[p][n[p]/2])/2, ad=st283_abs(d), agree=0;
        if(ad<3500 || ad>60000) continue;  /* do not alter clean frames / implausible scene estimates */
        for(int j=0;j<n[p];j++) if((val[p][j]>0)==(d>0) && st283_abs(val[p][j]-d)<=6000+ad/2) agree++;
        if(agree*4<n[p]*3) continue;
        if(d>40000)d=40000; if(d< -40000)d=-40000;
        gain[p][0]=(int)(32768000000LL/(1000000-d));
        gain[p][1]=(int)(32768000000LL/(1000000+d));
        mask|=1<<p;
    }
    if(!mask)return 0;
    for(int y=0;y<h;y++) {
        unsigned short *r=(unsigned short*)((unsigned char*)base+(long long)y*rs);
        int p=(y&2), g0=gain[p][0],g1=gain[p][1],g2=gain[p+1][0],g3=gain[p+1][1];
        for(int x=0;x<w;x+=4) {
            int v=r[x]; if(g0!=32768 && v>64 && v<1023){v=64+((v-64)*g0+16384)/32768;r[x]=v>1023?1023:v;}
            v=r[x+1]; if(g1!=32768 && v>64 && v<1023){v=64+((v-64)*g1+16384)/32768;r[x+1]=v>1023?1023:v;}
            v=r[x+2]; if(g2!=32768 && v>64 && v<1023){v=64+((v-64)*g2+16384)/32768;r[x+2]=v>1023?1023:v;}
            v=r[x+3]; if(g3!=32768 && v>64 && v<1023){v=64+((v-64)*g3+16384)/32768;r[x+3]=v>1023?1023:v;}
        }
    }
    return mask;
}
#endif
