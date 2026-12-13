# J700 validation on the 27.2 R7 trial, 13 December 2026

These checks used the second boot described in the [R7 GPU and sleep report](20261213-linux-5742-r7.md). The kernel was [be4939b30b62](https://github.com/aurora-silicon/linux/commit/be4939b30b623767d8eb8d649fed4e40a5db7639) with Stage 2 b93a92cf49ae and Mesa 07d1abe6e6. The running GPU, display, power and sensor modules matched [build 49019237962](https://github.com/aurora-silicon/cloud-build/actions/runs/49019237962). These trial results leave release grades unchanged.

## GPU

Geekbench 6.7.1 Preview completed eight workloads each with [Vulkan](https://browser.geekbench.com/v6/compute/7014340) and [OpenCL](https://browser.geekbench.com/v6/compute/7014346). The desktop used the balanced profile. The lab session forced Zink for GL. Under that override Rusticl enumerated no GPU and the initial OpenCL run exited 255. Removing only MESA_LOADER_DRIVER_OVERRIDE for the benchmark process exposed one native Apple A18 Pro. AC briefly reported offline during that run. Treat the OpenCL result as a functional check.

Vulkan API smoke passed 8/8. The mesh and task plus mesh triangle tests each passed 1/1. The driver did not advertise rayQuery, so the ray test did not run. vkmark scored 11,703. At depth 1 with three 250 ms runs, gpubench render.light reported medians of 129.7353 µs per Vulkan submission and 129.9376 µs per GL submission. The GPU fault count remained zero.

### Offscreen GL on Zink over Borealis

The glmark2 ES2 Wayland run used build, Phong shading and texture for four seconds each, then terrain for six seconds. Scene columns show frames per second. Each group started with an empty temporary cache.

| Run | Build | Phong | Texture | Terrain | Score | Change from reference |
|---|---:|---:|---:|---:|---:|---:|
| 26.6.2 reference | 20,808 | 15,844 | 22,181 | 859 | 14,922 | — |
| R7 before USB role change | 16,611 | 15,166 | 16,979 | 807 | 12,389 | −16.97% |
| R7 after role change | 16,672 | 15,237 | 17,349 | 804 | 12,514 | −16.14% |
| R7 repeat with warm cache | 17,114 | 15,345 | 17,595 | 790 | 12,710 | −14.82% |

Build and texture accounted for 92.79% of the summed scene deficit on the first R7 run. During separate diagnostic runs, the main thread spent 0.0192% of elapsed time runnable and waiting for a CPU in build and 0.0229% in texture. That measure excludes blocking waits and worker threads. The score gap persisted after the USB errors stopped. Kernel, boot conditions and temperature were not controlled across the two OS versions.

## Camera, microphone and display

The ISP delivered 30 consecutive buffers numbered 0 through 29 at 3,110,400 bytes per buffer. The measured rate between first and last was 19.79 fps. The processed microphone produced 48,000 samples at −43.34 dBFS RMS. Media was discarded on the device.

The kernel owned the capture indicators. Active camera state appeared in 79 samples spanning 1,510 ms and microphone state in 46 spanning 1,018 ms. A separate overlapping test progressed from idle through microphone, both, microphone and idle. The combined state lasted at least 1,521 ms across 38 samples. The panel reached backlight levels 24 and 38 and returned to zero in all three tests. Visual appearance, calibration, acoustic quality and [the updated indicator](https://github.com/aurora-silicon/linux/pull/5295) remain unverified.

## USB and power

The rear port was a PD sink and the front port was open. Only the internal 480 Mb/s hub was present. With the rear port in the device data role, a 13.007 s sample recorded three SuperSpeed configuration errors and three enable failures. After a brief AC interruption the rear port was in the host data role and still a PD sink. A 13.008 s repeat recorded neither error. The boot totals stayed at 211 configuration errors and 204 enable failures through the final check. Neither physical port has a verified data transfer from this run.

The battery reported charging for 11 consecutive passive samples and reached 99% with 993 mA flowing in at the final check. The charge threshold test stopped before writes at 98%. Temperature channels 1 through 3 each returned 11 readings, ranging from 40.75 to 48.75 °C across the three. Channel 5 returned one reading. Channels 4 and 6 reported no data throughout.
