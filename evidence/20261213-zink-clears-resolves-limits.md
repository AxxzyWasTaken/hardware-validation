# Zink controls for framebuffer clears, integer resolves and shader buffer limits

Contributors compared these drafts with upstream Mesa on non-Apple GPUs. The revisions below identify the submissions. The reports do not establish the exact test binaries or native Apple GPU behavior.

| Draft | GPU | Reported result |
| --- | --- | --- |
| [#1375](https://github.com/aurora-silicon/mesa/pull/1375) `733a825b9f5e` | RTX 5070 and Radeon 680M | Partial clears showed no changes in the 12,618-case CTS subset in default, rp and rpzap modes. The separate host checks exercised flipped reads and writes that straddle a clear boundary. |
| [#1441](https://github.com/aurora-silicon/mesa/pull/1441) `43033697f055` | Radeon 680M | Uploads and copies to another mip level and a write to one of two array layers lost pending clears on the baseline. The draft preserved them in all three modes. The 428 Piglit cases and CTS subset were unchanged. |
| [#1381](https://github.com/aurora-silicon/mesa/pull/1381) `ca4bf1ebf7d4` | RTX 5070 and Radeon 680M | No new CTS passes or failures in the three modes. On Radeon, a uniform update benchmark was 3.9% slower. Moving functions back left a 0.4% difference in the other direction. This workload did not reach the changed resolve path. The reported Honeykrisp abort still needs a native rerun. |
| [#1409](https://github.com/aurora-silicon/mesa/pull/1409) `6d7e165aaa00` | Radeon 680M | With a simulated 2,147,483,647-byte limit, 132 of 2,184 links and 66 of 3,734 SSBO cases failed on the baseline. The draft passed both sets. With the native Radeon limit both versions passed both sets. |

The Radeon CTS subset reported 10,145 passes, 2,472 unsupported cases and one warning per reported run. These results carry no Apple board grade.
