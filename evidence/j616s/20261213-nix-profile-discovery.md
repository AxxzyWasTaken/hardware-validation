# J616s three-profile discovery with the Nix daemon

On 13 December 2026 the [NixOS #497 daemon at 2b42d43c0ecc](https://github.com/aurora-silicon/nixos-aurora/commit/2b42d43c0ecc1999c1108f2b22e8eb9aa413f977) ran natively on the M4 Pro MacBook Pro with saved kernel 876e1144deec. This complements the [two-profile switching test on J615](../j615/20261213-nix-power-profiles.md).

The daemon read the real Apple CLPC choices from sysfs. Both D-Bus interfaces returned Power Saver, Balanced and Performance, in that order. All six entries identified `platform_profile` as the platform driver. The candidate loaded its Nix libc and its running executable matched the J615 test (SHA-256 `c11313550e732a0163bfdddbb5bb69a19995fa92532e9338d49f4769d0cba27c`).

## Scope

This was a discovery check on a private bus. The kernel settings were read-only. I overlaid the writable profile attribute with a private file initialized to Performance. The daemon selected Balanced in that file at startup. The live host stayed in Performance with tuned and tuned-ppd running. No live profile change or full NixOS installation was tested here.

The saved boot was successful before and after, with no pending boot, SELinux enforcing and zero failed services. Temporary files were removed. No reboot or package change was needed.
