# J773g dock teardown history

The contributor to [Linux #5961](https://github.com/aurora-silicon/linux/pull/5961) found 28 failed teardowns followed by DP IN 1 waiting in saved J773g boot history. None recorded the specific failed final clock stop needed to confirm the retry path. The history does not identify the cause of those waits.

The draft at `539554715977` adds diagnostics on top of [#5944](https://github.com/aurora-silicon/linux/pull/5944). The contributor checked the object build and a reader with synthetic sequences. There is no hardware result for the new diagnostics at this revision. The earlier [stock connector observation](20261213-j773g-display-pipeline.md) addresses a separate part of the display path.

A return from the stop retry alone cannot confirm a new clock start or active scanout. Release grades remain unchanged.
