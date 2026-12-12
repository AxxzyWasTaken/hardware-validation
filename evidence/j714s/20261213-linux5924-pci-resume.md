# J714s · PCI resume during deep wake

The [Linux #5924 report](https://github.com/aurora-silicon/linux/pull/5924) describes three PCI power errors on an M5 Pro with kernels `9ee3121648c4` and `1051852f6bff`. On the latter kernel the SD functions returned 568 ms after suspend exit and the two secondary radio functions returned at 848 and 853 ms. The display, Wi-Fi carrier and six PCI power states recovered by the 15-second check.

The [author’s follow-up commit](https://github.com/aurora-silicon/linux/commit/488e7cd8d142dea15d9e1a7263204458f4d1f382) reports that the two endpoint errors disappeared, while the root still attempted D3hot to D0 on task thaw roughly 257 ms before the link returned. The commit describes the observation that motivated a further runtime PM change. It does not identify the tested kernel for that observation or validate the new revision.

This report records the baseline and partial recovery only. It leaves feature status unchanged.

## Subsequent wake tests

The [updated report](https://github.com/aurora-silicon/linux/pull/5924#issuecomment-7654258388) identifies the intermediate kernel as `aa2935554a19`. It recorded one remaining root error, down from three on `f02aed54995d`. On [488e7cd8d142dea15d9e1a7263204458f4d1f382](https://github.com/aurora-silicon/linux/commit/488e7cd8d142dea15d9e1a7263204458f4d1f382), both 45-second deep sleep cycles on the same boot returned without inaccessible D0 transitions. All six PCI functions were readable and active in D0. The SD endpoint returned 578 ms and 569 ms after resume. Two existing failed services, a country update error and an IOAV diagnostic persisted.

Only the host test registry changed at `d7212ee83c41`. The two physical cycles were on `488e7cd8d142`. They did not cover dark wake, aborted suspend, keep-alive, failed link recovery or Bluetooth traffic.
