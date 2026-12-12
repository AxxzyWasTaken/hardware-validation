# Zink image transfer and depth attachment controls

The contributors compared these submissions with upstream Mesa on an RTX 5070 and a Radeon 680M. The hashes identify the drafts reviewed. The reports do not pin the test binaries or establish a result on Apple hardware.

| Draft | Reported results |
| --- | --- |
| [#1384](https://github.com/aurora-silicon/mesa/pull/1384) `3b90efe15420` | No changes in the 12,618-case CTS subset in default, rp or rpzap modes on either GPU. The comparison did not isolate depth sampling across a render pass split. |
| [#1388](https://github.com/aurora-silicon/mesa/pull/1388) `a8adf92cc36c` | No new passes or failures in the default subset on either GPU. The report does not isolate an upload to a previously cleared array layer. |
| [#1389](https://github.com/aurora-silicon/mesa/pull/1389) `68c336f0ccdf` | The RTX run reported 220 new passes by bypassing the existing shader draw path. The isolated RGB32F case failed on both builds. Radeon default CTS results were unchanged. |
| [#1390](https://github.com/aurora-silicon/mesa/pull/1390) `6e65127f2349` | No CTS changes in the three modes on either GPU. Radeon default block uniform updates were reported 4.4% faster. |

For #1389, the RTX host PBO test at 1024 and 4096 pixels square ran 2.0–2.3 times as fast. Repeated uploads without sampling at 64 and 256 pixels square were roughly 48–50% slower. Radeon 4096-square uploads were 11.1% faster, while repeated 64-square uploads were 59.5% slower. Sampling between those small uploads changed the Radeon comparison to 30.4% faster. The measurements depend on the workload.

Where reported, the Radeon subset comprised 10,145 passes, 2,472 unsupported cases and one warning. These results do not check the LP64 stride conversion in the submitted paths.
