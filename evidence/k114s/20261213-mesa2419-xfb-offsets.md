# K114s (M5 Pro, G17S B1) — Mesa #2419 transform-feedback per-begin offset A/B

- **Date:** 2026-12-13
- **Board:** K114s (MacBook Pro 14" M5 Pro, `G17S B1`)
- **Kernel:** `7.3.0-487fee35a842-48919956020.1-aurora-edge` (saved default, SELinux `Enforcing`, `boot_id` `324ef0be-90fb-4c8d-9858-805e2ba58e82`)
- **Environment:** `MESA_SHADER_CACHE_DISABLE=true`, relocatable `VK_DRIVER_FILES` overlay, `deqp-vk` (`/var/lib/aurora-test/ctssweep/vkcts/bin/deqp-vk`), zero reboots or package installs

## Same-boot A/B results

| Arm | Mesa commit | `libvulkan_asahi.so` SHA-256 | Suite | Result |
| --- | --- | --- | --- | --- |
| A (parent `aurora-wip`) | `5f526e0127e4fa52dc6f4a0baf35241137ca49f4` | `0a86605270645a33031e628d3a67af7e0e0c139dc28e2b031c72a7d7435ff33e` | 20×64 `dEQP-VK.transform_feedback.primitives_generated_query.{get,copy}.host_reset.*.tese.xfb.*.pqg_first.{none,after}_2_queries` | **1,271 / 1,280 Pass, 9 Fail** (3× `[Query 0]` + 6× `[Query 1]` `xfbWritten == 0, expected 29`) |
| B (fix `fix/borealis-xfb-offsets-per-begin`) | `3842e03d699cdcda368907a51bdce115badcd919` | `392a77fbebefa181a239e374f8d66b46794d8f62bf28b4b1bcae19a7281f291a` | 40×64 same subset | **2,560 / 2,560 Pass, 0 Fail** |
| B | `3842e03d699cdcda368907a51bdce115badcd919` | `392a77fbebefa181a239e374f8d66b46794d8f62bf28b4b1bcae19a7281f291a` | 5×228 `dEQP-VK.transform_feedback.primitives_generated_query.*.tese.xfb.*.pqg_first.*_2_queries` | **1,140 / 1,140 Pass, 0 Fail** |
| B | `3842e03d699cdcda368907a51bdce115badcd919` | `392a77fbebefa181a239e374f8d66b46794d8f62bf28b4b1bcae19a7281f291a` | Full `dEQP-VK.transform_feedback.primitives_generated_query.*.tese.xfb.*` | **1,308 / 1,308 Pass, 0 Fail** |
| B | `3842e03d699cdcda368907a51bdce115badcd919` | `392a77fbebefa181a239e374f8d66b46794d8f62bf28b4b1bcae19a7281f291a` | `dEQP-VK.transform_feedback.simple.*` | **5,005 / 7,899 Pass (2,894 NS), 0 Fail** |
| B | `3842e03d699cdcda368907a51bdce115badcd919` | `392a77fbebefa181a239e374f8d66b46794d8f62bf28b4b1bcae19a7281f291a` | `dEQP-VK.api.smoke.*` | **8 / 8 Pass, 0 Fail** |

- **Kernel/health:** 0 GPU faults, 0 AVCs, SELinux `Enforcing`, 0 failed systemd units before and after.
- **Arm B cloud-build run:** https://github.com/aurora-silicon/cloud-build/actions/runs/49075949434
