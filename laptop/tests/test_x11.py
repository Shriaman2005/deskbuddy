#!/usr/bin/env python3
"""X11 backend (platforms/x11.py, XFCE and other non-GNOME X11 desktops): xrandr parsing and which sessions count
as X11 run anywhere; on such a desktop it also reads the pointer, idle time, monitors and lock for real.
Nothing is typed. Run: python3 -I laptop/tests/test_x11.py   (exit 0 = passed, 1 = a check failed)"""
import json
import os
import sys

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
