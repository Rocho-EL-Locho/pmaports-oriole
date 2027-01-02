# Changelog

## Unreleased

- The update watcher names published packages that need a rebuild: a library they were built with is no longer in any of the
  repositories, as with `mesa` 26.3.3-r100 and libdisplay-info 0.4. If a repository cannot be read, this check is left out.

## 1.32.0 (2026-12-31)

What was tried on the phone is said with each entry, everything else only ran on a PC.

- `linux-postmarketos-gs101` 7.3.11-r340 (linux-gs101 v7.3.11-r340): NFC. Together with it:
  - New fork `neard` 0.20-r100: no longer uses freed memory when a tag is taken away while it is read (482 invalid accesses under
    valgrind before, none now), and says that a tag is written only when it is. Alpine's build can crash there, `oriole-system`
    refuses it.
  - `oriole-system` 1.13.0: `oriole-nfc` shows links and Wi-Fi access data of tags.
  - Tried on the phone with a bank card: found every time, also after sleep and next to camera and flashlight. **Reading and writing
    NTAG tags and the power use over a longer sleep are not tried yet.**
- `oriole-system` 1.13.0 also stays awake with a dark display while something plays, and Firefox prefers the hardware encoder for
  internet calls. **Neither is tried on the phone yet.**
- `plasma-mobile-back-gesture` 1.0.0-r1: rebuilt for KWin 6.8.4-r5. Without it the back gesture and taps at the edge of the screen get
  lost after the update of KWin. Tried on the phone.
