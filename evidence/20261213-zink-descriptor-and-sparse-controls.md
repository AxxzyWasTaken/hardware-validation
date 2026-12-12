# Zink and NIR comparison runs on NVIDIA and AMD

The contributor reports below describe x86-64 controls against upstream Mesa. The identifiers are the draft commits reviewed. The reports do not establish an Apple GPU result at these commits.

The default 12,618-case CTS subset had no reported pass or failure changes on the RTX 5070 or Radeon 680M for these four drafts. The Radeon 680M breakdown was 10,145 passed, 2,472 unsupported and one warning.

| Draft | What the comparison measured |
| --- | --- |
| [#1395](https://github.com/aurora-silicon/mesa/pull/1395) `b346306a1a19` | The RTX subset included 658 double-precision cases and omitted the maximum-uniform-components stress case. Neither GPU establishes that the software FP64 initializer path ran. |
| [#1400](https://github.com/aurora-silicon/mesa/pull/1400) `ab6cc482e1bc` | The Radeon uniform update benchmark was 5.6% faster. It did not isolate the cost of program switches reusing vertex buffers. |
| [#1403](https://github.com/aurora-silicon/mesa/pull/1403) `3e657f8c34c7` | In 32 runs per arm the Radeon default-block uniform update rate improved 13.4% with 3.9% fewer CPU instructions per draw. Using all five graphics stages changed throughput by 0.5%, within the reported 0.9% A/A spread. The rotating UBO test slowed 7.5% in one build and ranged from 6.6% slower to 2.3% faster over five matched layouts. |
| [#1410](https://github.com/aurora-silicon/mesa/pull/1410) `ec31fdeb5831` | All 693 page-size comparisons were unchanged on RTX 5070 and Radeon 610M. Of 2,950 sparse CTS cases, RTX passed 2,700 with the same two sparse-buffer failures as upstream. Radeon 610M passed 931. Radeon 680M separately passed 931 with 2,019 unsupported on each arm. None demonstrated a change in page size with image usage. |

The source and arithmetic checks on these drafts used no physical GPU. The sparse query still needs a comparison on a driver whose answers vary with usage.
