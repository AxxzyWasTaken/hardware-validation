# J616s (MacBook Pro 16" M4 Pro, T6040) — Media Parity, NVMe, Camera & Lid Disconnect on Promoted EDGE `735485e60c8c`

- **Date:** 2026-12-13 (AEDT)
- **Host:** `j616s` (`apple,j616s`, `apple,t6040`, `apple,arm-platform`, fw 27.2 stub)
- **Kernel:** `7.3.0-735485e60c8c-49092825627.1-aurora-edge` (promoted default boot `p12132312-735485e6`, default cmdline)
- **Boot ID:** `c797b4be-159a-4b16-b5dd-2423e0679720`
- **Aura:** Stage 1 `1.0.0b20-179-gb8c198bd`, Stage 2 `dev-048369eb64c8`
- **Health:** SELinux `Enforcing`, `systemctl --failed` = `0`, `gdm` = `active`, scoped kernel faults/warnings = `0`
- **Fixtures:** Local synthetic and Big Buck Bunny test clips (Blender Foundation, CC BY 3.0, https://peach.blender.org/). Silent, zero reboot, no package or module changes.

## Results
1. **AVD hardware video decode (`video`, `av1`):** **19/19 clips (2,407/2,407 frames) bit-exact MD5 match** vs FFmpeg software reference (H.264 660f, HEVC 680f incl. 4K HDR10 + 8K 8/10-bit, VP9 480f, AV1 587f incl. 4K10 + both 8K Main 10 streams), 0 faults.
2. **JPEG both engines (`jpeg`):** `487000000.jpeg` (`video10`/`video11`) and `487060000.jpeg` (`video12`/`video13`) — 8/8 pair agreement on both `jpegenc` and `jpegdec`; NV12/NV16 decode `min PSNR-Y = 66.36 dB`, **`max diff = 1`** across all 16 frames, 0 faults.
3. **AVE encode & MCTF (`video-enc`) + Scaler (`scaler`):**
   - AVE H.264 (`153,016 B`, `32.74 dB` PSNR-Y) and HEVC (`154,887 B`, `34.93 dB` PSNR-Y).
   - Scaler (`521000000.scaler`, `/dev/video19`): 4x 1080p->720p NV12 `50.83 dB` PSNR-Y vs Lanczos; AL8V DMA-BUF around MCTF 90/90 frames (`25.50 -> 30.71 dB` PSNR-Y vs clean, bit-identical repeat `3a2b099d...`, level 31 `74.93 dB` vs noisy), 0 scoped kernel lines.
4. **NVMe `O_DIRECT` (`nvme`):** 16 MiB write/read bit-exact SHA-256 (`adc37f624128a304`), write `0.0101 s` (`1578.2 MiB/s`), read `0.0071 s` (`2245.9 MiB/s`).
5. **Camera (`camera`):** `/dev/video0` (`apple-isp` `580000000.isp`) 1920x1080 NV12 30 fps 10-frame capture PASS (discarded locally), `0` ISP/kernel errors.
6. **Lid disconnect (`touchid-lid-disable`, `mic-lid-disconnect`):** Emulated `SW_LID` under `systemd-inhibit`: `fprintd` `ao 1 Device/0 -> ao 0 -> ao 1 Device/1` (enrolled `#0: right-index-finger` preserved), `sgv2.mic.j616` `1 -> 0 -> 1`.
