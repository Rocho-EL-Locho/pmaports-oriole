#!/bin/sh
# Copy the recipes of this repository into a pmaports checkout: install-into-pmaports.sh <pmaports>
set -eu
[ $# -eq 1 ] && [ -d "$1/device" ] || { echo "usage: $0 <pmaports checkout>" >&2; exit 1; }
here=$(cd "$(dirname "$0")/.." && pwd)
dst=$1
copy() {	# copy <package folder> <target folder>; files that exist only in the target (private ones) stay
	mkdir -p "$2"
	cp -r "$1" "$2/"
	echo "$(basename "$1") -> ${2#"$dst"/}"
}
for p in "$here"/device/*/; do copy "${p%/}" "$dst/device/testing"; done
for p in ffmpeg libcamera mesa gst-plugins-base qt6-qtsvg powerdevil kdeconnect plasma-camera plasma-mobile plasma-nm neard; do copy "$here/forks/$p" "$dst/temp"; done
for p in networkmanager; do copy "$here/forks/$p" "$dst/extra-repos/systemd"; done
