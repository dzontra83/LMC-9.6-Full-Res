/* X96_154: conservative display-referred shadow-only curve. Original code.
 * The existing GCam RGB callback owns the image and supplies its byte strides.
 * No allocations, no external calls, no modification of HDR metadata or RAW.
 * JNI arguments: J address, I width, height, xstride, ystride, cstride, channels.
 */
typedef unsigned char u8;
typedef unsigned long long u64;
static int shadow154(u8 *p,int w,int h,int xs,int ys,int cs,int ch) {
    if (!p || ch != 3 || cs != 1 || (xs != 3 && xs != 4)) return -1;
    if (!((h==6144 && (w==8192 || w==8160)) || (w==6144 && (h==8192 || h==8160)))) return -2;
    if (ys < w*xs || ys > w*xs+4096) return -3;
    /* m'=m[1+0.4(1-m/192)^2] for m<192. Max-channel ratio protects hue
     * and retains white/black endpoints; every pixel with max>=192 unchanged. */
    unsigned gain[256];
    for (int m=0;m<256;m++) {
        unsigned t=(m<192)?(192-m):0;
        gain[m]=4096+(unsigned)((8192ULL*t*t+5ULL*192*192/2)/(5ULL*192*192));
    }
    for (int y=0;y<h;y++) {
        u8 *q=p+(u64)y*ys;
        for(int x=0;x<w;x++,q+=xs) {
            unsigned r=q[0],g=q[1],b=q[2],m=r>g?r:g; m=m>b?m:b;
            if(m==0||m>=192)continue;
            unsigned k=gain[m];
            q[0]=(u8)((r*k+2048)>>12);q[1]=(u8)((g*k+2048)>>12);q[2]=(u8)((b*k+2048)>>12);
        }
    }
    return 1;
}
__attribute__((visibility("default"))) int Java_X96Lift154_apply(void *env,void *cls,long long addr,int w,int h,int xs,int ys,int cs,int ch){
    (void)env;(void)cls;return shadow154((u8*)(__UINTPTR_TYPE__)addr,w,h,xs,ys,cs,ch);
}
