#!/usr/bin/env python3
"""X11 backend (platforms/x11.py, XFCE and other non-GNOME X11 desktops): xrandr parsing, which sessions count as X11,
following a new login, stopping when the screen locks, and install.sh's choices run anywhere (with stand-ins for
systemd, xdotool and ssh-keygen); on such a desktop it also reads the pointer, idle time, monitors and lock for real.
Nothing is typed. Run: python3 -I laptop/tests/test_x11.py   (exit 0 = passed, 1 = a check failed)"""
import json
import os
import subprocess
import sys
import tempfile
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))  # laptop/
from platforms import linux, x11  # noqa: E402

checks = []


def check(name, ok, detail=""):
    checks.append({"name": name, "ok": bool(ok), **({"detail": detail} if not ok else {})})


LISTMONITORS = """Monitors: 3
 0: +*HDMI-A-0 2560/597x1440/336+1680+0  HDMI-A-0
 1: +DisplayPort-1 1920/531x1080/299+4240+360  DisplayPort-1
 2: +HDMI-A-1 1680/433x1050/270+0+390  HDMI-A-1
"""
mons = x11.parse_monitors(LISTMONITORS)
check("xrandr monitors parsed", mons == [
    {"x": 1680, "y": 0, "w": 2560, "h": 1440, "primary": True},
    {"x": 4240, "y": 360, "w": 1920, "h": 1080, "primary": False},
    {"x": 0, "y": 390, "w": 1680, "h": 1050, "primary": False}], mons)
check("no monitors from empty xrandr output", x11.parse_monitors("") == [])

for env, want in [({"DISPLAY": ":0", "XDG_SESSION_TYPE": "x11", "XDG_CURRENT_DESKTOP": "XFCE"}, True),
                  ({"DISPLAY": ":0", "XDG_SESSION_TYPE": "x11", "XDG_CURRENT_DESKTOP": "ubuntu:GNOME"}, False),
                  ({"DISPLAY": ":0", "XDG_SESSION_TYPE": "wayland", "XDG_CURRENT_DESKTOP": "KDE"}, False),
                  ({"XDG_SESSION_TYPE": "x11", "XDG_CURRENT_DESKTOP": "XFCE"}, False)]:
    check(f"x11_session() is {want} for {env}", x11.x11_session(env) is want)

XFCE0 = {"DISPLAY": ":0", "XAUTHORITY": "/a", "XDG_SESSION_TYPE": "x11", "XDG_CURRENT_DESKTOP": "XFCE"}
XFCE1 = {"DISPLAY": ":1", "XDG_SESSION_TYPE": "x11", "XDG_CURRENT_DESKTOP": "XFCE"}
GNOME = {"DISPLAY": ":0", "XDG_SESSION_TYPE": "wayland", "XDG_CURRENT_DESKTOP": "GNOME"}
for name, had, systemd, want in [
        ("DISPLAY without XDG_SESSION_TYPE is completed", {"DISPLAY": ":0"}, XFCE0, XFCE0),
        ("a later login on another display is followed", XFCE0, XFCE1, XFCE1),
        ("a GNOME login replaces an X11 session", XFCE0, GNOME, GNOME),
        ("a GNOME session leaves the bridge's environment alone", {}, GNOME, {}),
        ("systemd without a session type changes nothing", XFCE0, {"DISPLAY": ":1"}, XFCE0)]:
    show = "\n".join(f"{k}={v}" for k, v in systemd.items())
    with mock.patch.dict(os.environ, had, clear=True), mock.patch.object(x11, "run", lambda *cmd: show), \
            mock.patch.object(x11, "_env_checked", float("-inf")):
        is_active, env = x11.active(), dict(os.environ)
    check(name, env == want and is_active is x11.x11_session(want), env)

with mock.patch.object(linux, "popen", lambda *a, **k: subprocess.Popen(["sleep", "30"], stdout=subprocess.PIPE)), \
        mock.patch.object(x11, "active", lambda: False):
    watch = linux.GazeWatch(None)
    before = watch.alive()
    with mock.patch.object(x11, "active", lambda: True):
        after = watch.alive()
    watch.stop()
