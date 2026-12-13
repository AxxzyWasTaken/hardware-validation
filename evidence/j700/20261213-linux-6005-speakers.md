# J700 built-in speaker playback on the display trial kernel

On 13 December 2026 two short streams completed through the J700 speaker voicing path with speakerguardd-v2 active. The [same one-shot boot](20261213-linux-6005-acer-desktop.md) used the 27.2 stub, Linux [d757d35896f8](https://github.com/aurora-silicon/linux/commit/d757d35896f8084ac80880d483dae85f5a2d3c40) (7.3.0-n272dp2) and Aura dev-b8c198bdd3c1.

A silent control preceded the audio stream. The source contained 0.75 seconds each of left only, right only and both channels, then a 1.25-second stereo sweep. The last stream ended at 19:44:19 AEDT.

| Observation | Silent control | Audio stream |
|---|---:|---:|
| Active protection at 48 kHz | 17/17 samples | 17/17 samples |
| Engine reports with zero health flags and zero lost records | 8/8 | 8/8 |
| Reported gain, left and right | 0.0 dB each | 0.0 dB each |

Protection was granted and released twice. The hardware volume control read 87 at idle, 127 during the streams and 87 again afterward. The session volume read 1.00 before and after. The final check found no player running, no failed units and no service restarts.

The channel order describes the input signal. There was no microphone measurement or independent listening result for these clips. The readings cannot establish room loudness or left/right balance. The [DisplayPort audio test](20261213-linux-6005-dp-audio-format.md) used a separate device.
