# J700 installed Wi-Fi policy and s2idle on 13 December 2026

J700 ran [Linux 9efc9c8f18e0](https://github.com/aurora-silicon/linux/pull/5991) as `7.3.0-n272v4` with Aura Stage 2 `dev-b8c198bdd3c1` on the 27.2 stub. The one-shot kernel matched the [arm64 artifact](https://github.com/aurora-silicon/cloud-build/actions/runs/49084126054). The boot entry's initramfs contained both version 2 and version 4 AU files. The driver reported AU applied, class source policy-v4 and no fallback on each side of sleep.

The Apple PMU clock was rtc0. Its alarm was empty before a 15-second freeze request. The kernel recorded one s2idle entry at 22:02:08 AEDT and one exit at 22:02:23.

| Sample | Wi-Fi replies | Minimum RTT (ms) | Mean RTT (ms) | Maximum RTT (ms) | Bluetooth powered |
|---|---:|---:|---:|---:|---|
| Before sleep | 10/10 | 0.955 | 1.112 | 1.454 | Yes |
| After wake | 10/10 | 1.036 | 97.904 | 967.443 | Yes |

All replies arrived. The post-wake maximum accounts for most of the increase in mean latency. These aggregates do not show which reply was slow. Bluetooth coverage here is limited to controller power.

SELinux was enforcing with zero failed units and zero kernel AVCs. The operator removed the temporary version 4 file and empty directory. The system returned to the same saved 453da1d981f9 kernel with no trial marker or pending boot entry. This result applies to the one-shot image.
