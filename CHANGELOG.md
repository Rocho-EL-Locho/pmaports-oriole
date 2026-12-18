# Changelog

## 1.1.0 (2026-12-18)

- libcamera r51: built from the tag v0.7.2-r50 of [libcamera-gs101](https://github.com/Rocho-EL-Locho/libcamera-gs101)
  instead of 46 patch files; same code. Checked on the phone: all three cameras deliver frames.

## 1.0.0 (2026-12-18)

- First release: recipes of the device package, the kernel (built from the tags of linux-gs101, bcmdhd-gs101 and
  cpif-gs101), the oriole services and the six forks (libcamera, mesa, gst-plugins-base, gnome-settings-daemon,
  phosh, networkmanager), as used on the phone on 2026-12-18.
- Comments, patch descriptions and patch file names are English; our patches carry the project's anonymous author.
- Not included: Google's files (firmware, `oriole-*-android`) and the three camera tuning files of the libcamera fork
  that are derived from Google's tuning.
