# Changelog

## 1.3.1 (2026-12-18)

- Update watcher: talks to the GitHub API directly with a token from `~/.config/oriole-update-watch/github-token`
  (or `$GITHUB_TOKEN`), so it runs on a server without `gh`.

## 1.3.0 (2026-12-18)

- Update watcher `tools/update-watch.py` with a daily systemd timer: reports newer Linux stable releases, libcamera
  releases, newer Alpine/postmarketOS versions of the forks and KWin changes, and opens an issue per finding.

## 1.2.0 (2026-12-18)

- Dropped the phosh and gnome-settings-daemon forks. They only matter for the Phosh fallback session; the phone now
  uses phosh 0.59 from postmarketOS and gnome-settings-daemon 51.1 from Alpine and gets their updates again. In Phosh,
  logind waits up to 5 s after a background wake-up again, and the display may briefly turn on after one.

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
