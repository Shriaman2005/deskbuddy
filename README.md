<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="laptop/logo/chip-dark.png">
    <img src="laptop/logo/chip-light.png" width="160" alt="Chip logo">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/Shriaman2005/deskbuddy/releases/latest"><img src="https://img.shields.io/github/v/release/Shriaman2005/deskbuddy" alt="Latest release"></a>
  <a href="https://github.com/Shriaman2005/deskbuddy/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/Shriaman2005/deskbuddy/ci.yml?branch=main&amp;label=CI" alt="CI on main"></a>
  <a href="https://github.com/Shriaman2005/deskbuddy/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-MIT-green" alt="MIT license"></a>
  <a href="https://github.com/Shriaman2005/deskbuddy/graphs/contributors"><img src="https://img.shields.io/github/contributors/Shriaman2005/deskbuddy" alt="Contributors"></a>
  <a href=".github/traffic.json"><img src="https://img.shields.io/badge/Clones%20tracked-1430-blue" alt="Cumulative repository clones since tracking began"></a>
</p>

<p align="center">
  <a href="https://github.com/Shriaman2005/deskbuddy/archive/refs/heads/main.zip">Download ZIP</a> ·
  <a href="#installation"><strong>Install Chip</strong></a> ·
  <a href="https://youtu.be/3re3coZKLrU">Watch the demo</a> ·
  <a href="#what-works-where">Platform comparison</a>
</p>

<p align="center">
  <img src="docs/img/chip-tabs.gif" width="80%" alt="Chip types, bobs to music, and types with headphones, then shows the animated LED visualizer, clock, laptop stats, and Pomodoro timer">
</p>

<p align="center">
  Like Chip? <a href="https://github.com/Shriaman2005/deskbuddy"><strong>Give it a ⭐</strong></a> to support the project.
</p>

<p align="center"><b>Pick any accent colour & eye styles: Toon and Button. </b></p>
<p align="center">
  <img src="docs/img/accent-violet.png" width="24%" alt="Chip in violet">
  <img src="docs/img/accent-rose.png" width="24%" alt="Chip in rose">
  <img src="docs/img/eyes-toon.png" width="24%" alt="Toon eyes in violet">
  <img src="docs/img/eyes-button.png" width="24%" alt="Button eyes in rose">
</p>

<p align="center"><b>Custom skins</b><br>Create a skin for any character. <a href="https://drive.google.com/drive/folders/1_VOiW8M_9Lz_kZR_Q8r-gX8wkcXqCck5?usp=sharing">Try out the skins</a>.</p>
<p align="center">Made a skin or want to show Chip on your desk? Post your skin file or a setup photo in the <a href="https://github.com/Shriaman2005/deskbuddy/discussions/12">community skin gallery</a>.</p>

<p align="center">
  <img src="docs/img/skin-codex.png" width="32%" alt="Codex skin">
  <img src="docs/img/skin-clawd.png" width="32%" alt="Clawd skin">
  <img src="docs/img/skin-openclaw.png" width="32%" alt="OpenClaw skin">
</p>

<p align="center">
  <img src="docs/img/skin-knight.png" width="32%" alt="A dark knight skin">
  <img src="docs/img/skin-mask.png" width="32%" alt="A red masked hero skin">
  <img src="docs/img/skin-web.png" width="32%" alt="A web-slinger skin">
</p>

<table align="center">
  <tr>
    <th width="50%" align="center">Typing along</th>
    <th width="50%" align="center">Headphones while music plays</th>
  </tr>
  <tr>
    <td align="center"><img src="docs/img/chip-typing.gif" alt="Nine skins, including Codex, Clawd, and OpenClaw, take turns typing on Chip's laptop"></td>
    <td align="center"><img src="docs/img/chip-headphones.gif" alt="Nine skins, including Codex, Clawd, and OpenClaw, take turns bobbing to music with headphones on"></td>
  </tr>
  <tr>
    <th width="50%" align="center">Clock &amp; weather</th>
    <th width="50%" align="center">Laptop stats and music</th>
  </tr>
  <tr>
    <td align="center"><img src="docs/img/clock.png" alt="Clock and weather screen"></td>
    <td align="center"><img src="docs/img/laptop.png" alt="Laptop stats and music screen"></td>
  </tr>
  <tr>
    <th width="50%" align="center">Pomodoro timer</th>
    <th width="50%" align="center">Music visualizer</th>
  </tr>
  <tr>
    <td align="center"><img src="docs/img/timer.png" alt="Pomodoro timer screen"></td>
    <td align="center"><img src="docs/img/chip-visualizer.gif" alt="Chip's music visualizer cycles through Bars, Mirror, Radial, Neon, Waves, LED, and Silk"></td>
  </tr>
  <tr>
    <th width="50%" align="center">Voice dictation</th>
    <th width="50%" align="center">Eyes follow the cursor</th>
  </tr>
  <tr>
    <td align="center"><img src="docs/img/chip-dictation.gif" alt="After a two-finger hold on Chip, the dictated sentence is typed into the laptop's text editor, shown in slow motion"></td>
    <td align="center"><img src="docs/img/chip-cursor-follow.gif" alt="Chip's eyes track the mouse pointer as it moves across two screens"></td>
  </tr>
