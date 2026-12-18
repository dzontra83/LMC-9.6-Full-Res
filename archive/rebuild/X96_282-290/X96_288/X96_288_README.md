# X96_288 — UW GR1 unity Sabre sharpness
Base: exact X96_287 APK (SHA256 enforced by builder).
Only classes5.dex changes, specifically acquire.sq217() and acquire.sh219(I).
Existing 50MP/GR1 and marker gates remain; when the current session ID X96ID is "4", sharpness is 1000 per mille. Other lenses keep the original 1100/1050/1000 ISO policy. The first open before the session ID is populated may use the previous/default factor; the existing per-shot hook and sh219 re-evaluate the active session ID before processing.
Noise tuning, RAW column correction and native libraries remain byte-identical.
Diagnostic log: X96_217 SABRE_SHARP 1000 (if native reports changes); X96_219 GR1 shot iso=... | per-ISO sharpness x1000/1000, values changed: ...
The verbose open log and marker-off/MTK diagnostic text were shortened to fit unchanged DEX code-item sizes. Marker behavior preserved.
Build: python3 build288.py XENIUS_X96_287_UNSIGNED.apk XENIUS_X96_288_UNSIGNED.apk
Validation: ZIP CRC, all entry payloads except classes5.dex byte-identical, stored entry alignment, DEX SHA-1/Adler32, branch targets and changed-byte scope. Android ART runtime not verified.
