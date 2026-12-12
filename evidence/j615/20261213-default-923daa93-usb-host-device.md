# J615 USB host and device qualification on default 923daa93ee74

On 2026-12-13, J615 (`MacBook Air 15" M3`, T8122, `DWC_usb31 1.90a so10`) was verified in both USB host mode and USB device mode over a live USB-C cable to J316s (`M1 Pro`, T6000).

## 1. Host mode on promoted default install (`7.3.0-923daa93ee74-48721539396.1-aurora-edge`, Aura `dev-b93a92cf49ae`)

- **J615 kernel / state:** `7.3.0-923daa93ee74-48721539396.1-aurora-edge`, SELinux `Enforcing`, `0` failed units, `SOURCE_PORTS=2` (untouched saved default).
- **USB-C peer:** J316s running exact-head [`aurora-silicon/linux#5937`](https://github.com/aurora-silicon/linux/pull/5937) (`5a9cc25ea69b6ad5ca7108d0ccbf9bf696e58901`, [`cloud-build` run `49007052821`](https://github.com/aurora-silicon/cloud-build/actions/runs/49007052821), `vmlinuz-7.3.0+` SHA-256 `5abde127bfad2584e8ab0e8c8bca708abf87beb7f0a466e57cfd62948edc21d2`).
- **Root hubs:** In `[host]` role, `xhci-hcd` instantiated USB 2.0 (`Bus 001`, 480M) and USB 3.0 (`Bus 002`, 10000M) root hubs cleanly. (The 0-root-hub inventory in [20261211-edge-c81f3f22-usb-qualification.md](20261211-edge-c81f3f22-usb-qualification.md) occurred with all three Type-C ports negotiated into `[device]` role via DRP with no downstream host-requesting device.)
- **Pre-sleep `cdc_ncm` (default `max_speed=super-speed-plus`):** J615 enumerated `1d6b:0104` at 480M, bound `cdc_ncm` -> `enu1`, and passed **10/10 ICMP pings (0% loss, `1.710/1.902/3.422 ms`)**.
- **`cdc_acm`:** J615 bound `cdc_acm` -> `/dev/ttyACM0` (480M).
- **`usbhid` (`hid_inonly`, Interrupt IN):** J615 bound `usbhid` -> `input11` / `hidraw4` (480M).
- **Post-sleep `cdc_ncm` (after 10 s peer deep sleep `rtc1`):** J615 re-enumerated `cdc_ncm` -> `enu1` and passed **10/10 ICMP pings (0% loss, `1.767/1.980/3.641 ms`)**.

## 2. Device mode (`T8122` `DWC_usb31 1.90a so10`, non-quirk control)

- **J615 trial (`5a9cc25ea69b`, `boot_id=a07c42cb-57e4-4d48-9fb7-ce25e553ba94`, `Enforcing`, `0` failed, `SOURCE_PORTS=2`)** cabled to J316s on saved `7.3.0-8b06c2bae9f9` host:
  - Default-speed `cdc_ncm`: attached in 1 s (`state=configured speed=high-speed`), J316s bound `cdc_ncm` -> `enu1`, **10/10 ICMP pings (0% loss, `1.795/2.005/3.595 ms`)**.
  - Default-speed `cdc_acm`: J316s bound `cdc_acm` -> `/dev/ttyACM0`.
  - Default-speed `usbhid` (`hid_inonly`): J316s bound `usbhid`.
  - 10 s deep sleep (`rtc1`) + wake: `SELINUX=Enforcing`, `FAILED=0`, `SOURCE_PORTS=2`.
  - Clean restore to saved `7.3.0-923daa93ee74` (`boot_id=194bebbe-8aa7-4b01-ae41-f72609e00da2`, `Enforcing`, `0` failed, `next_entry` empty, `SOURCE_PORTS=2`).

## Root-cause resolution of earlier `#5327` note

The earlier `SET_CONFIGURATION` `-110` timeout (`aurora-silicon/linux#5327`) was isolated to the peer M1 Pro (`T6000`, `atcphy_hw_t8103` SuperSpeed device stall + `DWC_usb31 1.90a so09` periodic endpoint LSP deadlock), not J615 (`T8122` `so10`). Fix in [`aurora-silicon/linux#5937`](https://github.com/aurora-silicon/linux/pull/5937) ([exact-head proof](https://github.com/aurora-silicon/linux/pull/5937#issuecomment-7659389723)).

Lab traces: `traces/usb/20261213-5327-verify-5a9cc25ea69b/{m1pro-j615.log,j615-t8122.log}`.
