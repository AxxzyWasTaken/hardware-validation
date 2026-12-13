# J615 power profiles with the Nix daemon

On 13 December 2026 I tested [NixOS #497 at 2b42d43c0ecc](https://github.com/aurora-silicon/nixos-aurora/commit/2b42d43c0ecc1999c1108f2b22e8eb9aa413f977) on the M3 MacBook Air. One temporary boot ran [Linux #5930 at 38f0176d4572](https://github.com/aurora-silicon/linux/commit/38f0176d45727b66927a81cd313dfcccbf09572a) with its matching device tree and Aura dev-b8c198bdd3c1. The Apple CLPC driver offered Low Power and Balanced.

I stopped the Aurora power budget and mode services for both runs. The desktop reported Power Saver during each hold. Only the Nix daemon changed the kernel profile. Both runs returned to Balanced after release.

| Daemon | Platform driver | Kernel during hold | Policy 0 / 1 limits during hold (MHz) | Limits after release (MHz) |
| --- | --- | --- | --- | --- |
| Installed Fedora 45 0.30-4.fc45.aurora1 | placeholder | balanced | 4056 / 2748 | 4056 / 2748 |
| Nix 0.30 from #497 | platform_profile | low-power | 2172 / 2004 | 4056 / 2748 |

The values are CPU frequency policy limits. This comparison does not measure energy use or instantaneous frequency.

## Runtime and restoration

I verified the [hosted export](https://github.com/aurora-silicon/nixos-aurora/actions/runs/49072663150/job/151002702307) against the original PR build. All 87 runtime paths matched by references, NAR digest and size. I bound the daemon and runtime read-only into the Fedora service, checked the running executable hashes and confirmed the candidate loaded libc and GIO from its Nix store. This tests the package on hardware. A full NixOS installation and its service configuration remain untested.

| Running executable | SHA-256 |
| --- | --- |
| Fedora | `a1944328d66d6efa479ead71b0a53528f6f714f03872fe27db8ffced0bdaf85b` |
| Nix | `c11313550e732a0163bfdddbb5bb69a19995fa92532e9338d49f4769d0cba27c` |

The original daemon, both policy services and Balanced were restored. The saved kernel 923daa93ee74 booted successfully with the original Stage 2, no pending boot, SELinux enforcing and zero failed services. The trial files and temporary store were removed. No packages or saved boot defaults changed.

The [earlier J615 comparison](20261213-profile-daemons.md) covers Fedora, Debian and Arch Linux ARM candidates on the same kernel revision.
