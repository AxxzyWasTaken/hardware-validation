# Zink render-pass comparisons on NVIDIA and AMD

The following contributor results compare the drafts with upstream Mesa. The hashes identify the sources reviewed. No Apple GPU result was reported for these split drafts.

| Draft | RTX 5070 | Radeon 680M |
| --- | --- | --- |
| [#1383](https://github.com/aurora-silicon/mesa/pull/1383) `ce1cd9b3487d` | No changes in default, rp or rpzap | No changes in default, rp or rpzap |
| [#1386](https://github.com/aurora-silicon/mesa/pull/1386) `ae3e32cf6cfa` | No changes in the three modes at the first commit or the tip | No changes in the three modes at the tip |
| [#1407](https://github.com/aurora-silicon/mesa/pull/1407) `79842364846d` | No changes in default or rp. No rpzap result | No changes in the three modes |
| [#1408](https://github.com/aurora-silicon/mesa/pull/1408) `fcb7b0582e51` | Default unchanged | Default unchanged |

The table refers to pass and failure changes in the 12,618-case CTS subset. The reported Radeon breakdown was 10,145 passes, 2,472 unsupported cases and one warning per mode. Neither GPU exercises the Borealis default in #1408.

For #1407 with render-pass tracking forced, the contributor reported older-fence waits 53% faster at zero timeout and 50% faster at infinite timeout on RTX. The corresponding Radeon results were 51.7% and 53.2% faster, with 18.9% faster frames for infinite waits. These benchmark results do not establish the ordering of the ready signal when the batch ring fills.

The #1407 author states that the measurements predate the minimized release logic. Its depth load flag and placement of the release step changed. The comparison remains historical until rerun on the reviewed revision.
