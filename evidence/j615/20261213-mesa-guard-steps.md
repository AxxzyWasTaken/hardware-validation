# J615 compute readback after every submission

On 2026-12-13 the M3 Air (G15G) ran the [Mesa 1536](https://github.com/aurora-silicon/mesa/issues/1536) shaders on saved Linux `7.3.0-923daa93ee74-48721539396.1-aurora-edge` with Aura `dev-b93a92cf49ae`. The compute launch feature was set. This supplements the [fixed-limit run](20261213-mesa-guard-replay.md) with changing uniform values. It measures correctness only.

The [reproduction steps and expected digests](https://gist.github.com/RyanTheTide/7036c98b484b3e5947c31b64784eefb2/fce0513ea04bd8c65c2e79c512a59efa27812807#file-steps-md) use the same two process-local Borealis overlays and library hashes as the fixed-limit run. Each overlay ran biased, balanced and original in fresh processes. The shader cache was disabled. Each process reused one command buffer for 24 submissions. Only the signed limit changed within the 16-byte uniform descriptor. The destination was filled anew before each submission.

| Overlay | Submissions passed | Result words checked | Padding words checked |
| --- | ---: | ---: | ---: |
| [9d04c26f98d9](https://github.com/aurora-silicon/cloud-build/actions/runs/47518488368) | 72/72 | 2,359,296 | 2,359,296 |
| [43155e812215](https://github.com/aurora-silicon/cloud-build/actions/runs/47513046726) | 72/72 | 2,359,296 | 2,359,296 |

Every readback preserved the source and uniform regions. A separate calculation of each invocation's signed guard and XOR result matched every per-step hash and all six aggregate hashes. At limit 951 all modules agreed. At 16,385 the balanced result first differed from the other two at word 16,512 as expected.

The compiler's binary records were identical across revisions for each module. Original and biased had 112-byte main programs and balanced had 132 bytes. All six had 88-byte preambles. This board therefore cannot resolve the pending comparison on a compute path without a preamble.

The temporary overlays were removed. The saved entry and kernel were unchanged, boot success was set, the next entry was empty, SELinux stayed enforcing and there were no failed units. No GPU errors or denials appeared in the kernel log during the test. The default driver validation remains unchanged.
