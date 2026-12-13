# J700 NVRAM, lid disconnect, USB/PD, input and reboot checks on the saved 27.2 boot

On 13 December 2026 at 17:09–17:13 AEDT, seven platform rows were verified on the promoted MacBook Neo (J700) 27.2 installation with zero reboots, zero boot or package changes, and silent operation throughout.

The [saved boot](20261213-edge-453da1d9-boot.md) used Linux `453da1d981f9f7c17c91e168274fafc9573f352f` (`7.3.0-453da1d981f9-49044298859.1-aurora-edge`) and persistent Stage 2 Aura `dev-b8c198bdd3c1` / U-Boot `2026.07-g0eb95ea82e8a`. Both OS and system firmware properties reported `27.2`. SELinux stayed Enforcing with zero failed units, zero kernel faults and zero AVC denials before and after the run.

## NVRAM (`/dev/mtd3`)

`aurora-nvram 0.2.5-aurora.1` completed a non-destructive write, read and delete round-trip on `/dev/mtd3` (`nvram`, `0x1d0000` bytes) using a temporary key (`system:aurora-hv-test`):

| Step | Result |
|---|---|
| `write system:aurora-hv-test=ok-20261213` | exit 0 |
| `read system:aurora-hv-test` | `system:aurora-hv-test=ok-20261213` (exit 0) |
| `delete system:aurora-hv-test` | exit 0 |
| `read system:aurora-hv-test` (post-delete) | `VariableNotFound` |

Startup-disk switching and recovery return remain outside this non-destructive check.

## Virtual lid disconnect (`mic-lid-disconnect` and `touchid-lid-disable`)

A synthetic `SW_LID` close/open cycle (`uinput`, 10 s closed under `systemd-inhibit --what=sleep:handle-lid-switch`) was run against the unmodified packaged `speakerguardd-v2` (`1.0.0~alpha.2-0.75.20261211gitb9a33b4ca07f.fc45`) and `fprintd` services:

| State | `sgv2.mic*` PipeWire nodes | Default audio source | `fprintd` sensor state |
|---|---|---|---|
| Before (open) | `sgv2.mic.j700`, `sgv2.mic.j700.in`, `sgv2.mic.raw.j700` | `sgv2.mic.j700` | 1 device (`Apple secure enclave fingerprint sensor`, 3 enrolled fingers) |
| Closed (`SW_LID=1`) | `sgv2.mic.raw.j700` only (`Internal Mic Jack off`) | fell back off `sgv2.mic.j700` | `No devices available` (`Lid closed; removing apple-sep`) |
| Reopened (`SW_LID=0`) | `sgv2.mic.j700`, `sgv2.mic.j700.in`, `sgv2.mic.raw.j700` (`Internal Mic Jack on`) | `sgv2.mic.j700` restored | 1 device re-probed cleanly (`error: none`, 3 enrolled fingers loaded) |

Physical lid hardware confirmation stays queued for the next staffed lab visit.

## USB-C data and power delivery (`usb` and `usb-pd`)

Both USB-C ports had active partners on the saved 27.2 boot:

| Interface / port | Observed state |
|---|---|
| `Bus 002` (USB 3.x root hub, `10000M`) | Realtek `0bda:0423` hub (`10000M`), Samsung PSSD T7 (`04e8:4001`, `uas`, `10000M`), Plugable UD-ULTC4K dock (`17e9:6011`, `cdc_ncm`, `5000M`, `1000Mb/s` Ethernet link up with direct SSH verified), Realtek `0bda:0411` hub (`5000M`) |
| `Bus 001` (USB 2.0 root hub, `480M`) | VIA Labs `2109:2122` hub (`480M`), Google Titan Security Key v2 (`12M`), Realtek Billboard (`480M`) |
| `typec/port0` | `power_role=source [sink]`, `data_role=[host] device`, `partner=1`, `usb_pd=yes`, AC online (`100% Full`), DP Alt Mode SVID `ff01` active |
| `typec/port1` | `power_role=[source] sink`, `data_role=[host] device`, `partner=1` |

Swapping a USB 3 fixture and charger across both sockets stays queued for the staffed visit.

## Input enumeration (`input`)

`libinput list-devices` enumerated all four built-in input devices on the saved 27.2 boot:

- `Apple MTP keyboard` (`/dev/input/event3`, keyboard)
- `Apple MTP multi-touch` (`/dev/input/event1`, pointer, gesture)
- `Apple SMC power/lid events` (`/dev/input/event2`, keyboard, switch)
- `MacBook Neo J700 Headphone Jack` (`/dev/input/event4`, keyboard)

Interactive typing, trackpad gestures and brightness-key visual checks stay queued for the staffed visit.

## Reboot and watchdog (`reboot`)

- Plain reboot verification on the promoted stack (`453da1d981f9` + persistent `dev-b8c198bdd3c1`, no `aura-try`, no `next_entry`) returned cleanly to desktop in 40 s (`boot_success=1`, Enforcing, 0 failed units; see [saved boot](20261213-edge-453da1d9-boot.md)).
- Hardware watchdog active: `/dev/watchdog0` (`Apple SoC Watchdog`, version 0), `RuntimeWatchdogUSec=1min`, `RebootWatchdogUSec=1min`.
- Deliberate power-off and cold power-button return stay queued for the staffed visit.
