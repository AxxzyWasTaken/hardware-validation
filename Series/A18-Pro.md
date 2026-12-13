# A18 Pro series

[Back to the board](../README.md) · [All features](../Features.md)

✅ working · ⚠️ partial · ❌ not working (links to its issue) · ⬜ untested · ➖ not applicable (this Mac lacks the hardware). Click a mark for the receipt.

| Feature | MacBook Neo<br>`j700` T8140 |
|---|---|
| Boot to desktop (default cmdline) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-boot.md) |
| On the 27.2 stub (stub + system firmware upgraded) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-boot.md) |
| Internal display + brightness | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-kernel-aurora-58-refresh.log) |
| External display (USB-C/TB/HDMI) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261206-ext-display.log) |
| Audio over HDMI / DisplayPort (incl. multichannel) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261206-display-audio.txt) |
| HDCP 2.2 on external outputs (DRM Content Protection reaches Enabled; Type 1 where the sink supports it) | [⚠️](https://github.com/aurora-silicon/linux/issues/4990) |
| GPU full clocks + GL/Vulkan | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-gpu.md) |
| GPU hardware ray tracing + mesh shading (Vulkan ray query / mesh shader) | [⚠️](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-gpu.md) |
| Speakers (speakerguardd v2) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261212-speakers-login-screen.log) |
| Headphone jack | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261206-headphones.log) |
| Microphones (HQ default, LP hidden) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-kernel-aurora-58-refresh.log) |
| Mic hardware disconnect on lid close (capture recovers on open) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-default-730-stale-refresh.log) |
| Camera | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-kernel-aurora-58-refresh.log) |
| On-screen camera and microphone privacy indicator (GNOME) | [✅](https://github.com/aurora-silicon/fedora-aurora/pull/680#issuecomment-7485262645) |
| Wi-Fi | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-kernel-aurora-58-refresh.log) |
| Wi-Fi 6 GHz band (Wi-Fi 6E / 7) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261206-wifi-6ghz.log) |
| Bluetooth | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-kernel-aurora-58-refresh.log) |
| Keyboard, trackpad, Force Touch | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-kernel-aurora-58-refresh.log) |
| Touch ID, built-in sensor (enrol + unlock + sudo) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261206-touchid.log) |
| Touch ID on an external Magic Keyboard with Touch ID | ⬜ |
| Touch ID disabled while the lid is closed (clamshell; re-enabled on open) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261206-touchid.log) |
| Secure Enclave: mailbox, secure storage, TRNG | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-kernel-aurora-58-refresh.log) |
| Secure boot chain: signed Stage 2 + UEFI Secure Boot + signed UKI + lockdown (unsigned or tampered pieces refused) | [⚠️](https://github.com/aurora-silicon/aurora-platform/issues/57) |
| SMC: sensors/thermals, fans, AC adapter, lid + power button, RTC wake | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-kernel-aurora-58-refresh.log) |
| SMC battery + charging (incl. charge limit) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-kernel-aurora-58-refresh.log) |
| USB-C power delivery: charge from any USB-C port, fast charge, power to devices | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-kernel-aurora-58-refresh.log) |
| Power profiles (low power / balanced / performance, macOS-like budgets) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-default-730-stale-refresh.log) |
| CPU frequency scaling (all clusters reach max, idle down) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-kernel-aurora-58-refresh.log) |
| CPU idle states (deep idle, residency) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-kernel-aurora-58-refresh.log) |
| CPU performance counters (perf on every core type) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-boot.md) |
| Arm SME matrix unit (M4 / A18 Pro and later) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-boot.md) |
| Sleep (s2idle) + wake | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-kernel-aurora-58-refresh.log) |
| Deep sleep (SoC off) + wake | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-default-730-stale-refresh.log) |
| Reboot, power off, watchdog | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-kernel-aurora-58-refresh.log) |
| Boot NVRAM: set startup disk, reboot to macOS / recovery | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-default-730-stale-refresh.log) |
| Internal NVMe storage (ANS): throughput, TRIM, flush across sleep | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-kernel-aurora-58-refresh.log) |
| Neural Engine | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-ane-bench-refresh.log) |
| Video decode (AVD: H.264/HEVC/VP9; AV1 on its own row) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-default-730-stale-refresh.log) |
| AV1 hardware decode (M3 / A18 Pro and later) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-default-730-stale-refresh.log) |
| Video encode (AVE: H.264/HEVC) + MCTF pre-filter | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-kernel-aurora-58-refresh.log) |
| JPEG encode + decode (hardware) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-kernel-aurora-58-refresh.log) |
| ProRes encode + decode (hardware) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-default-730-stale-refresh.log) |
| Hardware scaler / colour converter (M2M) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-kernel-aurora-58-refresh.log) |
| USB-C data, USB4/Thunderbolt | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-kernel-aurora-58-refresh.log) |
| Wake on LAN / WLAN (magic packet over Ethernet, or Wi-Fi on Macs without Ethernet) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261206-sleep-wowlan.log) |
| AOP sensors (ambient light / TrueTone, lid angle, accel/gyro) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-kernel-aurora-58-refresh.log) |
| Camera privacy indicator LED | [⚠️](https://github.com/aurora-silicon/linux/pull/5295) |
| Hardware AES crypto engine (apple-aes) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-kernel-aurora-58-refresh.log) |
| NFC (Stockholm, Apple Pay controller on SPMI) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261210-kernel-aurora-58-refresh.log) |
| CPU identification (CPU-X, the Linux CPU-Z): cores, clusters, max clocks | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-boot.md) |
| Geekbench 6 CPU (single / multi) | [✅](https://browser.geekbench.com/v6/cpu/19581932) |
| Geekbench 6 GPU (Vulkan + OpenCL) | [✅](https://browser.geekbench.com/v6/compute/7014449) |
| Boot ESP contains an exact copy of this Mac’s Hardware FactoryData cache | ⬜ |

47 of 53 applicable cells working (0 not applicable).

## Not working / partial

- ⚠️ **j700** HDCP 2.2 on external outputs (DRM Content Protection reaches Enabled; Type 1 where the sink supports it): Released EDGE 84734bd09c79 (#4946+#4947+#5005): SEP transmitter ch7, HDCP interface ep 0x2d started, Content Protection property exposed (Undesired/type0) on DP-1; no HDCP 2.2 sink attached in lab (https://github.com/aurora-silicon/linux/issues/4990)
- ⚠️ **j700** GPU hardware ray tracing + mesh shading (Vulkan ray query / mesh shader): 27.2 API smoke 8/8 and mesh 2/2 passed. Missing rayQuery prevented the ray benchmark. https://github.com/aurora-silicon/linux/issues/5996 (https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-gpu.md)
- ⚠️ **j700** Secure boot chain: signed Stage 2 + UEFI Secure Boot + signed UKI + lockdown (unsigned or tampered pieces refused): Enforce chain proven with an enforcing Stage 2 trial + owner keys on EDGE: unsigned/foreign/tampered UKI and tampered Stage 2 refused; unsigned module, kexec, /dev/mem refused. Enforcing Stage 1 enrolment, release keys, installer option, read-only root still open. (https://github.com/aurora-silicon/aurora-platform/issues/57)
- ⚠️ **j700** Camera privacy indicator LED: linux#5295 draft (head before the camera-route commit; Neo route unchanged): camera/main/LP mic gated on a confirmed present (GNOME + sway), revoke on panel off, relight re-arms, uncovered 0; eyes on the panel still to do (https://github.com/aurora-silicon/linux/pull/5295)

