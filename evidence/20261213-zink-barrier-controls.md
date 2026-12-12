# Zink barrier measurements on RTX 5070 and Radeon 680M

These observations come from the draft descriptions. The revision identifies the code reviewed. The reports compare against upstream Mesa and do not pin the measured binaries or establish an Apple hardware result.

| Draft | Reported comparison |
| --- | --- |
| [Uniform buffer bind #1402](https://github.com/aurora-silicon/mesa/pull/1402) `33d8d098e9de` | With descriptor buffers, changing default-block uniforms each draw gained 4.6% on RTX and 7.0% on Radeon. Rebinding the same UBO or rotating UBOs showed no clear improvement on RTX. Neither GPU showed regressions in the 12,618-case subset. |
| [Transfer to host #1406](https://github.com/aurora-silicon/mesa/pull/1406) `d79126712623` | Radeon glFinish round trips were 3.2% faster. RTX results stayed within the observed noise. Both 12,618-case subsets showed no new failures or passes. The comparison does not isolate a direct linear image read after batch reuse. |
