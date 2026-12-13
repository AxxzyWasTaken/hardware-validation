# Vulkan memory budget queries and combined driver trials

The contributor compared [Mesa #2578](https://github.com/aurora-silicon/mesa/pull/2578) at `8d8d9095a1e4` with `b9e15c4f7a54`. Both builds used the [same adapter](https://github.com/aurora-silicon/mesa/pull/2476) at `efb1e99374c6`. Each time below is the median of five single-threaded batches of 10,000 budget queries, control first. Each query returned a positive budget within the heap size.

| Mac | Control (ms) | Candidate (ms) | Vulkan passed per build | Unsupported per build |
| --- | ---: | ---: | ---: | ---: |
| J313 | 36.860 | 4.149 | 1,184 | 383 |
| J713 | 35.535 | 3.247 | 1,248 | 319 |
| J716c | 34.077 | 2.118 | 1,263 | 304 |

Each build ran the same 1,567 dEQP-VK cases at `7ba03cdac7ae` once per Mac, with the shader cache off and no retries. Outcomes matched case by case with no failures, crashes, timeouts, device losses or new GPU errors. J313 kept its existing kernel.

On earlier control boots with an older adapter, multi-draw tessellation lost the device on J713 (10 cases) and J716c (13 cases). Both trials stopped. The table covers fresh boots with the matching adapter. The cause of the earlier failures remains open.

## Combined kernel on J713 and J716c

The [timestamp report](https://github.com/aurora-silicon/linux/pull/5981) and [heap growth report](https://github.com/aurora-silicon/linux/pull/5982) describe the same integration tree `8ba606669139`. It included `be72bdde7265` and `2b5b724fc3fd` along with Linux #5126, #5732, #5740 and #5147. The pool error return was adapted to the newer queue type. Both Macs booted with the default command line. Four timestamp submissions on each returned ordered pairs.

These runs cover normal readback. They leave the missing tiling end, actual M5 heap promotion and subsequent reuse unconfirmed on hardware. This is combined evidence only. Default board grades remain unchanged.
