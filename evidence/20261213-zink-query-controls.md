# Zink query and imported-fence controls

Contributors ran these tests on non-Apple GPUs against upstream Mesa. The commit IDs identify the drafts reviewed on December 13. None of the reports identifies a Mac run of the split patch.

| Draft | GPU | Observation |
| --- | --- | --- |
| [#1379](https://github.com/aurora-silicon/mesa/pull/1379) `3a9b861c498a` | RTX 5070 and Radeon 680M | The 12,618-case subset had no new failures or passes in default, rp or rpzap modes. |
| [#1380](https://github.com/aurora-silicon/mesa/pull/1380) `c7d73898a402` | RTX 5070 and Radeon 680M | Same three modes and subset size, with no new failures or passes. These runs did not establish behavior on allocation failure. |
| [#1444](https://github.com/aurora-silicon/mesa/pull/1444) `94b6b2575c5d` | Radeon 680M | Before the change, seven of eight query types reported an unavailable result through a buffer for a query with no draw. The revised branch passed all 16 checks with and without a draw. |
| [#1446](https://github.com/aurora-silicon/mesa/pull/1446) `1752f845227d` | Radeon 680M | Native-fence import and server wait matched upstream. All 898 synchronization cases passed on both versions with threading enabled and disabled. The GL and EGL tests did not reach the changed deferred-context branch. |

For #1444 the 75 Piglit cases yielded 73 passes, one skip and one warning on each build. The geometry-shader invocation subtests produced the same warning on the baseline. Both #1444 and #1446 reported the same 10,145 passes, 2,472 unsupported cases and one warning in the broader 12,618-case Radeon subset. These controls carry no Apple GPU validation credit.
