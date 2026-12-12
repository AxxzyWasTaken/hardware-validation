# J473 selects the MSI display by name in GNOME

On 13 December 2026, GNOME Shell showed **MPG 325CQRXF – DisplayPort**
in Quick Settings on the logged-in desktop. Selecting that item changed
the active output to the PipeWire sink for the connected monitor.

| Check | Observed |
| --- | --- |
| Saved Edge kernel and Aura | a83e69cc592b and dev-b93a92cf49ae |
| Fedora 45 packages | GNOME Shell 51.1-1.fc45.aurora12, PipeWire 1.6.11-1.fc45.aurora5, WirePlumber 0.5.19-1.fc45 |
| DP-2 | Connected and enabled after display wake, 384 EDID bytes, valid base checksum |
| ALSA card 9 | Apple USB-C DisplayPort, jack on, ELD name MPG 325CQRXF, one audio descriptor |
| PipeWire | Product, sink description and output port description all MPG 325CQRXF |
| Selected sink | `alsa_output.platform-238334000.audio-controller.HiFi__HDMI1__sink` |

The first check stopped before switching because the unplugged headphone
jack still appeared in the sink list. Pulse reported its only port as
unavailable. The second check verified visibility and keyboard focus on
the System menu, Sound Output button and named item before each Enter.
The selected sink matched the active DCP controller and ALSA card. The
original configured and effective defaults and the four saved preferences
returned in their original order. Both display PCMs were closed, the
display returned to power save mode 3, the saved boot matched, the next
entry was empty, SELinux was enforcing and no units failed.

This check was silent. Native HDMI was disconnected. The [earlier
playback tests](20261129-pipewire-monitor-audio.log) used a384e81f and
tested USB-C DP and HDMI separately. Rechecking their 619 running samples
per route gave 617.964 and 617.985 seconds respectively, one PCM trigger
per route, zero PipeWire errors and no sampled XRUNs. The measured rates
were 47,999.908 and 47,999.906 frames per second. Those tests used the
earlier connector labels in GNOME and monitor names in PipeWire.

## Checking the monitor identity after a reboot

A separate silent check on the same saved kernel verified the checksums of all three
128-byte EDID blocks on DP-2 and read MPG 325CQRXF from
the display name descriptor. Card 9 reported the same product through
ELD and had its jack on. PipeWire assigned node 82 to the sink above.
With that sink held constant, the probe rejected an intentionally
incorrect expected product (QG270 S3) before opening a stream. Both
display PCMs were closed after the check and display power saving
returned to mode 3.

The older playback logs assign USB-C to card 8 and HDMI to card 9.
Look up the live card and controller each time before selecting a sink.

| Kernel | ALSA card | Controller | ELD product |
| --- | --- | --- | --- |
| a384e81f | 8 | 238330000.audio-controller | MPG 325CQRXF |
| a384e81f | 9 | 238334000.audio-controller | QG270 S3 |
| a83e69cc592b | 8 | 238330000.audio-controller | Jack off, empty ELD |
| a83e69cc592b | 9 | 238334000.audio-controller | MPG 325CQRXF |

In particular, the same sink name that played to the Acer in the earlier
HDMI test selected the MSI in the later GNOME test.
