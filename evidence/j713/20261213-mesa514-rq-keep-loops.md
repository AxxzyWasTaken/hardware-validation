# J713 (MacBook Air 13" M4, G16G B0) — Mesa #514 ray-query loop preservation regression check

- **Date:** 2026-12-13 (AEDT)
- **Machine:** J713 (`apple,j713`, `Apple M4 (G16G B0)`)
- **Kernel:** `7.3.0-3ab95c81a636-48483219110.1-aurora-edge` (`boot_id c67393f0-cf27-416b-97a0-64d48708d18f`, saved default untouched)
- **SELinux / Units:** `Enforcing`, `0` failed units before and after
- **Mesa overlay:** `2d6953325a9677ebd1b37e9ee8ffe280076a808a` (`Mesa 27.0.0-devel (git-2d6953325a)`, Borealis)
  - `libvulkan_asahi.so` SHA256: `102f2ffe52ca512fb81b14eff5331b1e6cd14795898dbf02d271f4bed06f9c64`
  - Built via `aurora-silicon/cloud-build` run `49081917292` (Fedora 44 arm64 overlay, command-scoped via `VK_DRIVER_FILES` + `LD_LIBRARY_PATH`, isolated `MESA_SHADER_CACHE_DIR`)

## Results (`deqp-vk` on `Apple M4 (G16G B0)`)

| Suite | Passed | Failed | Not supported | Warnings |
| --- | ---: | ---: | ---: | ---: |
| `dEQP-VK.ray_query.builtin.*` | 516/516 (100.0%) | 0 | 0 | 0 |
| `dEQP-VK.ray_query.ray_flags.*` | 216/216 (100.0%) | 0 | 0 | 0 |
| `dEQP-VK.ray_query.traversal_control.*` | 48/48 (100.0%) | 0 | 0 | 0 |
| `dEQP-VK.ray_query.multiple_ray_queries.*` | 12/12 (100.0%) | 0 | 0 | 0 |
| `dEQP-VK.api.smoke.*` | 8/8 (100.0%) | 0 | 0 | 0 |
| **Total** | **800/800 (100.0%)** | **0** | **0** | **0** |

## Kernel GPU health

- `dmesg` GPU/DRM/fault lines: `66` before -> `66` after (`0` new lines).
- Post-run health: `Enforcing`, `0` failed units, staging directory removed cleanly.
