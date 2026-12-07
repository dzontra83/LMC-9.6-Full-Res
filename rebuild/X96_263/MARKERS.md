# X96 marker files (helper 224, + 227 / 229 / 230 / 231 / 235 / 236 / 237 / 238 / 239 / 240 / 241 / 242 / 243 / 244 / 245 / 247 / 254; native: 251 / 252 / 253) — audit

86 marker files are read by the helper (`flag154`, an existence check on the marker name), 3 more by libtbin (251 / 252 / 253). Nothing is removed yet:
retiring a marker deletes the code path it selects, so it waits for the owner's list of marker files actually on the
phone. Classes:

- **keep** — current opt-in / rollback switch, still useful.
- **retire?** — selects an old experiment or an older default that later builds replaced; proposed for removal.

| Marker | What it selects | Proposal |
|---|---|---|
| x96_verbose_log.txt | full per-frame log (224 quiet list, 173 list) | keep |
| x96_lean_log.txt | file log off (logcat only) | keep |
| x96_diag_on.txt | X96_213 RAW probe (224) | keep |
| x96_rawdump214_on.txt | RAW dump of a frame | keep |
| x96_teleev231_off.txt | 231 / 232: no tele ZSL EV offset | keep |
| x96_zslslow254_off.txt | 254 / 255: main ZSL keeps GCam's short shutter in every 50 MP mode (no longer-shutter / lower-ISO swap) | keep |
| x96_memguard260_off.txt | 260 only; no longer read since 262 | delete |
| x96_framecut262_on.txt | 262 only; no longer read since 263 | delete |
| x96_framecut263_off.txt | 263: no HDR+e frame cut when free memory is low (every frame; risk of a low-memory kill on quick shots) | optional |
| x96_wait262_off.txt | 262 only; the wait is not called since 263 | delete |
| x96_prevlog262_on.txt | 263: log the previous run's logcat after it ended by itself / crashed | optional |
| x96_logcat258_off.txt | 258: no logcat dumps on failures / crashes (crash stack still written) | keep |
| x96_warm257_on.txt | 261: turn the 257 50 MP warm-up request back on (off by default since 261; `x96_warm257_off.txt` is no longer read) | keep |
| x96_nrbright256_off.txt | 256 (native): full-strength luma NR on bright areas again (255 behaviour) | keep |
| x96_nrprio255_on.txt | 255 (native): night-NR GPU context MEDIUM instead of LOW priority (camera restart) | test |
| x96_mainev230_off.txt | 230: no main-camera ZSL EV offset (229 brightness) | keep |
| x96_gpulow235_off.txt | 235: GCam GL contexts keep default GPU priority (234 behaviour) | keep |
| x96_gpusplit239_off.txt | 239: GCam's large off-screen draws run as one GPU job each (238 behaviour) | keep |
| x96_gr1guide240_off.txt | 240: GR1 with GCam's guide tensor — default since 241, marker has no effect | retire? |
| x96_wb247_on.txt | 247/248: white balance towards neutral, measured per area (248), 0.7 at any ISO (GPU pass) | keep |
| x96_wb247_strong.txt | 247/248: same, 1.0 at any ISO, also with a light source in the frame | keep |
| x96_wb247_off.txt | 250: no WB shift (default: 1.0 when viewfinder ET x ISO >= 400 ISO*s (251 rev 2; 250: ISO >= 3200) and no light source in the frame) | keep |
| x96_ergpu252_off.txt | 252: ER remosaic back on the CPU (default since 252: QSC, passes A, M, C of 50 MP main / tele frames on the GPU; read natively by libtbin) | keep |
| x96_pfin253_off.txt | 253: per-shot passes of ER frames (auto-QSC statistics, green equilibration, noise statistics, black-level fix) back on one thread (native, libtbin) | keep |
| x96_ergpu251_on.txt | 251 opt-in for the GPU remosaic; not read since 252 (default) | gone (252) |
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
| x96_sabreforcequad217_on.txt | force QUAD_BAYER define | retire? |
| x96_gr1_bento217_on.txt | Bento force in GR1 | keep |
| x96_bento_ersr201_on.txt | Bento force in ER / SR (test: bad) | retire? |
| x96_bento_force_off193.txt | GR Bento force off | keep |
| x96_bento16_on197.txt | 16x Bento ultrashort | keep |
| x96_bento189_off.txt | real Bento ultrashort frame off | keep |
| x96_tcr_legacy182.txt | pre-192 TCR path | retire? |
| x96_pace199_off.txt | 197 pacing (paced captures without loss) | retire? |
| x96_pace154.txt / x96_pace16.txt | 12+16 / 16+12 legacy PACE bases | retire? |
| x96_hdrpace155.txt / x96_ersrpace156.txt / x96_telepace157.txt | legacy PACE per mode | retire? |
| x96_trim156.txt | TRIM off | retire? |
| x96_bracket156.txt / x96_telebracket158.txt / x96_telexp157.txt | old bracket / tele exposure experiments | retire? |
| x96_exp153.txt / x96_tone153.txt / x96_noise153.txt | 153 exposure / tone / noise experiments | retire? |
| x96_zslnoise211_off.txt | 211 stock ZSL noise model off | keep |
| x96_zslplan186_off.txt | 186 ZSL plan off | retire? |
| x96_retry185_off.txt | 185 same-request retry off | keep |
| x96_grmeter187_off.txt | 187 GR metering-frame CFA fix off | retire? |
| x96_still_af156.txt / x96_tele_af159.txt | still AF experiments | retire? |
| x96_tele_aflock208_off.txt / x96_main_aflock212_on.txt | burst focus lock | keep |
| x96_gyro_off205.txt | real gyro to GCam off | keep |
| x96_tele_gain_on206.txt | tele gain cap | keep |
| x96_iso_cap209_off.txt | per-lens ISO ceilings off | keep |
| x96_dark_zsl207_off.txt | dark ZSL exposure off | keep |
| x96_hotpix209_off.txt | hot-pixel passes off | keep |
| x96_edge215_off.txt | edge fill off | keep |
| x96_ray212_on / _off.txt | Ray-style night pass | keep |
| x96_cnr212_off / x96_hlpink212_off / x96_tint213_off / x96_shadowcnr215_off.txt | parts of the night pass | keep |
| x96_ersr_ev_on215.txt | ER / SR EV experiment | retire? |
| x96_gr_exp173.txt | GR exposure experiment | retire? |
| x96_vfpause191_on.txt | preview pause during the burst | keep |
| x96_exif162.txt / x96_portrait163.txt / x96_clamp_probe.txt | old EXIF / portrait / clamp probes | retire? |
| x96_meta_hdr.txt / x96_meta_legacy.txt | pre-153 metadata paths | retire? |

Next step: the owner lists the `x96_*.txt` files present on the phone; every "retire?" marker that is not in use is
removed together with its code path, one small patch with tests.
