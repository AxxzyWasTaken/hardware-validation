# J713 (M4 Air, G16G) — Mesa #2419 transform-feedback per-begin offset regression

- **Date:** 2026-12-13
- **Board:** J713 (MacBook Air 13" M4, `G16G`)
- **Kernel:** `7.3.0-3ab95c81a636-48483219110.1-aurora-edge` (saved default, SELinux `Enforcing`, `boot_id` `c67393f0-cf27-416b-97a0-64d48708d18f`)
- **Mesa commit:** `3842e03d699cdcda368907a51bdce115badcd919` (`libvulkan_asahi.so` SHA-256 `392a77fbebefa181a239e374f8d66b46794d8f62bf28b4b1bcae19a7281f291a`, Fedora 44 overlay from https://github.com/aurora-silicon/cloud-build/actions/runs/49075949434)
- **Environment:** `MESA_SHADER_CACHE_DISABLE=true`, relocatable `VK_DRIVER_FILES` overlay, `deqp-vk` (`/var/lib/aurora-test/j713-gpu/cts-vk4/deqp-vk`), zero reboots or package installs

## Results

| Suite | Result |
| --- | --- |
| `dEQP-VK.transform_feedback.primitives_generated_query.*.tese.xfb.*` | **1,308 / 1,308 Pass, 0 Fail, 0 Warnings** |
| `dEQP-VK.transform_feedback.simple.*` | **5,005 / 7,899 Pass (2,894 NS), 0 Fail, 0 Warnings** |
| `dEQP-VK.api.smoke.*` | **8 / 8 Pass, 0 Fail, 0 Warnings** |

- **Kernel/health:** 0 GPU faults, 0 AVCs, SELinux `Enforcing`, 0 failed systemd units before and after.
