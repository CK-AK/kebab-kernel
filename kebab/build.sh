#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
export ARCH=arm64
export CROSS_COMPILE="${CROSS_COMPILE:-aarch64-linux-gnu-}"
export KBUILD_BUILD_USER=armbian KBUILD_BUILD_HOST=kebab-display-fix
export KBUILD_BUILD_TIMESTAMP='Mon Nov 23 07:36:46 UTC 2026'

make_args=(LOCALVERSION=)
if command -v ccache >/dev/null; then
    make_args+=("CC=ccache ${CROSS_COMPILE}gcc")
fi

dtb_dir=qcom
make "${make_args[@]}" olddefconfig
if [[ "${1:-}" == --dtbs-only ]]; then
    make -j"${JOBS:-$(nproc)}" "${make_args[@]}" \
        "$dtb_dir/sm8250-oneplus-kebab.dtb" "$dtb_dir/sm8250-oneplus-kebab-dp-test.dtb"
else
    make -j"${JOBS:-$(nproc)}" "${make_args[@]}" \
        Image dtbs modules "$dtb_dir/sm8250-oneplus-kebab-dp-test.dtb"
fi
