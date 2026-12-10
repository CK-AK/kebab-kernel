# Releases

The stable source baseline is Linux 6.18.65. The annotated tag `kebab-v6.18.65-display1` identifies the source and configuration used to rebuild the tested OnePlus 8T baseline. The stable kernel release stays `6.18.65-kebab-display1`. Historical upstream tags retain their upstream names and provenance.

`main` is the development line. Build candidates with `build/bundle development` so the BinderFS config and development module path are separate from stable. The development kernel release includes the source commit. Keep experimental device trees separate from the production DTB. Advance stable with a new tag after reviewing source changes, testing the bundle and updating DRIVER_STATUS.md. Preserve earlier tags for rollback. Change the next stable local version when changing the stable config or kernel/module interface.

## Prepare a bundle

1. Build from the intended commit or tag with the toolchain recorded for the release.
2. Verify the bundle's `SHA256SUMS`, inspect `build-manifest.json` and confirm module installation and the expected kernel release.
3. Test the bundled production DTB, Image and modules together on kebab. Record which downstream rootfs, firmware and boot packaging were used for each test.
4. Use the exact verified archive for downstream packages. Keep build archives, device firmware and initramfs outside source commits.

The CI workflow checks the production and experimental device trees on changes and builds the stable bundle for stable tags and on demand. A stable tag identifies the kernel baseline and package inputs. Record fresh boot and hardware results before claiming acceptance for a newly built archive or a different distribution.
