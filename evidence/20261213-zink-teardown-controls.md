# Zink batch teardown and descriptor sizing

[Batch teardown #1382](https://github.com/aurora-silicon/mesa/pull/1382) at `fc32ab2f5b8f` reports no changes in a 12,618-case subset in default, rp and rpzap configurations on RTX 5070 and Radeon 680M. These runs did not induce a failed queue submission. The 2.0% faster 64×64 GPU-filled PBO upload reported on Radeon does not measure teardown after a failed submit.

[Buffer descriptor sizing #1450](https://github.com/aurora-silicon/mesa/pull/1450) at `1340406f3147` reports 1,395 focused cases passing on both branches without validation errors on Radeon 680M. The 12,618-case comparison was unchanged. The driver reported 16 bytes for each of the four sizes in both modes. A debug run selected the plain sizes with device robustBufferAccess disabled. The runs cannot distinguish different descriptor lengths.

These are contributor reports. The hashes identify the drafts reviewed. No Apple hardware result or grade change.
