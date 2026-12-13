# J516s fixed HDMI sleep recovery after the CEC state fixes

The contributor tested [Linux #6022](https://github.com/aurora-silicon/linux/pull/6022) at [a7f7726d58d1](https://github.com/aurora-silicon/linux/commit/a7f7726d58d1c9414f630168a42e017e2c557f23) on a 16-inch M3 Pro MacBook Pro. The system ran Linux `7.3.0-m3cecfix2+`, firmware 27.2 and Aura Stage 2 `1.0.0b20-g10f2289c` with a Dell S2725QC connected to fixed HDMI.

Both deep sleep cycles passed. The contributor reported elapsed times of 12.26 and 12.82 seconds. The internal panel and HDMI returned connected, enabled and on, with both display controllers active. Both display services restarted without a controller crash or CEC open warning.

All 19 CEC adapter KUnit cases passed on this build. The four sleep cases cover pause and resume, a retained service, termination without replacement, and local disable and logical address clearing. The physical tests kept HDMI attached. Cable removal during sleep was covered by the adapter tests only.

The [earlier trials](20261213-linux-6022-cec.md) used the first version. The [follow-up review](https://github.com/aurora-silicon/linux/pull/6022#pullrequestreview-6319302985) checked the revised state handling. This receipt leaves board grades unchanged.
