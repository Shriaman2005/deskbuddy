"""X11 desktops other than GNOME (XFCE, MATE, ...): what linux.py otherwise asks GNOME for, while active().
Idle time and the pointer come from libX11/libXss through ctypes, the monitors from xrandr, the lock from the
desktop's screensaver on the session bus, and typing from xdotool."""
import ctypes
import os
import re
import shutil
import threading
import time

from textclean import typable

from .base import TypingError
from .proc import TimeoutExpired, complete, run

SESSION_KEYS = ("DISPLAY", "XAUTHORITY", "XDG_SESSION_TYPE", "XDG_CURRENT_DESKTOP")
# Only lockers whose GetActive is known to mean "this screen is locked": a service that merely owns a screensaver name
# while another program (i3lock, xscreensaver) holds the lock would say false and let typing into the lock screen.
SCREENSAVERS = ("org.xfce.ScreenSaver",)  # xfce4-screensaver (xflock4 locks with it while it runs)
_env_checked = float("-inf")


def adopt_session_env():
    """The bridge starts at boot, before the login session exists: take its display from the systemd user manager
    once the session has exported it there (looked up at most every 30 s while DISPLAY is missing)."""
    global _env_checked
    if os.environ.get("DISPLAY") or time.monotonic() - _env_checked < 30:
        return
    _env_checked = time.monotonic()
    session = dict(line.partition("=")[::2] for line in run("systemctl", "--user", "show-environment").splitlines())
    if x11_session(session):  # GNOME and Wayland sessions keep the bridge's environment as it was
        # shortcut: adopted once; a later login on another display (:1) needs a bridge restart, rare on a laptop
        for key in SESSION_KEYS:
            if key in session:
                os.environ.setdefault(key, session[key])  # os.environ also sets the C environment XOpenDisplay reads


def x11_session(env):
    """True for an X11 session whose desktop isn't GNOME (GNOME keeps linux.py's own code, X11 or Wayland)."""
    return (bool(env.get("DISPLAY")) and env.get("XDG_SESSION_TYPE") == "x11"
            and "GNOME" not in env.get("XDG_CURRENT_DESKTOP", "").upper())


def active():
    adopt_session_env()
    return x11_session(os.environ)


# ---------------------------------------------------------------- libX11 / libXss

class XssInfo(ctypes.Structure):
    _fields_ = [("window", ctypes.c_ulong), ("state", ctypes.c_int), ("kind", ctypes.c_int),
                ("til_or_since", ctypes.c_ulong), ("idle", ctypes.c_ulong), ("event_mask", ctypes.c_ulong)]


_libs = None


def libs():
    """(libX11, libXss) with their signatures set, or None if either is missing."""
    global _libs
    if _libs is None:
        try:
            x, xss = ctypes.CDLL("libX11.so.6"), ctypes.CDLL("libXss.so.1")
        except OSError:
            _libs = False
            return None
        x.XInitThreads()  # GazeWatch and idle_ms use displays from different threads (needed before libX11 1.8)
        p, win, out_win, out_int = ctypes.c_void_p, ctypes.c_ulong, ctypes.POINTER(ctypes.c_ulong), ctypes.POINTER(ctypes.c_int)
        x.XOpenDisplay.restype, x.XOpenDisplay.argtypes = p, [ctypes.c_char_p]
        x.XCloseDisplay.argtypes = [p]
        x.XDefaultRootWindow.restype, x.XDefaultRootWindow.argtypes = win, [p]
        x.XQueryPointer.argtypes = [p, win, out_win, out_win, out_int, out_int, out_int, out_int,
                                    ctypes.POINTER(ctypes.c_uint)]
        xss.XScreenSaverQueryInfo.argtypes = [p, win, ctypes.POINTER(XssInfo)]
        _libs = (x, xss)
    return _libs or None


