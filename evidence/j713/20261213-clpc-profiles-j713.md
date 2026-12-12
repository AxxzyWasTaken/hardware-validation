# J713 · CLPC profile choices

The [Linux #5930 contributor](https://github.com/aurora-silicon/linux/pull/5930) reports booting the M4 MacBook Air to the desktop on [38f0176d4572](https://github.com/aurora-silicon/linux/commit/38f0176d45727b66927a81cd313dfcccbf09572a). The kernel exposed low-power and balanced. A direct performance write returned EOPNOTSUPP. The internal panel and both external displays were connected.

Power-profiles-daemon 0.30 selected its placeholder driver. With aurora-power-budget running, the contributor observed these results three seconds after switching.

| Desktop | Kernel | Cluster maximums in kHz |
| --- | --- | --- |
| Power Saver | low-power | 2088000, 2172000 |
| Balanced | balanced | 2892000, 4464000 |

The contributor also reported 21 GPU and 12 policy KUnit passes. The earlier combined boot at 4a3b23867908 showed a DPTX crossbar warning which did not recur on the final run. The desktop result depends on the extra service. Daemon-only profile switching remains unresolved. No feature rating changed.
