# J700 Wake-on-WLAN and Wi-Fi 6 GHz checks on the saved 27.2 boot (radio fw 25G83)

On 13 December 2026 at 17:10–17:12 AEDT, Wake-on-WLAN from deep sleep and 6 GHz Wi-Fi association were verified on the promoted MacBook Neo (J700) 27.2 installation.

The [saved boot](20261213-edge-453da1d9-boot.md) used Linux `453da1d981f9f7c17c91e168274fafc9573f352f` (`7.3.0-453da1d981f9-49044298859.1-aurora-edge`) and persistent Stage 2 Aura `dev-b8c198bdd3c1`. Both OS and system firmware properties reported `27.2`. **Radio firmware remained 25G83** (the installed MT7932 Wi-Fi/BT files are unchanged from 25G83 pending the separate 26B123 radio driver and packaging update). The boot stayed unchanged throughout (`Enforcing`, 0 failed units, 0 kernel faults, 0 AVC denials).

## Wake-on-WLAN from deep sleep (`wake-on-lan`)

With `mem_sleep=deep` and `apple-pmu-rtc` (`rtc0`) armed as a 60 s safety fallback, `iw phy phy0 wowlan enable magic-packet disconnect` was set for the cycle. After 16 s of silent deep sleep, a UDP port 9 magic packet burst was transmitted from the lab host:

| Metric | Observed |
|---|---|
| Suspend entry | `PM: suspend entry (deep)` (`1797142246.370`) |
| Magic packet sent | `1797142262.296` (16 s into 60 s safety alarm) |
| Wake latency | `0.475 s` (`1797142262.771`, SSH reachable within 1 s) |
| Wake source | `SMC.OutboxNotEmpty`, wake record `MBSE 0x10050`, `MBSW ...: wifibt` |
| Driver reason | `mt7932-fullmac 0000:01:00.0: woken by Wi-Fi: firmware reason 0 (magic packet)` |
| Suspend stats | `success 3 -> 4`, `fail 0`, same boot |
| Post-test state | `iw phy phy0 wowlan` restored to pre-test `magic-packet` configuration; PMU alarm empty |

## Wi-Fi 6 GHz band (`wifi-6ghz`)

A temporary lab 6 GHz access point (`mt7925u` + `hostapd`, country `AU`, `op_class=131`, channel 5 = `5975 MHz`, 802.11ax 20 MHz, WPA3-SAE H2E, PMF required) was started while wired USB-C Ethernet kept management access independent. The Neo (`neo-wifi0`) scanned, joined, obtained DHCP and ran 20 interface-bound pings before restoring its normal 5 GHz connection:

| Metric | Observed |
|---|---|
| Scan | Channel 5, `5975 MHz`, WPA3, `-36 dBm` |
| Associated link | `5975.0 MHz`, `-41 dBm`, DHCP `192.168.66.64/24` |
| Ping (`ping -I neo-wifi0 -c 20 192.168.66.1`) | `20/20` received, `0%` packet loss, RTT min/avg/max `0.517 / 0.673 / 1.251 ms` |
| Restoration | Restored `neo-wifi0` to `5745.0 MHz`, deleted temporary profile, stopped temporary AP |

Both rows carry the **radio fw 25G83** qualification and should be re-verified after the 26B123 MT7932 firmware migration lands.
