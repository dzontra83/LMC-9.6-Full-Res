# X96 marker files (helper up to 282; native: 251 / 252 / 253 / 255 / 256)

A marker is an empty file in Download whose name switches something away from the default. Since 264 every marker of an
old experiment is gone from the code (owner 19:10 deleted all marker files; 'clean up obsolete things'), together with
the 257 warm-up and the 260 / 262 waits. With no marker files the app runs its defaults; the list below is what is
still read.

| Marker | What it selects | Proposal |
|---|---|---|
| x96_verbose_log.txt | full per-frame log (224 quiet list, 173 list) | keep |
| x96_lean_log.txt | file log off (logcat only) | keep |
| x96_diag_on.txt | X96_213 RAW probe (224) | keep |
| x96_rawdump214_on.txt | RAW dump of a frame | keep |
| x96_teleev231_off.txt | 231 / 232: no tele ZSL EV offset | keep |
| x96_black271_off.txt | 271: 50 MP frames keep the camera's own dynamic black level instead of 64 | keep |
| x96_ccm270_off.txt | 270: 50 MP frames keep their own (identity) colour matrix instead of the 12 MP frame's | keep |
| x96_blfix270_on.txt | 270: ER black-level estimate applied again (off since the covered-lens dump showed black = 64) | keep |
| x96_tint268_on.txt | 269: green-tint removal on the final RGB (268, opt-in) | keep |
| x96_noiseiso267_off.txt | 267: ZSL noise profile stays at the viewfinder ISO (266 behaviour) instead of following the 50 MP frame ISO | keep |
| x96_zslslow254_off.txt | 254 / 255: main ZSL keeps GCam's short shutter in every 50 MP mode (no longer-shutter / lower-ISO swap) | keep |
| x96_spare264_off.txt | 264: unused spare 50 MP frames stay until the next shot (263 behaviour) | optional |
| x96_framecut263_off.txt | 263: no HDR+e frame cut when free memory is low (every frame; risk of a low-memory kill on quick shots) | optional |
| x96_logcat258_off.txt | 258: no logcat dumps on failures / crashes (crash stack still written) | keep |
| x96_nrbright256_off.txt | 256 (native): full-strength luma NR on bright areas again (255 behaviour) | keep |
| x96_nrprio255_on.txt | 255 (native): night-NR GPU context MEDIUM instead of LOW priority (camera restart) | test |
| x96_mainev230_off.txt | 230: no main-camera ZSL EV offset (229 brightness) | keep |
| x96_gpulow235_off.txt | 235: GCam GL contexts keep default GPU priority (234 behaviour) | keep |
| x96_gpusplit239_off.txt | 239: GCam's large off-screen draws run as one GPU job each (238 behaviour) | keep |
| x96_wb247_on.txt | 247/248: white balance towards neutral, measured per area (248), 0.7 at any ISO (GPU pass) | keep |
| x96_wb247_strong.txt | 247/248: same, 1.0 at any ISO, also with a light source in the frame | keep |
| x96_wb247_off.txt | 250: no WB shift (default: 1.0 when viewfinder ET x ISO >= 400 ISO*s (251 rev 2; 250: ISO >= 3200) and no light source in the frame) | keep |
| x96_ergpu252_off.txt | 252: ER remosaic back on the CPU (default since 252: QSC, passes A, M, C of 50 MP main / tele frames on the GPU; read natively by libtbin) | keep |
| x96_pfin253_off.txt | 253: per-shot passes of ER frames (auto-QSC statistics, green equilibration, noise statistics, black-level fix) back on one thread (native, libtbin) | keep |
| x96_ergpu251_check.txt | 251 (with _on): pre-merge frames run on both; CPU result kept, log `chk=<pixels differing>/<max diff>` | keep (test) |
| x96_hlshoulder245_off.txt | 245: libtbin's original highlight stretch (clips above p99.9) | keep |
| x96_neutral244_on.txt | 244: dark near-neutral pixels pulled towards grey, 0.5 (GPU path) | keep |
| x96_neutral244_strong.txt | 244: same, 0.75 | keep |
| x96_hdrenoise243_off.txt | 243: HDR+e noise model x0.5 / x0.5 in daylight too (as 242) | keep |
| x96_gpunr242_off.txt | 242: no GPU night denoise (CPU chroma NR as 241, no luma NR) | keep |
| x96_lumanr242_off.txt | 242: GPU chroma NR only, no luma NR | keep |
| x96_lumanr242_strong.txt | 242: luma NR "medium" (Lmax 205) instead of "light" (128) | keep |
| x96_gr1guide241_on.txt | 241: GR1 with our quad plane-fit guide again (tests; restart) | keep |
| x96_gr1merge240_off.txt | 240: GR1 with GCam's merge kernel (diagnosis; restart) | keep |
| x96_gr1stretch240_off.txt | 240: GR1 merge without the edge stretch (diagnosis; restart) | keep |
| x96_gr1fit240_off.txt | 240: GR1 merge without the plane fit (diagnosis; restart) | keep |
| x96_gr1r1240_on.txt | 240: GR1 merge 3x3 support (diagnosis; restart) | keep |
| x96_sabredump240_on.txt | 240: save GCam's Sabre sources to Download (diagnosis; restart) | keep |
| x96_sabrecap240_off.txt | 240: no Sabre draw capture | keep |
| x96_gr1fitgate236_off.txt | 236: GR1 colour fit for every frame (235 behaviour); restart the app | keep |
| x96_gr1halfcell236_off.txt | 236: GR1 merge reads GCam rejection / flow / covariance at nominal cells (235); restart the app | keep |
| x96_manualev237_keep.txt | 237: keep the 230 / 231 ZSL EV offset in manual-shutter shots (236 behaviour) | keep |
| x96_manualiso238_off.txt | 238: manual-shutter request takes the first plan frame's ISO (237 behaviour) | keep |
| x96_tele_dark229_on.txt | 229: X96_136 dark mode on the tele again (default: stock GCam AF on the tele) | keep |
| x96_tapwait227_off.txt | 227: dark mode no longer waits for a running tap-focus scan (225 behaviour) | keep |
| x96_keep223_off.txt | 223 previous-shot frames off | keep |
| x96_zslpace222_off.txt | 222 on-demand ZSL frames off | keep |
| x96_gr1_sharpiso219_on / _off.txt | GR1 per-ISO Sabre sharpness | keep |
| x96_sabresharp217_off.txt | GR1 Sabre sharpness x1.15 off | keep |
| x96_sabrequad217_off.txt | GR1 quad merge shader off | keep (timing test) |
| x96_gr1_bento217_on.txt | Bento force in GR1 | keep |
| x96_bento_force_off193.txt | GR Bento force off | keep |
| x96_bento16_on197.txt | 16x Bento ultrashort | keep |
| x96_bento189_off.txt | real Bento ultrashort frame off | keep |
| x96_zslnoise211_off.txt | 211 stock ZSL noise model off | keep |
| x96_retry185_off.txt | 185 same-request retry off | keep |
| x96_tele_aflock208_off.txt / x96_main_aflock212_on.txt | burst focus lock | keep |
| x96_gyro_off205.txt | real gyro to GCam off | keep |
| x96_tele_gain_on206.txt | tele gain cap | keep |
| x96_iso_cap209_off.txt | per-lens ISO ceilings off | keep |
| x96_dark_zsl207_off.txt | dark ZSL exposure off | keep |
| x96_hotpix209_off.txt | hot-pixel passes off | keep |
| x96_edge215_off.txt | edge fill off | keep |
| x96_ray212_on / _off.txt | Ray-style night pass | keep |
| x96_cnr212_off / x96_hlpink212_off / x96_tint213_off / x96_shadowcnr215_off.txt | parts of the night pass | keep |
| x96_vfpause191_on.txt | preview pause during the burst | keep |

