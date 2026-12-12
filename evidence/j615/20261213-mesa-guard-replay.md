# M3 Air uniform DMA replay

On J615, Apple M3 G15G C0, Fedora 45, saved Linux `923daa93ee74`, Aura `dev-b93a92cf49ae`, I ran the original SPIR-V and both generated guards for [Mesa 1536](https://github.com/aurora-silicon/mesa/issues/1536). The [compute launch feature](20261213-mesa-compute-feature.md) was enabled on this boot.

| Borealis overlay | libvulkan_asahi.so SHA-256 |
| --- | --- |
| [9d04c26f98d9](https://github.com/aurora-silicon/cloud-build/actions/runs/47518488368) | `823fbd6ccda75baca0ddeacae82e424e63526fe394c18a493503114dc125d4a4` |
| [43155e812215](https://github.com/aurora-silicon/cloud-build/actions/runs/47513046726) | `dd4e6a89b38cde975df83e5a9e61a3b226eb080b88fb4cddbdfb1cf1beab067b` |

I selected each private overlay with VK_DRIVER_FILES and LD_LIBRARY_PATH, disabled the shader cache and ran the [checked fixture](https://gist.github.com/RyanTheTide/7036c98b484b3e5947c31b64784eefb2/fdfe389ec2e3b2380ec150f9bca5ecfdf1d4f0d0#file-replay-md) for each revision.

```sh
for mode in original biased balanced; do
    ASAHI_MESA_DEBUG=perf AGX_MESA_DEBUG=shaders,shaderdb timeout 18 python3 -B checked.py "$mode" "$ref"
done
```

The live uniform and storage limits were 65,536 and 4,294,967,295 bytes. The fixture used 16 bytes for the uniform and 262,144 for each storage buffer. All six diagnostics matched 32,768 expected output words and preserved 32,768 padding words each.

The [binary hashes](https://gist.github.com/RyanTheTide/7036c98b484b3e5947c31b64784eefb2/fdfe389ec2e3b2380ec150f9bca5ecfdf1d4f0d0#file-j615-replay-txt) match across revisions. The original and generated biased shaders yielded identical 112-byte main programs. The balanced shader produced a 132-byte main program. Every run retained the same 88-byte preamble with 11 instructions. This confirms functional equivalence for these inputs on this boot. The branch versus select timing question remains open.

No new GPU errors or denials appeared in the kernel journal. The saved boot and running kernel were unchanged, boot_success was 1, next_entry was empty, SELinux was Enforcing and no units failed. The overlays were removed after testing.

[Prior board receipt](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j615/20261213-mesa-compute-feature.md) · [Previous GPU notes](https://github.com/aurora-silicon/hardware-validation/blob/6acffd1dd93df43754ed2946114997395d51bf7a/status/j615.yml)