- New fork `plasma-mobile` 6.8.4-r102 (three patches, one of them from KDE's master branch): swipes on the home screen no longer get
  lost. After going home from the widget list the home screen ignored every swipe until `plasmashell` was restarted; a quick swipe
  down did not close the app drawer; a quick, slightly slanted swipe up did not open it; after a touch was taken away (screen off,
  gesture) the next tap was swallowed. Tried on the phone.
- Pressing the power key twice opens the camera without locking the phone first, as on Android. Tried on the phone. Needs both:
  - `powerdevil` 6.8.4-r103: the power key locks 400 ms after it is released, and the lock can be dropped until then
    (`keepUnlocked()` on the bus). The energy settings show the active power profile, they showed "Power Save" if none was configured
    (this part is not tried on the phone yet).
  - `oriole-plasma` 1.4.0 with the new `oriole-gestures`. Also new there and **not tried on the phone yet**: turning the ringing phone
    over ends the ringtone, `oriole-apps` (one set of apps), `oriole-dav` (contacts and calendars from a server).
- Tap to focus and expose in the camera. Needs `libcamera` r57 (libcamera-gs101 v0.8.0-r57), `plasma-camera` 26.08.3-r105 and, for the
  exposure, `oriole-camera` 1.2.0 with a rebuilt exposure service in `oriole-camera-android`. Focus with the main camera is tried on the
  phone, **exposure, front camera and video are not**.
- `libcamera` r57 also avoids bands under lamps that flicker with the mains. **Not tried under a real lamp yet.**
- `oriole-sensors` 1.1.1: `oriole-gestures` can ask how the phone lies, for the ringtone. **Not tried on the phone yet.** (There is still
  no compass: ours never showed a heading on the phone and was taken out again.)
- `plasma-nm` 6.8.4-r101: the hotspot settings say what a password needs, and the hotspot works while Wi-Fi is switched off, as on
  Android. The latter is tried on the phone.
- `oriole-audio` 1.0.1-r1 depends on the PulseAudio variant of `postmarketos-base-ui`. New installations got PipeWire since
  2026-12-22, but our audio profile, the speaker tuning and the sound of calls are made for PulseAudio only.
- `mesa` 26.3.3-r101: rebuilt for libdisplay-info 0.4; with r100 the Vulkan drivers (`mesa-vulkan-*`) kept a system from updating.
  Runs on the phone, Firefox and the camera look as before.

## 1.31.0 (2026-12-25)

- New fork `plasma-nm` 6.8.4-r100: `plasmashell` no longer crashes when the WiFi hotspot is switched off. NetworkManager removes
  the connection of the hotspot first, and plasma-nm then asked the removed connection for its mode. Tried on the phone:
  hotspot off eight times without a crash, before it crashed every time.
- `oriole-system` 1.12.0: `rtkit-daemon` no longer dies after a few days with many suspends.

## 1.30.0 (2026-12-24)

- `linux-postmarketos-gs101` 7.3.11-r339 (linux-gs101 v7.3.11-r339): Linux 7.3.11. The battery model also starts when the boot
  waits longer than a minute for the PIN.
- `mesa` 26.3.3-r100: follows Alpine, our patch is unchanged.
- `tools/refresh-fork.py` reads recipes with busybox ash or bash. With dash as `sh`, as on Debian, it failed at the recipe of mesa.

## 1.29.0 (2026-12-24)

- `linux-postmarketos-gs101` 7.3.10-r338 (linux-gs101 v7.3.10-r338, bcmdhd-gs101 1.4): GPU level like Android (498 instead of
  848 MHz with the camera open), the GPU imports the raw frames of the camera, no `aware_nmi0` interface.
- WiFi hotspot from the button of Plasma Mobile, next to a WiFi connection or over mobile data, with WPA2 and WPA3. Tried with a
  second phone. WiFi has to be switched on, but not connected. Needs all of these:
  - `networkmanager` r104: opens the hotspot with RSN and CCMP only (it also offered WPA1 and TKIP, and every client left during
    the handshake), and a hotspot can start on a WiFi device that is unmanaged otherwise.
  - `oriole-system` 1.11.0: `wlan1` serves the hotspot, no sleep while it runs, off after 10 minutes without a device.
  - `oriole-modem` 1.3.0: the firewall lets devices of the hotspot use mobile data, and only those.
- `powerdevil` r101: switch for a charge limit of 80 % in the energy settings of phones.
- `libcamera` r56 (libcamera-gs101 v0.8.0-r56) and `plasma-camera` r104: small view finder, photos in the full size on demand;
  the GPU needs 1.0 instead of 2.3 W with the camera open. The autofocus follows after a pan in about 0.25 s. 16:9 videos show
  the middle of the picture. The flash button has symbols for off, auto and on.

## 1.28.0 (2026-12-24)

- `linux-postmarketos-gs101` 7.3.10-r337 (linux-gs101 v7.3.10-r337, bcmdhd-gs101 1.3): image stabilizer and flash of the main
  camera, charge limit, slower charging and slower CPU and GPU when the case is hot, driver for the wireless charging receiver
  (only watches for now), video plane (off by default).
- `libcamera` r55 (libcamera-gs101 v0.8.0-r55): stabilizer and flash. The flash needs a tuning file with a section `Flash:`
  (`oriole-camera-android` r3, not redistributable).
- `oriole-system` 1.10.0: the charge limit stays after a restart.
- `plasma-camera` r103: photos with flash (off, on, or only in dark scenes; main camera, needs libcamera r55). The camera
  switches off five seconds after the app went to the background or behind the lock screen and on again when it is back,
  before it kept heating up the phone. Photos without flash wait up to 1.5 seconds for the autofocus.

## 1.27.1 (2026-12-22)

- `oriole-plasma`: shorter `pkgdesc`, abuild refused to build the recipe of 1.27.0.

## 1.27.0 (2026-12-22)

- `oriole-plasma` 1.3.0: alarms and timers of KClock ring to the end. Before, the phone went back to sleep 31 s after an alarm had
  woken it. They also ring on a muted phone, like on Android. New dependencies `py3-gobject3`, `libkscreen`, `pulseaudio-utils`.

## 1.26.1 (2026-12-22)

- The update watcher tries a failed pull request again on every run and comments on the issue once it worked; so far the
  version counted as reported and nothing happened any more. A connection error stops only the finding it hits, and a
  branch that was pushed without a pull request is used on the next run. The state is written after every finding.
  Pull requests from other people's forks are no longer taken for our own.

## 1.26.0 (2026-12-22)

- `oriole-modem` 1.2.0: warning messages (cell broadcast, DE-Alert) with tone, vibration and screen on under Plasma Mobile, by Android's
  rules for each level. The modem takes the channels, a real warning was not received yet. New dependency `pulseaudio-utils`.

## 1.25.1 (2026-12-22)

- `linux-postmarketos-gs101` r336: same code as r335 (linux-gs101 v7.3.10-r335). The kernel no longer contains the name of the
  machine that built it (`KBUILD_BUILD_USER`, `KBUILD_BUILD_HOST`), and it cannot be installed together with `oriole-system`
  older than 1.5.0, which would rename `wlan0`.

## 1.25.0 (2026-12-22)

- `oriole-system` 1.9.0: `oriole-upgrade --rollback` really puts back the packages an upgrade replaced. It works for upgrades
  made with 1.9.0 or newer.

## 1.24.0 (2026-12-22)

- `linux-postmarketos-gs101` 7.3.10-r335 (linux-gs101 v7.3.10-r335): Bluetooth runs at 4 Mbaud like on Android. Switching it
  on takes about 2.0 instead of 2.4 s; the throughput stays the same, the radio link limits it.

## 1.23.1 (2026-12-22)

- `oriole-audio` 1.0.1: on a freshly installed system the speakers get their factory calibration and Android's gain
  again (they were about 6.5 dB too quiet). New dependency `e2fsprogs-extra`.

## 1.23.0 (2026-12-22)

- `linux-postmarketos-gs101` 7.3.10-r334 (linux-gs101 v7.3.10-r334): Linux 7.3.10; the bootloader no longer reports the
  boot reason `reboot,uvlo,pmic,if` every time; memory clock at start and reboot like Android, for which `clk-acpm` is
  now built in (`CONFIG_EXYNOS_ACPM_CLK=y`).
- `oriole-system` 1.8.0: saves the bootloader's log of each boot; `oriole-upgrade` rejects unknown options.

## 1.22.1 (2026-12-22)

- `linux-postmarketos-gs101` r332 (linux-gs101 v7.3.9-r332): videos played in a loop no longer freeze, and the video
  codec chooses its clocks like Android.

## 1.22.0 (2026-12-22)

- `linux-postmarketos-gs101` r331 (linux-gs101 v7.3.9-r331): driver for the video codec (`CONFIG_VIDEO_GS101_MFC`).
  It decodes and encodes H.264, HEVC, VP8 and VP9 in hardware. bcmdhd-gs101 1.2: WPA3 works. The compiler clears stack
  variables (`CONFIG_INIT_STACK_ALL_ZERO`), like in Android's kernel; Google's drivers were only ever used that way.
- New fork `ffmpeg` 9.1-r107 (Alpine community): the V4L2 decoders pass their frames as DMA-BUF (`AV_PIX_FMT_DRM_PRIME`)
  and can seek. Firefox and mpv need that to use the video codec. The V4L2 encoders name their pixel formats, Qt
  ignores them otherwise; they work with narrow pictures and no longer stop when the muxer waits for sound.
- New fork `plasma-camera` 26.08.3-r102 (Alpine community): video recording works. It took frames in the full sensor
  size, gave several frames the same time and left files that no player opened. It now records 1080p with the hardware
  encoder, 30 frames/s by default, with the right orientation and complete AAC sound (Qt's recording buffer was too
  small, about one video in four lost some).
- The update watcher also follows both new forks.
- `device-google-oriole` r74 depends on `firmware-google-oriole-video`, the firmware of the codec. It is private like
  the other firmware packages, build it with oriole-android-parts 1.3.0.
- `oriole-system` 1.7.0 (Firefox defaults for hardware decoding), `oriole-camera` 1.1.0 (Snapshot records with the
  hardware encoder).

## 1.21.0 (2026-12-20)

- `kdeconnect` fork 26.08.3-r101: before system sleep KDE Connect closes its links to devices it is not paired with.
  Their TCP keepalives (every 30 s) woke the sleeping phone; paired devices keep their links. Patch 0001 now describes
  what upstream actually does on sleep (stop discovery, announce again on resume).
- `oriole-system` 1.6.0 (Wi-Fi stays connected across sleep), `oriole-modem` 1.1.0 (fast dormancy like Android).

## 1.20.0 (2026-12-20)

- New fork `kdeconnect` 26.08.3-r100 (Alpine community): KDE Connect keeps its links across system sleep and only
  closes them on shutdown. Before, it closed and reopened all links on every suspend and resume and broadcast its
  identity again; on a phone that sleeps every few seconds the answers of the other devices (and their ICMP
  "reassembly time exceeded" for the fragmented broadcast) woke it up again and again.
- `oriole-plasma` 1.2.0: firewall rule for KDE Connect and mDNS on Wi-Fi. The postmarketOS firewall drops everything
  else, so paired devices never got an answer and kept retrying, each attempt waking the phone.
- The update watcher also follows the new fork.

## 1.19.1 (2026-12-20)

- `powerdevil` fork: OpenMP values for CMake in the recipe. In our cross build CMake's OpenMP test fails, and Kirigami's
  CMake config needs OpenMP; the 1.19.0 recipe did not build.

## 1.19.0 (2026-12-20)

- New fork `powerdevil` 6.8.4-r100 (Alpine community): the display stays off when a suspend was aborted before the
  system slept (no wakeup source counted), and the resume counts as a dark wakeup, like Android. Before, every aborted
  suspend turned the display on; on mains power it then stayed on for 10 minutes and the phone did not sleep.
- The update watcher also follows the new fork.

## 1.18.0 (2026-12-20)

- `networkmanager` fork r103: while a device stays up across suspend (keep-on-suspend or Wake-on-WLAN), the global
  state stays as it is instead of ASLEEP, like Android. Before, every resume looked like a new network to applications:
  KDE Connect announced itself again, its peers reconnected and woke the phone every few seconds.
- `tools/refresh-fork.py`: for the same upstream version pkgrel never drops below the fork's own (a local patch change
  raises it above upstream + 100).

