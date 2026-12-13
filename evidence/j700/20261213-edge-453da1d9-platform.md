# J700 silent speaker routing, sensors and remaining coverage

## Silent SGV2 checks

Three snapshots on the saved desktop covered the start of the run, the end of the media tests and the return from both sleep modes. Each showed the SGV2 voicing sink as the default, one link for each of its two output channels and the processed SGV2 microphone as the default source. The v2 service was active with zero restarts. No sound was played. Listening, channel balance and acoustic response were outside this check.

## Ambient light

The AOP exposed ALS and audio. IIO returned eight zero readings with the panel off. The lit panel test recorded 0 and 0.394074 lux. Eight further readings after each wake were zero with the panel off. This confirms live ALS values. There was no controlled shade or calibration test.

## Boot and external checks

The [saved reboot](20261213-edge-453da1d9-boot.md) returned to Linux. The Apple SoC watchdog was active at 60 seconds. There was no power-off, forced watchdog reset or startup-disk change. The [boot-chain report](20261213-edge-453da1d9-cpu.md) showed advisory mode with UEFI Secure Boot off. The outstanding enforcement work is tracked by [platform issue 57](https://github.com/aurora-silicon/aurora-platform/issues/57).

The USB SuperSpeed port logged ten configuration errors and eight enable failures by the initial snapshot. Both counters were unchanged at the end. Only the internal hub enumerated. External DP was disconnected. One external DCP service did not match, tracked by [Linux #5997](https://github.com/aurora-silicon/linux/pull/5997). No external display, USB data or HDCP pass is claimed.

**radio fw 25G83** applies to this run. The radio advertised 24 frequencies in the 6 GHz band, but the link remained on 5745 MHz. Bluetooth was powered, with zero HCI errors and no connected device at handback. No 6 GHz join, active discovery, pairing or wireless wake was tested. One built-in SEP fingerprint sensor was reported. Physical verification and a second reader remain untested on this boot.

This run used the [saved 27.2 boot](20261213-edge-453da1d9-boot.md) with Linux 453da1d981f9 and Aura b8c198bdd3c1 on 13 December 2026.
