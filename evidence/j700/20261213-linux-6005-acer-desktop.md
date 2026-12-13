# J700 desktop visible on the Acer over DisplayPort

On 13 December 2026 the tester saw the GNOME desktop on the external Acer monitor through the USB-C dock. The picture looked washed out. This confirms that the link carried a visible image on the trial kernel. Colour accuracy remains open.

The MacBook Neo used the 27.2 stub, [Linux #6005](https://github.com/aurora-silicon/linux/pull/6005) at [d757d35896f8](https://github.com/aurora-silicon/linux/commit/d757d35896f8084ac80880d483dae85f5a2d3c40) (7.3.0-n272dp2), the matching device tree and Aura dev-b8c198bdd3c1.

| Check | Observation |
|---|---|
| Desktop | GNOME was running. The internal panel was active at 2408 × 1506, 60 Hz, alongside the external display at 1920 × 1080, 180 Hz. |
| DisplayPort | Three consecutive samples showed DP-1 connected and enabled, a valid 256-byte EDID, a 414090 kHz pixel clock and one framebuffer plane. |
| Boot health | One failed unit (geoclue.service) before the trial. Zero failed units on the trial boot. SELinux was enforcing on both. |

## Colour check

GNOME reported its default colour mode and automatic RGB range. DP-1 reported default colour space, automatic broadcast RGB, zero HDR output metadata and a maximum of 12 bits per channel. The active display controller output was **10-bit full-range RGB in SDR**, with HDR output and the HDR infoframe off.

These readings do not explain the washed-out appearance. The monitor’s own HDR mode and input range were not observed. No colour settings were changed during this check.

The saved boot entry remained on Linux 453da1d981f9 at the time of sampling. This trial adds visual confirmation to the [earlier link test](20261213-linux-6005-ext-display.md). The saved build still needs a retest after it picks up the [display fix](https://github.com/aurora-silicon/linux/issues/5998).
