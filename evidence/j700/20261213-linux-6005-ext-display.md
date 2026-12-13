# J700 external DisplayPort trial (`linux#6005` / `#5998`) on 27.2

On 13 December 2026 at 18:09–18:11 AEDT, a guarded `aura-try` one-shot trial of `linux#6005` (`d757d35896f808`, kernel `7.3.0-n272dp2`, paired with persistent Stage 2 Aura `dev-b8c198bdd3c1`) verified native USB-C DP Alt Mode external display bring-up on the MacBook Neo (J700, T8140) running the macOS 27.2 stub (`os_fw=27.2`, `sys_fw=27.2`).

This is a pre-merge PR trial only; the promoted saved default (`453da1d981f9` + `dev-b8c198bdd3c1`) was cleanly restored afterward (`Enforcing`, 0 failed units, `next_entry` empty, trial unstaged). Promoted-release grades remain unchanged until `linux#6005` lands in promoted EDGE.

## Observed results (`7.3.0-n272dp2` on Plugable UD-ULTC4K DP Alt Mode)

| Check | Observed |
|---|---|
| External DCP services (`416e00000.dcp`) | `AFK[ep:23]: dispext-service`, `AFK[ep:24]: AppleDCPDPTXController` (ch 1 & 3), `AFK[ep:2c]: AppleDCPDPTXRemotePort` (ch 1, `DPTX0 caps: width=6144 total=600000000`), `AFK[ep:29]: DCPDPDevice`, `AFK[ep:2a]: DCPDP13Service`, `AFK[ep:2b]: dispext0:dcpav-video-interface-` & `dcpav-audio-interface-` |
| Failure counters | `unmatched_dispext_service=0`, `dptx_not_enabled=0`, kernel errors (`-p err`): `0` |
| DRM connector (`card1-DP-1`) | `status=connected`, `enabled=enabled`, `dpms=On`, `256`-byte valid EDID (`valid-blocks`), `34` advertised modes |
| Active CRTC snapshots (3/3) | `crtc=64`, `mode=1920x1080@180`, `clock_khz=414090`, `fb_planes=1` (10-bit digital out) |
| Internal panel (`card1-eDP-1`) | `status=connected`, `enabled=enabled`, `dpms=On`, `2408x1506` preserved |
| Display audio (`audio-controller-1`) | `av_service_connect: starting audio service, plugged:1`; ALSA `card 8: USBC [Apple USB-C DisplayPort]` enumerated (no audio playback in this trial) |
| HDCP endpoints | `HDCP: transmitter on SEP channel 7`, `ep:29` DP device, `ep:2d` HDCP interface, `AppleDCPDPTXHDCP1Controller` (ch 3) & `AppleDCPDPTXHDCP2Controller` (ch 5) started (no HDCP 2.2 negotiation toggle in this trial) |
| Restoration | Returned cleanly to saved `7.3.0-453da1d981f9-49044298859.1-aurora-edge` + `dev-b8c198bdd3c1`, `Enforcing`, 0 failed units |

## Remaining before flipping promoted board cells

- Merge `linux#6005` into `main` and promote the resulting EDGE kernel on J700, then re-verify `ext-display` (plus Ryan visual step 5), `display-audio` (silent/monitor-jack PCM), and `hdcp` (`Content Protection` negotiation on an HDCP 2.2 sink).
