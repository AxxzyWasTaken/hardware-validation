# Platform diagnostics on J316s and J615, 2026-12-13

Read-only platform checks for [aurora-diag #50](https://github.com/aurora-silicon/aurora-diag/pull/50). These tests exercise the diagnostic program. They do not change the hardware feature grades.

## Initial check at 76ff6bc8258967eacc11b7e29729d9d3442a5f75

[Measured results on both machines](https://github.com/aurora-silicon/aurora-diag/pull/50#pullrequestreview-6318415919)

| Machine | Kernel | Observations |
| --- | --- | --- |
| J316s, M1 Pro | 7.3.0-8b06c2bae9f9 | SPI keyboard and trackpad, bound PMP, two readable fans at 0 rpm. All 46 temperature channels passed, peak 45.182 °C. |
| J615, M3 Air | 7.3.0-923daa93ee74 | MTP keyboard and trackpad, bound PMP and fanless detection passed. The platform gate exited 2 because six idle GPU channels reported −2.849 °C. The peak was 40.75 °C. |

## J615 retest at cdc50b365c9513f74c1f24ab9a737c965377d061

[Retest results](https://github.com/aurora-silicon/aurora-diag/pull/50#pullrequestreview-6318432530)

The read-only command `python3 -m aurora_diag gate platform --json` exited 0. All 13 checks passed. The gate counted six inactive channels separately and evaluated 29 active sensors spanning 22.799 to 41.0 °C. No active sensor was outside the limits. Only J615 ran this retest.
