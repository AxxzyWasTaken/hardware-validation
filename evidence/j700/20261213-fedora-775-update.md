# J700 Fedora 45 package update on 13 December 2026

The package transaction completed on Linux `7.3.0-453da1d981f9-49044298859.1-aurora-edge` with Stage 2 `dev-b8c198bdd3c1`. DNF reported 322 upgrades, 28 installations and six skipped candidates. No system units had failed after the transaction.

The installed GStreamer Qt 6 plugin remained at `1.28.9-1.fc45.aurora3` and Qt GUI at `6.11.2-3.fc45`. The plugin required `Qt_6.11_PRIVATE_API`, preventing the move to Qt GUI 6.12.1 in this transaction. The [Fedora 45 testing index](https://aurorasilicon.org/fedora-aurora/45/testing/aarch64/repodata/repomd.xml) checked at 22:08 AEDT had the same plugin and requirement. The repository signature and compressed and uncompressed primary metadata checksums verified. The index SHA-256 was `bfbcaf231a810f2d58bf68878a703f1893f27d476f2ffe30471b24454af34ba4`.

[Fedora #775](https://github.com/aurora-silicon/fedora-aurora/pull/775) rebuilds the affected packages. This observation covers the earlier signed packages. Delivery of the rebuilt packages and a successful Qt 6.12 transaction remain unverified.
