# Camera source visibility on two MacBook Air systems

The [reported comparison](https://github.com/aurora-silicon/camera-denoise/pull/32#issuecomment-7670981466) used isolated PipeWire 1.6.11 and WirePlumber 0.5.19 sessions on 13 December 2026. Both machines ran Fedora 45 aarch64 with SELinux enforcing and zero failed units.

| Board | Kernel | Filter running | Filter stopped | Filter restarted |
|---|---|---|---|---|
| J615 | 7.3.0-923daa93ee74-48721539396.1-aurora-edge | Filter only | Raw only | Filter only |
| J713 | 7.3.0-3ab95c81a636-48483219110.1-aurora-edge | Filter only | Raw only | Filter only |

At baseline `f869f1d`, portal and unrestricted clients could see both sources together. The table shows the same clients on [21e917cc4ff3](https://github.com/aurora-silicon/camera-denoise/commit/21e917cc4ff328fab4da743fa9cf9608ee93d6f7). Both machines accepted the string permission mode in the live WirePlumber check, with no warnings or errors reported.

The Lua file and configuration at the tested revision match the two SHA-256 digests in the report. The updated unit test fails on the previous script at the numeric permission argument and passes on the tested script. These results cover source selection in isolated sessions. A browser using the live camera through the desktop portal remains untested here. Camera grades are unchanged.
