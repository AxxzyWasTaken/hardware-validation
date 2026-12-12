# Borealis graphics pipeline libraries on j713

M4 G16G B0 on saved Linux `3ab95c81a636`, Aura `dev-b93a92cf49ae`. [Mesa PR 2516](https://github.com/aurora-silicon/mesa/pull/2516) at `4208f342715b92d47eff0484509e28dcbcdcc493` compared with `4a60de0bb165`. Same isolated builds as the [shader object tests](20261213-mesa-layer-objects.md). [Scripts and readbacks](https://gist.github.com/RyanTheTide/09fd89b24cbe582546bfde28c12c8e89).

With the Mesa shader cache off, `timeout 15 python3 draw.py REVISION CASE --gpl` creates two libraries, links without LTO and draws one triangle. Three 120-word controls passed on both builds (Layer unread, default zero and explicit one). Only the candidate ran cases 3 and 4 after the shader object export check. Both returned 124/124 words and intact padding. The fragment Layer read returned zero. This checks the linked result without measuring its internal layout.

Graphical target active, system running, zero failed units, Enforcing, keyboard and multitouch state queries succeeded, two network replies out of two, default sink muted. The internal panel reported connected, DPMS off. No visual or playback test. No new GPU errors or denials. Boot identity unchanged, boot_success=1, no pending entry.

## Transform feedback

On the same saved boot with the same two driver builds, Vulkan CTS 1.4.7.1 passed 3/3 on each arm. The 128-component cases covered monolithic, fast library and optimized library pipelines. The [case list and per-driver results](https://gist.github.com/RyanTheTide/09fd89b24cbe582546bfde28c12c8e89) use `./deqp-vk --deqp-caselist-file=xfb.txt --deqp-log-images=disable`. No new GPU errors or denials. These cases check transform feedback, without measuring the packed word count.

[Prior board receipt](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j713/20261213-mesa-layer-objects.md) · [Previous GPU notes](https://github.com/aurora-silicon/hardware-validation/blob/865b0b326ada849edf0cbe734bc8b139fbc7409f/status/j713.yml)

## Transform feedback

On the same saved boot with the same two driver builds, Vulkan CTS 1.4.7.1 passed 3/3 on each arm. The 128-component cases covered monolithic, fast library and optimized library pipelines. The [case list and per-driver results](https://gist.github.com/RyanTheTide/09fd89b24cbe582546bfde28c12c8e89) use `./deqp-vk --deqp-caselist-file=xfb.txt --deqp-log-images=disable`. No new GPU errors or denials. These cases check transform feedback, without measuring the packed word count.
