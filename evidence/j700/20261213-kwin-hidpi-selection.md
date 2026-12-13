# J700 internal display mode selection

The [J700 Fedora 44 report](https://github.com/aurora-silicon/linux/issues/5987) covers kernel `7.3.0-58.fc44.aurora.aarch64` with KWin 6.8.2-3. The report does not specify the Aura revision, kernel command line or DT selection.

The native 2408 × 1506 mode worked. Selecting KWin's 1920 × 1200 mode enabled full-aspect scaling and exposed six more timings. KWin failed to apply all six.

| Width | Height | Result |
| ---: | ---: | --- |
| 4816 | 3012 | Rejected |
| 4012 | 2508 | Rejected |
| 3612 | 2260 | Rejected |
| 3212 | 2008 | Rejected |
| 2768 | 1732 | Connector check returned −22 |
| 1928 | 1204 | Rejected |

The [follow-up analysis](https://github.com/aurora-silicon/linux/issues/5987#issuecomment-7664545230) traces a switch back to disabled scaling in the same commit as the virtual timing. The [Fedora candidate](https://github.com/aurora-silicon/fedora-aurora/pull/773) at `b438a30d0673` has no on-device result here. This observation concerns the KWin mode picker. It does not retest native panel operation or brightness on a new kernel.
