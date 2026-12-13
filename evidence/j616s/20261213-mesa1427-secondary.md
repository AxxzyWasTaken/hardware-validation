# Borealis two-queue draw replay on M4 Pro G16S B1

All three pixel checks passed on j616s with the installed Fedora 45 Mesa 26.3.0-devel driver at 07d1abe6e6, Linux 876e1144deec and Aura dev-b93a92cf49ae. Graphics family 0 exposed eight queues. The clients used two.

| Client | Test | Iterations passed |
| --- | --- | --- |
| 28d0274e8ca9 | layer-disjoint-queues | 300/300 |
| 55083a78276f | layer-disjoint-queues | 300/300 |
| 55083a78276f | layer-shared-secondary | 300/300 |

The two queues target separate layers of the same image. The new case runs the same secondary draw in each primary with a different inherited attachment. Each primary also draws a different right half. The test waits on both timelines before checking pixels. This covers independent submissions and readback. Their timing cannot prove simultaneous execution on the GPU. The [G17C report](https://github.com/aurora-silicon/mesa/issues/1427) still needs its own device.

The [ARM64 package](https://github.com/aurora-silicon/cloud-build/actions/runs/49066438045) includes the original and candidate clients. Run each case separately with . Both used the installed Vulkan manifest, with the shader cache disabled. No shim, serial control or driver overlay ran on this Mac.

SHA-256 for the candidate client is . The base client is . The driver is .

No new GPU errors or denials in the kernel log. Saved boot unchanged, no pending boot entry, SELinux enforcing and zero failed units. Removed the temporary test directory.

[Prior board receipt](https://github.com/aurora-silicon/mesa/pull/2403#issuecomment-7666654772) · [Previous GPU notes](https://github.com/aurora-silicon/hardware-validation/blob/f194a01459dd33974a1b114d9d2cee15f0b1722d/status/j616s.yml)
