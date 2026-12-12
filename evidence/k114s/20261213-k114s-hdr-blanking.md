# K114s · HDR headroom before and after display sleep

The [measurements on Linux #5890](https://github.com/aurora-silicon/linux/issues/5890#issuecomment-7655812964) used firmware 27.2 on the M5 Pro and the [saved kernel](https://github.com/aurora-silicon/linux/commit/487fee35a84261beac9d04ae4e27f3a6884794d8). Full-screen eDP-1 patches alternated with black in BT.2100 mode. The display went off for five seconds while showing PQ 1000. Values below are ambient light sensor readings in lux above black. The ratio compares PQ 1000 with sRGB white at the same backlight setting.

| Backlight | Phase | sRGB 255 | PQ 594 | PQ 800 | PQ 1000 | Ratio |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 185/1000 | fresh | 59.980 | 59.411 | 305.167 | 331.661 | 5.530× |
| 185/1000 | after DPMS | 60.270 | 59.717 | 306.386 | 332.847 | 5.523× |
| 1000/1000 | fresh | 329.993 | 327.774 | 338.990 | 339.166 | 1.028× |
| 1000/1000 | after DPMS | 331.462 | 329.238 | 340.151 | 340.377 | 1.027× |

The ratio stayed close to 5.5× at 185/1000 and 1.03× at maximum before and after blanking. This baseline did not reproduce the loss of headroom reported on J616s. It does not test [Linux #5922](https://github.com/aurora-silicon/linux/pull/5922) or establish the effect of that patch. No feature status changed.
