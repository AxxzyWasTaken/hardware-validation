# J773g dock display on the stock main4 kernel

The [J773g observations for Linux #5908](https://github.com/aurora-silicon/linux/pull/5908#issuecomment-7655219735) cover the stock kernel at `ebee6bbe29a2`. The [diagnostic draft #5959](https://github.com/aurora-silicon/linux/pull/5959) cites this baseline. Neither patch was present in the measured boot.

On December 12 UTC the operator examined 126 samples across 18 windows on one boot. Only the 6 → 12 route carried video with both AUX directions. At 22:47 UTC both dock HPDs were high. The 23.607 ms snapshot found no cached Apple EDID or Apple scanout. The external GPU drove HDMI.

At 22:58 UTC the operator read pipeline state before and after the atomic snapshot over 29.128 ms. Back Right DP-3 still had a pipeline and driver data at both reads while disconnected, without a CRTC or cached EDID. The bus inventory included the primary adapter and no secondary adapter for that port.

Slot ownership, connector adoption and active scanout are separate observations. The baseline cannot identify the owner generation or establish a pass for either draft. No grade change.