class Display:
    """An open X display (DISPLAY, XAUTHORITY) for a with-block; falsy if libX11 is missing or it can't be opened.
    shortcut: Xlib's default I/O error handler exits the process if the X server dies mid-call (logout);
    systemd restarts the bridge 5 s later, so it isn't worth a handler."""

    def __enter__(self):
        self.x, self.xss = libs() or (None, None)
        self.d = self.x.XOpenDisplay(None) if self.x else None
        return self

    def __exit__(self, *exc):
        if self.d:
            self.x.XCloseDisplay(self.d)

    def __bool__(self):
        return bool(self.d)

    def pointer(self):
        root, child, rx, ry, wx, wy, mask = (ctypes.c_ulong(), ctypes.c_ulong(), ctypes.c_int(), ctypes.c_int(),
                                              ctypes.c_int(), ctypes.c_int(), ctypes.c_uint())
        if not self.x.XQueryPointer(self.d, self.x.XDefaultRootWindow(self.d), ctypes.byref(root), ctypes.byref(child),
                                    ctypes.byref(rx), ctypes.byref(ry), ctypes.byref(wx), ctypes.byref(wy),
                                    ctypes.byref(mask)):
            return None  # the pointer is on another X screen
        return rx.value, ry.value

    def idle_ms(self):
        info = XssInfo()
        ok = self.xss.XScreenSaverQueryInfo(self.d, self.x.XDefaultRootWindow(self.d), ctypes.byref(info))
        return info.idle if ok else None


def idle_ms():
    with Display() as d:
        return d.idle_ms() if d else None


def locked():
    """The first screensaver on the session bus that answers; None if none does (then nothing is typed)."""
    for name in SCREENSAVERS:
        out = run("gdbus", "call", "--session", "--dest", name, "--object-path", "/" + name.replace(".", "/"),
                  "--method", name + ".GetActive")
        if out in ("(true,)", "(false,)"):
            return out == "(true,)"
    return None


def type_text(text):
    """Types text into the focused window with xdotool and returns what was typed. Never sends Enter (clean() makes
    it one line), and xdotool types Unicode by remapping a spare key, so no clipboard is involved."""
    if not shutil.which("xdotool"):
        raise TypingError("unsupported", "Typing on this desktop needs xdotool: sudo apt install xdotool")
    text = typable(text)  # one line, no control characters (U+0008 would act as Backspace)
    if not text:
        return ""
    text += " "  # so back-to-back dictations don't run together (as typer.py does)
    try:
        ok = complete(["xdotool", "type", "--clearmodifiers", "--delay", "8", "--", text], timeout=60).returncode == 0
    except (OSError, TimeoutExpired):
        ok = False
    if not ok:
        raise TypingError("typing_failed", "xdotool couldn't type it")
    return text


# ---------------------------------------------------------------- the pointer, for Chip's eyes

def gaze_call(method):
    """GNOME's extension needs Start() to keep reporting; X11 is asked directly, so there is nothing to call."""
    return None


def gaze_pointer():
    with Display() as d:
        return d.pointer() if d else None


MONITOR = re.compile(r"^\s*\d+: \+(\*?)\S+ (\d+)/\d+x(\d+)/\d+\+(-?\d+)\+(-?\d+)", re.M)


def parse_monitors(text):
    """`xrandr --listmonitors` output → [{x, y, w, h, primary}]."""
    return [{"x": int(x), "y": int(y), "w": int(w), "h": int(h), "primary": star == "*"}
            for star, w, h, x, y in MONITOR.findall(text)]


def gaze_monitors():
    return parse_monitors(run("xrandr", "--listmonitors"))


class GazeWatch:
    """Polls the pointer on one open display and calls on_move(x, y) when it moved (X11 only reports motion to a
    window that asks for it, so there is no signal to wait for). Stops by itself if the display goes away; the
    bridge starts a new one 5 s later."""
    EVERY = 0.2  # s; the bridge publishes at most 3 looks a second

    def __init__(self, on_move):
        self.stopped = threading.Event()
        self.thread = threading.Thread(target=self.poll, args=(on_move,), daemon=True)
        self.thread.start()

    def poll(self, on_move):
        last = None
        with Display() as d:
            while d and not self.stopped.wait(self.EVERY):
                p = d.pointer()
                if p is not None and p != last:
                    last = p
                    on_move(*p)

    def alive(self):
        return self.thread.is_alive()

    def stop(self):
        self.stopped.set()


def caps():
    """The caps this module provides, laid over linux.py's GNOME ones."""
    x, lock_known = bool(libs()), locked() is not None
    return {"idle": x, "locked": lock_known, "gaze": x and bool(shutil.which("xrandr")),
            "typing": lock_known and bool(shutil.which("xdotool"))}  # the bridge never types while the lock is unknown
