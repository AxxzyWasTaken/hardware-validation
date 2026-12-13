# J700 DisplayPort audio format check on 13 December 2026

The direct audio device rejected the requested format before playback. This trial confirms an active display link and a detected audio receiver. It leaves audio playback and HDCP negotiation unverified.

A one-shot boot used [Linux #6005](https://github.com/aurora-silicon/linux/pull/6005) at [d757d35896f8](https://github.com/aurora-silicon/linux/commit/d757d35896f8084ac80880d483dae85f5a2d3c40), kernel 7.3.0-n272dp2 and Aura dev-b8c198bdd3c1. See also the [external display test](20261213-linux-6005-ext-display.md).

| Check | Observation |
|---|---|
| DisplayPort | All three samples showed DP-1 connected and enabled at 1920 × 1080, 180 Hz, with valid 256-byte EDID data. |
| Content protection | Undesired, Type0. |
| Audio receiver | Jack connected. ELD advertised stereo 48 kHz LPCM with 16-bit samples. |
| Direct ALSA device | The silent probe requested S16_LE on `hw:CARD=USBC,DEV=0`. During parameter setup, `aplay` rejected that format and listed only S24_LE. |

The receiver’s advertised capabilities did not establish which format the direct PCM device would accept. A separate silent S24_LE trial is needed to test that path.

The Mac returned to saved Linux 453da1d981f9 and Aura dev-b8c198bdd3c1 with the trial marker cleared. Both boots reported SELinux enforcing and zero failed units.
