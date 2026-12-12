# K114s · audio socket recovery after a quick login

The [speakerguardd #393 author](https://github.com/aurora-silicon/speakerguardd/pull/393) applied the [021ee832067b53c3d860c8546961661ab145c33e](https://github.com/aurora-silicon/speakerguardd/commit/021ee832067b53c3d860c8546961661ab145c33e) patch over the installed `b9a33b4c` on Fedora 45 with kernel `7.3.0-58.fc45.aurora.aarch64` and SELinux enforcing.

The same user manager survived logout and login five seconds later. Handover stopped both PipeWire sockets. On return, the provisioner restored `pipewire-pulse.socket` and cleared the pending record. A client activated the PulseAudio compatibility service. GNOME volume controls and `pactl` reconnected automatically.

The author reported audible playback with protection granted, zero frames over capacity, zero trips, zero failed units and no AVC denials. The live run covers one returning user. Multiple users and other distributions remain untested on hardware in this report. No feature status changed.
