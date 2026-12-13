# J700 display, camera, microphone and input checks

The internal panel was active on CRTC 47. With a 640×360 Wayland client running, all 95 DRM samples contained a framebuffer. The framebuffer set changed 75 times in 1.915 seconds. Brightness read back at 24, 38, 34 and 38, then the panel returned to disabled with actual brightness zero. The DCP frame counter stayed at zero. The DRM sequence query returned operation unsupported. The framebuffer changes establish compositor activity. A person still needs to check the picture.

The Apple ISP returned 30 consecutive frames numbered 0–29 at 3,110,400 bytes each. The processed SGV2 microphone was the default with no visible low-power microphone source. The one-second check counted 48,000 samples at −53.47 dBFS. The test stopped the client after the required sample count. Frames and audio were discarded on the machine.

| Capture | Activity observed with kernel ownership |
|---|---|
| Camera | Idle, camera active, idle. 80 samples over 1,510 ms. |
| Microphone | Idle, microphone active, idle. 46 samples over 1,016 ms. |
| Overlap | Idle, microphone, both, microphone, idle. 38 simultaneous samples over 1,515 ms. |

These checks cover capture state only. Indicator visibility, the physical camera light, image quality and acoustic quality need local observation. The SGV2 service was active with zero restarts. No speaker playback was attempted.

The keyboard, multi-touch trackpad, lid and power switches and headphone jack enumerated. The fingerprint service reported one device. The ambient light sensor returned zero across eight dark samples and later returned 0.394074 lux with the panel on. No controlled light stimulus or physical input was applied.

This run used the [saved 27.2 boot](20261213-edge-453da1d9-boot.md) with Linux 453da1d981f9 and Aura b8c198bdd3c1 on 13 December 2026.

For the independent 26.6.2 trial of Linux #5992 with stock KWin, see [internal display mode selection](20261213-kwin-hidpi-selection.md). The 27.2 capture above did not exercise those six modes.
