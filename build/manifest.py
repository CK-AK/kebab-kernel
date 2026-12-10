#!/usr/bin/env python3
"""Write the artifact manifest and check that installed modules match the Image release."""

import hashlib
import json
import subprocess
import sys
from pathlib import Path


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def command_version(command):
    return subprocess.check_output([command, "--version"], text=True).splitlines()[0]


def main():
    bundle, staging, config, revision, profile, release, epoch, compiler, linker = sys.argv[1:]
    bundle = Path(bundle)
    module_dir = Path(staging) / "lib" / "modules" / release
    modules = sorted(module_dir.rglob("*.ko"))
    if not modules:
        raise SystemExit(f"No modules installed under {module_dir}")

    for path in modules:
        vermagic = subprocess.check_output(["modinfo", "-F", "vermagic", path], text=True).split()
        if not vermagic or vermagic[0] != release:
            raise SystemExit(f"{path.relative_to(module_dir)} has unexpected vermagic: {vermagic}")

    manifest = {
        "schema_version": 1,
        "device": "oneplus-kebab",
        "architecture": "arm64",
        "source_commit": revision,
        "profile": profile,
        "kernel_release": release,
        "source_date_epoch": int(epoch),
        "toolchain": {"compiler": command_version(compiler), "linker": command_version(linker)},
        "input_config_sha256": sha256(Path(config)),
        "module_count": len(modules),
        "artifacts": {
            str(path.relative_to(bundle)): {"sha256": sha256(path), "bytes": path.stat().st_size}
            for path in sorted(bundle.rglob("*"))
            if path.is_file()
        },
    }
    (bundle / "build-manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
