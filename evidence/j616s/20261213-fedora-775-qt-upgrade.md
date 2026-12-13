# Fedora 45 Qt upgrade on J616s, 2026-12-13

[Journal of the package checks and solver comparison](https://github.com/aurora-silicon/fedora-aurora/pull/775) at `e5303f4a9e6f6e6d3c0a69c5616088ca0e1b7819` for [the reported upgrade failure](https://github.com/aurora-silicon/fedora-aurora/issues/774).

The M4 Pro ran Fedora 45 with qt6-qtbase 6.11.2-3.fc45 installed. The comparison used `dnf5 upgrade --assumeno --best` twice on the same boot.

| Package sources | Result |
| --- | --- |
| Configured repositories | The GStreamer Qt 6 plugin required Qt_6.11_PRIVATE_API and blocked qt6-qtbase-gui 6.12.1-1.fc45. |
| Same repositories plus the [candidate Fedora 45 RPMs](https://github.com/aurora-silicon/fedora-aurora/actions/runs/49071165615) | The solver proposed 44 upgrades and 44 replacements with zero conflicts, including Qt 6.12.1-1.fc45 and GStreamer Good 1.28.9-2.fc45.aurora1. |

The run checked dependency resolution only. No packages were installed. A GNOME Software upgrade from the published repository remains unverified. Hardware feature grades are unchanged.
