# J615 power profile switching on 13 December 2026

The M3 MacBook Air ran [Linux #5930](https://github.com/aurora-silicon/linux/commit/38f0176d45727b66927a81cd313dfcccbf09572a) in a single temporary boot with Aura dev-b8c198bdd3c1. The trial image contained the exact J615 device tree from that kernel kit. The Apple CLPC driver offered only Low Power and Balanced. The machine was on AC power at 100% charge.

I stopped the Aurora power budget and mode services. For each comparison I bound the extracted AArch64 daemon executable read-only into the Fedora 45 service, restarted it, verified the running executable hash and checked that neither policy service was active. All six runs used the same Fedora libraries, service unit and [HOME setting](https://github.com/aurora-silicon/fedora-aurora/pull/768). SELinux stayed enforcing. The tests exercise the executable on physical hardware. Debian and Arch Linux ARM package installation and native service integration remain untested.

## Power Saver hold and release

Each daemon reported Power Saver during a temporary hold. The three published versions selected the placeholder driver and left the kernel in Balanced. Each candidate selected the platform profile driver and applied Low Power. Releasing each hold returned the desktop and kernel to Balanced with zero holds remaining.

| Daemon source | Build | Kernel during hold | Policy 0 / 1 limits during hold (MHz) | After release (MHz) |
| --- | --- | --- | --- | --- |
| Debian testing channel | 0.30-2+aurora1 | balanced | 4056 / 2748 | 4056 / 2748 |
| [Debian #87](https://github.com/aurora-silicon/debian-aurora/pull/87) | 0.30-2+aurora2 | low-power | 2172 / 2004 | 4056 / 2748 |
| Arch Linux ARM testing channel | 0.30-1.1 | balanced | 4056 / 2748 | 4056 / 2748 |
| [ALARM #656](https://github.com/aurora-silicon/alarm-aurora/pull/656) | 0.30-1.2 | low-power | 2172 / 2004 | 4056 / 2748 |
| Fedora 45 testing channel | 0.30-4.fc45.aurora1 | balanced | 4056 / 2748 | 4056 / 2748 |
| [Fedora #768](https://github.com/aurora-silicon/fedora-aurora/pull/768) | 0.30-4.fc45.aurora3 | low-power | 2172 / 2004 | 4056 / 2748 |

The readings are CPU frequency limits from `scaling_max_freq`. The [earlier saved-kernel GPU measurements](20261212-923daa93-dpaudio-clpc.md#gpu-limit) remain separate. Each daemon stayed in the powerprofiles_t domain and its PID had zero audit denials during the sample.

## Executable provenance

| Candidate commit | Hosted artifact | Running executable SHA-256 |
| --- | --- | --- |
| [ee04627bd403895268e3b18339eb937c061cb096](https://github.com/aurora-silicon/debian-aurora/commit/ee04627bd403895268e3b18339eb937c061cb096) | [16653008345](https://github.com/aurora-silicon/debian-aurora/actions/runs/49048457506/artifacts/16653008345) | `b4f968f23505dda07b73c97cac932f210fbdedf037ab985f0516a9b48e7f2e89` |
| [305ad410eb3431c2898db564a51474630f4b3da9](https://github.com/aurora-silicon/alarm-aurora/commit/305ad410eb3431c2898db564a51474630f4b3da9) | [16647219090](https://github.com/aurora-silicon/alarm-aurora/actions/runs/49023335688/artifacts/16647219090) | `a7410fe6078cc0048a56ed89ea05a1af0fba1031b01abc02d9f54de39a6f488e` |
| [4cb7cad64b9cb27da4522bf981b7df8f08a1d3af](https://github.com/aurora-silicon/fedora-aurora/commit/4cb7cad64b9cb27da4522bf981b7df8f08a1d3af) | [16656616955](https://github.com/aurora-silicon/fedora-aurora/actions/runs/49045433008/artifacts/16656616955) | `913db9e5bf84fda933f34504a26bd74dc38081db35c1c9b97c530cfcf2f8e50c` |

The published controls came from Aurora's signed testing indexes. At 05:30 UTC on 13 December all three still served the old releases. This comparison establishes no delivery date.

## Return to the saved system

The trial kernel log contained no matching oops, kernel panic, BUG or CPU warning. I restored the original daemon, policy services and Balanced profile, removed the temporary Stage 2 and let the machine boot its saved kernel. I observed the automatic boot-success flag at 183 seconds uptime. The saved kernel was 923daa93ee74 and Stage 2 was unchanged at dev-b93a92cf49ae. The original boot entry matched its prior checksum. There was no pending boot, no failed unit, no package transaction and no remaining trial files or timer. SELinux was enforcing.
