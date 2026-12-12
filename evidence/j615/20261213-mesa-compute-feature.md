# M3 Air GPU compute launch capability

On J615 with saved Linux `923daa93ee74`, Aura `dev-b93a92cf49ae` and Fedora 45, the [read-only probe](https://gist.github.com/RyanTheTide/7036c98b484b3e5947c31b64784eefb2#file-features-py) returned the following result with `timeout 6 python3 -B features.py`.

```
aurora G15G COMPUTE_TI_SPILL_LAUNCH=1 ORDERED_PARTIAL_RENDERS=0
```

The [G15 compute preamble decision](https://github.com/aurora-silicon/mesa/blob/43155e812215/src/asahi/lib/agx_device.h) uses the first flag. This explains the [previous matched compiler output](20261212-mesa-uniform-guards.md) on this boot. [Mesa #1536](https://github.com/aurora-silicon/mesa/issues/1536) still needs a pair with a confirmed no-preamble branch and select. The second flag is reported for completeness. G15G cannot establish G17C partial render ordering.

This query submitted no GPU work. The saved boot, enforcing state and failed-unit count remained unchanged. See the [earlier shader and pipeline library draws](20261213-mesa-layer-library.md) for rendering results.

[Prior board receipt](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j615/20261213-mesa-layer-library.md) · [Previous GPU notes](https://github.com/aurora-silicon/hardware-validation/blob/80c08ead0bc109fc55c56d15a0fd7af0fb0df660/status/j615.yml)
