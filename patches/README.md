# Patch maintenance

The stable kernel is built from the integrated Git tree. Keep changes under their normal kernel subsystem paths and record the origin and upstream state in the commit message.

To inspect or export the existing downstream layers, use their commit boundaries.

```bash
git show 25fd02b83
git show 8b5f3644f
git format-patch --stdout d92a8b718..8b5f3644f > /path/to/downstream-review.mbox
```

For mainline submissions, port one focused change at a time onto the relevant upstream tree and run the corresponding kernel checks before exporting it. DTS bindings, SoC clock fixes and device-specific changes should have separate reviewable commits. Record upstream references as patches are accepted. See the kernel's [submission guide](../Documentation/process/submitting-patches.rst).
