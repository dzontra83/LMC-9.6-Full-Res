from pathlib import Path
p=Path(__file__).with_name('helper_gen.py'); s=p.read_text()
def rep(old,new):
 global s
 assert s.count(old)==1,(old,s.count(old));s=s.replace(old,new)
# Static camera audit; no override.
rep("for key in ('SENSOR_INFO_WHITE_LEVEL','SENSOR_BLACK_LEVEL_PATTERN'):","for key in ('SENSOR_INFO_WHITE_LEVEL','SENSOR_BLACK_LEVEL_PATTERN','SENSOR_INFO_SENSITIVITY_RANGE','SENSOR_MAX_ANALOG_SENSITIVITY','SENSOR_INFO_TIMESTAMP_SOURCE','SENSOR_INFO_EXPOSURE_TIME_RANGE'):")
rep("a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0]); a.go('snr')","a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0]); a.inv(0x71,g.M(ME,'isoAudit184','('+PNU+')V'),[14]); a.go('snr')")
# Actual Google ring, on main-camera open and resume; close on stop or camera switch.
rep("a.L('opk')   # X96_124", "a.L('opk'); a.inv(0x71,g.M(ME,'startMotion184','('+STR+')V'),[14])   # X96_124")
rep("a.inv(0x71, g.M(ME, 'gate0', '()' + OBJ), []); a.mro(2)\n    a.t21(0x22, 0, tSB); a.inv(0x70, sbi, [0]); app(a, 0, 1, 'X96_142 CameraActivity stopped", "a.inv(0x71,g.M(ME,'stopMotion184','()V'),[]); a.inv(0x71, g.M(ME, 'gate0', '()' + OBJ), []); a.mro(2)\n    a.t21(0x22, 0, tSB); a.inv(0x70, sbi, [0]); app(a, 0, 1, 'X96_142 CameraActivity stopped")
rep("a.L('x142skiprearm'); a.raw(0x11 | 14 << 8)","a.L('x142skiprearm'); a.inv(0x71,getp,[]); a.mro(1); a.cs(2,S('X96CAM')); a.inv(0x72,mget,[1,2]); a.mro(2); a.t21(0x1f,2,g.T(STR)); a.inv(0x71,g.M(ME,'startMotion184','('+STR+')V'),[2]); a.raw(0x11 | 14 << 8)")
# Noise hook carries explicit FrameMetadata + (source result, HAL noise). BuildNoisePairs remains on normal path.
rep("    # X96_019: \"noise\"", """    FM184='Lcom/google/googlex/gcam/FrameMetadata;'
    a.iof(1,13,g.T(FM184)); a.b21(0x38,1,'noise184old'); a.iof(1,14,tPRc); a.b21(0x38,1,'noise184old')
    a.t21(0x1f,13,g.T(FM184)); a.t21(0x1f,14,tPRc); a.raw(0x54|0<<8|14<<12,fPF); a.raw(0x54|14<<8|14<<12,fPS); a.t21(0x1f,14,tPRA); a.t21(0x1f,0,tPRO)
    a.inv(0x71,g.M(ME,'gyro184','('+FM184+PRO+')V'),[13,0]); a.inv(0x71,g.M(ME,'physicalNoise184','('+PRO+'[Landroid/util/Pair;)Z'),[0,14]); a.mr(1); a.b21(0x39,1,'nzr')
    a.inv(0x71,g.M('Lmod/deeznutz/NoiseMODELer;','BuildNoisePairs','([Landroid/util/Pair;)[Landroid/util/Pair;'),[14]); a.mro(14); a.cs(13,S('noise')); a.L('noise184old')
    # X96_019: \"noise\"""")
# Clean 12MP control, optional. Never changes 50MP paths.
rep("    a.inv(0x71, g.M(IIU, 'e', '(' + IIU + ')J'), [11]);", "    a.inv(0x71,g.M(ME,'on','()Z'),[]); a.mr(0); a.b21(0x39,0,'rgb184go'); a.cs(0,S('x96_clean12_184.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'rgb184go'); a.cs(0,S('X96_184 12MP RGB legacy hook bypass')); a.inv(0x71,lg,[0]); a.raw(0x0e); a.L('rgb184go')\n    a.inv(0x71, g.M(IIU, 'e', '(' + IIU + ')J'), [11]);")
# New code inserted before class registration; uses actual capture result not metadata fallback.
insert=Path(__file__).with_name('motion184.inc').read_text()
rep('    g.cls(ME, OBJ, 0x1,',insert+'\n    g.cls(ME, OBJ, 0x1,')
rep("('trace177','('+OBJ+OBJ+')V',0x9,code_trace177),", "('isoAudit184','('+PNU+')V',0x9,code_isoAudit184), ('startMotion184','('+STR+')V',0x9,code_startMotion184), ('stopMotion184','()V',0x9,code_stopMotion184), ('gyro184','('+FM184+PRO+')V',0x9,code_gyro184), ('physicalNoise184','('+PRO+'[Landroid/util/Pair;)Z',0x9,code_physicalNoise184), ('trace177','('+OBJ+OBJ+')V',0x9,code_trace177),")
p.write_text(s)
