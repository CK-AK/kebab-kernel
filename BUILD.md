# Build the OnePlus 8T kernel

A Linux build host needs Git, Bash, GNU make and coreutils, GNU tar, gzip, a host C compiler, AArch64 GCC and binutils, bc, bison, flex, OpenSSL and libelf development headers, Python 3.11 or later, and kmod (`modinfo` and `depmod`). ccache is optional. The historical kernel used AArch64 GCC 15.2.0 and GNU binutils 2.46. Use the same toolchain for builds you intend to compare.

```bash
JOBS=8 build/bundle stable /path/to/new-build-directory
JOBS=8 build/bundle development /path/to/another-new-build-directory
```

The builder archives the selected Git commit and compiles it with Kbuild in an isolated work directory. It selects `HEAD` by default and accepts `KERNEL_REF` for a local commit or tag. Use a new output directory outside the source checkout. Allow several GiB for the source, objects and modules. On an ARM64 host use `CROSS_COMPILE=` with a native toolchain. On a cross-build host the default prefix is `aarch64-linux-gnu-`.

The stable profile uses `configs/kebab-deployed.config`. The development profile uses the tracked `.config`, enables the configuration's BinderFS setting and appends `-dev.<commit>` to the configured local version. Both configs remain complete files. The builder records the input configuration hash and exports the effective post-Kconfig configuration.

## Outputs and distribution integration

| File | Use |
| --- | --- |
| `Image.gz` | ARM64 Linux Image, gzip-compressed. Decompress if the downstream boot format expects a raw Image. |
| `sm8250-oneplus-kebab.dtb` | Production kebab device tree. |
| `experimental/sm8250-oneplus-kebab-dp-test.dtb` | DP experiment, available in development bundles. |
| `modules-<kernel-release>.tar.gz` | Root-relative installation tree under `lib/modules/<kernel-release>/`. |
| `kernel.config` | Effective Kconfig used to build the bundle. |
| `build-manifest.json` and `SHA256SUMS` | Source commit, profile, compiler and linker, ABI, module count and artifact hashes. |

The top-level `kebab-<kernel-release>.tar.gz` contains the bundle. Extract it and run `sha256sum -c SHA256SUMS` before packaging. Extract the inner modules archive into an offline target root using the distribution's packaging workflow. For merged-/usr images, use the downstream package's `usr/lib/modules` layout if required. Run the target's module dependency and initramfs steps and use the corresponding Image and DTB in its boot package. The builder validates each installed module's release via vermagic. Use the manifest and checksums as the build identity, even when two builds report the same stable release.

The production DTB is appended or packaged by the downstream boot tooling. The supported kebab bundle has no separate DTBO input. The experimental DP file is a complete DTB. An Android DTBO partition with device-specific overlay table metadata belongs to the downstream boot/recovery workflow.

The builder uses the source commit's timestamp by default, with `SOURCE_DATE_EPOCH` as an override. Kernel build identity and archive ordering, owner, and time are normalized. A new bundle can differ from the historical binary because the historical build used incremental build metadata. Toolchain changes can affect the effective config and binary hashes.

## Device tree development

`kebab/build.sh --dtbs-only` remains available for quick checks of both DTS files in a disposable working checkout. For release artifacts, use `build/bundle`.
