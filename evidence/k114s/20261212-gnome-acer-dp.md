# K114s Acer DisplayPort output in GNOME Shell

On 12 December 2026 the QG270 S3 was the automatic default at the GNOME
login screen. To test a real change, I made a temporary silent null sink
the default, opened the System menu and then Sound Output, and selected
**QG270 S3 – DisplayPort**. GNOME switched the default to the exact
PipeWire node backed by the connected display PCM.

| Check | Result |
| --- | --- |
| Saved Edge kernel and Aura | 3d1b89eef820 and dev-b93a92cf49ae |
| GNOME Shell, PipeWire and WirePlumber | 50.6-1.fc44.aurora12, 1.6.11-1.fc44.aurora5 and 0.5.19-1.fc44 |
| DP-2 | Enabled, 256 EDID bytes, valid base checksum, QG270 S3 |
| Apple USB-C DisplayPort | Card 9, jack on, ELD QG270 S3, one audio descriptor |
| PipeWire product and sink description | Both QG270 S3 |
| Default before menu selection | `pw_monitor_silence` |
| Default after pressing Enter on the focused item | `alsa_output.platform-audio-controller-2.HiFi__HDMI1__sink` |

I verified visibility and keyboard focus with AT-SPI before each Enter.
The test removed the null sink, cleared the temporary configured choice
and verified that the original automatic default returned. The PCM stayed
closed. The saved kernel matched the running kernel, GRUB reported boot
success with no next entry, SELinux was enforcing and no units failed.

This tests switching in the GNOME Shell greeter. The logged-in desktop and
native HDMI still need selection checks. HDMI was disconnected here.
The [separate playback runs](20261211-pipewire-monitor-audio.log) measured
618 continuous seconds on each monitor with zero PipeWire errors and no
sampled XRUNs on 0bb278a539f2. No audio played during the selector check.

## Loaded display audio drivers on 13 December

At 10:03 AEDT the K114s was back on its saved kernel
`7.3.0-487fee35a842-48919956020.1-aurora-edge`. The three playback PCMs
each had a reciprocal link to a display processor and their own display
ADMAC provider on TX channel 0. The table uses the card numbers observed
on this boot. The last column identifies earlier playback by controller.

| Controller | ALSA card | Earlier playback on 0bb278a539f2 |
| --- | --- | --- |
| audio-controller-1 | 8 | S90F on native HDMI |
| audio-controller-2 | 9 | QG270 S3 on USB-C DisplayPort |
| audio-controller-3 | 10 | No playback tested on this path |

For each card, following the sound device and its DMA provider to their
bound Linux modules gave the same two GNU build IDs. Both matched the
[487fee35a842 package](https://github.com/aurora-silicon/linux/actions/runs/48919956020).

| Module | Build ID |
| --- | --- |
| appledrm | `bf66295304dbf16fb274221310becef017de5074` |
| apple-admac | `c62b67bb3b7a7070f2c3df993babc43bec7d9667` |

The module and device tree archives matched their SHA-256 manifests.
The three routes resolved to the same endpoints, DMA providers and
channels in the playback, greeter and saved kernel packages. The packaged
trees marked the remote paths disabled when checking ancestor status.
All three paths were enabled in the running device tree.

The unrelocated function bodies of `dcpaud_fill_fmt_sieve`,
`dcp_pcm_pointer` and `admac_tx_status` matched across the three builds.
The rate mask and DMA position fixes are documented in
[Linux #3264](https://github.com/aurora-silicon/linux/pull/3264) and
[Linux #3692](https://github.com/aurora-silicon/linux/pull/3692).

On the saved boot all three display audio jacks were off. None of the
13 external DRM connector files contained EDID data. This was a driver
inventory at the greeter. The duration and switching results above
apply only to their respective earlier kernels.
