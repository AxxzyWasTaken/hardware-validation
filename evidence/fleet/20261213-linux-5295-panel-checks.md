# Capture indicators on four Macs, 13 December 2026

The [capture checks](https://github.com/aurora-silicon/linux/pull/5295#issuecomment-7668890653) ran on K114s, J713 and J615 at Linux [71f306d9082c](https://github.com/aurora-silicon/linux/commit/71f306d9082cddc4227a07e1adb0bc0e6ee3273c). An observer also [checked three panel designs](https://github.com/aurora-silicon/linux/pull/5295#issuecomment-7671448641) on K114s, J713 and J700. The indicator appeared during capture and disappeared after capture stopped on all three. On J700 the centre dot overlapped the GNOME clock. Desktop spacing remains unresolved.

## Capture checks at the PR head

The one-shot kernel was `7.3.0-aurora-privv2-71f306d9` with matching device trees. The three systems admitted high-quality, low-power and mixed capture after the display reported presentation. Turning off the panel revoked capture. Reopening in the dark returned -19. All three reported zero uncovered captures, kernel warnings and failed units.

| Mac | Session | Presentation events | Other observations |
|---|---|---:|---|
| K114s | GNOME | 13 | 30 of 30 camera frames completed with BT.2100 active. The pill outline measured 124 × 70 and the dot buffer 32 × 32. |
| J713 | GNOME and Sway | 206 and 13 | With the physical camera light, automatic camera reporting used `none`. The explicit camera opt-in used `kernel`. |
| J615 | GNOME | 222 | Same camera selection behavior as J713. This row covers capture checks only. |

## Visual checks

The automatic pill outline on K114s and the U-shaped notch outline on J713 showed green for camera, red for microphone and split red and green for both. Each panel also showed the corresponding single or split dot to the right of its cutout. K114s kept normal HDR exposure. J713 used the camera opt-in for the eye check. The operator confirmed byte-identical saved defaults after the trials.

### J700 combined kernel

An observer confirmed all eight changes on the built-in 2408 × 1506 panel. The active dot overlapped the GNOME clock text. J700 has no separate camera lamp. The default on-screen bar covers both camera and microphone. The trial device tree declares `apple,camera-indicator` and omits `apple,camera-privacy-led` on J700. The J713 control declares both properties.

The 27.2 one-shot used Linux `7.3.0-aurora-privv2-neo-e4e3d8a9` (c0f8ec59 with [capture privacy v2 at 71f306d9](https://github.com/aurora-silicon/linux/pull/5295)) and Aura Stage 2 `dev-b8c198bdd3c1`. SELinux was enforcing and no units had failed. The external 1920 × 1080 display stayed attached during the check.

| Step | Style | Input | Visible at the centre of the top edge |
|---|---|---|---|
| B1 | Auto | Camera | Thin green bar |
| B2 | Auto | Microphone | Thin red bar |
| B3 | Auto | Both | Red left and green right in one bar |
| B4 | Dot | Camera | Green dot |
| B5 | Dot | Microphone | Red dot |
| B6 | Dot | Both | One split red and green dot |
| B7 | Outline | Camera | Green bar with no dot |
| B8 | Auto | All stopped | Indicator gone |

The operator reported zero uncovered captures at B1 through B7. The [earlier gating and panel-off tests](../2026-12-09-linux5295-privacy-v2-j700-j713.md) ran on a different kernel. The observations above apply to the trial build.

The combined commit was `e4e3d8a92bf49d056b918c472a7f4de5283c4ed3`. The operator confirmed return to saved kernel `453da1d981f9` with Stage 2 `dev-b8c198bdd3c1`, boot success set and no next entry.
