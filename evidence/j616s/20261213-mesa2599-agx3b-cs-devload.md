# J616s (Apple M4 Pro, G16S B1) — Mesa PR #2599 AGX3B compute device-load batching

- **PR / head:** `aurora-silicon/mesa#2599` (`87d8540ddab0ac8e001a086e59edd2897227f873`) vs paired parent `aurora-wip` (`53d0ae50e04548032bc649f8d0fae3baca530808`)
- **Host / Kernel:** J616s (`Apple M4 Pro`, `G16S B1`), `7.3.0-421d31d215d7-49065431312.1-aurora-edge`, `SELinux=Enforcing`, `failed=0`, `dmesg` GPU lines unchanged (`95 -> 95`)
- **Overlays (`libvulkan_asahi.so` SHA256):**
  - Base (`53d0ae50e045`): `38aca42f202bca971c17f9cd61b59aedede26114aa98751373f0c57b93a59626`
  - Cand (`87d8540ddab0`): `771766a21e4e4fae4f68e24a28376cfb29f1711cfdce95d408d5d3ae7f5f1336`

## Paired same-boot A/B latency & throughput (`MESA_SHADER_CACHE_DISABLE=true`, 100% bit-exact FNV-1a hashes)

| Benchmark | Base (`53d0ae50e045`) | Cand (`87d8540ddab0`) | Delta |
|---|---:|---:|---:|
| `cs_lat_k16_1w` (`ns/iter`, 5 rds) | `1596.0` | `1406.0` | **`-11.90%`** |
| `cs_lat_k32_1w` (`ns/iter`, 5 rds) | `2690.0` | `2318.7` | **`-13.80%`** |
| `cs_lat_k48_1w` (`ns/iter`, 5 rds) | `3508.0` | `3246.3` | **`-7.46%`** |
| `cs_lat_k16_32w` (`ns/iter`, 5 rds) | `4178.8` | `4062.1` | `-2.79%` |
| `cs_lat_k32_32w` (`ns/iter`, 5 rds) | `7875.1` | `7786.7` | `-1.12%` |
| `cs_lat_k48_32w` (`ns/iter`, 5 rds) | `11562.7` | `11532.6` | `-0.26%` |
| `fs_lat_k32_1w` *(control)* (`ns/iter`) | `2504.1` | `2485.0` | `-0.76%` |
| `cs_gather_k32` (`us/disp`, 3 rds) | `3815.91` | `3820.28` | `+0.11%` |
| `cs_stream_k32` (`us/disp`, 3 rds) | `146.77` | `147.37` | `+0.41%` |

## `dEQP-VK` CTS on candidate `87d8540ddab0` (`478/478 Pass`, `0 Fail`, `dmesg 95 -> 95`)

- `dEQP-VK.api.smoke.*`: `8/8` Pass
- `dEQP-VK.compute.pipeline.basic.*`: `81/81` Pass
- `dEQP-VK.compute.pipeline.indirect_dispatch.*`: `36/36` Pass
- `dEQP-VK.ssbo.layout.single_basic_type.std430.*`: `303/303` Pass
- `dEQP-VK.ssbo.layout.random.all_shared_buffer.*`: `50/50` Pass
