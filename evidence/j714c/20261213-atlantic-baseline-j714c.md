# J714c · Atlantic resume baseline

The [Linux #5931 contributor](https://github.com/aurora-silicon/linux/pull/5931) reports a suspend abort on a 14-inch M5 Max MacBook Pro with a Thunderbolt 3 CalDigit Connect-10G adapter using an Aquantia AQC113. The Mac model identifies J714c. The baseline kernel revision was unspecified.

The endpoint lost memory decoding and bus mastering. The first NIC initialization write logged an unsupported request. Resume timed out with error -110, and recovery required a driver unload, PCI function reset and reload.

This describes the original symptom. The contributor reports an object build and checkpatch for the change, with no patched hardware result. No feature rating changed.
