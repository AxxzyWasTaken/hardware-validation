# J316s · Debian updater probe handling

The [native aarch64 verification](https://github.com/aurora-silicon/debian-aurora/pull/84#issuecomment-7653348689) for Debian #84 at [5bd90e5e9e9f](https://github.com/aurora-silicon/debian-aurora/commit/5bd90e5e9e9f6f19e4dfecc467febf01838c3a56) ran on J316s with kernel `7.3.0-8b06c2bae9f9-48687699427.1-aurora-edge`. Both shell syntax checks passed, along with 7 vendor firmware name tests, 181 shared bootchain tests and 25 Debian bootchain tests. This includes coverage of probe waiting while the updater locks are held.

The reporter ran the checks in a temporary directory and left the live EFI system partition untouched. Failed unit counts were zero before and after. This covers the native test suite only. It does not establish a live boot or updater deployment.
