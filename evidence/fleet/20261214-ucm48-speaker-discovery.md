# Speaker PCM discovery · Five control-only checks

The [operator's matrix](https://github.com/aurora-silicon/alsa-ucm-conf-asahi/pull/48)
covers UCM a33ddba2ac44a19ac4b235614943dfc70d1c0ed5 and
Linux 7.3.0-735485e60c8c-49092825627.1-aurora-edge. Each check
queried the configuration through ALSA controls using a temporary
UCM directory. The operator reported no PCM opens, playback or
mixer sequence execution.

| Machine | Profile | Result |
| --- | --- | --- |
| J700 | Combined laptop | The ownership marker hid Speaker. Jack devices remained available. |
| J413 | Combined laptop | The same ownership and jack checks passed. |
| J473 | Mono desktop | Speaker stayed hidden with the marker and both jack devices remained. |
| J616s | Split laptop | The marker removed Speaker and the HiFi verb remained valid. |
| J713 | Split laptop | The marker removed Speaker and the HiFi verb remained valid. |

The legacy fixtures resolved the secondary playback device at index
one on all five machines. With that device absent, Speaker was omitted
or removed in all five. J616s and J713 also exercised the mono AOP
desktop configuration as a fixture.

All five observed devices happened to use index one. These results
cover discovery and omission. They do not demonstrate a renumbered
PCM on hardware, playback quality or a change in speaker protection.
