# J714s · Display and neural engine observations from Boot 18

The contributor booted the 14-inch M5 Pro MacBook Pro (J714s, T6050) on `7.3.0-j714s-b18+` with zero failed units. The reported kernel combined 22 PR heads on `6e5bab1b5b08`. All five reports below describe that single boot. They do not isolate individual changes. No feature status changed.

## Display power cycling

[Linux #5655 report](https://github.com/aurora-silicon/linux/pull/5655#issuecomment-7630539421) at [`f57b0754f8fc`](https://github.com/aurora-silicon/linux/commit/f57b0754f8fc1ba0ae24ddf906a96cfcdac4a2f4)

Hyprland cycled the internal panel three times, the external display three times and both together once. The tester checked DPMS status after each step and observed no vblank timeouts or driver errors.

## External scanout

[Linux #5663 report](https://github.com/aurora-silicon/linux/pull/5663#issuecomment-7630541644) at [`4f14377127de`](https://github.com/aurora-silicon/linux/commit/4f14377127de69803f7a5a5feb1c70922958d9a6)

The external display ran vkcube in immediate mode through three DPMS cycles. The client remained running with zero driver errors. This does not exercise slot exhaustion on a paired modeset.

## HDMI routing across s2idle

[Linux #5667 report](https://github.com/aurora-silicon/linux/pull/5667#issuecomment-7630543243) at [`512c290115c9`](https://github.com/aurora-silicon/linux/commit/512c290115c97b20570a09271456a2687a70e3a3)

The tester enabled HDMI in the local device tree. One initial suspend attempt stopped during filesystem work. With the LG G5 attached, all three completed wakes restored route 0 and the picture returned. Each wake logged eight link fault 22 messages during resume before link recovery. With the cable disconnected, no phantom display appeared.

## Cursor fallback

[Linux #5668 report](https://github.com/aurora-silicon/linux/pull/5668#issuecomment-7630543795) at [`6b79c4464f50`](https://github.com/aurora-silicon/linux/commit/6b79c4464f50ae6cbb43f303b4d96673343175dc)

Without `apple,iomfb-surfaces` in the device tree, the display driver exposed zero cursor planes, five primary planes and six overlay planes. Primary and overlay presentation continued working. Enabled cursor movement, hotplug and DPMS on a capable engine remain untested by this run.

## Neural engine on the earlier revision

[Linux #5661 report](https://github.com/aurora-silicon/linux/pull/5661#issuecomment-7630540835) at [`5f158899094d`](https://github.com/aurora-silicon/linux/commit/5f158899094dbba6e9c11bbc4e013258277e0899)

Add, multiply and a two-output program each returned exact results in 80 runs. MobileNet passed four of four runs and the engine remained responsive. The [subsequent changes through b44817d96aa0](https://github.com/aurora-silicon/linux/compare/5f158899094d...b44817d96aa0) include ANE driver changes. These measurements apply only to the earlier stack.
