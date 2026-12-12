# Zink ordered blit and buffer access controls

The [ordered blit draft](https://github.com/aurora-silicon/mesa/pull/1373) at `fd15f3aa2ccb` and the [buffer ordering draft](https://github.com/aurora-silicon/mesa/pull/1385) at `3715452707a7` report headless comparisons with upstream Mesa. The revisions identify the submissions. The reports do not pin the binaries used for each comparison.

| Contributor hardware | Reported result for each draft |
| --- | --- |
| RTX 5070 | The 12,618-case CTS subset showed no new passes or failures in default, rp and rpzap modes. |
| Radeon 680M | Each mode reported 10,145 passes, 2,472 unsupported and one warning. No changes from the baseline. |

For #1373 the contributor reported no performance difference beyond noise. For #1385 the contributor measured 3.8% faster rotating uniform buffer rebinding on Radeon. The subset does not establish that an ordered index read followed by a transfer read reached the disputed write promotion. No Apple hardware result is claimed.
