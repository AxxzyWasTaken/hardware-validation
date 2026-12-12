# Zink query and fence controls on non-Apple GPUs

These are the contributors’ headless results against the upstream Mesa baseline. The hashes identify the reviewed drafts. The reports do not identify exact GPU test binaries, and none covers Apple GPU hardware after the patches were split. No Mac feature status changes here.

| Draft | Device | Reported outcome |
| --- | --- | --- |
| [#1393](https://github.com/aurora-silicon/mesa/pull/1393) `21cc9d05428e` | RTX 5070 and Radeon 680M | No new passes or failures across 12,618 CTS cases per mode in default, rp and rpzap. Four-stream overflow was not isolated. |
| [#1397](https://github.com/aurora-silicon/mesa/pull/1397) `415140409e36` | RTX 5070 | No change in the 12,618-case subset. For a fence three frames old, median poll time fell from 7.40 to 3.35 µs. Median infinite wait fell from 8.64 to 4.49 µs. |
| [#1397](https://github.com/aurora-silicon/mesa/pull/1397) `415140409e36` | Radeon 680M | No changes in default CTS, with 10,145 passes, 2,472 unsupported and one warning. Older-fence poll and infinite wait times improved by 42.7% and 44.8% respectively. |
| [#1449](https://github.com/aurora-silicon/mesa/pull/1449) `3501e79dcd15` | Radeon 680M | Upstream returned success on 48 of 64 waits while an imported fence was still pending. The branch had no early or late waits with threading on or off. All 898 sync cases passed on both versions in both modes. The wider 12,618-case subset was unchanged. |

The reported runs do not isolate [concurrent deferred submission](https://github.com/aurora-silicon/mesa/pull/1397#pullrequestreview-6315534181) or establish behavior [when descriptor duplication fails or the timeout is very large](https://github.com/aurora-silicon/mesa/pull/1449#pullrequestreview-6315533607).
