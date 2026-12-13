# J713 (Apple M4 Air, G16G B0) — Mesa PR #2599 AGX3B compute device-load batching

- **PR / head:** `aurora-silicon/mesa#2599` (`87d8540ddab0ac8e001a086e59edd2897227f873`) vs paired parent `aurora-wip` (`53d0ae50e04548032bc649f8d0fae3baca530808`)
- **Host / Kernel:** J713 (`Apple M4 Air`, `G16G B0`), `7.3.0-3ab95c81a636-48483219110.1-aurora-edge`, `SELinux=Enforcing`, `failed=0`, `dmesg` GPU lines unchanged (`75 -> 75`)
- **Overlays (`libvulkan_asahi.so` SHA256):**
  - Base (`53d0ae50e045`): `38aca42f202bca971c17f9cd61b59aedede26114aa98751373f0c57b93a59626`
  - Cand (`87d8540ddab0`): `771766a21e4e4fae4f68e24a28376cfb29f1711cfdce95d408d5d3ae7f5f1336`

## Paired same-boot A/B & CTS (`MESA_SHADER_CACHE_DISABLE=true`, 100% bit-exact FNV-1a hashes)

- `cs_lat_k32_1w`: `3205.1 -> 2726.7 ns/iter` (**`-14.93%`**, faster on 5/5 interleaved rounds with non-overlapping intervals `[3114.9..3699.0]` vs `[2640.1..2913.0]`)
- `cs_lat_k48_1w`: `4094.6 -> 3595.0 ns/iter` (**`-12.20%`**)
- **`dEQP-VK` CTS (`478/478 Pass`, `0 Fail`, `dmesg 75 -> 75`):** `api.smoke.*` `8/8`, `compute.pipeline.basic.*` `81/81`, `compute.pipeline.indirect_dispatch.*` `36/36`, `ssbo.layout.single_basic_type.std430.*` `303/303`, `ssbo.layout.random.all_shared_buffer.*` `50/50`.
