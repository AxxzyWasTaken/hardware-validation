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

## Ten-minute playback on the named MSI output

A separate 620-second digital silence stream on a83e69cc592b targeted
the MSI sink by its exact live node name. The stream disabled fallback
and reconnection. Native HDMI was disconnected. The source was stereo
S16LE at 48 kHz.

Before and after playback, the enabled DP-2 connector, card 9 and
PipeWire node 82 matched, including the PipeWire object identifier.
The 384-byte EDID and the ALSA ELD both named MPG 325CQRXF and
advertised two-channel LPCM at 32, 44.1, 48 and 96 kHz.

| Measurement | Result |
| --- | --- |
| PipeWire | 619 running samples, ERR 0 throughout, 2,048-frame quantum |
| ALSA | S24_LE, 48 kHz, two channels, interleaved mmap |
| Period and buffer | 512 and 8,192 frames |
| Hardware position | 29,662,720 frames over 617.974537 s, or 47,999.906 frames/s |
| Largest gap between running samples | 1.002717 s |
| Sampled queue depth | 2,560 to 4,608 frames |
| Continuity | One ALSA trigger time, zero sampled XRUNs, zero interruptions |

UCM and timer scheduling were active. PipeWire had no period override,
extra headroom, start delay, forced graph rate or forced quantum.
The probe exited successfully. The original default stayed selected,
both display PCMs closed, and the display returned to power save mode 3.
This test measured the digital playback path only. It did not measure
the monitor’s analog output.

## Separate player and sink counters

The 620-second test above recorded the sink error counter and ALSA
position. A player can miss a deadline while the sink continues to run.
A separate 22-second check on the same kernel recorded both counters
on the MSI display.

Two active stereo links connected the player (91) to the named DP sink
(82). Both reported zero errors in all 22 observations, including 21
running samples at 48 kHz. The PCM advanced continuously for 20 measured
seconds. The DP-2 connector, EDID and ELD product, ALSA card and PipeWire
sink object matched before and after the check. Both display PCMs closed
and the default output stayed unchanged.

## Ten minutes with both counters

A new 620-second run on 13 December recorded both counters throughout
playback on the saved a83e69cc592b kernel with the 27.2 stub and
Aura dev-b93a92cf49ae. Two active links connected player 95 to MSI sink
82. Both reported zero errors on all 620 observations. The 619 running
samples covered **617.995841 seconds** of continuous PCM progress.

| Measurement | Result |
| --- | --- |
| Source and sink | S16LE to S24_32, 48 kHz stereo, 2,048-frame graph quantum |
| ALSA card 9 | Interleaved mmap, S24_LE, 512-frame period, 8,192-frame buffer |
| Hardware position | 29,663,744 frames at 47,999.909 frames/s |
| Largest sample gap | 1.002795 seconds |
| Queued frames | 2,560 to 4,608 |
| Continuity | One trigger time, zero sampled XRUNs, zero interruptions, player exit 0 |

The DP-2 connector, MPG 325CQRXF name, EDID and ELD format summaries,
card and sink object matched before and after playback. UCM, timer
scheduling and stock buffer and clock settings remained in effect.
The player sent digital silence with fallback, moves and reconnection
disabled. The default output stayed unchanged, both display PCMs closed
and the display returned to power save mode 3.

## What display sleep looks like on this route

A read-only check on the same saved kernel distinguished display sleep
from a cable disconnect. With Mutter in power save mode 3, DP-2 still
reported **connected** and supplied the 384-byte MSI EDID. The connector
was disabled, the ALSA display jack was off and PipeWire had no monitor
sink. The display audio card remained present.

After wake, DP-2 became enabled. The jack came on, ELD reported stereo
48 kHz support and the UCM sink returned under the name MPG 325CQRXF.
The cable stayed in place. This check exercised no playback and establishes
no unplug or replug result. The display returned to power save mode 3
with both display PCMs closed.

## Detecting display changes between samples

On the same saved kernel, two independent ALSA control subscriptions
watched the MSI display card. One covered a complete display wake and
sleep cycle. The other covered only 14 seconds of digital silence while
the monitor was awake. The cable stayed connected.

