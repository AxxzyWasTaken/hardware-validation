# J700 offscreen GL after the 13 December package update

All six glmark2 ES2 Wayland runs completed on Zink over Borealis, Apple A18 Pro. The best score was 12,895, 13.58% below the 14,922 reference. The six-run median was 12,602.5, down 1.54% from the [earlier series](20261213-edge-453da1d9-gl-cache.md). This comparison spans a reboot, a Stage 1 update and multiple package changes. It cannot isolate the cause of the difference.

Both series used the 27.2 stub, Linux 453da1d981f9, Aura Stage 2 b8c198bdd3c1 and glmark2 2023.01^20250221gitcebbb63-4.fc45. The newer run used Mesa Aurora 26.3.0-46 and Mutter 51.1-31, previously 26.3.0-45 and 51.1-24. The saved boot had SELinux enforcing, zero failed units, zero kernel AVCs and no new GPU errors.

Each pair used a fresh temporary directory and then reused it, with 0 and 76 files at the respective starts. These counts do not establish cache hits. Build, Phong shading and texture ran for four seconds each, then terrain for six. All runs were consecutive on AC with panel brightness at 525.

| Pair and directory | Build FPS | Phong FPS | Texture FPS | Terrain FPS | Score | PMP channel 1 before run (°C) |
|---|---:|---:|---:|---:|---:|---:|
| A empty | 17625 | 15336 | 17836 | 790 | 12895 | 47.500 |
| A reused | 17222 | 15331 | 17966 | 771 | 12821 | 92.719 |
| B empty | 17357 | 14790 | 18083 | 727 | 12738 | 101.297 |
| B reused | 17227 | 14402 | 17544 | 701 | 12467 | 102.641 |
| C empty | 17055 | 14232 | 17470 | 690 | 12360 | 103.531 |
| C reused | 17139 | 14203 | 17556 | 689 | 12395 | 104.438 |

Empty and reused medians were 12,738 and 12,467. PMP channel 1 read 103.313 °C at the end. The sensor values alone cannot establish throttling. All temporary directories were removed.
