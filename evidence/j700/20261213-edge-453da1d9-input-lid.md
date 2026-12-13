# J700 keyboard, trackpad, backlight and physical lid checks

On 13 December 2026, 20:32–20:38 AEDT, a MacBook Neo ran the [saved 27.2 configuration](20261213-edge-453da1d9-boot.md) with Linux `453da1d981f9` and Aura `b8c198bdd3c1`. AC was connected. DP was disabled.

The operator confirmed typing and erasing text, clicking, dragging, two-finger scrolling and using the brightness keys. No flicker was reported. This check did not establish pressure-sensitive clicking.

## Light sensor and panel

The AOP sensor supplied lux readings to iio-sensor-proxy 3.9. HasAmbientLight was true, the unit was lux and GNOME automatic brightness was enabled during the check. In 12 seconds monitor-sensor reported 13 light changes from 0.33 to 5.48 lux. After the second lid opening the actual brightness rose from 124 to 525 over about five seconds. Shading alone produced no clear visual change in the dim room. The sensor path passed. A controlled visual check of automatic brightness remains open.

## Two physical lid cycles

The laptop stayed awake with a temporary sleep inhibitor. Each state sample checked the lid switch before and after reading the internal microphone switch, PipeWire routes and the number of devices available through fprintd.

| Lid position | Samples | Internal mic switch | Processed source | Fingerprint readers |
| --- | ---: | --- | --- | ---: |
| Open at start | 125 | On | Default | 1 |
| Closed | 8 | Off | Absent | 0 |
| Reopened | 12 | On | Default | 1 |
| Closed again | 9 | Off | Absent | 0 |
| Open at end | 82 | On | Default | 1 |

All 236 samples matched the state shown. The raw microphone node remained listed while closed. No audio was recorded. Both reopenings restored the microphone route and the reader. The inhibitor was released with no intervening suspend. These physical checks supplement the [earlier synthetic lid tests](20261213-edge-453da1d9-nvram-lid-usb-reboot.md).

## Built-in Touch ID

The operator confirmed both unlock and sudo using an existing enrolment. The first unlock after boot used a password. After the screen was locked again, one unenrolled finger did not unlock it. An enrolled finger unlocked it. Touch ID also succeeded at the local prompt for `sudo -k true`. The session lock indicator independently recorded two lock and unlock cycles. The authentication outcomes come from the operator.

The installed versions were fprintd and fprintd-pam `1.94.5-99.fc45.aurora3` and libfprint `1.94.100-1.fc45.aurora11`. This run used the built-in reader. There was no new enrolment or external reader test.
