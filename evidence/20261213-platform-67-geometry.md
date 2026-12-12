# First-boot conversion on M1 Pro and M2 Max

[The author’s test report](https://github.com/aurora-silicon/aurora-platform/pull/67) identifies [b1549613250c](https://github.com/aurora-silicon/aurora-platform/commit/b1549613250c75742110438cefada18d48b038c2) for the Aurora loop conversions. This records published results and preserves the current board grades. No fresh installation on an entire internal root was reported.

## Aurora conversion on loop devices

The [M1 Pro](https://lab.omarchy-mac.org/jobs/j1210-170001-06ae) and [M2 Max](https://lab.omarchy-mac.org/jobs/j1210-170216-30cc) conversions preserved Btrfs UUIDs and file digests after reopening. The logical 4 KiB loop went from 512-byte to 4,096-byte encryption sectors. The 512-byte control remained at 512.

The performance fixtures used a second encryption layer on the internal SSD. With a 16 GiB fixture, M1 Pro random writes fell from 13.0 to 10.3 kIOPS in the reported averages ([forward](https://lab.omarchy-mac.org/jobs/j1210-170404-2848), [reverse](https://lab.omarchy-mac.org/jobs/j1210-171844-a1d1)). On [M2 Max](https://lab.omarchy-mac.org/jobs/j1210-170634-f51f) they went from 10.8 to 10.7 kIOPS ([reverse](https://lab.omarchy-mac.org/jobs/j1210-171749-814d)).

The repeated 56 GiB fixtures used an 8 GiB working set and both sector orders. All file digests and sentinels passed. The table uses the author's means, with relative p99 changes calculated from those means.

| Machine | Sequential read / write | Random write | Random-write p99 at 512 B | p99 at 4 KiB | p99 change |
| --- | --- | --- | --- | --- | --- |
| M1 Pro [first](https://lab.omarchy-mac.org/jobs/j1210-193354-ef58) / [reverse](https://lab.omarchy-mac.org/jobs/j1210-201003-61fd) | +19.4% / +13.0% | −5.2% | 4.88 ms | 5.67 ms | +16.2% |
| M2 Max [first part 1](https://lab.omarchy-mac.org/jobs/j1210-193354-dd7b) / [part 2](https://lab.omarchy-mac.org/jobs/j1210-195000-7ca2) / [reverse](https://lab.omarchy-mac.org/jobs/j1210-200602-3353) | +14.0% / +8.0% | −4.5% | 8.91 ms | 10.81 ms | +21.3% |

The first M2 Max pair spanned boots. The separate single-layer 128 MiB working set saw essentially flat throughput on [M1 Pro](https://lab.omarchy-mac.org/jobs/j1210-173703-19ad) and [M2 Max](https://lab.omarchy-mac.org/jobs/j1210-173703-441b).

## Other converter revisions

The native M1 Pro [first](https://lab.omarchy-mac.org/jobs/j1211-175721-d6d0) and [reverse](https://lab.omarchy-mac.org/jobs/j1211-181212-db48) measurements used [Omarchy #302](https://github.com/omacom/omarchy-mac-pkgs/pull/302) and its parent. Random-write throughput improved by 35.1%, with allocation timing and transaction counts differing across runs. Mean p99 rose from 28.57 to 30.28 ms. The subsequent 4,800 IOPS comparison put median p99 at 0.287 and 0.305 ms respectively. The native interrupted-conversion recovery also used the shipping converter. These observations cannot qualify the Aurora head.
