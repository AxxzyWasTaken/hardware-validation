# J873g · G18G fragment shader binary round trips

The [Mesa #2532 author](https://github.com/aurora-silicon/mesa/pull/2532) compared [1aa706fda513354fde5e53c997567c1fbdc709a7](https://github.com/aurora-silicon/mesa/commit/1aa706fda513354fde5e53c997567c1fbdc709a7) with `a8725cffbf4` on a Mac mini M6, G18G B1. Shader caching was disabled for the paired Vulkan CTS runs. No GPU faults were reported. The Asahi assert suite passed 300 of 301 tests with one skip, `hk_m5_direct_refit`. The new fragment round-trip test passed.

| Vulkan CTS subset | Baseline passes | Candidate passes | Candidate unsupported |
| --- | ---: | ---: | ---: |
| Dynamic rendering local read with shader objects | 1/3 | 3/3 | 0 |
| Shader object creation | 13/22 | 16/22 | 6 mesh shader cases |
| Shader object binaries | 453/459 | 459/459 | 0 |

Eleven cases moved from failing to passing. Both release and assert builds passed all three local-read cases. The [earlier #2529 run](https://github.com/aurora-silicon/mesa/pull/2529) had two local-read failures on both arms. These results cover the listed selections. No board feature status changed.
