# J316s · gpubench enrollment driver selection

The [native aarch64 report for gpubench #80](https://github.com/aurora-silicon/gpubench/pull/80#issuecomment-7653673395) records a pass on `7.3.0-8b06c2bae9f9-48687699427.1-aurora-edge` on 13 December 2026 AEDT. The [enrollment runner](https://github.com/aurora-silicon/gpubench/blob/4602eeaa6e1060f405c7b5ba20e55ecc351d6f9d/tools/batch-enrollment/run.py) identified `apple,j316s` and wrote `MESA_LOADER_DRIVER_OVERRIDE="aurora"` to `env.json` with the default settings.

The reporter used a temporary checkout of the archive for `4602eeaa6e1060f405c7b5ba20e55ecc351d6f9d` (SHA-256 `dec5128551d9bc1f3ac4b892def3d3389fb3cd4820b023987331d1ce967783f8`). SELinux was enforcing and the count of failed units was zero before and after the check. The report did not specify an Aura version.

This result covers hardware identification and loader configuration only. It provides no rendering, clock or benchmark measurement.
