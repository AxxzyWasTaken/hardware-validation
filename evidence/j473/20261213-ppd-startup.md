# J473 Fedora 45 power profile service startup

On the M2 mini, a temporary service setting removed the startup denial tracked in [Fedora #767](https://github.com/aurora-silicon/fedora-aurora/issues/767). The denial recurred when the original unit restarted. This test covers service startup and profile enumeration. The [existing power budget measurements](20261207-power-profiles-macos-parity.log) and feature grade remain unchanged.

The machine ran its saved [a83e69cc592b kernel](https://github.com/aurora-silicon/linux/commit/a83e69cc592b0fe3ac1d5943d602f7aff91ceb1b) on Aurora Edge. The preceding fleet restore recorded Stage 2 dev-b93a92cf49ae. The installed package was power-profiles-daemon-0.30-4.fc45.aurora1.aarch64. Its executable SHA-256 was `a1944328d66d6efa479ead71b0a53528f6f714f03872fe27db8ffced0bdaf85b`. No RPM changed.

I counted denials from the current boot's audit journal for the powerprofiles_t domain and passwd_file_t target, matching the current daemon PID at each step. The first row is the existing process. For the second row I applied only `Environment=HOME=/` in a runtime service drop-in and restarted the daemon. For the third I removed that drop-in, reloaded the manager and restarted the original unit. Each restart was sampled after the service became active and a further second elapsed.

| Service | Current PID denials | Boot total | Native profiles | Desktop / kernel |
| --- | ---: | ---: | ---: | --- |
| Original | 1 | 1 | 3 | balanced / balanced |
| Temporary setting | 0 | 1 | 3 | balanced / balanced |
| Restored original | 1 | 2 | 3 | balanced / balanced |

All three checks found SELinux enforcing, the same service domain, no profile holds, no failed units, the saved kernel active and no pending boot. The original drop-in list was restored. No profile was switched. This is one comparison on the installed package, separate from [the two-profile kernel trial](../20261213-clpc-j473-j616s.md).

## Packaged daemon on 13 December at 15:43 AEDT

The [Fedora 45 job](https://github.com/aurora-silicon/fedora-aurora/actions/runs/49045433008/job/150901544295) built [Fedora #768 at 4cb7cad64b9c](https://github.com/aurora-silicon/fedora-aurora/commit/4cb7cad64b9cb27da4522bf981b7df8f08a1d3af). All five RPMs matched the manifest. All 137 tests passed, including the eight new platform profile cases.

On J473 I ran the executable and service drop-in extracted from [artifact 16656616955](https://github.com/aurora-silicon/fedora-aurora/actions/runs/49045433008/artifacts/16656616955). The installed unit matched the candidate unit byte for byte. A temporary read-only bind in the service namespace supplied the executable at its normal path. The temporary copy had the installed executable’s SELinux label. The packaged drop-in was loaded from `/run`. I verified the running executable through `/proc` and checked the drop-in hash after reload.

| Phase | Desktop | Kernel | Account file denials for that daemon |
| --- | --- | --- | ---: |
| Installed aurora1 | balanced | balanced | 1 |
| Candidate aurora3 | balanced | balanced | 0 |
| Temporary Power Saver hold | power-saver | low-power | 0 |
| Hold released | balanced | balanced | 0 |
| Original aurora1 restored | balanced | balanced | 1 |

The candidate PID had zero audit denials over the trial. The service kept `ProtectHome=yes`, `ProtectSystem=strict` and the `powerprofiles_t` domain with SELinux enforcing. The Apple CLPC driver offered three profiles. After cleanup the original executable and drop-in list were restored, the temporary files were gone, no profile holds remained and no units had failed. The saved kernel `7.3.0-a83e69cc592b-48509991698.1-aurora-edge` remained active with no pending boot. No reboot or RPM transaction took place. This checks the Fedora 45 service payload only. It does not establish two-profile operation, Fedora 44 behavior or repository delivery.

| Fedora 45 input | SHA-256 |
| --- | --- |
| 0.30-4.fc45.aurora3.aarch64 RPM | `5413e33856a6ae569fd242ffad6f18f667b61adae9d37e2fb0f37cff9ffc3c17` |
| Daemon | `913db9e5bf84fda933f34504a26bd74dc38081db35c1c9b97c530cfcf2f8e50c` |
| Service unit | `b2e366bc17c9971cd3eafa3285370e4b80bee7e0caa64694e76be954738ac96c` |
| 50-aurora-service-home.conf | `c72f35035340286d1110f6d9ad3c650ba0244d409be87997d56d1725ee409e74` |
