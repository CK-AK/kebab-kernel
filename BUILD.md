# Build the OnePlus 8T kernel

Use a disposable checkout on an x86-64 Linux host. The original source was built with AArch64 GCC 15.2.0 and GNU binutils 2.46. On Debian or Ubuntu install `build-essential gcc-aarch64-linux-gnu binutils-aarch64-linux-gnu bc bison flex libssl-dev libelf-dev pkg-config rsync`. Install `ccache` to reuse compiler output.

```bash
JOBS=8 kebab/build.sh
make ARCH=arm64 CROSS_COMPILE=aarch64-linux-gnu- LOCALVERSION= kernelrelease
make ARCH=arm64 CROSS_COMPILE=aarch64-linux-gnu- LOCALVERSION= \
    INSTALL_MOD_PATH="$PWD/staging" INSTALL_MOD_STRIP=1 modules_install
```

The full build produces `arch/arm64/boot/Image`, QCOM DTBs under `arch/arm64/boot/dts/qcom/` and the matching modules. `kebab/build.sh --dtbs-only` checks the production and DP test DTBs.

The tracked `.config` preserves the current source checkout, including BinderFS. To reproduce the configuration used on 2026-12-06, copy `configs/kebab-deployed.config` to `.config` in a fresh disposable checkout before starting the build. Both configs use the same kernel release string. Keep their modules and initramfs together with the corresponding Image. The script invokes Kbuild in the checkout because Kbuild rejects a source tree containing a root `.config` when using `O=`.

The standalone kernel build recovers the configuration and ABI used for the manual boot image. The original initramfs was generated on the phone using the matching rootfs. Rebuilding with another toolchain or different initramfs inputs can change the binary hashes.
