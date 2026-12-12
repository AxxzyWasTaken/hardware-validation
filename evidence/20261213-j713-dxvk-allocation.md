# J713 D3D11 storage allocation handling

[Contributor report for aurora-steam-native #45](https://github.com/aurora-silicon/aurora-steam-native/pull/45) at `09ec541d7316c280906af473827fc6192eba5a40` on a 16 GB M4 Air with the default kernel. The contributor tested an x64 probe with ARM64EC Wine and FEX. Both ARM64X DLLs loaded natively.

| Probe | Normal DLL | Test DLL with selected allocations denied |
| --- | --- | --- |
| Buffer, staging and three texture dimensions over two rounds | 10 successes | 10 out-of-memory results, all outputs null |
| Invalid descriptors | 2 invalid arguments | 2 invalid arguments |
| Subsequent valid creations | 4 successes | 4 successes |
| GPU copy | All 20,416 pixels matched | All 20,416 pixels matched |

The contributor reported 17/17 checks per build. The injection log confirmed the denied inline-copy replacement. Neither run logged a GPU fault or reset. Deferred resolves and transfer discards were reviewed in source only.

Earlier game runs with a trial kernel included a crash after an allocation failure, a stall and two completions with more memory available. Those trials do not establish game recovery or change a compatibility grade. This record covers the focused probe.
