import numpy as np
import os
D=os.environ.get('X96RAW_DIR','/home/claude/data/z1/')   # RAW dumps; the JPEGs sit in the sibling z2/ folder (data is never committed)
SHOTS={1:'X96RAW_158374764707645_id3_8192x6144_rs16384_q1_m3.raw16',2:'X96RAW_158385227051159_id3_8192x6144_rs16384_q1_m3.raw16',
       3:'X96RAW_158400841891544_id3_8192x6144_rs16384_q1_m3.raw16',4:'X96RAW_158415612212030_id3_8192x6144_rs16384_q1_m3.raw16'}
JPG={1:'IMG_20261206_140551790_9.6-GR1.jpg',2:'IMG_20261206_140602344_9.6-GR1.jpg',3:'IMG_20261206_140617839_9.6-GR1.jpg',4:'IMG_20261206_140632532_9.6-GR1.jpg'}
META={1:dict(et=12.6,iso=258,wb=(1.582,2.450)),2:dict(et=17.06,iso=174,wb=(1.518,2.579)),3:dict(et=8.0,iso=181,wb=(2.230,1.655)),4:dict(et=100.0,iso=1600,wb=(1.437,2.886))}
def raw(i): return np.fromfile(D+SHOTS[i],'<u2').reshape(6144,8192)
