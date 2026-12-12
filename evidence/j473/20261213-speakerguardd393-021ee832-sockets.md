# J473 · live user socket recovery

The [speakerguardd #393 hardware report](https://github.com/aurora-silicon/speakerguardd/pull/393#issuecomment-7654713618) covers [021ee832067b53c3d860c8546961661ab145c33e](https://github.com/aurora-silicon/speakerguardd/commit/021ee832067b53c3d860c8546961661ab145c33e) on J473 (T8112) with kernel `7.3.0-a83e69cc592b-48509991698.1-aurora-edge`. The provisioner SHA-256 was `8c718ad16050256007a37b306fcd08a17e71219d652a56c6066e15cd7cfd39ca`.

All 35 focused handover and refresh tests passed. The live user manager stopped the active PulseAudio compatibility socket. The provisioner recorded the socket, started it again and removed the pending record. Both PipeWire sockets were active afterward. The v2 service stayed active with SELinux enforcing and zero failed units.

This silent test used an isolated state directory and the live user bus. It did not exercise a full logout, login or playback. No feature status changed.
