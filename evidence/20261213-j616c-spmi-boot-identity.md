# J616c SPMI boot identity for Linux #5511

The [contributor's build record](https://github.com/aurora-silicon/linux/pull/5511#issuecomment-7661262328) identifies the boot behind the [earlier observation](https://github.com/aurora-silicon/hardware-validation/commit/7200f9982704b4ec3622d005b00152eb5e889a4e). This is an update to that report. The newer next3 boot row remains unchanged.

| Item | Reported identity |
| --- | --- |
| Boot | J616c M4 Max, 7.3.0-j616c-272-next1+ |
| Combined tree | `4f5ac70841e1bee1172bd95f9f96ee9be2747a2b` over `1374ebfb1f1332dd91ea540ec0835a31d4f3cda6` |
| DTB SHA-256 | `00fa4e9698fe63ce573b35ab31c84f7547290a2a7cbb02fa706c1f82737ac291` |
| Compressed kernel SHA-256 | `8f864c3112b34c275845c85183ca1c304e033e851b7ca55629c9ca23ce353df4` |

The tree included local commit `e04c4c7ab18ce` with the same two controller changes as [#5511](https://github.com/aurora-silicon/linux/pull/5511) at `ff9968c3dac6` and a separate PMGR series. With buses 3 and 4 disabled the contributor reported zero deferred-probe timeouts for those buses, an empty deferred list and no kernel errors. Buses 1 and 2 remained enabled with no reported probe errors. The contributor did not archive their driver links.

[Linux #5956](https://github.com/aurora-silicon/linux/issues/5956) tracks enabling the power domains and verifying all four buses bind. No enabled-bus result is implied by the timeout check.