## 1.17.0 (2026-12-20)

- `linux-postmarketos-gs101` r330 with bcmdhd-gs101 1.1 and cpif-gs101 1.1: the Wi-Fi and modem interfaces hang below
  their device in sysfs, so PowerDevil recognises their wake-ups as network wake-ups and keeps the display off.
- `oriole-system` 1.5.0: a `.link` file keeps the interface names (`wlan0`, `rmnet*`). Install it before kernel r330.

## 1.16.2 (2026-12-20)

- `linux-postmarketos-gs101` r329 from linux-gs101 `v7.3.9-r329`: the memory frequency driver keeps looking for the
  ACPM clock after the first minute. With an encrypted root the PIN delays clk-acpm, and the DRAM stayed at its boot
  frequency (about 47 mW more in deep sleep).

## 1.16.1 (2026-12-19)

- `oriole-fde` 0.1.3: throttle times of the Titan M2 as 64-bit values (from the 16th failed attempt the wait no longer
  fits into 32 bits), long waits shown in minutes, hours or days, `oriole-weaver timeout SLOT`.

## 1.16.0 (2026-12-19)

- `oriole-system` 1.4.0: a rebuilt initramfs (new mkinitfs hook, kernel command line) now also reaches the phone through
  the inactive A/B slot, not only a new kernel.

