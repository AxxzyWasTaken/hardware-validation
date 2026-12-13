# J700 Bluetooth discovery on the saved 27.2 boot

On 13 December 2026 at 16:54 AEDT, the built-in MT7932 Bluetooth controller discovered **13 distinct Bluetooth addresses** with signal readings in 5.0005 seconds. All 13 came from newly added devices during discovery. No cached list was counted. The controller stayed powered and discovery was idle before and after the test. The kernel log contained 15 Bluetooth lines and zero HCI errors. This check covers discovery only. Pairing and audio were outside the test.

The [saved boot](20261213-edge-453da1d9-boot.md) used Linux `453da1d981f9f7c17c91e168274fafc9573f352f` and Aura `dev-b8c198bdd3c1`. The system and OS firmware properties both reported 27.2. **Radio firmware was still 25G83**, as in the [earlier radio check](20261213-edge-453da1d9-soak.md). The controller and boot stayed the same throughout.

| Wi-Fi check | Frequency | Replies | Round trips in ms | RX and TX error increments |
|---|---:|---:|---|---|
| Before discovery | 5745 MHz | 4/4 | 1.13, 1.18, 1.47, 3.44 | 0, 0 |
| After discovery | 5745 MHz | 4/4 | 1.37, 0.809, 1.22, 1.07 | 0, 0 |

The Wi-Fi checks used the existing 5 GHz connection. The 6 GHz band and wake by network packet remain unverified on this boot.
