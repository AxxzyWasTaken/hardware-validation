# J700 kernel and Stage 2 selection before update-aura release 15

The contributor to [Fedora #756](https://github.com/aurora-silicon/fedora-aurora/pull/756) reported the following observation from a stock J700.

- GRUB selected kernel release 58. Its image matched the installed copy, and the two packaged device trees matched at digest prefix `0a4ce271bf05`.
- The active Stage 2 still matched the committed 7.3.0+ CTXR image at `400a5e4145a5`. The release 58 candidate had been withdrawn before commit.

The [earlier release 58 boot](20261210-kernel-aurora-58-refresh.log) records the kernel version. The new observation distinguishes that kernel selection from the Stage 2 image.

The nine-entry replay in the PR used a simulated ESP and substitute kernel files on a PC. It does not establish a packaged installation or boot of update-aura release 15 at `8ddc69f6f6e0`. The release 59 tree, interrupted upgrade and fallback boot remain unverified here.