| Observation | Across wake and sleep | During playback |
| --- | --- | --- |
| HDMI/DP Jack notification | Yes | No |
| ELD notification | Yes | No |
| DP-2 EDID at both endpoints | 384 bytes | 384 bytes |

The first subscription began and ended with the jack off. Matching
endpoint snapshots alone would have missed the intervening changes.
ALSA can combine notifications for one control, so these observations
establish presence without counting transitions.

A first attempt captured only 11 of 14 player reports. The initial PCM
read came 4.283 seconds after the trigger. A clock diagnostic took
3.15 seconds with name lookup and 2 milliseconds with numeric output.
The probe rejected that incomplete recording. Moving the diagnostic
before playback and using numeric output brought the first PCM read
to 1.061 seconds after the trigger.

On the repeat, both player and sink reported zero errors in all 14
observations. The 13 running samples covered 11.968 seconds and 574,464
frames with one trigger time and no sampled XRUNs. The default output
stayed unchanged, both display PCMs closed and power save mode returned
to 3. The earlier ten-minute run predates these subscriptions.

## Checking errors through the last playback cycle

On the same saved kernel and Aura, the MSI display on DP-2 received a
six-second stream of digital silence. PipeWire 1.6.11 linked both player
channels to the named monitor. The display node drove the player at
48 kHz. ALSA used a 512-frame period and an 8,192-frame ring.

The profiler reported 142 consecutive graph cycles with the player
attached. Both the driver and player had zero errors throughout. The
cycles covered 290,816 graph frames, including startup and drain. The
source supplied 288,000 frames. Six pw-top reports included five running
samples spanning 3.979 seconds. Neither the ELD nor the jack changed.
The original default stayed selected, both PCMs closed and power save
mode returned to 3.

A separate virtual control on the build machine explains the extra
measurement. A 240 ms pause beginning 5.55 seconds into playback caused
10 player errors after the last pw-top report. The sink reported zero
errors and the player exited successfully. The profiler detected the
late errors. The six-second hardware control supplements the earlier
ten-minute run. It does not measure analog output.

## Checking ALSA recovery and graph position

A separate six-second run on saved kernel a83e69cc592b sent digital
silence to the MSI MPG 325CQRXF on DP-2. PipeWire 1.6.11 used a 48 kHz
stereo PCM with a 512-frame period and an 8,192-frame buffer.

