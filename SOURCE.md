# Source provenance

| Layer | Commit | Contents |
| --- | --- | --- |
| Linux stable snapshot | `d92a8b718` | Linux stable 6.18.65 baseline |
| Downstream SM8250 baseline | `25fd02b83` | Armbian-origin tracked diff plus SM8250 source additions |
| Tested kebab source | `8b5f3644f` | Local display, touch and Wi-Fi adaptations, DP test DTS, and complete configs |

The downstream code is integrated into the kernel source. Kbuild compiles it directly on all supported build hosts. No patch application step forms part of the standalone build.

- Linux stable tag `v6.18.65`, upstream commit `4700e3adf3b24b39dd4929e9c6d62811ba3ccea8` from [Greg Kroah-Hartman's stable mirror](https://github.com/gregkh/linux).
- The original local reconstruction started from stable 6.18.50 at `7cfc41f8e80f11ffa8382ed1a505154ceffb79c7`. The version upgrade reversed the stable 6.18.50 patch and applied the stable 6.18.65 patch. This migration uses the published 6.18.65 tree directly.
- The first downstream commit applies the recorded Armbian SM8250 tracked diff to that baseline and includes its remaining source additions. The second preserves the local tree byte-for-byte for the downstream source paths, including the mixed-origin kebab DTS and AMB655X driver. These commits already contain the changes needed to build. The historical Armbian patch series is provenance only.
- The kebab DTS restores panel AVDD pinctrl on GPIO65 and uses active-high enable on GPIO61. The display port uses the DSI multi-context API, two DSC slices per packet and a standards-based PPS packet. The display clock changes restore SM8250 pclk0 parent behavior from the older working kernel. The Synaptics S3908 source is adapted from the Armbian 6.12 patch. The QCA6390 board power and PCI nodes came from a known-good kebab DTB.
- The DP test DTS carries a separate Type-C/DP graph, PM8150B TCPM and FSA4480 switch configuration. OnePlus 8/instantnoodle provided reference material. Its DTS remains a separate downstream board file.
- BinderFS was enabled on 2026-12-09. That build reached Image and DTB generation. The preserved deployed configuration differs by the BinderFS option.

The local `upstream-based` branch retains the real stable tag and fetched upstream ancestry. The public branch starts with a snapshot of upstream tree `53a2b12381fe5a8b0909bc2a44bc69d2ac715c98`, excluding two upstream self-test key fixtures under `tools/testing/selftests/`. The empty GitHub repository rejected the shallow history. The snapshot preserves the versioned kernel source and the downstream commit boundaries. Use the upstream tag to obtain the original history or the two self-test fixtures for those test suites.
