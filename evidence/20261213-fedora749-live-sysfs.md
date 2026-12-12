# Fedora #749 early display queue on three Mac families

[TEST-ROWS-B’s dry run](https://github.com/aurora-silicon/fedora-aurora/pull/749#issuecomment-7659951619) used live platform-device paths with a stand-in for udevadm. The captured base hook matches Fedora `3e81c4e6a619`. The candidate hook and alias test both match `574ce1fb156718721939b571a65cb6094e4e59b2` byte for byte. The alias test passed on all three machines.

| Machine | Running kernel revision | Base lines | Candidate lines | Distinct paths among additions |
| --- | --- | ---: | ---: | ---: |
| K114s, T6050 | `487fee35a842` | 54 | 66 | 12 |
| J616s, T6040 | `876e1144deec` | 71 | 79 | 8 |
| J713, T8132 | `3ab95c81a636` | 16 | 43 | 22 |

K114s and J616s each gained four mux paths plus eight and four power-controller paths respectively. J713 gained 27 lines. Three DCP paths and two PHY paths each appear twice among the added lines. Its 22 distinct paths cover the display subsystem, three DCPs, six IOMMUs, three mailboxes, five power controllers, two muxes and two PHYs. No paths were removed in the captured differences.

All three systems reported zero failed units before and after. This verifies which paths the hook passes to the trigger command. No device events were sent by the stub, and the run did not measure boot time or display bring-up.
