# J316S multisample transfer checks

**32 of 32 comparisons matched** on Apple M1 Pro (G13S C0). The [test change](https://github.com/aurora-silicon/mesa/commit/dd4dd78cd6af33197044f9b11be2aeac9b8bac94) checks image sample support before creating a device. The driver is unchanged.

Saved Linux kernel `8b06c2bae9f9`, Stage 2 `dev-b93a92cf49ae`, installed Mesa `07d1abe6e6` selected through its Asahi Vulkan manifest. No preloads, shim, installation or reboot. The test programs came from the [baseline](https://github.com/aurora-silicon/cloud-build/actions/runs/49046656813) and [candidate](https://github.com/aurora-silicon/cloud-build/actions/runs/49047139023) ARM64 builds. Both staging commits changed only the build recipe to package the clients.

| Test source | SHA-256 of vulkan-msaa-xfer | Passed |
| --- | --- | ---: |
| Unchanged client at `a75d2f056bde` | `393c73bd7950de01f818af7d9356450df9ec6ea891710efb67cfba13f886009a` | 32/32 |
| `dd4dd78cd6af33197044f9b11be2aeac9b8bac94` | `58963f290e911222dc46bfd1e951336bbf93536eb4493e598438833eda0aa3c7` | 32/32 |

Graphics family 0 had one queue. The 12 image queries covered four colour and two depth formats with both the base transfer and attachment flags and the additional input attachment flag. Every query returned sample mask `0x7`. Depth and stencil resolve masks were `0xf` and `0xd`.

Run each combination on the same boot, baseline immediately before candidate.

```sh
for depth in d32 d32s8; do
  for colour in rgba8 rgb10a2 rgba16f r11g11b10f; do
    for mode in copy mixed mixed-src clear; do
      for arm in out check; do
        timeout 15 "./$arm/vulkan-msaa-xfer" "$depth" "$colour" "$mode" || exit 1
      done
    done
  done
done
```

All 64 invocations exited 0 with identical output within each pair. Each checked 4,096 pixels, with zero colour or depth differences and zero stencil differences where applicable. The saved boot remained unchanged, with no pending entry, failed units, GPU errors or denials. This checks the transfer client used by the synchronization suite. It does not cover the separate G17C queue issue.

## Four-client synchronization group

**Both groups skipped with exit 77.** The M1 Pro exposed one graphics queue and no separate copy family. The two rendering clients passed, but the missing queues prevented a complete run.

On the same saved kernel, Stage 2 and installed driver listed above, run both transfer clients with the [merged runner](https://github.com/aurora-silicon/mesa/blob/93a0395843fd285912d8a44d5ee43e463c9fdd97/src/asahi/vulkan/tests/sync/runner.py) and its unmodified [cases.json](https://github.com/aurora-silicon/mesa/blob/93a0395843fd285912d8a44d5ee43e463c9fdd97/src/asahi/vulkan/tests/sync/cases.json). Use the same `borealis-sync` and `vulkan-render-area` from the baseline build for both groups. Only `vulkan-msaa-xfer` changes between the baseline and [Mesa 2583](https://github.com/aurora-silicon/mesa/pull/2583) at `dd4dd78cd6af33197044f9b11be2aeac9b8bac94`. The group exercises the layer case from [Mesa 1427](https://github.com/aurora-silicon/mesa/issues/1427). Its G17C retest remains separate.

```sh
python3 -B runner.py --bindir stock --cases cases.json --seed 716 --timeout 38 cross-process-pressure
python3 -B runner.py --bindir guarded --cases cases.json --seed 716 --timeout 38 cross-process-pressure
```

| Member | Baseline | Guarded |
| --- | --- | --- |
| layer-disjoint-queues | SKIP, needs two graphics queues | SKIP, needs two graphics queues |
| feedback-loop-outside-area | SKIP, needs another queue | SKIP, needs another queue |
| partial-render-area | PASS | PASS |
| msaa-transfer-mixed | PASS | PASS |

Both transfer runs reported zero wrong pixels among 4,096. The observer saw all four client processes together once in each group, insufficient to bound their shared lifetime. The saved boot remained unchanged. No timeouts, GPU errors, denials or failed units were observed.
