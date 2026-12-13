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
