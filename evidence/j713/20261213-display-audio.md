# J713 USB-C DisplayPort audio

## Playback on 6 December

The [MSI line-out recording](20261206-ext-display.log) established that
the monitor received audio on kernel `f5f6446c0265` with Aura `1.0.0b19`.
The 440 Hz tone measured −59.7 dB at the buildbox line input against
−84.3 dB in the 1 kHz control band. The output label was generic on
that build. [Monitor naming](https://github.com/aurora-silicon/linux/issues/4621)
remains to be checked on a connected J713 desktop.

## Driver inventory on 13 December

At 09:26 AEDT the M4 Air had returned to its saved kernel
`7.3.0-3ab95c81a636-48483219110.1-aurora-edge`. Each of the two
display audio controllers had a playback PCM, an enabled transmit
provider and reciprocal device tree links to the display processor.

| Controller | ALSA playback | SIO TX | Display endpoint |
| --- | --- | --- | --- |
| audio-controller-1 | Card 8, PCM 0 | 0x66 | dcp@286e00000 |
| audio-controller-2 | Card 9, PCM 0 | 0x68 | dcp@48ae00000 |

For each route the sound card and its DMA provider led to the following
loaded module build IDs. Both matched the [kernel package](https://github.com/aurora-silicon/linux/actions/runs/48483219110).

| Module | GNU build ID |
| --- | --- |
| appledrm | `b65741f9d22e7d62d0163efa3fa4b5f8f100ed6b` |
| apple-sio | `a5c42d1e47795ddee99759470e75e5a305849df6` |

The module and device tree archives matched their SHA-256 manifest
entries. The TX providers, channels and display endpoints matched
the packaged J713 device tree. All four external connectors reported
zero EDID bytes and both audio jacks were off. No playback or GNOME
selection took place on this visit. The playback result above applies
to the earlier kernel.
