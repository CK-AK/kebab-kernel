# Driver status

The device observations below come from the OnePlus 8T tests on 2026-12-06. They describe the kernel and DTS exercised at the time. Each downstream installation still needs to supply compatible firmware and userspace for its own hardware test.

| Component | Recorded evidence |
| --- | --- |
| Boot | Slot B rebooted into `6.18.65-kebab-display1`. The installed boot image matched the partition readback. |
| Internal display | Samsung AMB655X DSI panel showed output at 1080 × 2400. |
| Touch | Synaptics S3908 enumerated as an input device. The archived touch-event capture is empty. |
| Wi-Fi | QCA6390 enumerated and scanned 23 access points after reboot. Wi-Fi operation was confirmed on the device. |
| USB-C external display | A temporary boot with the separate DP test DTB produced EDID and a visible external picture. Disconnect and reconnect were observed. |
| BinderFS | Enabled in the development config on 2026-12-09. Kernel compilation was verified. Device acceptance is pending. |
| GPU acceleration, Bluetooth, audio, cellular, camera, suspend and USB keyboard with DP | Device acceptance is pending for this baseline. |

For a new stable tag, capture the device model, Image and DTB hashes, module archive hash, kernel release, boot ID and relevant hardware results. Record each distribution with the bundle it actually booted. Cross-distribution package compatibility and device acceptance are separate checks.
