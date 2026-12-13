# External HDCP configuration and connector properties · 13 December 2026

Silent, read-only observations on the saved Linux builds. For each row the config for the running release in /boot contained both `CONFIG_DRM_APPLE_HDCP=y` and `CONFIG_APPLE_SEP_HDCP_INTERFACE=y`. For each external DRM connector ID, libdrm reported both `Content Protection` and `HDCP Content Type`. Counts are logical connectors. Internal eDP is excluded.

| Board | Kernel | Aura Stage 1 | Aura Stage 2 | External connectors | Connected and enabled | Both properties |
|---|---|---|---|---|---|---|
| j616s | 7.3.0-421d31d215d7-49065431312.1-aurora-edge | b8c198bd | b8c198bdd3c1 | 3 DP, 1 HDMI | HDMI-A-1 | 4/4 |
| k114s | 7.3.0-487fee35a842-48919956020.1-aurora-edge | b8c198bd | b93a92cf49ae | 12 DP, 1 HDMI | None | 13/13 |
| j473 | 7.3.0-421d31d215d7-49065431312.1-aurora-edge | b8c198bd | b8c198bdd3c1 | 2 DP, 1 HDMI | DP-2, HDMI-A-1 | 3/3 |
| j713 | 7.3.0-3ab95c81a636-48483219110.1-aurora-edge | b8c198bd | b93a92cf49ae | 4 DP, 0 HDMI | None | 4/4 |
| j615 | 7.3.0-923daa93ee74-48721539396.1-aurora-edge | b8c198bd | b93a92cf49ae | 2 DP, 0 HDMI | None | 2/2 |
| j700 | 7.3.0-453da1d981f9-49044298859.1-aurora-edge | b8c198bd | b8c198bdd3c1 | 1 DP, 0 HDMI | None | 1/1 |
| j413 | 7.3.0-38bfb6b2bd37-48750247646.1-aurora-edge | b8c198bd | b93a92cf49ae | 2 DP, 0 HDMI | None | 2/2 |
| j316s | 7.3.0-8b06c2bae9f9-48687699427.1-aurora-edge | 409b7e15 | b93a92cf49ae | 6 DP, 1 HDMI | None | 7/7 |

All sampled external connectors reported Undesired (0) and Type 0 (0) at rest. The connected column describes display output only. No authentication request was made. This leaves the existing grades unchanged. Test Desired → Enabled for both types on a real HDCP 2.2 sink, then verify recovery after suspend and physical hotplug on each path. Repeat against the release builds.
