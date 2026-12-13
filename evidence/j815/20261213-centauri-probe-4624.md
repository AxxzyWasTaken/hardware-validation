# J815 automatic radio startup

The [contributor report for Linux #4624](https://github.com/aurora-silicon/linux/pull/4624#issuecomment-7505772888) describes a cold boot of a 15-inch M5 MacBook Air. The kernel was `7.3.0-12m5g2` with #4937 and the changes from `ea6a6a523584`. The tester reported a 27.2 stub and 27.2.1 system.

Without #4624 the radio required manual startup. With the patch the device started during probe, Wi-Fi registered and associated on 5 GHz, and Bluetooth attached. The tester reported no manual startup commands.

The combined kernel revision was unspecified. This observation covers J815 only. The original [J813 report](https://github.com/aurora-silicon/linux/issues/4616) still needs a cold boot exercising automatic probe on that machine.
