# J616s Broadcom regression check for Fedora firmware 44-10

On 13 December 2026 the M4 Pro MacBook Pro ran a one-shot Fedora 45 test of [Fedora #777](https://github.com/aurora-silicon/fedora-aurora/pull/777) at `74b81e0931cb82c3598685ffb5c3ce40fb97bac7`. The kernel was `7.3.0-n272dp2` from [Linux #6005](https://github.com/aurora-silicon/linux/pull/6005) at `d757d35896f8084ac80880d483dae85f5a2d3c40`, with Aura `dev-b93a92cf49ae`.

The first attempt to arm the trial failed. A second staging attempt stopped because the kernel was already present. The completed boot used the same kernel image digest as the earlier J616s display trial.

| Check | Observation |
|---|---|
| Installed packages | aurora-firmware-44-10.fc45 and aurora-vendor-firmware-20261207-1.fc45 |
| Peripheral helper | The F45 RPM, root filesystem and trial initramfs all contained SHA-256 `892efae2abc46100078a893563d27402e8eda6bee270255ae31d016c122b0aed`. |
| Service | The peripheral helper exited successfully. systemd also reported a change on disk to the unit or its drop-ins. |
| Broadcom drivers | brcmfmac and hci_bcm4377 loaded. Bluetooth was powered with discovery idle. |
| Display | The internal panel and HDMI were connected and enabled. All three DisplayPort connectors were disconnected. |
| System health | SELinux enforcing, zero kernel AVCs and zero failed units. |

The check covers module loading and controller power on a Mac without MT7932. It does not establish Wi-Fi throughput, Bluetooth pairing or audio operation. The saved kernel `876e1144deec` and original package selection were restored. The final state recorded no trial and zero failed units. Saved device grades are unchanged.
