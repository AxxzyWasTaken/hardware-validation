# J700 internal display mode selection

The [J700 Fedora 44 report](https://github.com/aurora-silicon/linux/issues/5987) covers kernel `7.3.0-58.fc44.aurora.aarch64` with KWin 6.8.2-3. The report does not specify the Aura revision, kernel command line or DT selection.

The native 2408 × 1506 mode worked. Selecting KWin's 1920 × 1200 mode enabled full-aspect scaling and exposed six more timings. KWin failed to apply all six.

| Width | Height | Fedora 7.3.0-58 | Linux #5992 with stock KWin |
| ---: | ---: | --- | --- |
| 4816 | 3012 | Rejected | Passed |
| 4012 | 2508 | Rejected | Passed |
| 3612 | 2260 | Rejected | Passed |
| 3212 | 2008 | Rejected | Passed |
| 2768 | 1732 | Connector check returned −22 | Passed |
| 1928 | 1204 | Rejected | Passed |

The [follow-up analysis](https://github.com/aurora-silicon/linux/issues/5987#issuecomment-7664545230) traces a switch back to disabled scaling in the same commit as the virtual timing.

## Kernel trial with stock KWin

The [J700 tester](https://github.com/aurora-silicon/linux/pull/5992#issuecomment-7665981951) ran [Linux #5992 at `c791b73230df`](https://github.com/aurora-silicon/linux/commit/c791b73230dff91850e6f4796e332cc878559455) on firmware 26.6.2 with stock `kwin-6.8.2-3.fc44`. All six timings committed at 59.98 Hz. KWin’s own 1920 × 1200 and 2560 × 1600 modes also passed at 60 Hz.

The eDP connector offered Full, Center and Full aspect with Full aspect selected. DP-1 retained None. That checks the external connector property only. [Dock output on 27.2](https://github.com/aurora-silicon/linux/issues/5998) remains a separate issue.

The tester restored native 2408 × 1506 compressed AR30 scanout at scale 1.45. Wayland vkcube ran for 60 frames and an eight-second s2idle cycle passed. The tester reported zero DRM EINVAL events and zero kernel warnings or oops. The report omitted the Aura revision.

The [Fedora KWin fallback](https://github.com/aurora-silicon/fedora-aurora/pull/773#issuecomment-7665982232) was absent from this trial. The result covers the kernel change alone.