check("GNOME's pointer watch ends after an X11 login", before and not after, (before, after))

SAID = "the quick brown fox jumps over the lazy dog"
for name, locks, code, typed in [("unlocked: all of it is typed", [False] * 99, None, SAID + " "),
                                 ("typing stops when the screen locks", [False, False, True], "locked", SAID[:16]),
                                 ("typing stops when the lock is unknown", [False, None], "locked", SAID[:8]),
                                 ("nothing is typed while locked", [True], "locked", "")]:
    calls, got = [], None
    with mock.patch.object(x11, "locked", mock.Mock(side_effect=locks)), \
            mock.patch.object(x11.shutil, "which", lambda name: name), \
            mock.patch.object(x11, "complete", lambda cmd, timeout, input="": calls.append((cmd, input)) or mock.Mock(returncode=0)):
        try:
            x11.type_text(SAID)
        except x11.TypingError as e:
            got = e.code
    check(name, got == code and "".join(text for _, text in calls) == typed, (got, calls))
    check(f"{name}: the transcript isn't in the arguments", not any("quick" in a for cmd, _ in calls for a in cmd), calls)


def install(session, keygen, paired=False):
    """install.sh in a throwaway home with stand-in programs → (exit status, output, is the GNOME extension linked)."""
    with tempfile.TemporaryDirectory() as home:
        for name, body in {"systemctl": "\n".join(f"echo {k}={v}" for k, v in session.items()), "loginctl": "",
                           "gnome-extensions": "", "ssh-keygen": keygen}.items():
            with open(os.path.join(home, name), "w") as f:
                f.write("#!/bin/sh\n" + body + "\n")
            os.chmod(f.name, 0o755)
        if paired:
            with open(os.path.join(home, "known_hosts"), "w") as f:
                f.write("chip-phone ssh-ed25519 AAAA\n")
        r = subprocess.run(["bash", os.path.join(os.path.dirname(HERE), "install.sh")], capture_output=True, text=True,
                           timeout=60, env={"HOME": home, "USER": "chip", "CHIP_CONFIG_DIR": home,
                                            "PATH": home + ":/usr/bin:/bin"})
        ext = os.path.join(home, ".local/share/gnome-shell/extensions/chip-gaze@deskbuddy")
        return r.returncode, r.stdout + r.stderr, os.path.islink(ext)


if sys.platform == "linux":
    status, out, linked = install(XFCE0, "exit 1")
    check("install.sh reports a failed ssh-keygen", status == 0 and "Couldn't make Chip's ssh key" in out, out)
    check("install.sh on XFCE leaves GNOME's extension out", not linked, out)
    status, out, linked = install(GNOME, 'while [ "$1" != -f ]; do shift; done; touch "$2" "$2.pub"')
    check("install.sh is quiet when the key is made", status == 0 and "Couldn't make" not in out, out)
    check("install.sh on GNOME links the extension", linked, out)
    status, out, linked = install(XFCE0, "exit 1", paired=True)
    check("install.sh keeps an existing pairing's key", status == 0 and "Couldn't make" not in out, out)

if x11.active():  # a live X11 desktop: read what the bridge would
    caps = linux.caps()
    check("caps say idle and gaze work", caps["idle"] and caps["gaze"], caps)
    check("idle_ms is a number", isinstance(linux.idle_ms(), int), linux.idle_ms())
    p = linux.gaze_pointer()
    check("pointer is (x, y)", isinstance(p, tuple) and len(p) == 2 and all(type(v) is int for v in p), p)
    check("monitors found", linux.gaze_monitors(), linux.gaze_monitors())
    check("lock is readable", isinstance(linux.locked(), bool), linux.locked())
    moves = []
    watch = linux.GazeWatch(lambda x, y: moves.append((x, y)))
    watch.thread.join(0.5)
    check("GazeWatch reports the pointer once it starts", watch.alive() and moves, moves)
    watch.stop()

print(json.dumps({"x11": x11.active(), "checks": checks}, indent=1))
sys.exit(0 if all(c["ok"] for c in checks) else 1)
