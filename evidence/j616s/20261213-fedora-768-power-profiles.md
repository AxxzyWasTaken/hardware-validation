# J616s Fedora 45 power profile package preflight

The [reported dry run](https://github.com/aurora-silicon/fedora-aurora/pull/768#issuecomment-7666205745) used J616s (T6040) on the saved `7.3.0-876e1144deec` kernel with SELinux enforcing. The RPM came from [Fedora #768 at 4cb7cad64b9c](https://github.com/aurora-silicon/fedora-aurora/commit/4cb7cad64b9cb27da4522bf981b7df8f08a1d3af), [artifact 16656616955](https://github.com/aurora-silicon/fedora-aurora/actions/runs/49045433008/artifacts/16656616955).

DNF resolved the proposed replacement of tuned-ppd with power-profiles-daemon 0.30-4.fc45.aurora3 without missing dependencies. The transaction stopped before installation. The extracted service drop-in had mode 0644 and set `HOME=/`. Linking, unit verification and the executable’s help command passed. No units had failed.

The installed tuned-ppd remained in place. This check covers packaging only. For a live service comparison see [the J473 trial](../j473/20261213-ppd-startup.md).
