# K114s (MacBook Pro 14" M5 Pro, G17S B1) — Mesa #514 same-boot paired A/B

- **Date:** 2026-12-13 (AEDT)
- **Machine:** K114s (`apple,k114s`, `Apple M5 Pro (G17S B1)`)
- **Kernel:** `7.3.0-487fee35a842-48919956020.1-aurora-edge` (`boot_id 324ef0be-90fb-4c8d-9858-805e2ba58e82`, same boot for both arms, saved default untouched)
- **SELinux / Units:** `Enforcing`, `0` failed units before and after
- **Paired Fedora 44 arm64 Mesa overlays (same base revision, differing only in ray-query loop preservation):**
  - **Arm A (exact base):** `af5b354be9ccb1cb3326aa1e2faa1216c52213ed` (`aurora-silicon/cloud-build` run `49081894952`, `libvulkan_asahi.so` SHA256 `184a209fc37dd493b5c9c08987d59f17411a5ff5ac6c5e926d1eb85981281103`)
  - **Arm B (candidate):** `2d6953325a9677ebd1b37e9ee8ffe280076a808a` (`aurora-silicon/cloud-build` run `49081917292`, `libvulkan_asahi.so` SHA256 `102f2ffe52ca512fb81b14eff5331b1e6cd14795898dbf02d271f4bed06f9c64`)

## 1. Shader code size & compile wall time (`MESA_SHADER_CACHE_DISABLE=true`, `AGX_MESA_DEBUG=shaderdb`, 147 cases)

Covered all 43 `vert`, 43 `tese`, and 43 `frag` cases in `dEQP-VK.ray_query.builtin.*` plus all 24 `dEQP-VK.ray_query.builtin.rayqueryterminate.*` indexed-array controls:

| Metric | Arm A (`af5b354be9cc`) | Arm B (`2d6953325a96`) | Delta |
| --- | ---: | ---: | ---: |
| Statuses | 147/147 Pass | 147/147 Pass | 0 diffs |
| Wall time (cold compile + run) | 108.854 s | 57.980 s | -50.874 s (-46.7%) |
| Total shader code size | 69,016,344 B | 33,542,402 B | -35,473,942 B (-51.4%) |
| Largest shader binary | 1,313,142 B | 111,640 B | -1,201,502 B (11.8x smaller) |
| Changed cases | — | 18 (all `*.tese.*`) | 0 non-TES cases changed |
| All 24 `rayqueryterminate.*` controls | Pass | Pass | 0 B changed (byte-identical) |

Selected TES shader-variant code sizes (both TES-as-VS variants shrank ~60x; 14 largest cases shrank from ~1.21-1.31 MB per variant to ~19-21 KB, and 4 `objecttoworld`/`worldtoobject` TES cases shrank from ~171-177 KB to ~21-23 KB):

| Case | Arm A TES variants (B) | Arm B TES variants (B) | Wall A -> B |
| --- | --- | --- | --- |
| `dEQP-VK.ray_query.builtin.objectrayorigin.tese.aabbs` | `1,313,142` / `1,288,190` | `21,596` / `20,736` | `4,090 ms` -> `358 ms` |
| `dEQP-VK.ray_query.builtin.objectraydirection.tese.aabbs` | `1,307,228` / `1,283,066` | `21,526` / `20,650` | `4,072 ms` -> `357 ms` |
| `dEQP-VK.ray_query.builtin.instanceid.tese.aabbs` | `1,288,764` / `1,261,166` | `20,722` / `20,228` | `3,989 ms` -> `352 ms` |
| `dEQP-VK.ray_query.builtin.instancecustomindex.tese.aabbs` | `1,288,120` / `1,261,306` | `20,718` / `20,224` | `3,993 ms` -> `356 ms` |
| `dEQP-VK.ray_query.builtin.primitiveid.tese.aabbs` | `1,247,742` / `1,233,848` | `19,862` / `19,582` | `3,910 ms` -> `347 ms` |
| `dEQP-VK.ray_query.builtin.flow.tese.aabbs` | `1,233,164` / `1,224,484` | `19,738` / `19,548` | `3,864 ms` -> `353 ms` |
| `dEQP-VK.ray_query.builtin.intersectiont.tese.aabbs` | `1,223,570` / `1,220,604` | `19,758` / `19,552` | `3,909 ms` -> `344 ms` |
| `dEQP-VK.ray_query.builtin.objecttoworld.tese.aabbs` | `177,316` / `174,820` | `23,036` / `22,170` | `705 ms` -> `384 ms` |

## 2. Complete `dEQP-VK.ray_query.*` same-boot A/B (all 49,359 cases, isolated shader caches)

| Metric | Arm A (`af5b354be9cc`) | Arm B (`2d6953325a96`) |
| --- | ---: | ---: |
| Cases completed | 49,359 / 49,359 | 49,359 / 49,359 |
| Passed | 33,683 | 33,683 |
| NotSupported | 15,676 | 15,676 |
| Failed / Crash / Timeout | 0 / 0 / 0 | 0 / 0 / 0 |
| Per-case status diffs (Arm A vs Arm B) | — | **0** |
| Process restarts / recoveries | 0 | 0 |
| New `dmesg` GPU/fault/recovery lines | 0 | 0 |
| Total wall time | 404.491 s | **317.377 s (-87.114 s / -21.5%)** |

## 3. Post-run smoke and health

- `dEQP-VK.api.smoke.*` on Arm B (`2d6953325a96`): **8/8 Pass (100.0%)**, 0 Fail.
- `boot_id` unchanged (`324ef0be-90fb-4c8d-9858-805e2ba58e82`), `Enforcing`, `0` failed units, staging directory removed cleanly.
