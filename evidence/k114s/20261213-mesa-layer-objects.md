# Independent Vulkan shader objects on k114s

M5 Pro G17S B1, saved Linux `487fee35a842`, Aura `dev-b93a92cf49ae`, Fedora 44. [Borealis PR 2516](https://github.com/aurora-silicon/mesa/pull/2516) addresses [issue 1558](https://github.com/aurora-silicon/mesa/issues/1558). The comparison used isolated driver overlays from [4a60de0bb165](https://github.com/aurora-silicon/cloud-build/actions/runs/48978239187) and [4208f342715b](https://github.com/aurora-silicon/cloud-build/actions/runs/48977891549) with LLVM 22.1.8. The installed driver stayed in place.

[Python tests, input list and raw results](https://gist.github.com/RyanTheTide/09fd89b24cbe582546bfde28c12c8e89). Driver identity checked with shader cache off. Five independent vertex exports passed per build. With Position and 124 generic components, the parent added an implicit Layer and used 125 user words, 131 total. The candidate used 124 user words, 129 total. The 123-component automatic and explicit controls both kept 124 user words.

The parent passed all three 120-component attachmentless draws. The candidate passed those three plus two full-width draws. All 124 flat words and padding were correct with and without a Layer read. Default Layer read back as zero, explicit Layer as one. No 125-user-word raster draw was submitted. All six multiview index cases passed on each build in Vulkan CTS 1.4.7.1.

Median paired change in full-width vertex creation time was −7.04% across eight ABBA blocks and −1.93% across 16 alternating blocks on CPU 17. Measurements varied across blocks. No throughput claim. No new GPU errors or SELinux denials, zero failed units, enforcing, saved boot unchanged with no pending boot entry.

This is a candidate check. It does not establish that the production packages contain the change.

[Prior board receipt](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/k114s/20261212-mesa-layer-controls.md) · [Previous GPU notes](https://github.com/aurora-silicon/hardware-validation/blob/aae185285ab17d93dcb2251c97f482fbf6d9aa03/status/k114s.yml)
