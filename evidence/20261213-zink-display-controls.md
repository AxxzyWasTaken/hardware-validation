# Zink window reuse and display device selection

[Wayland drawable replacement #1392](https://github.com/aurora-silicon/mesa/pull/1392) at `eb10540d3f91` reports Weston 16.0.2 with a headless GL renderer and RADV on a Radeon 610M. Address reuse failed on upstream in four of four attempts. Multiple windows failed in two of two attempts. The contributor reports that replacement passed both workloads, including 14 of 14 multi-window runs, along with live-window EGL surface recreation and resize tests. These are successful allocation paths. X11 and NVIDIA Wayland were outside this test.

[Display-only routing #1394](https://github.com/aurora-silicon/mesa/pull/1394) at `621b64aca2a7` reports only surfaceless controls. On both drafts the RTX 5070 and Radeon 680M headless comparisons showed no change across the 12,618-case CTS subset and no clear performance difference. Those runs bypass display-only DRM device selection and Wayland window replacement.

The hashes identify the reviewed revisions. The reports do not pin individual test binaries. No result on Apple hardware or feature grade follows from these controls.
