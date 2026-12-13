# J700 (Apple A18 Pro, G17P B1) — Mesa PR #2599 AGX3B compute device-load batching

- **PR / head:** `aurora-silicon/mesa#2599` (`87d8540ddab0ac8e001a086e59edd2897227f873`) vs paired parent `aurora-wip` (`53d0ae50e04548032bc649f8d0fae3baca530808`)
- **Host / Kernel:** J700 (`Apple A18 Pro`, `G17P B1`), `7.3.0-453da1d981f9-49044298859.1-aurora-edge`, `SELinux=Enforcing`, `failed=0`, `dmesg` GPU lines unchanged (`61 -> 61`)
- **Overlays (`libvulkan_asahi.so` SHA256):**
  - Base (`53d0ae50e045`): `38aca42f202bca971c17f9cd61b59aedede26114aa98751373f0c57b93a59626`
  - Cand (`87d8540ddab0`): `771766a21e4e4fae4f68e24a28376cfb29f1711cfdce95d408d5d3ae7f5f1336`

## Paired same-boot A/B latency & throughput (`MESA_SHADER_CACHE_DISABLE=true`, 100% bit-exact FNV-1a hashes)

| Benchmark | Base (`53d0ae50e045`) | Cand (`87d8540ddab0`) | Delta |
|---|---:|---:|---:|
| `cs_lat_k16_1w` (`ns/iter`, 5 rds) | `1860.8` | `1624.0` | **`-12.73%`** |
| `cs_lat_k32_1w` (`ns/iter`, 5 rds) | `3152.5` | `2572.3` | **`-18.40%`** |
| `cs_lat_k48_1w` (`ns/iter`, 5 rds) | `3707.6` | `3251.9` | **`-12.29%`** |
| `cs_lat_k16_32w` (`ns/iter`, 5 rds) | `16609.4` | `16504.4` | `-0.63%` |
| `cs_lat_k32_32w` (`ns/iter`, 5 rds) | `33393.2` | `33188.8` | `-0.61%` |
| `cs_lat_k48_32w` (`ns/iter`, 5 rds) | `50509.0` | `50245.1` | `-0.52%` |
| `cs_gather_k32` (`us/disp`, 3 rds) | `17595.71` | `17498.43` | `-0.55%` |
| `cs_stream_k32` (`us/disp`, 3 rds) | `738.35` | `733.42` | `-0.67%` |
