# J700 DisplayPort after returning to the saved kernel

On 13 December 2026 the Neo returned to its saved kernel after the [visible desktop trial](20261213-linux-6005-acer-desktop.md). No cable change was requested or reported. Both boots used the macOS 27.2 stub and byte-identical Aura dev-b8c198bdd3c1 images. The trial image contained the matching J700 device tree.

| Check | Linux d757d35896f8 | Saved Linux 453da1d981f9 |
|---|---|---|
| External display | Visible 1920 × 1080 desktop at 180 Hz | DP-1 disconnected |
| Kernel errors | 0 | 2 |
| Failed services | 0 | 0 |

During the trial DP-1 was enabled in all 857 polls over five minutes. Before and after that interval the connector reported Content Protection Undesired and Type 0. No HDCP negotiation was requested.

On the saved boot the external display controller failed to match the display service on channel 1. Reconnect failed after five attempts with error −19. The desktop service started, the boot succeeded and SELinux was enforcing. The [display issue](https://github.com/aurora-silicon/linux/issues/5998) remains reproducible on this saved release. A packaged kernel containing [the fix](https://github.com/aurora-silicon/linux/pull/6005) still needs a dock test.
