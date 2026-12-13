# J700 offscreen GL repeats on 13 December 2026

[Saved EDGE setup](20261213-edge-453da1d9-boot.md) with OS firmware 27.2, Linux 453da1d981f9, Aura b8c198bdd3c1 and Mesa 07d1abe6e6. All six glmark2 ES2 Wayland runs completed on Zink over Borealis, Apple A18 Pro. See the [original graphics checks](20261213-edge-453da1d9-gpu.md) for the other workloads.

Each pair used its own temporary directory for XDG_CACHE_HOME, MESA_SHADER_CACHE_DIR and TMPDIR. The first invocation started with zero files, the second with 76. The directory counts do not measure cache hits. The runs were consecutive on AC with panel brightness reading 525 throughout. Build, Phong shading and texture ran offscreen for four seconds each, then terrain for six seconds.

| Pair and directory | Build FPS | Phong FPS | Texture FPS | Terrain FPS | Score | PMP channel 1 before run (°C) |
|---|---:|---:|---:|---:|---:|---:|
| A empty | 17588 | 15254 | 18461 | 792 | 13022 | 46.25 |
| A reused | 17550 | 15337 | 18427 | 770 | 13020 | 90.23 |
| B empty | 17660 | 14921 | 18110 | 736 | 12855 | 94.25 |
| B reused | 17663 | 14499 | 18110 | 711 | 12744 | 98.25 |
| C empty | 17540 | 14364 | 17935 | 699 | 12633 | 102.41 |
| C reused | 17596 | 14330 | 18041 | 690 | 12663 | 102.86 |

Reusing the directory changed each score by less than 1% in either direction. The median scores were 12,855 empty and 12,744 reused. Even the highest score was 12.73% below the historical 14,922. Run order, temperature and differences between software stacks limit the comparison. Channel 1 returned data at each boundary. Some other channels returned no data.

The separate, unscored terrain diagnostic stopped because the CPU policy snapshots differed. The changed field was not recorded. These results cannot establish a clock limit or the cause of the gap. The six scored runs passed the graphics health checks. Cleanup completed and the boot, AC state, failed unit count and kernel error count matched their starting values.
