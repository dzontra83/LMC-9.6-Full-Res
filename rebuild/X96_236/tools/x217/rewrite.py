import os
D=os.environ.get('X217_GLSL', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'native'))
# GLSL_DIR (GCam blocks) for glh.blk(): env X217_GCAM, default this folder
MERGE=open(os.path.join(D,'x217_merge.glsl')).read(); GUIDE=open(os.path.join(D,'x217_guide.glsl')).read()
PRE236='float x96_fw = 1.0;\n#define X96_FWMIN 0.95\n#define x96_sh (vec2(0.5) * tex_size.zw)\n'
MAIN236=[('texture(rejection_texture, zoomed_tc)','texture(rejection_texture, zoomed_tc + x96_sh)'),
         ('vec2 flow_tc = zoomed_tc *','vec2 flow_tc = (zoomed_tc + x96_sh) *'),
         ('texture(kernel_covariance_texture, sampl_uv)','texture(kernel_covariance_texture, sampl_uv + x96_sh)'),
         ('SampleNeighborhoodRBF(sampl_uv, covariance,','x96_fw = frame_weight; SampleNeighborhoodRBF(sampl_uv, covariance,')]
def rewrite(src):
    if '#define QUAD_BAYER' not in src or '#define SABRE_RGB' in src: return src, 0
    n=0
    if 'void SampleNeighborhoodRBF(' in src:
        src=src.replace('void SampleNeighborhoodRBF(','void X96NatSampleNeighborhoodRBF(',1); n|=1
        i=src.index('void main()'); src=src[:i]+PRE236+MERGE+'\n'+src[i:]
    if 'vec4 ComputeStructureTensorFromGreen(' in src:
        src=src.replace('vec4 ComputeStructureTensorFromGreen(','vec4 X96NatStructureTensor(',1); n|=2
        i=src.index('void main()'); src=src[:i]+GUIDE+'\n'+src[i:]
    if n & 1:   # X96_236 main() edits (default flags: gate on, half-cell shift on)
        i=src.rindex('void main()'); m=src[i:]
        for a_,b_ in MAIN236: m=m.replace(a_,b_,1)
        src=src[:i]+m
    return src, n