## 1.15.5 (2026-12-19)

- `oriole-fde` 0.1.2: a PIN is 4 to 16 digits; any other input is only tried as the recovery passphrase, so typing it
  no longer counts as a failed attempt on the Weaver slot of the PIN.

## 1.15.4 (2026-12-19)

- `linux-postmarketos-gs101` r328: rebuild of the unchanged source `v7.3.9-r327`. It gives the phone a new kernel
  release (own module folder) to check a kernel update through the A/B slots on an encrypted root.

## 1.15.3 (2026-12-19)

- `oriole-modem` 1.0.1: replays the journal of the `persist` working copy before the read-only mount, so the modem
  also starts when the template was taken from a `persist` partition that had not been unmounted cleanly.

## 1.15.2 (2026-12-19)

- `oriole-fde` 0.1.1: `cryptsetup` stand-in for the initramfs, so that the postmarketOS init switches to
  `/dev/mapper/root` after the hook opened it; the root must not be listed in `/etc/crypttab`.

## 1.15.1 (2026-12-19)

- `oriole-fingerprint` r1 and `oriole-modem` r1: declare the files they take over from other packages
  (`replaces`), so that a fresh install does not stop with "trying to overwrite": `oriole-fingerprint` owns
  `/etc/pam.d/kde-fingerprint` (kscreenlocker) and the modified lock screen `BottomIconIndicator.qml` (plasma-mobile),
  `oriole-modem` owns the D-Bus activation file `org.mobian_project.CallAudio.service` (callaudiod). Found by
  installing all packages into a new image.

## 1.15.0 (2026-12-19)

