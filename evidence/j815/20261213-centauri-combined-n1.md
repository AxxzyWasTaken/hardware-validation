# J815 · Centauri N1 combined Wi-Fi tests

The contributor tested a 15-inch M5 MacBook Air with N1 firmware 92.4.10 on 2026-12-08. The reports describe combined kernels, including a second run after cold boot. No exact combined commit was supplied. The observations below do not establish a hardware pass on any individual PR head.

- [Linux #4874](https://github.com/aurora-silicon/linux/pull/4874) lists TKIP in the advertised ciphers. The CCMP connection reported 585 Mbit/s VHT with 0% loss. Legacy association and event reporting remain untested.
- [Linux #4875](https://github.com/aurora-silicon/linux/pull/4875) reports that 2.4 GHz advertised neither HE160 nor HE 80+80. The first run kept HE160 on 5 and 6 GHz. The cold run confirmed HE160 on 5 GHz. Firmware supplied no EHT element, and the driver advertised no EHT.
- [Linux #4876](https://github.com/aurora-silicon/linux/pull/4876) reports 90 MB downloads with the traffic hold enabled and power save switched off. The user setting was restored after traffic.

| Run | Power save on with hold, Mbit/s | Power save off, Mbit/s | Idle gateway RTT in both modes |
| --- | ---: | ---: | ---: |
| First kernel, 1 | 151 | 148 | 2.9 ms |
| First kernel, 2 | 139 | 149 | 2.9 ms |
| Cold boot, 1 | 141 | 142 | 3.2 ms |
| Cold boot, 2 | 133 | 156 | 3.2 ms |

The comparison varies the user setting on the patched kernels. It does not measure improvement over the original driver or idle power consumption. The contributor reported no new N1 warnings, kernel faults or failed services. Feature ratings are unchanged.