</table>

<p align="center"><b>Laptop dashboard</b></p>

<p align="center"><img src="docs/img/dashboard.png" width="85%" alt="The Chip dashboard in light mode, showing accent controls and eye-style previews on the Appearance page"></p>

## What works where

✅ works · ⚠️ works with an extra step · 🧪 written, not proven yet · ❌ not yet (the dashboard greys it out and says so)

| Feature | Linux (GNOME or XFCE on X11) | Windows 10/11 | macOS 14+ |
|---|:---:|:---:|:---:|
| Wi-Fi link, pairing wizard, auto-reconnect, auto-update of the phone | ✅ | ✅ | 🧪 |
| Dashboard (all settings) | ✅ | ✅ | 🧪 |
| Start automatically at login / boot | ✅ systemd (at boot) | ✅ at login | 🧪 LaunchAgent |
| CPU, RAM, uptime, network | ✅ | ✅ | 🧪 |
| Laptop battery | ✅ | ✅ (code only: the test PC had no battery) | 🧪 |
| GPU ring | ✅ (AMD) | ❌ | ❌ |
| Temperatures and fan | ✅ | ❌ | ❌ |
| Dictation typed into the focused window | ✅ GNOME · ⚠️ XFCE needs `xdotool` and `xfce4-screensaver` | ✅ | 🧪 (needs Accessibility) |
| Dictation engine: phone (offline) | ✅ | ✅ | ✅ |
| Dictation engine: cloud | ✅ | ✅ | ✅ |
| Dictation engine: laptop (offline whisper.cpp) | ✅ | ✅ `Install Chip.cmd --stt` downloads it | ✅ `install.py --stt` (Homebrew) |
| Knows when you're idle or the screen is locked | ✅ Idle · ⚠️ XFCE lock detection needs `xfce4-screensaver` | ✅ (Windows 10 lock screen proven) | 🧪 |
| AI-agent alerts (Codex, Claude Code, Gemini CLI, opencode) | ✅ | ✅ (Claude Code hooks tested from cmd, PowerShell and Git Bash) | 🧪 |
| Alerts for other apps' notifications | ✅ | ❌ | ❌ |
| Music card: now playing, play/pause, next | ✅ | ✅ (read from Windows' media sessions) | ❌ |
| Volume control | ✅ | ❌ | ❌ |
| Music visualizer | ✅ | ❌ | ❌ |
| Headphones on Chip while music plays | ✅ | ✅ | ❌ |
| Chip types along with you | ✅ | ✅ (counts key presses only) | ❌ |
| Eyes follow the mouse pointer | ✅ GNOME extension or native X11 tracking on XFCE | ❌ | 🧪 |
| "Only connect on my home Wi-Fi" | ✅ | ✅ | ⚠️ macOS may hide the Wi-Fi name |
| Custom skins | ✅ | ✅ (needs Node.js) | ✅ (needs Node.js) |

Chip has been tested on XFCE with X11 on Debian 13. Other non-GNOME X11 desktops may also work.
Chip skips typing if it can't verify that the screen is unlocked.

## Installation

### 1. Install on the laptop

[Download the ZIP](https://github.com/Shriaman2005/deskbuddy/archive/refs/heads/main.zip) and extract it to a folder you can keep. Chip runs from that folder.
If you use Git, open a terminal and run:

```bash
git clone https://github.com/Shriaman2005/deskbuddy.git
cd deskbuddy
```

Choose your laptop instructions below. After installation, continue to [phone setup](#2-set-up-the-phone).

#### Linux (GNOME or XFCE on X11)

Use GNOME (Ubuntu 24.04+ recommended) or XFCE on X11 (tested on Debian 13).
Both need Python 3.12+, systemd and the OpenSSH client. Git is needed if you clone the repository.
For custom skins, install [Node.js](https://nodejs.org/) 18+.

**XFCE on X11** uses `xdotool` for dictation and needs `xfce4-screensaver` running to check the screen lock.
On Debian or Ubuntu, install both with `sudo apt install xdotool xfce4-screensaver`.

Open a terminal in the Chip folder and run:

```bash
laptop/install.sh
```

This installs the bridge as a systemd user service (`deskbuddy-bridge`) that starts at boot, even before you log in.

- **GNOME** — The installer links the GNOME Shell extension for cursor tracking. **Log out and back in once** to load it.
- **XFCE on X11** — Chip follows the pointer directly through X11. Run `python3 -I laptop/tests/test_x11.py` from your desktop session to check the setup.

Then open the dashboard: <http://127.0.0.1:8765>

Optional extras:
- Music visualizer and volume need PipeWire/PulseAudio tools (`wpctl`, `parec`), which Ubuntu has by default.
- Offline dictation on the laptop: build [whisper.cpp](https://github.com/ggml-org/whisper.cpp) and put `whisper-cli`
  and a model (e.g. `ggml-base-q8_0.bin` in `models/`) in `~/.local/share/deskbuddy/stt/`. The dashboard's Dictation
  page shows whether it was found.

#### Windows 10/11

Chip uses the built-in Windows OpenSSH client. The installer handles Python 3.12+ and Node.js.

1. Get the Chip folder: on GitHub click **Code → Download ZIP**, then right-click the ZIP in Downloads and choose
   **Extract All… → Extract** (or git clone, see above). With a ZIP the folder is `deskbuddy-main` inside
   `deskbuddy-main`: use the inner one, the one that has `Install Chip.cmd`.
2. Double-click **`Install Chip.cmd`**. If Windows says the publisher could not be verified, click **Run**.
3. Wait about a minute. If Python 3.12+ isn't installed, it installs Python 3.14 from python.org with winget, just for
   your Windows user (no admin, no UAC). Then it creates a private Python environment and Chip's own ssh key, fetches
   Node.js for skins, sets Chip to start when you sign in, starts it and opens the dashboard. (The first time Edge
   opens, it shows its own welcome screen first.)
4. In the dashboard open **Connections → Add phone**. If Windows asks whether to allow Python on the network, choose
   **Allow** on **private networks**. If it doesn't ask and the phone can't download, the wizard shows one
   `netsh` command to paste into an administrator terminal (and the command that undoes it).

Running `Install Chip.cmd` again updates or repairs Chip; it also moves Chip to a new folder if you run it from a
newer download. From a terminal: `"Install Chip.cmd" --uninstall` or `--repair` (the same options as `laptop\install.py`).
Logs are in `%USERPROFILE%\.local\share\deskbuddy\bridge.log`.

<details>
<summary>Windows testing, known limits, and optional features</summary>

**Tested on:** Windows 10 Pro 22H2 (build 19045), a desktop PC (Ryzen 5, wired network, no battery), a standard
(non-admin) account, Python 3.14 and 3.15, Microsoft Edge, a phone running Termux with OpenSSH 10.6; reboot and sign-in,
a killed bridge (back in about 8 s), pairing, auto-deploy, typing along, music, skins and dictation. CI also runs
Windows Server's `windows-latest` on every push.

Known limits on Windows:
- Dictation can't type into a window that runs **as administrator** (Windows blocks this). Chip answers "The window in
  front is running as administrator" instead of typing; click a normal window first. It also won't type while the PC is
  locked.
- Chip runs when you are signed in (it starts at sign-in, not at boot) and only in your own Windows user.
- No GPU ring, temperatures or fan, other apps' notifications, volume control, music visualizer,
  or eyes following the mouse. See the [platform comparison](#what-works-where).
- Custom skins need Node.js; the installer fetches it itself (checksummed). Without it the Skins page says so.
- Offline dictation on the laptop: run `"Install Chip.cmd" --stt` in a terminal in the Chip folder. It downloads
  whisper-cli.exe and the small and base models (about 300 MB, checksummed, safe to repeat) into
  `%USERPROFILE%\.local\share\deskbuddy\stt\`. Short sentences take about a second. A `whisper-cli.exe` on your PATH
  also works. The phone and cloud engines work without it.
- If the phone's Termux keeps stopping (Android kills it), give Termux, Termux:Boot and the kiosk app **Unrestricted**
  battery use and run `termux-wake-lock`.
- Don't use the Microsoft Store Python: Chip skips it and installs the python.org one next to it.

</details>

#### macOS (experimental)

Use macOS 14+ with Python 3.12+ from python.org or Homebrew. For custom skins, install [Node.js](https://nodejs.org/) 18+.
Open Terminal in the Chip folder and run:

```bash
python3 laptop/install.py
```

The installer adds a
LaunchAgent so Chip starts at login, and opens **System Settings → Privacy & Security → Accessibility**: allow the
**Python** it names there, otherwise dictation can't type. It also shows that Python.app selected in Finder: drag it
into the Accessibility list and switch it on. Log: `~/Library/Logs/deskbuddy-bridge.log`.
Offline dictation on the laptop: `python3 laptop/install.py --stt` installs Homebrew's `whisper-cpp` (if it isn't
there yet), links its `whisper-cli` into `~/.local/share/deskbuddy/stt/` and downloads the small and base models
(about 300 MB, checksummed, safe to repeat). Needs [Homebrew](https://brew.sh). Chip picks it up within 30 s.
Please open an issue with what you see.

---

### 2. Set up the phone

Use an Android 7+ phone and connect both devices to the same home network. If guest Wi-Fi blocks pairing, try the phone’s hotspot. Pairing takes about five minutes.

1. On the phone, install [Termux](https://f-droid.org/packages/com.termux/) and [Termux:API](https://f-droid.org/packages/com.termux.api/) from F-Droid and open Termux once.
2. On the laptop, open the dashboard → **Connections** → **Add phone** → **Start pairing**.
3. The dashboard shows a one-line command. Type it into Termux on the phone (it downloads the setup from your laptop,
   checks it, installs what's needed and starts Chip's server). The download is open for 10 minutes and only for one phone.
4. When it finishes, the phone prints a **PAIRING CODE** (4 groups of 4 characters). Type it into the dashboard and
   press **Pin this phone**. Nothing is trusted until you do this.
5. On the phone, give these permissions in **Settings → Apps** (the setup script lists them too):
   - Termux → **Microphone** (for dictation)
   - Termux → **Notifications: allowed**
   - Termux → **Battery: Unrestricted** (otherwise Android closes the connection when the screen is off)
   - Termux:API → **Modify system settings** — only on a phone that's dedicated to Chip, so Chip can control brightness

**Check your setup.** On the laptop, open <http://127.0.0.1:8765> to see the dashboard.
On the phone, open <http://127.0.0.1:8080> to see Chip’s face. Tap Chip and watch for a smile.

Choose how you want to open Chip day to day:

**A phone you also use (personal phone)**
- Open `http://127.0.0.1:8080` in Chrome, then ⋮ → **Install app** (or **Add to Home screen**). Chip then opens full
  screen and keeps the screen on while it's showing.
- Turn on **Personal phone** on the dashboard's Connections page.
- Chip runs while Termux runs: open Termux (or type `chip-start`) to start it; type `chip-stop`, or tap **Exit** in
  Termux's notification, to stop it. `chip-restart` restarts it and keeps the connection; the dashboard's Connections
  page has the same as **Restart Chip on the phone**, **Stop Chip on the phone** and **Start Chip when the phone starts**.

**A spare phone that lives on the desk (always on)**
- Install [Termux:Boot](https://f-droid.org/packages/com.termux.boot/) and open it once, so Chip starts by itself when the phone reboots.
- Install **kiFOSSk**, set it as the home app, and point it at `http://127.0.0.1:8080`. Set its orientation to
  Auto-rotate if you like; every screen has a portrait layout.
- Set Termux, Termux:Boot and kiFOSSk to **Battery: Unrestricted** (Android Go phones kill them otherwise).
- Long-press anywhere with one finger to reach kiFOSSk's own settings ("Switch to different launcher" gives you the
  normal home screen back).

**Voice dictation runs offline on the laptop by default.** Follow the whisper.cpp setup for [Windows](#windows-1011),
[Linux](#linux-gnome-or-xfce-on-x11), or [macOS](#macos-experimental) above. With the laptop unlocked, focus a text field, hold
Chip's face with two fingers, speak, and let go. The phone records the audio and the laptop turns it into text.

To run transcription on the phone instead, run `bash ~/deskbuddy/stt-setup.sh` in Termux (about 10 minutes),
then select **Phone** under **Dictation → Runs on** in the dashboard.

From now on everything is automatic: when the laptop or phone restarts, the link comes back by itself within a minute,
and when you update the Chip folder on the laptop, the phone gets the new files the next time it connects.

## Uninstall

1. **Remove AI-agent hooks first.** If you enabled hooks, open **AI agents** in the laptop dashboard and remove them while Chip is running.
2. **Stop Chip on the laptop.** Open a terminal in the Chip folder and use the command for your system.

   | System | Command |
   | --- | --- |
   | Windows | `py -3 laptop\install.py --uninstall` |
   | macOS | `python3 laptop/install.py --uninstall` |
   | Linux | `systemctl --user disable --now deskbuddy-bridge` |

   On Linux, also delete `~/.config/systemd/user/deskbuddy-bridge.service`. To remove saved settings, keys, and data as well, delete `~/.config/deskbuddy/` and `~/.local/share/deskbuddy/` from your user folder.
3. **Remove Chip from the phone.** Run `chip-stop` in Termux, then delete `~/deskbuddy`. If you installed the Termux apps solely for Chip, you can uninstall them instead.

## Connections and reboots

Everything below is on the dashboard's **Connections** page (<http://127.0.0.1:8765/#connections>). Windows commands
use `py -3` instead of `python3` and `laptop\chip.py` for the path.

**Keep the manual.** Press **Download the manual** at the top of the Connections page. It is one page, made for your
laptop's system (Windows, macOS or Linux), with the commands to copy and paste to start, stop or set up Chip again, for
when the dashboard can't open (after a reboot with start-at-login off, or after you close Chip). The dashboard offers it
again after you add a phone and when you switch start-at-login off.

**Switch between phones you paired before**
1. Open **Your phones**. Every phone you paired with the code is listed.
2. Get that phone ready (next section), then press **Switch to this phone**. No new code is needed.
3. If it says "key mismatch", Termux was reset on that phone: press **Pair again** and follow the wizard.
4. **Remove...** deletes a saved phone; **Disconnect this phone...** (under Add phone) stops the link but keeps it saved.

**Get the phone ready to connect**
1. Same Wi-Fi as the laptop.
2. Open Termux (Chip starts by itself), or type `chip-start`.
3. Leave Termux in the background and set its battery to **Unrestricted**.
4. Press **Switch to this phone** (or **Reconnect**).

**Restart Chip on the phone**
1. Press **Restart Chip on the phone** (the connection stays up). Or, in Termux on the phone: `chip-restart`.
2. **Stop Chip on the phone...** (or `chip-stop`) also stops the phone's ssh server, so the laptop can't start it
   again: open Termux on the phone and type `chip-start`.

**Stop and start Chip on the laptop**
1. Press **Stop Chip...** on the **This laptop** card, or in a terminal: `python3 laptop/chip.py stop`.
   The dashboard closes with it, and the phone shows nothing until Chip runs again.
2. Start it again: `python3 laptop/chip.py start`. Also: `restart`, `status`.

**Don't start Chip by itself**
1. Laptop: switch off **Start Chip when the laptop starts**, or `python3 laptop/chip.py autostart off` (`on` to undo).
   After that, start it by hand with `python3 laptop/chip.py start`. Keep the one-page manual
   for your laptop (**Download the manual** at the top of the Connections page, or `docs/manual/` for
   [Windows](docs/manual/chip-manual-windows.pdf), [macOS](docs/manual/chip-manual-macos.pdf),
   [Linux](docs/manual/chip-manual-linux.pdf)): every command to copy and paste, for when the dashboard can't open.
2. Phone: switch off **Start Chip when the phone starts** (it needs Termux:Boot). Then Chip starts when you open
   Termux, or when you type `chip-start`.

**Set up again**
1. Phone (after a Termux reset, or when packages broke): press **Set up again** on that phone in **Your phones**.
   It opens the Add phone wizard: run the command it shows in Termux, then type the code the phone prints.
2. Laptop: Windows `py -3 laptop\install.py --repair`, macOS `python3 laptop/install.py --repair`. It builds the venv
   again and restarts Chip; your settings, Chip's ssh key, saved phones and the start-at-login choice stay.
3. Linux: run `laptop/install.sh` again. It only rewrites the service and keeps your settings, key and phones.

## Privacy and security

- **Nothing leaves your home network** except weather/air-quality lookups (Open-Meteo, by city coordinates), the daily
  update check (one anonymous request to GitHub; switch it off on the About page) and, only if you choose the cloud
  dictation engine, the audio clip to that provider.
- **The link** is ssh with keys only: the laptop opens one tunnel to Termux's sshd (port 8022) and pins the phone's
  host key, so another device can't pretend to be your phone, even if it takes over its IP address. Passwords,
  agent/X11 forwarding and port forwards into the phone are switched off in the phone's sshd config.
- **The bridge** listens only on `127.0.0.1:8765`. Only the dashboard (origin `http://127.0.0.1:8765`) can change link
  settings or pair a phone; web pages and the phone's page can't. The only port opened to the network is the
  10-minute pairing download.
- **Safe on your own phone.** Chip only uses the battery level, the Wi-Fi signal, the torch (for alerts) and, while you
  hold the face to dictate, the microphone. It never reads your photos, messages, contacts or other apps, and never uses
  the camera. It runs inside Termux's own sandbox, and with **Personal phone** switched on it never changes your
  screen brightness.
- **Notifications:** only the sending app's name is kept, never the content. **Typing along** counts key presses,
  never which keys. **Eye tracking** reads only the pointer position while it's on. No webcam, no analytics.
- Your settings, keys and data live in `~/.config/deskbuddy/` and `~/.local/share/deskbuddy/` (the same folders on
  Windows and macOS, under your user folder). They're never in the repo.

## Troubleshooting

Run the doctor first. It checks every link and says what to do:
```bash
python3 -I laptop/doctor.py        # Windows: py -3 -I laptop\doctor.py
```
The dashboard's **Connections** page has a **Doctor** button too, and shows why the phone is offline.

| Problem | Fix |
|---|---|
| Pairing: the phone can't download the setup | Allow Python through the firewall (private networks). On Linux the wizard shows the exact `ufw` command to allow it for this pairing only. |
| Pairing: the laptop can't find the phone | Both must be on the same Wi-Fi. Guest/office networks often isolate devices: use your home Wi-Fi or the phone's hotspot. |
| Chip goes offline when the phone screen turns off | Set Termux (and Termux:Boot, kiFOSSk) to **Battery: Unrestricted**. |
| Torch, battery or voice don't work | Termux:API must be installed from F-Droid, like Termux, and opened once. Check with `termux-battery-status` in Termux. |
| Red "Termux:API Error: Connection refused" notification | Termux:API woke too slowly (common on Android 14+). Open it once, set its battery to **Unrestricted**, allow its permissions, run `pkg upgrade termux-api`. Harmless otherwise. The dashboard's **Troubleshooting** page lists every error with its fix. |
| "Key mismatch" on the Connections page | Something else answers at the phone's address, or Termux was reinstalled. Press **Set up again** (or **Pair again**) on that phone and type the new code. |
| Dictation types nothing (Windows) | The focused window may be running as administrator. Click a normal window. |
| Dictation types nothing (macOS) | Allow the Python the installer named in **Accessibility**. |
| A feature is greyed out with "Linux only for now" | It isn't available on your OS yet (see the [table](#what-works-where)). |
| Eyes don't follow the mouse (Linux) | Log out and back in once after installing; `doctor.py` tells you if the extension is off. |

One phone pairs with one laptop at a time. Pairing a new laptop replaces the old one's key on the phone.

### Useful commands
```bash
./deploy.sh                                   # push phone/ to the phone now (it also happens automatically)
systemctl --user restart deskbuddy-bridge     # after editing bridge.py (Linux)
python3 -I laptop/selftest.py                 # throwaway bridge, checks routes and capabilities
python3 -I laptop/test_skins.py               # skin checker tests
node laptop/check_pack.js                     # art pack check
CHIP_FAKE_CAPS=gpu=0,media=0 python3 -I laptop/selftest.py   # pretend a feature is missing
```
Preview the phone page without a phone (bridge running):
`http://127.0.0.1:8765/preview/index.html?screen=0&typing` — also `mood=focus`, `&accent=sage`, `&music`,
`&eyes=toon`, `&skin=<id>`, `&screen=1..3`.

## Codex alerts

Codex alerts are available in Chip 1.3.5 and later. They’re opt-in on both fresh installs and upgrades.
Chip can blink the phone’s torch, play a sound, or both when a local Codex turn finishes or asks for tool approval.

1. Connect your phone to Chip and open **Alerts → AI agents** in the laptop dashboard.
2. Find **Codex** and click **Install**. If it already has an older Chip hook, click **Refresh**.
3. In Codex desktop open **Settings → Hooks**, or enter `/hooks` in the CLI. Review and trust Chip’s
   **PermissionRequest** and **Stop** hooks. If you don’t see them, reopen Codex.
4. Send Codex a short prompt and let it finish. You can also click **Test** in the Chip dashboard to check
   the phone alert independently.

Set sound and torch behavior under **Alerts → Attention**. To disable Codex alerts, click **Remove** in the
**AI agents** card. Chip’s Codex hooks send a generic alert without chat text or tool details.

## Updating

Once a day the laptop checks GitHub for a new release of Chip. When there is one, the dashboard shows a banner and
**About → Updates** shows what's new; Chip also says so on the phone (switch that off with **Chip mentions updates**,
or the whole check with **Check for updates**).

- **Installed with `git clone`:** press **Update now**. Chip pulls the release, restarts the bridge, and the phone
  gets the new files by itself when it reconnects. It refuses if you've edited files in the Chip folder, so your
  changes are never overwritten.
- **Installed from a ZIP:** press **Update now** too (from 1.3.4 on). Chip downloads the release's ZIP from
  GitHub, checks it, puts the new files into the same folder and restarts. Your settings, skins and paired phone are
  kept (they live outside the Chip folder). Coming from 1.3.3 or older, or if the folder can't be written: press
  **Download**, unzip the new version over the old folder and run the installer again.

## Contributing

- **Request a feature.** Tell us what you’d like Chip to do and how you’d use it. Even a couple of sentences are enough. [Open an issue](https://github.com/Shriaman2005/deskbuddy/issues/new)
- **Report a bug.** Share what happened, what you expected, and how to reproduce it. If it’s a connection problem, include the relevant output from **Connections → Doctor**. [Report a bug](https://github.com/Shriaman2005/deskbuddy/issues/new)
- **Help with testing, documentation, or code.** Pick something you’d like to work on and see how to get started. [Contribution guide](CONTRIBUTING.md)
- **Share a skin or your setup.** Post a skin you made or a photo of Chip on your desk. [Community skin gallery](https://github.com/Shriaman2005/deskbuddy/discussions/12)

## For developers

### How it fits together
```
 Phone (Termux)                                     Laptop
 ┌────────────────────────────┐   ssh -R 8765    ┌──────────────────────────────────┐
 │ face page  127.0.0.1:8080  │ ◄──────────────► │ bridge.py  127.0.0.1:8765        │
 │ server.py  (page, torch,   │  one tunnel over │  stats, typing, dictation,       │
 │   speech, dictation)       │   home Wi-Fi     │  settings, dashboard, link       │
 │ sshd :8022 (keys only)     │                  │ platforms/{linux,windows,macos}  │
 └────────────────────────────┘                  └──────────────────────────────────┘
```

CI (`.github/workflows/ci.yml`) runs the checks on Linux, Windows and macOS on every push, including a fake phone
for the tunnel and real typing into Notepad on Windows.

## Support Chip

Chip is free and open source. If you’ve enjoyed giving your old phone a second life, you can support my work on Chip through [GitHub Sponsors](https://github.com/sponsors/Shriaman2005). Sponsorships help me spend more time testing on different devices, fixing bugs, and building new features.

## Credits and license

Chip's art and animation were designed in Claude Design. Pixel font: VT323. Weather and air quality:
[Open-Meteo](https://open-meteo.com/). Speech: [whisper.cpp](https://github.com/ggml-org/whisper.cpp).

<a href="https://origintech.live/products/deskbuddy" target="_blank"><img src="https://origintech.live/badge.svg" alt="DeskBuddy — featured on Origin Tech" width="200" height="44"></a>

[MIT License](LICENSE) © 2026 Aman Shrivastava