- New package `oriole-fde` 0.1.0 (from [oriole-fde](https://github.com/Rocho-EL-Locho/oriole-fde)): disk encryption
  like Android. The root partition is a LUKS2 container whose data goes through the UFS inline crypto engine; the PIN
  is protected by Weaver in the Titan M2. Its mkinitfs hook unlocks the root with unl0kr before postmarketOS would try
  `cryptsetup open`, and shows the charging display when the phone was powered off on the cable. Without such a
  container nothing changes. Needs kernel r327 or later.

## 1.14.0 (2026-12-19)

- Kernel r327 (linux-gs101 v7.3.9-r327): `/dev/gsc0` for the Titan M2 security chip, and the UFS inline crypto engine
  (FMP) is enabled: `BLK_INLINE_ENCRYPTION` (with the software fallback), `SCSI_UFS_CRYPTO` and `DM_INLINECRYPT`.
  Nothing uses it yet; it is the base for disk encryption with the PIN protected by the Titan M2 (Weaver), like
  Android. Checked on a Pixel 6: FMP and dm-crypt give identical data, also after deep sleep; FMP writes about 2x
  and reads about 2x faster than dm-crypt, without CPU load.

## 1.13.0 (2026-12-19)

- New fork `qt6-qtsvg` 6.12.1-r100: QtSvg does not support `<clipPath>` and drew the content of such unsupported
  elements as normal shapes. Recent GNOME app icons (Snapshot, Loupe, Decibels, Phosh mobile settings, many Adwaita
  icons) keep a `<clipPath>` with a plain rectangle outside of `<defs>`, which showed as a black square in Plasma.
  The patch skips the whole subtree of an unknown element, except `<a>`. Checked with 3007 icons: only the 30 affected
  icons change, all of them to the correct image. The update watcher follows the fork; Alpine's next Qt release
  replaces it until the fork is regenerated.

## 1.12.0 (2026-12-19)

- libcamera r54: libcamera 0.8.0 with our patches (libcamera-gs101 v0.8.0-r54). The software ISP IPA is called
  `softisp` since 0.8.0, so the generic tuning files go to `/usr/share/libcamera/ipa/softisp/`. The tuning files of
  the three Pixel 6 cameras come from `oriole-camera-android` r2 (oriole-android-parts 1.2.0), which installs them
  there as well; with the older `oriole-camera-android` the cameras run without their tuning.
- Checked on the phone: all three cameras stream with `cam` (auto exposure, white balance, autofocus of the main camera),
  PipeWire lists them through the rebuilt `pipewire-spa-libcamera`, the front camera gives the same image as with r53.

## 1.11.1 (2026-12-18)

- oriole-plasma: shorter `pkgdesc` (abuild refuses more than 128 characters, 1.11.0 did not build).

## 1.11.0 (2026-12-18)

- oriole-plasma 1.1.0: one PIN prompt after a login at the greeter (`oriole-lock-on-login` sets `LockOnStart=false`
  for the user when greetd opened the session without automatic login); now depends on `kconfig` for `kwriteconfig6`.

## 1.10.0 (2026-12-18)

- `tools/publish-repo.py`: builds the public apk repository [oriole-packages](https://github.com/Rocho-EL-Locho/oriole-packages)
  (re-signs the packages with the repository key, signed index, refuses packages with Google's files).

## 1.9.0 (2026-12-18)

- Kernel r326 (linux-gs101 v7.3.9-r326): writable UFS boot LU for A/B switching from Linux; the package saves the
  modules of the running kernel before an upgrade (`pre-upgrade`) and a trigger tries to put them back.
- oriole-system 1.3.0: `oriole-kernel-update` switches the slot like Android (devinfo plus boot LU) and puts back the
  modules of the running kernel. Kernel updates go through `oriole-upgrade`, which calls it.
- Checked on the phone: kernel written into the other slot, switched from Linux without fastboot, the old kernel in the
  other slot still boots with its kept modules.

## 1.8.0 (2026-12-18)

- Kernel r325 (same code as tag v7.3.9-r324): every build has its own module folder (`7.3.9-gs101-r325`), and the
  package keeps the modules of the running kernel when it is upgraded, so a kernel in the other A/B slot can fall back.
- oriole-system 1.2.0 with `oriole-kernel-update` (kernel updates through the A/B slots).

## 1.7.0 (2026-12-18)

- libcamera r53: without the three tuning files of the Pixel 6 cameras, which are derived from Google's camera tuning;
  the private package `oriole-camera-android` installs them now. libcamera can be shared in a public repository.

## 1.6.0 (2026-12-18)

- oriole-system 1.1.0: new `oriole-upgrade` for safe system upgrades.

## 1.5.0 (2026-12-18)

- libcamera r52: new subpackage `pipewire-spa-libcamera`, PipeWire's libcamera plugin built against our libcamera.
  postmarketOS ships that package only as an empty placeholder and Alpine's is built against Alpine's libcamera 0.8,
  so since an upgrade on 2026-12-14 PipeWire had no camera support and Snapshot found no camera.
- Update watcher: reports a new PipeWire version, because the plugin is built from PipeWire's source.

## 1.4.0 (2026-12-18)

- Forks follow upstream: `tools/refresh-fork.py` regenerates a fork from the current upstream recipe plus our changes
  (`fork.conf`, `fork.diff`), pkgrel = upstream + 100.
- mesa 26.3.2-r100 (was 26.2.4-r101; the Mali-G78 patch refreshed for 26.3.2, `llvm23.patch` dropped like upstream),
  gst-plugins-base 1.28.9-r100 (was 1.28.7-r100, includes two security fixes), networkmanager 1.58.0-r102 (follows
  the postmarketOS rebuild r2).
- Update watcher: with `--pull-requests` it regenerates a fork whose upstream moved and opens a pull request.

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
