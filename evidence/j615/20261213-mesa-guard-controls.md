# M3 Air compute pipeline controls

On J615, G15G C0, Fedora 45, saved Linux `923daa93ee74`, Aura `dev-b93a92cf49ae`, I checked [Mesa 1536](https://github.com/aurora-silicon/mesa/issues/1536) with the [same two verified ARM64 overlays](https://github.com/aurora-silicon/hardware-validation/blob/2a9ca633b5e10f0bca1ac28c8e29865a9a62cf49/evidence/j615/20261213-mesa-guard-replay.md). The DRM query reported `SOFT_FAULTS=1` and `COMPUTE_TI_SPILL_LAUNCH=1`.

| Compiler settings | Pipelines | Result |
| --- | ---: | --- |
| Default optimizations | 6 | Main and preamble bytes matched the earlier physical replay. Preambles were 88 bytes. |
| Mesa soft-fault optimizations disabled for the process | 6 | All main programs and 168-byte preambles matched the G15G shim with launch enabled. |
| Compiler debug option nopreamble | 4 | Both drivers emitted identical programs for each guard, 216 bytes biased and 236 balanced. |

The [pipeline-only reproduction](https://gist.github.com/RyanTheTide/7036c98b484b3e5947c31b64784eefb2/8c933c553c8a646fae15d696ea97f1e19374897d#file-controls-md) and [hashes](https://gist.github.com/RyanTheTide/7036c98b484b3e5947c31b64784eefb2/8c933c553c8a646fae15d696ea97f1e19374897d#file-compiler-controls-txt) show why suppressing preamble generation with the debug option does not qualify this boot for the branch versus select comparison. No GPU work was dispatched and no timing was taken. The earlier functional result still covers 32,768 verified outputs and 32,768 untouched words per case.

The saved kernel and boot ID were unchanged before and after the run. Boot success was 1, next entry was empty, SELinux was Enforcing and no units failed. No new GPU errors or access denials appeared in the kernel journal. Both temporary overlays were removed.

[Prior board receipt](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j615/20261213-mesa-guard-replay.md) · [Previous GPU notes](https://github.com/aurora-silicon/hardware-validation/blob/8fd998d44a99824b248d3fe449973b0a33b6d0de/status/j615.yml)
