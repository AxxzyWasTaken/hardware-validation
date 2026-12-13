# J413 Fedora 45 saved boot before the U-Boot package trial

Two read-only checks found the saved Linux 38bfb6b2bd37 kernel with boot success, no pending one-shot, no trial marker, enforcing SELinux and zero failed services. The saved boot image digest starts with 1f9fbe57209c. The boot filesystem had 393 MiB free and the ESP had 198 MiB free.

The installed packages were uboot-aurora 2026.07-15, update-aura 20261124-2 and grub2-common 2.12-83. The installed RPM trigger invokes update-aura for the legacy U-Boot payload directory. The Stage 2 commit service and guard timer were enabled.

[The requested F45 build](https://github.com/aurora-silicon/fedora-aurora/actions/runs/48995712235/job/150734955662) targets 2026.07-20. Its installation and boot remain untested. The existing boot rating is unchanged.
