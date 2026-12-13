# J713 USB host, multi-class, and sleep qualification on promoted EDGE 735485e60c8c

On 2026-12-14, J713 (`MacBook Air 13" M4`, T8132, Stub `27.2`) was qualified in USB host mode on the promoted saved default EDGE kernel over a live USB-C tether to J413 (`MacBook Air 13" M2`, T8112, `382280000.usb`), complementing J713's previously verified USB device mode and 40 Gb/s USB4/TB4 PCIe tunnelling.

## Provenance

- **J713 (host, `40a280000.usb` / `port1` `1-0a`):** `7.3.0-735485e60c8c-49092825627.1-aurora-edge`, Aura `dev-048369eb64c8`, Stub `27.2`, default cmdline, `SELinux=Enforcing`, `0` failed units, zero reboots.
- **J413 (USB gadget peer, `382280000.usb` / `port2` `0-0038`):** `7.3.0-735485e60c8c-49092825627.1-aurora-edge`, Aura `dev-048369eb64c8`, Stub `27.2`, default cmdline, `SELinux=Enforcing`, `0` failed units, zero reboots.

## Results

- **xHCI root hubs:** `Bus 001` (`xhci-hcd`, 480M) and `Bus 002` (`xhci-hcd`, 10000M) registered cleanly on `40a280000.usb`.
- **SN201202x `apple,no-data-role-swap`:** active in DT on `usb-pd@a` and `usb-pd@c`; writing `device` to `port1/data_role` (`1-0a`) and `port2/data_role` (`1-0c`) returns `-EOPNOTSUPP` in `0.02 ms` and `0.01 ms` without wedging `CMD1`.
- **Pre-sleep `cdc_ncm` (configfs default `max_speed=super-speed-plus`, isolated netns):**
  - J413 UDC configured in 2 s (`speed=high-speed`, `ifname=usb0`); J713 enumerated `1-1` (`480M`, `cdc_ncm` -> `enu1`, `usb2_hardware_lpm=n/a`).
  - J713 -> J413: **10/10 ICMP, 0% loss**, RTT `1.772/1.957/3.448 ms`.
  - J413 -> J713: **10/10 ICMP, 0% loss**, RTT `1.798/1.871/2.334 ms`.
  - `enu1` counters: RX `2280 B / 30 pkts / 0 err / 0 drop`, TX `3239 B / 33 pkts / 0 err / 0 drop`.
- **`cdc_acm` (serial):** J413 bound `acm.usb0` (`ttyGS0`); J713 enumerated `1-1` (`480M`, `cdc_acm` -> `/dev/ttyACM0`).
- **`usbhid` (Interrupt IN):** J413 bound `hid.usb0`; J713 enumerated `1-1` (`480M`, `usbhid` -> `hidraw4`).
- **s2idle + post-sleep `cdc_ncm`:**
  - J713 `rtcwake -d rtc1 -m freeze -s 12`: `wall=13s`, `suspend_stats success 1->2, fail 0->0`.
  - Post-wake J713 re-enumerated `1-1` (`480M`, `cdc_ncm` -> `enu1`); J713 -> J413 **10/10 ICMP, 0% loss** (`1.734/1.937/3.458 ms`), J413 -> J713 **10/10 ICMP, 0% loss** (`1.754/1.797/1.900 ms`), `0` RX/TX errors.
- **Errors & restore:** `HOST_USB_ERRS=0`, `DEV_USB_ERRS=0`; configfs gadget and netns removed cleanly on both Macs (`SELinux=Enforcing`, `0` failed units, saved defaults unchanged).

## Complementary J713 device-mode and USB4 coverage

- **Device mode (`40a280000.usb` gadget):** verified in [`evidence/j413/20261206-mac-j413-usb-ncm-forward.log`](../j413/20261206-mac-j413-usb-ncm-forward.log) (`cdc_ncm` 480M, 10/10 ICMP 0% loss).
- **USB4 / TB4 40 Gb/s (2x20) PCIe:** verified in [`evidence/j713/20261201-egpu-summary.txt`](20261201-egpu-summary.txt) (EG02 + RX 7900 XTX at 16 GT/s x4 behind JHL9480).

Lab trace: `traces/usb/20261214-j713-edge-735485e6-usb/usb-qual.log`.
