#!/usr/bin/env bash
# Sets the laptop side up so it survives reboots: the bridge runs as a systemd user service, started at boot
# (linger) even before you log in. Safe to run again.
set -euo pipefail
here="$(dirname "$(readlink -f "$0")")"
unit="$HOME/.config/systemd/user/deskbuddy-bridge.service"
mkdir -p "$(dirname "$unit")"
cat >"$unit" <<EOF
[Unit]
Description=Desk buddy bridge (laptop stats and controls for the phone)

[Service]
ExecStart=/usr/bin/python3 -I $here/bridge.py
Restart=always
RestartSec=5

[Install]
WantedBy=default.target
EOF
# Chip's own ssh key for the phone link: pairing needs it (install.py makes it the same way on Windows and macOS).
# ensure_own_key() also returns None for a phone paired with a ~/.ssh key, which keeps using that key: not a failure.
/usr/bin/python3 -I -c 'import sys; sys.path.insert(0, sys.argv[1]); import sshlink
sys.exit(not (sshlink.ensure_own_key() or sshlink.pinned()))' "$here" \
  || echo "Couldn't make Chip's ssh key, and pairing needs it: check that ssh-keygen works (OpenSSH client), then run this again" >&2
# The desktop that is running decides, not what is installed: XFCE can have gnome-extensions too
if /usr/bin/python3 -I -c 'import sys; sys.path.insert(0, sys.argv[1]); from platforms import x11
sys.exit(not x11.active())' "$here"; then
  # X11 desktops other than GNOME (XFCE, ...): platforms/x11.py reads the pointer itself and types with xdotool
  command -v xdotool >/dev/null || echo "Dictation types with xdotool on this desktop: sudo apt install xdotool"
elif command -v gnome-extensions >/dev/null; then
  # Eyes follow the cursor: the GNOME Shell extension that reports the pointer position (see bridge.py Gaze)
  ext="$here/gnome-extension/chip-gaze@deskbuddy"
  mkdir -p "$HOME/.local/share/gnome-shell/extensions"
  ln -sfn "$ext" "$HOME/.local/share/gnome-shell/extensions/chip-gaze@deskbuddy"
  gnome-extensions enable chip-gaze@deskbuddy || true
  echo "Eyes follow the cursor: the chip-gaze extension is linked. On Wayland GNOME loads a new extension only at login,"
  echo "so log out and back in once (and run this script again after that if it says it isn't enabled yet)."
fi

systemctl --user daemon-reload
systemctl --user enable --now deskbuddy-bridge
systemctl --user restart deskbuddy-bridge
loginctl enable-linger "$USER"
echo "Bridge installed. Check everything with: python3 -I $here/doctor.py"
