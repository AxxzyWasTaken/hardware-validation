# A18 Pro series

[Back to the board](../README.md) · [All features](../Features.md)

✅ working · ⚠️ partial · ❌ not working (links to its issue) · ⬜ untested · ➖ not applicable (this Mac lacks the hardware). Click a mark for the receipt.

| Feature | MacBook Neo<br>`j700` T8140 |
|---|---|
| Boot to desktop (default cmdline) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-boot.md) |
| On the 27.2 stub (stub + system firmware upgraded) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-boot.md) |
| Internal display + brightness | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-capture.md) |
| External display (USB-C/TB/HDMI) | [⚠️](https://github.com/aurora-silicon/linux/issues/6019) |
| Audio over HDMI / DisplayPort (incl. multichannel) | [⚠️](https://github.com/aurora-silicon/linux/issues/4621) |
| HDCP 2.2 on external outputs (DRM Content Protection reaches Enabled; Type 1 where the sink supports it) | [⚠️](https://github.com/aurora-silicon/linux/issues/4990) |
| GPU full clocks + GL/Vulkan | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-soak.md) |
| GPU hardware ray tracing + mesh shading (Vulkan ray query / mesh shader) | [⚠️](https://github.com/aurora-silicon/linux/issues/5996) |
| Speakers (speakerguardd v2) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-platform.md) |
| Headphone jack | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261206-headphones.log) |
| Microphones (HQ default, LP hidden) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-capture.md) |
| Mic hardware disconnect on lid close (capture recovers on open) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-input-lid.md) |
| Camera | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-capture.md) |
| On-screen camera and microphone privacy indicator (GNOME) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-gnome.md) |
| Wi-Fi | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-soak.md) |
| Wi-Fi 6 GHz band (Wi-Fi 6E / 7) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-radio-wowlan-6ghz.md) |
| Bluetooth | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-bluetooth.md) |
| Keyboard, trackpad, Force Touch | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-input-lid.md) |
| Touch ID, built-in sensor (enrol + unlock + sudo) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-input-lid.md) |
| Touch ID on an external Magic Keyboard with Touch ID | ⬜ |
| Touch ID disabled while the lid is closed (clamshell; re-enabled on open) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-input-lid.md) |
| Secure Enclave: mailbox, secure storage, TRNG | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-cpu.md) |
| Secure boot chain: signed Stage 2 + UEFI Secure Boot + signed UKI + lockdown (unsigned or tampered pieces refused) | [⚠️](https://github.com/aurora-silicon/aurora-platform/issues/57) |
| SMC: sensors/thermals, fans, AC adapter, lid + power button, RTC wake | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-sleep.md) |
| SMC battery + charging (incl. charge limit) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-cpu.md) |
| USB-C power delivery: charge from any USB-C port, fast charge, power to devices | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-nvram-lid-usb-reboot.md) |
| Power profiles (low power / balanced / performance, macOS-like budgets) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-cpu.md) |
| CPU frequency scaling (all clusters reach max, idle down) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-cpu.md) |
| CPU idle states (deep idle, residency) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-cpu.md) |
| CPU performance counters (perf on every core type) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-boot.md) |
| Arm SME matrix unit (M4 / A18 Pro and later) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-boot.md) |
| Sleep (s2idle) + wake | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-sleep.md) |
| Deep sleep (SoC off) + wake | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-sleep.md) |
| Reboot, power off, watchdog | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-nvram-lid-usb-reboot.md) |
| Boot NVRAM: set startup disk, reboot to macOS / recovery | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-nvram-lid-usb-reboot.md) |
| Internal NVMe storage (ANS): throughput, TRIM, flush across sleep | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-sleep.md) |
| Neural Engine | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-media.md) |
| Video decode (AVD: H.264/HEVC/VP9; AV1 on its own row) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-media.md) |
| AV1 hardware decode (M3 / A18 Pro and later) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-media.md) |
| Video encode (AVE: H.264/HEVC) + MCTF pre-filter | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-media.md) |
| JPEG encode + decode (hardware) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-media.md) |
| ProRes encode + decode (hardware) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-media.md) |
| Hardware scaler / colour converter (M2M) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-media.md) |
| USB-C data, USB4/Thunderbolt | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-nvram-lid-usb-reboot.md) |
| Wake on LAN / WLAN (magic packet over Ethernet, or Wi-Fi on Macs without Ethernet) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-radio-wowlan-6ghz.md) |
| AOP sensors (ambient light / TrueTone, lid angle, accel/gyro) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-light.md) |
| Camera privacy indicator LED | [⚠️](https://github.com/aurora-silicon/linux/pull/5295) |
| Hardware AES crypto engine (apple-aes) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-cpu.md) |
| NFC (Stockholm, Apple Pay controller on SPMI) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-soak.md) |
| CPU identification (CPU-X, the Linux CPU-Z): cores, clusters, max clocks | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-boot.md) |
| Geekbench 6 CPU (single / multi) | [✅](https://browser.geekbench.com/v6/cpu/19591338) |
| Geekbench 6 GPU (Vulkan + OpenCL) | [✅](https://browser.geekbench.com/v6/compute/7014449) |
| Boot ESP contains an exact copy of this Mac’s Hardware FactoryData cache | ⬜ |

45 of 53 applicable cells working (0 not applicable).

## Not working / partial

- ⚠️ **j700** External display (USB-C/TB/HDMI): 27.2, Linux #6005 trial. Acer over USB-C DP Alt Mode at 1920×1080, 180 Hz. Edges, pointer and HDR passed. SDR looked washed out across every monitor colour preset tested. Cause unknown. Saved 453da1d981f9 still showed DP-1 disconnected. (https://github.com/aurora-silicon/linux/issues/6019)
- ⚠️ **j700** Audio over HDMI / DisplayPort (incl. multichannel): 27.2, Linux #6005. The USB-C audio device enumerated and DP-1 carried video. Playback and monitor naming remain unverified on this kernel. Earlier MSI line-out capture passed on f5f6446c0265. (https://github.com/aurora-silicon/linux/issues/4621)
- ⚠️ **j700** HDCP 2.2 on external outputs (DRM Content Protection reaches Enabled; Type 1 where the sink supports it): 27.2, Linux #6005. DP-1 connected and enabled on the Acer, Content Protection Undesired and Type 0 on both checks. No negotiation requested. [13 Dec connector check](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/fleet/20261213-hdcp-properties.md) on 453da1d981f9 found both properties on 1/1 external connectors at rest. No authentication requested. (https://github.com/aurora-silicon/linux/issues/4990)
- ⚠️ **j700** GPU hardware ray tracing + mesh shading (Vulkan ray query / mesh shader): 27.2 API smoke 8/8 and mesh 2/2 passed. Missing rayQuery prevented the ray benchmark. https://github.com/aurora-silicon/linux/issues/5996 (https://github.com/aurora-silicon/linux/issues/5996)
- ⚠️ **j700** Secure boot chain: signed Stage 2 + UEFI Secure Boot + signed UKI + lockdown (unsigned or tampered pieces refused): The saved 27.2 installation reported five measurements in advisory mode only. Stage 1 enforcement and UEFI Secure Boot were off, with lockdown set to none. The earlier enforcing trial at https://github.com/aurora-silicon/aura/pull/710 used different software and owner keys. No enforcement was demonstrated on this build. (https://github.com/aurora-silicon/aurora-platform/issues/57)
- ⚠️ **j700** Camera privacy indicator LED: linux#5295 draft (head before the camera-route commit; Neo route unchanged): camera/main/LP mic gated on a confirmed present (GNOME + sway), revoke on panel off, relight re-arms, uncovered 0; eyes on the panel still to do (https://github.com/aurora-silicon/linux/pull/5295)

