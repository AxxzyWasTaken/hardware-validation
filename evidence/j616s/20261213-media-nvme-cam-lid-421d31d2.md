# J616s (MacBook Pro 16" M4 Pro, T6040) — Media Parity, NVMe, Camera & Lid Disconnect on Promoted EDGE `421d31d215d7`

- **Date:** 2026-12-13 (AEDT)
- **Host:** `j616s` (`apple,j616s`, `apple,t6040`, `apple,arm-platform`, fw 27.2 stub)
- **Kernel:** `7.3.0-421d31d215d7-49065431312.1-aurora-edge` (saved default EDGE boot, default cmdline)
- **Boot ID:** `e4b3bb4e-9aeb-4f4d-84d2-20e978702ff9`
- **Aura:** Stage 1 `1.0.0b20-179-gb8c198bd`, Stage 2 `dev-b8c198bdd3c1`
- **Health:** SELinux `Enforcing`, `systemctl --failed` = `0`, `gdm` = `active`, scoped kernel faults/warnings = `0`
- **Fixtures:** Local synthetic and Big Buck Bunny test clips (Blender Foundation, CC BY 3.0, https://peach.blender.org/). Silent, zero reboot, no package or module changes.

## 1. AVD Hardware Video Decode (`video`, `av1`)
- GStreamer `v4l2sl{h264,h265,vp9,av1}dec ! videoconvert dither=none` compared frame-by-frame (MD5 per visible planar frame) against FFmpeg software references.
- **Result:** **19/19 clips, 2,407/2,407 frames BIT-EXACT**, 0 faults:
  - **AV1 (9 clips, 587 frames):** `av1-8.mkv` (300f 1080p), `av1-10.mkv` (120f 1080p10), `av1-1080-t1x2/t2x1/t2x2.mkv` (3x 30f), `av1-4k-10.mkv` (60f 4K10), `av1-4k-t4x1.mkv` (10f 4K10), `av1-8k-10.mkv` (3f 8K10), `av1-8k-t2x1.mkv` (4f 8K10).
  - **H.264 (2 clips, 660 frames):** `h264-high8.mp4` (600f 1080p), `h264-4k.mp4` (60f 4K).
  - **HEVC (5 clips, 680 frames):** `hevc-main8.mp4` (300f 1080p), `hevc-main10.mkv` (300f 1080p10), `hevc-4k-main10-hdr10.mp4` (60f 4K HDR10), `hevc-8k-main8.mkv` (10f 8K8), `hevc-8k-main10.mkv` (10f 8K10).
  - **VP9 (3 clips, 480 frames):** `vp9-p0.webm` (300f 1080p), `vp9-p2.webm` (120f 1080p10), `vp9-4k.webm` (60f 4K).

## 2. JPEG Both Physical Engines (`jpeg`)
- Bound both physical engines (`487000000.jpeg` `video10`/`video11`, `487060000.jpeg` `video12`/`video13`), 4x 1920x1080 NV12 + 4x 1920x1080 NV16 frames per engine:
  - **Encode (`v4l2jpegenc` / `v4l2video12jpegenc`):** 8/8 pair agreement between both engines; PSNR vs source `36.82-37.53 dB` (Y), `37.73-39.61 dB` (all).
  - **Decode (`v4l2jpegdec` / `v4l2video13jpegdec`):** 8/8 pair agreement between both engines; PSNR vs libjpeg-turbo `66.36-66.46 dB` (Y), `67.01-67.89 dB` (all), **`max` sample diff = `1`** on all 16 frames.

## 3. AVE Video Encode & MCTF (`video-enc`) + Apple Scaler (`scaler`)
- **AVE H.264 (`v4l2h264enc`):** 4x 1080p NV12 -> `153,016` bytes, FFmpeg software decode PSNR-Y = **`32.74 dB`**.
- **AVE HEVC (`v4l2h265enc`):** 4x 1080p NV12 -> `154,887` bytes, FFmpeg software decode PSNR-Y = **`34.93 dB`**.
- **Scaler (`521000000.scaler`, `/dev/video19`):** 4x 1080p -> 720p NV12 -> PSNR-Y vs FFmpeg Lanczos = **`50.83 dB`**.
- **Scaler AL8V DMA-BUF <-> AVE MCTF (`/dev/video16`):** 30 frames x 3 runs (90/90 frames, 0 blank):
  - Default (level `-1`): `93.9 fps`, denoises noisy input `25.50 -> 30.71 dB` PSNR-Y vs clean reference (`sha256 3a2b099d6fd91b5c...`).
  - Repeat (level `-1`): `80.0 fps`, bit-identical output (`sha256 3a2b099d6fd91b5c...`).
  - Level `31`: `84.6 fps`, `74.93 dB` PSNR-Y vs noisy input (`sha256 202e1d643d9672d2...`).
- Scoped kernel lines (`apple-ave`, `apple-jpeg`, `apple-scaler`, `mctf`, `avd`, `fault`, `SError`, `iommu`, `dart`, `BUG:`, `WARNING:`): **`0`**.

## 4. NVMe `O_DIRECT` Data Integrity (`nvme`)
- 16 MiB random payload written and read back with `O_DIRECT` + `fsync`:
  - Bit-exact SHA-256 match (`6861810016a44496`), write `0.0101 s` (`1577.5 MiB/s`), read `0.0069 s` (`2323.1 MiB/s`).

## 5. Camera Capture (`camera`)
- `/dev/video0` (`apple-isp` `580000000.isp`): `1920x1080` NV12 `30 fps` 10-frame streaming capture PASS (discarded locally to `/dev/null`), `0` ISP/kernel errors.

## 6. Lid Disconnect (`touchid-lid-disable`, `mic-lid-disconnect`)
- Emulated `SW_LID` close/open via `uinput` under `systemd-inhibit --what=handle-lid-switch`:
  - **Before:** `fprintd` `ao 1 "/net/reactivated/Fprint/Device/0"`, PipeWire `sgv2.mic.j616` present (`1`).
  - **Lid closed:** `fprintd` `ao 0` (sensor hidden), `sgv2.mic` source count = `0` (mic disconnected).
  - **Lid opened:** `fprintd` `ao 1 "/net/reactivated/Fprint/Device/1"` (enrolled `#0: right-index-finger` preserved), `sgv2.mic` source count = `1` (restored).
