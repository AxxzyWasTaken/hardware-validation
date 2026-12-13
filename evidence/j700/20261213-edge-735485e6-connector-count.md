# J700 dual-display trial on 13 December 2026

The MacBook Neo reached the desktop on [Linux 735485e60c8c](https://github.com/aurora-silicon/linux/commit/735485e60c8cc28bd195ea846793cd54a53c916c) with both displays enabled. The automatic comparison required the connected display count to stay equal. It rejected the increase from one to two and returned the machine to the prior installation.

This second 27.2 trial used [Edge build 49092825627](https://github.com/aurora-silicon/linux/actions/runs/49092825627), the matching J700 device tree and Aura Stage 2 `dev-048369eb64c8`. Stage 1 stayed at `1.0.0b20-179-gb8c198bd` and U-Boot at `2026.07-g0eb95ea82e8a`. The trial was reachable after 41 seconds. GNOME Shell was running, SEP was active, SELinux was enforcing and no system units failed.

## Displays and sleep

| Boot | Enabled outputs before and after wake | Kernel error count before and after | S2idle wall time |
|---|---|---|---|
| Baseline 453da1d981f9 | eDP-1 | 3 → 4 | 21 s |
| Trial 735485e60c8c | eDP-1 and DP-1 | 0 → 0 | 21 s |

Each boot completed one timed freeze using the Apple PMU RTC. Each journal showed one s2idle entry and exit for the test, with one additional success and no additional failures. The boot ID stayed the same across each wake. Both display controllers remained bound. The trial reported 2408 × 1506 first in the internal mode list and 1920 × 1080 first on DP-1. Active refresh rate and SDR colour quality need separate checks.

Wi-Fi was connected and the network probe succeeded at both trial snapshots. These samples do not measure the first reply after wake. The [earlier 15-second trial](20261213-edge-735485e6-trial.md) lost one reply in ten.

## Graphics

The installed Mesa `e186063e44` ran three short off-screen glmark2 tests per boot. Each test covered VBO build, Phong shading and texturing for four seconds each. These scores cover only those three scenes.

| Boot | Three scores | Median | Mesa 53d0ae50 overlay |
|---|---|---:|---|
| Baseline | 17218, 17241, 17153 | 17218 | 2/2 valid |
| Trial | 17225, 17262, 17138 | 17225 | 2/2 valid |

The separate Vulkan overlay passed gpubench `render.light` with triangles and `compute.light` at queue depth four. Each checksum matched its own expected value.

The prior Linux 453da1d981f9 and Aura Stage 2 `dev-b8c198bdd3c1` returned in 40 seconds. The saved entry and boot image matched the baseline, boot success was set and no trial marker or next entry remained active.
