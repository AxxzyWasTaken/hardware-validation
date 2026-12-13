# K114s (Apple M5 Pro, G17S B1) — Mesa PR #2599 AGX3C non-regression control

- **PR / head:** `aurora-silicon/mesa#2599` (`87d8540ddab0ac8e001a086e59edd2897227f873`) vs paired parent `aurora-wip` (`53d0ae50e04548032bc649f8d0fae3baca530808`)
- **Host / Kernel:** K114s (`Apple M5 Pro`, `G17S B1`), `7.3.0-487fee35a842-48919956020.1-aurora-edge`, `SELinux=Enforcing`, `failed=0`, `dmesg` GPU lines unchanged (`67 -> 67`)
- **Overlays (`libvulkan_asahi.so` SHA256):**
  - Base (`53d0ae50e045`): `38aca42f202bca971c17f9cd61b59aedede26114aa98751373f0c57b93a59626`
  - Cand (`87d8540ddab0`): `771766a21e4e4fae4f68e24a28376cfb29f1711cfdce95d408d5d3ae7f5f1336`

## Paired same-boot A/B control (`MESA_SHADER_CACHE_DISABLE=true`, 100% bit-exact FNV-1a hashes)

- AGX3C compute was already batched; all latency (`cs_lat_*`: `-0.55%..+1.11%`) and throughput (`cs_gather_*`: `-0.10%..+0.24%`) cases match within noise with identical hashes and zero GPU dmesg delta.
