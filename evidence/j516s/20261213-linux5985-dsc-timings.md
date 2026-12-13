# J516s external display timing inventory

The [Linux #5985 report](https://github.com/aurora-silicon/linux/pull/5985) describes the live HDMI-A-1 timing list for a Dell S2725QC on a J516s M3 Pro.

| 3840 × 2160 timing | ID | Safe uncompressed SDR entries | Safe DSC SDR entries |
| --- | ---: | ---: | ---: |
| 60 Hz | 61 | 23 | 0 |
| 120 Hz | 86 | 0 | 17 |

The 60 Hz mode was preferred. The contributor found no unsafe entries for the 120 Hz mode. The report supplies input to the selection test at `d7cfe7a3e903`. The kernel revision for the live inventory was unspecified. The default selected after booting that change remains unverified. Board grades are unchanged.
