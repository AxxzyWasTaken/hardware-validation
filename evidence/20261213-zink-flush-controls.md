# Zink flush scheduling and batch cleanup

The submitters compared upstream Mesa with these drafts using headless EGL. The hashes identify reviewed revisions. The reports do not identify the binaries by hash. These are comparisons on other GPUs and give no Apple hardware grade.

| Draft | Contributor observations |
| --- | --- |
| [#1398](https://github.com/aurora-silicon/mesa/pull/1398) `5dc2816ae270` | Inline Vulkan submission alone reduced median glFinish time by 4.7% on the RTX 5070 with overlapping ranges. The Radeon 680M showed no clear change. The RTX run with threading disabled passed 61 sync cases. Results for 30 piglit cases matched upstream in both modes. |
| [#1399](https://github.com/aurora-silicon/mesa/pull/1399) `2ca193e03a69` | Inline threaded-context finish alone reduced glFinish times by 13.2% on the Radeon and 2.9% on the RTX with overlapping RTX ranges. Combining #1398 and #1399 cut RTX time from 29.67 to 24.92 microseconds, 32 samples per side with disjoint ranges. The combined Radeon reduction was 8.2%. Both drafts reported unchanged 12,618-case CTS comparisons on both GPUs. |
| [#1447](https://github.com/aurora-silicon/mesa/pull/1447) `29c4bd92154b` | On Radeon the upstream probe reached the redundant branch 134 times without a caller context. All 39 pending waits with a context became ready during the earlier sync. All 898 sync cases passed on both builds with and without threading. |
| [#1448](https://github.com/aurora-silicon/mesa/pull/1448) `1c7d612843f9` | On Radeon, flushing after each draw rose from 59,100 to 61,670 flushes/s over eight blocks, then from 57,930 to 61,550 over 16 blocks. All blocks favored the change. The baseline repeat measured −0.6%. The 12,618-case comparison was unchanged. The report found too few resets to explain the separate UBO results. |
