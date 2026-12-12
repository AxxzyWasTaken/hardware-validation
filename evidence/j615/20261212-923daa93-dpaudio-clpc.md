# J615 USB-C audio inventory and GPU power limits

On 12 December 2026 at 03:27 UTC the M3 MacBook Air ran its saved kernel `7.3.0-923daa93ee74-48721539396.1-aurora-edge` and Aura `dev-b93a92cf49ae` on AC at 100% charge. All three runs used this boot. No audio played.

## DisplayPort

The live device tree has SIO enabled. The transmit channel of `audio-controller-1` resolves to that controller. The two endpoint references lead back to one another. ALSA exposes a playback PCM. Neither external connector supplied an EDID, so desktop routing and USB-C DP Alt Mode playback remain open in [linux#4301](https://github.com/aurora-silicon/linux/issues/4301). The [earlier monitor recording](20261205-pr4319-exact-head-rows.log#L1-L19) used a Thunderbolt dock.

```text
card1-DP-1 disconnected EDID_bytes=0
card1-DP-2 disconnected EDID_bytes=0
 8 [USBC           ]: apple_dcp - Apple USB-C DisplayPort
                      Apple USB-C DisplayPort audio
08-00: Apple USB-C DisplayPort : Apple USB-C DisplayPort : playback 1
DT data
sio /proc/device-tree/soc/dma-controller@2a1c00000 status okay
audio DMA 0x66 provider matches SIO True
audio endpoint reciprocal True
```

### Loaded drivers on 13 December

At 09:18 AEDT the saved J615 kernel was still `7.3.0-923daa93ee74-48721539396.1-aurora-edge`.
ALSA card 8 exposed playback PCM 0. Its live device tree endpoint linked
back to the DCP, and its transmit channel was SIO `0x66`. Both DP connectors
were disconnected with zero EDID bytes. The display audio jack reported off.

| Binding | Loaded GNU build ID | Match with packaged module |
| --- | --- | --- |
| Card 8 display driver | `3229921d4b150fd383e3ff0ce09f68e6fc8d7c63` | `appledrm.ko` |
| TX provider | `3a76d2c7546dc6f9d66f42405cd80e7b16af3589` | `apple-sio.ko` |

The check followed the driver links from the sound card and the platform
device for its DMA provider. Both loaded module notes matched the GNU build
IDs in the [923daa93 package](https://github.com/aurora-silicon/linux/actions/runs/48721539396).
The module and device tree archives matched their SHA-256 manifest entries.
The live endpoints, DMA provider and TX channel agreed with the packaged
J615 device tree. This establishes that the saved boot has the playback
drivers and PCM missing from the original report. The Plugable dock was
absent during the visit. No PCM was opened and no GNOME selection was tested.

### Disconnected monitor name on 13 December

At 10:10 AEDT on the same kernel, all 128 bytes of the card 8 PCM
`ELD` control read zero. The HDMI/DP jack reported off before and after
reading the active desktop's PipeWire graph. The graph contained one
ALSA device for card 8 and no sink for that card. Both DP connectors
were disconnected. This establishes the baseline for checking whether
a stale name survives a dock unplug. The dock was absent throughout,
so the unplug and reconnect test is still open.

## GPU limit

Ran `glmark2-es2-wayland --off-screen -b terrain:duration=8` three times under Wayland on Apple M3 (G15G C0). Only the kernel `apple-clpc` platform profile changed for the middle run. The desktop stayed balanced with zero profile holds. This checks the [kernel GPU limit](https://github.com/aurora-silicon/linux/issues/4306). It leaves the desktop profile switch untested.

| Kernel profile | FPS | Median heatpipe power | CLPC GPU cap | Effective GPU states | Peak CPU temperature |
| --- | ---: | ---: | ---: | --- | ---: |
| Balanced before | 1063 | 12.321 W | 0 | S6, S8 | 59.129 °C |
| Low power | 733 | 6.240 W | 1250–3750 mW | S1–S4, S6 | 57.902 °C |
| Balanced after | 1034 | 10.448 W | 0 | S6, S8 | 61.994 °C |

FPS and peak temperature cover the full runs. Power, cap and GPU states use 15 samples per run from 2 s inclusive to 8 s exclusive. All 45 samples requested S8 and the GPU driver reported the same cap as CLPC each time. A zero cap means unrestricted by CLPC. The first sample after returning to balanced still showed the previous driver cap, which cleared by 0.40 s. Thermal limits still apply. Heatpipe power covers the shared thermal load, including the CPU.

Read the SMC Heatpipe Power input, the CPU thermal zones and the `performance-controller*/status` and `aurora-g16/stats` debugfs files about every 400 ms. All three runs exited successfully. The final desktop and kernel profiles were balanced. The startup and final kernel, saved boot entry, Stage 2 hash and stored TuneD profiles matched. The next boot entry was empty, boot success was 1, SELinux was enforcing and there were zero failed units.

<details><summary>Sample log</summary>

```text
GPU columns: label seconds max_mC heat_uW target_mW cap_mW demand effective driver_mW cap_level
PROFILE balanced balanced
GPU balanced-before 0.0 39338 1513533 5000 0 S2 S2 0 0
GPU balanced-before 0.4 39338 1513533 5000 0 S8 S8 0 0
GPU balanced-before 0.81 42729 1513533 5000 0 S8 S8 0 0
GPU balanced-before 1.21 42729 12190244 5000 0 S8 S8 0 0
GPU balanced-before 1.61 48100 12190244 5000 0 S8 S8 0 0
GPU balanced-before 2.01 48100 12194526 5000 0 S8 S8 0 0
GPU balanced-before 2.41 51484 12194526 5000 0 S8 S8 0 0
GPU balanced-before 2.81 51484 12194526 5000 0 S8 S8 0 0
GPU balanced-before 3.22 51484 12352427 5000 0 S8 S8 0 0
GPU balanced-before 3.62 53062 12352427 5000 0 S8 S8 0 0
GPU balanced-before 4.02 53062 12360381 5000 0 S8 S8 0 0
GPU balanced-before 4.42 56296 12360381 5000 0 S8 S8 0 0
GPU balanced-before 4.82 56296 12360381 5000 0 S8 S8 0 0
GPU balanced-before 5.22 56296 12356043 5000 0 S8 S8 0 0
GPU balanced-before 5.63 57933 12356043 5000 0 S8 S8 0 0
GPU balanced-before 6.03 57933 12320598 5000 0 S8 S8 0 0
GPU balanced-before 6.43 59129 12320598 5000 0 S8 S8 0 0
GPU balanced-before 6.83 59129 12320598 5000 0 S8 S6 0 0
GPU balanced-before 7.23 59129 10098084 5000 0 S8 S6 0 0
GPU balanced-before 7.63 58463 10098084 5000 0 S8 S6 0 0
GPU balanced-before 8.04 58463 9970834 5000 0 S8 S6 0 0
RESULT balanced-before 0 ['    GL_RENDERER:    Apple M3 (G15G C0)\n', '[terrain] duration=8: FPS: 1063 FrameTime: 0.941 ms\n']
PROFILE balanced low-power
GPU low-power 0.0 57902 9970834 5000 5000 S2 S2 0 0
GPU low-power 0.4 57902 9970834 5000 5000 S8 S8 5000 0
GPU low-power 0.81 57902 10317125 5000 4375 S8 S7 4375 1
GPU low-power 1.21 52885 10317125 5000 4375 S8 S7 4375 1
GPU low-power 1.61 52885 9748477 5000 3750 S8 S6 3750 2
GPU low-power 2.01 53598 9748477 5000 3750 S8 S6 3750 2
GPU low-power 2.41 53598 9748477 5000 3750 S8 S6 3750 2
GPU low-power 2.82 53598 8890432 5000 3125 S8 S4 3125 3
GPU low-power 3.22 53370 8890432 5000 3125 S8 S4 3125 3
GPU low-power 3.62 53370 7197500 5000 2500 S8 S3 2500 4
GPU low-power 4.02 53120 7197500 5000 2500 S8 S3 2500 4
GPU low-power 4.42 53120 7197500 5000 2500 S8 S3 2500 4
GPU low-power 4.83 53120 6239773 5000 1875 S8 S2 1875 5
GPU low-power 5.23 52401 6239773 5000 1875 S8 S2 1875 5
GPU low-power 5.63 52401 5149943 5000 1250 S8 S1 1250 6
GPU low-power 6.03 51432 5149943 5000 1250 S8 S1 1250 6
GPU low-power 6.43 51432 5149943 5000 1250 S8 S1 1250 6
GPU low-power 6.83 51432 3641703 5000 1875 S8 S2 1875 5
GPU low-power 7.24 50229 3641703 5000 1875 S8 S2 1875 5
GPU low-power 7.64 50229 5085752 5000 1250 S8 S1 1250 6
GPU low-power 8.04 50229 5085752 5000 1250 S8 S1 1250 6
RESULT low-power 0 ['    GL_RENDERER:    Apple M3 (G15G C0)\n', '[terrain] duration=8: FPS: 733 FrameTime: 1.366 ms\n']
PROFILE balanced balanced
PROFILE balanced balanced
GPU balanced-after 0.0 50229 900399 5000 0 S2 S1 1250 6
GPU balanced-after 0.4 50229 900399 5000 0 S8 S8 0 0
GPU balanced-after 0.81 52635 900399 5000 0 S8 S8 0 0
GPU balanced-after 1.21 52635 12742499 5000 0 S8 S8 0 0
GPU balanced-after 1.61 60512 12742499 5000 0 S8 S8 0 0
GPU balanced-after 2.01 60512 10352199 5000 0 S8 S6 0 0
GPU balanced-after 2.41 60512 10352199 5000 0 S8 S6 0 0
GPU balanced-after 2.81 57692 10352199 5000 0 S8 S6 0 0
GPU balanced-after 3.22 57692 12102728 5000 0 S8 S8 0 0
GPU balanced-after 3.62 60394 12102728 5000 0 S8 S8 0 0
GPU balanced-after 4.02 60394 10286879 5000 0 S8 S6 0 0
GPU balanced-after 4.42 60394 10286879 5000 0 S8 S6 0 0
GPU balanced-after 4.82 61553 10286879 5000 0 S8 S6 0 0
GPU balanced-after 5.23 61553 10447768 5000 0 S8 S6 0 0
GPU balanced-after 5.63 61291 10447768 5000 0 S8 S6 0 0
GPU balanced-after 6.03 61291 10450209 5000 0 S8 S6 0 0
GPU balanced-after 6.43 61291 10450209 5000 0 S8 S6 0 0
GPU balanced-after 6.83 61624 10450209 5000 0 S8 S6 0 0
GPU balanced-after 7.23 61624 10990818 5000 0 S8 S6 0 0
GPU balanced-after 7.64 61994 10990818 5000 0 S8 S6 0 0
GPU balanced-after 8.04 61994 10798508 5000 0 S8 S6 0 0
RESULT balanced-after 0 ['    GL_RENDERER:    Apple M3 (G15G C0)\n', '[terrain] duration=8: FPS: 1034 FrameTime: 0.968 ms\n']
Final 61994 (5000, 0, 'S2', 'S2', 0, 0) balanced balanced holds 0
kernel=7.3.0-923daa93ee74-48721539396.1-aurora-edge aura=dev-b93a92cf49ae stage2=3d22b2e0fa4b02ec91a164912ffda8d2d0aece26b2b45ab62cbc857842cbd416
saved_kernel=7.3.0-923daa93ee74-48721539396.1-aurora-edge next= selinux=Enforcing failed=0 profile=balanced platform=balanced
boot_success=1
```

</details>