The [PipeWire ALSA driver](https://gitlab.freedesktop.org/pipewire/pipewire/-/blob/1.6.11/spa/plugins/alsa/alsa-pcm.c)
adds its estimate of missing frames to the clock's cumulative xrun
counter during XRUN recovery. Each cycle also advances the clock
position by the previous cycle's duration. We checked both fields in
the profiler stream while the player was attached.

| Measurement | Result |
| --- | --- |
| Consecutive cycles and graph frames | 142 cycles, 290,816 frames |
| Clock xrun counter | 0 at the start and throughout playback |
| Position discontinuities | 0 across 141 transitions |
| Driver and player errors | 0 on both nodes |
| Jack or ELD changes | None |

The original default remained selected. All playback PCMs closed and
the display returned to power save mode 3. The earlier ten-minute test
predates these two clock checks.

## Ten minutes with driver and player checks on every cycle

A 620-second stream of digital silence went to the MSI MPG 325CQRXF
on DP-2, with the logged-in GNOME session on saved kernel a83e69cc592b,
27.2 stub and Aura dev-b93a92cf49ae. This run combined the display
control subscription, PipeWire profiler and ALSA position checks.

| Observation | Result |
| --- | --- |
| PipeWire 1.6.11 | Two active links from player 107 to sink 81, 48 kHz stereo |
| Graph | 14,533 consecutive cycles at 2,048 frames per cycle |
| Driver and player errors | Zero on both throughout the profile |
| Driver clock | Zero recovery frames and zero position jumps |
| ALSA card 9 | UCM, interleaved mmap, 512-frame period, 8,192-frame buffer |
| PCM progress | 29,663,232 frames in 617.984732 seconds, one trigger time |
| Sampled queue depth | 2,560 to 4,608 frames |
| Display | Same EDID and ELD product, connector and sink object at both ends. No jack or ELD events. |

The graph processed 29,763,584 frames including startup and drain.
The first and last profiled cycle timestamps were 620.031990 seconds
apart. All 620 pw-top reports showed zero errors. The 619 running
observations included no PCM restart or sampled XRUN.

For an independent ten-minute check, removing nine running observations
at each end left a 600.000727-second interval with exactly 28,800,000
frames of ALSA hardware progress. All edge observations also passed.
Period, headroom, scheduling and graph clock settings remained at
their defaults. The original output stayed selected, playback PCMs
closed and display power save mode returned to 3. The test measures
digital continuity only.

## Measuring the PCM queue between samples

At 08:54 AEDT on 13 December, a separate six-second stream of digital
silence ran on the same saved kernel and MSI DP-2 connection. Player 107
linked both stereo channels to sink 82 on card 9. The PipeWire profiler
recorded 142 consecutive cycles of 2,048 frames with zero player errors,
sink errors, clock recovery frames or position jumps. The jack and ELD
controls reported no changes.

The PCM used a 512-frame period at 48 kHz. Both the ring size and the
stop threshold were 8,192 frames. Each of the seven status reads captured
the current queue and ALSA's highest retained count of available frames.

| Measurement | Values in read order, in frames |
| --- | --- |
| Queued, application pointer minus hardware pointer | 3072, 4096, 4608, 3072, 4096, 3584, 4608 |
| Peak available space, `avail_max` | 5632, 5632, 5632, 5632, 5632, 5632, 5632 |

The smallest instantaneous queue was 3,072 frames (64 ms). Subtracting
the peak available space from the stop threshold gives 2,560 frames
(53.33 ms) of observed margin. The instantaneous readings missed a dip
of one period. ALSA clears this peak when a status reader consumes it,
so the observations cannot guarantee a continuous minimum. This kernel
did not expose a separate XRUN counter in the PCM status.

The PCM stayed on one trigger time across all seven reads. There were
zero sampled XRUNs. Playback closed, the original default stayed selected
and display power save mode returned to 3. The 620-second test above
predates per-read peak logging.

## Checking the output after a display wake

At 09:10 AEDT on the same saved J473 kernel, a read-only check found
**MPG 325CQRXF** on DP-2, ALSA card 9. GNOME Quick Settings displayed
**MPG 325CQRXF – DisplayPort**. Selecting it changed the PulseAudio
default, the active PipeWire output and the configured output to the
same named sink. Restoring the original output also restored the
configured preference and WirePlumber's saved output history. The
monitor sink was suspended before and after selection. This check sent
no audio and returned the display to power save mode 3.

The earlier six-second check and this selection shared the same boot,
login session, monitor, connector, ALSA card and PipeWire node ID 82.
The PipeWire object serial changed from 111 to 140. The menu result
matched the fresh route with serial 140. Pairing it with the earlier
playback log correctly failed. A node ID alone cannot establish that
the same sink instance survived a display wake.

## Selection and playback on the same sink instance

At 09:56 AEDT, GNOME Quick Settings selected **MPG 325CQRXF – DisplayPort**
and restored the original active output, configured preference and saved
output history. A six-second digital silence control then targeted the
same MSI display explicitly. The route check, menu and player all saw
DP-2, ALSA card 9, PipeWire node 82 and object serial 187. Before and
after each step, both Linux suspend counters were zero and the PipeWire
service invocation was unchanged. The boot and login session matched.

The left and right player outputs each linked to the corresponding
monitor input. The graph recorded 142 cycles and 290,816 frames through
drain at 48 kHz, with no sink or player errors, driver clock XRUNs or
position jumps. The ALSA control subscription recorded no jack or ELD
events during playback. The highest availability across seven PCM
status reads was 5,632 frames, leaving 2,560 frames (53.33 ms) to
the 8,192-frame stop threshold. The kernel XRUN counter was unavailable.

All playback PCMs were closed after the test. The original output and
display power save mode 3 were verified. This short control pairs the
GNOME choice with playback. The longer timing evidence above was
collected separately.
