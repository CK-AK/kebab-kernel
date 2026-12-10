# kebab-kernel

A shared ARM64 Linux kernel for OnePlus 8T (kebab), based on Linux stable **6.18.65**. Arch Linux ARM, Debian ARM64, Ubuntu ARM64 and Armbian can consume the same kernel bundle. Each distribution supplies its own root filesystem, firmware and initramfs and handles device-specific boot packaging.

Device trees live in `arch/arm64/boot/dts/qcom/` and drivers in their usual kernel subsystems. The maintained configurations select the tested device features. The standalone builder uses Linux Kbuild and a GNU AArch64 toolchain. The long-term goal is to upstream device support by subsystem.

```bash
git switch --detach kebab-v6.18.65-display1
JOBS=8 build/bundle stable /path/to/new-build-directory
```

The stable bundle includes `Image.gz`, the production DTB, a modules archive, the effective kernel configuration, a build manifest and checksums. Install the Image and modules from the **same** bundle. Maintainers can use the development profile to test BinderFS and the separate DP device tree.

- [BUILD.md](BUILD.md) covers standalone builds and artifact integration.
- [SOURCE.md](SOURCE.md) records the upstream base and the downstream layers.
- [DRIVER_STATUS.md](DRIVER_STATUS.md) tracks device evidence.
- [RELEASE.md](RELEASE.md) describes the stable tag and development workflow.
- [patches/README.md](patches/README.md) describes patch exports and mainline submissions.
