#!/usr/bin/env python3
"""hooks.py against a temp HOME: install/remove for Claude Code, Gemini CLI and opencode keep everything else,
recognise the user's existing `python3 -I .../attention.py` lines, back up once, are idempotent, and refuse bad JSON.
Run: python3 -I laptop/tests/test_hooks.py   (never touches the real home folder)"""
import json
import os
import shutil
import sys
import tempfile
from io import StringIO
from unittest.mock import patch

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
tmp = tempfile.mkdtemp(prefix="chip-hooks-")
os.environ["HOME"] = os.environ["USERPROFILE"] = tmp
os.environ["CHIP_CONFIG_DIR"] = os.path.join(tmp, "cfg")
os.environ.pop("CODEX_HOME", None)
import hooks  # noqa: E402
import attention  # noqa: E402

fails = []


def check(name, ok, detail=""):
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"  {detail}"))
    if not ok:
        fails.append(name)


def load(agent):
    with open(hooks.target(agent), encoding="utf-8") as f:
        return json.load(f)


def put(agent, data):
    os.makedirs(os.path.dirname(hooks.target(agent)), exist_ok=True)
    with open(hooks.target(agent), "w", encoding="utf-8") as f:
        f.write(data if isinstance(data, str) else json.dumps(data, indent=2))


check("temp home in use", hooks.home() == tmp, hooks.home())
check("nothing installed in an empty home", not any(a["installed"] for a in hooks.listing()["agents"]))

# Codex owns only its two alert hooks and uses a separate user-level file.
check("Codex defaults to ~/.codex/hooks.json", hooks.target("codex") == os.path.join(tmp, ".codex", "hooks.json"))
with patch.dict(os.environ, {"CODEX_HOME": os.path.join(tmp, "custom-codex")}):
    check("Codex uses CODEX_HOME", hooks.target("codex") == os.path.join(tmp, "custom-codex", "hooks.json"))
    original = {"hooks": {"Stop": [{"hooks": [{"type": "command", "command": "echo mine"}]}]}}
    put("codex", original)
    hooks.install("codex")
    hooks.install("codex")
    data = load("codex")
    check("Codex installs each event once", hooks.status("codex")["current"]
          and len(data["hooks"]["Stop"]) == 2 and len(data["hooks"]["PermissionRequest"]) == 1, data)
    data["hooks"]["Stop"][1]["hooks"][0]["async"] = True
    put("codex", data)
    check("Codex background completion hook needs refresh", not hooks.status("codex")["current"])
    hooks.install("codex")
    check("Codex refresh waits for the completion alert", hooks.status("codex")["current"]
          and load("codex")["hooks"]["Stop"][1]["hooks"][0]["async"] is False)
    hooks.remove("codex")
    check("Codex removal preserves other hooks", load("codex") == original)

for name, active, expected_kind in (("PermissionRequest", False, "ask"), ("Stop", False, "done"),
                                    ("Stop", True, None), ("SubagentStop", False, None)):
    payload = json.dumps({"hook_event_name": name, "stop_hook_active": active, "cwd": "/private/project",
                          "last_assistant_message": "private reply", "tool_input": {"command": "private command"}})
    with (patch.object(sys, "argv", ["attention.py", "codex"]),
          patch.object(sys, "stdin", StringIO(payload)),
          patch.object(sys, "stdout", new_callable=StringIO) as output,
          patch.object(attention.urllib.request, "urlopen") as send):
        attention.main()
    check(f"Codex {name} active={active} returns no decision", json.loads(output.getvalue()) == {})
    if expected_kind is None:
        check(f"Codex {name} active={active} sends no alert", not send.called)
    else:
        body = json.loads(send.call_args.args[0].data)
        check(f"Codex {name} sends a generic alert", body == {
            "source": "Codex", "kind": expected_kind, "project": "",
            "text": "needs your approval" if name == "PermissionRequest" else "finished, waiting for you",
        }, body)

if os.name == "nt":
    folder = os.path.join(tmp, "Chip test")
    os.makedirs(folder)
    script = shutil.copyfile(hooks.ATTENTION, os.path.join(folder, "attention.py"))
    with patch.object(hooks, "ATTENTION", script), patch.object(hooks, "_short", side_effect=lambda path: path):
        result = hooks.proc.complete(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", hooks.command("codex")],
                                     input="{}", timeout=10)
    check("Codex runs from a Windows path with spaces", result.returncode == 0 and result.stdout.strip() == "{}", result.stderr)

# the user's existing hooks (copied from their real files): recognised, left as they are
old = "python3 -I /home/aman/deskbuddy/laptop/attention.py claude-code"
put("claude-code", {"theme": "dark", "hooks": {
    "PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "echo hi"}]}],
    "Notification": [{"hooks": [{"type": "command", "command": old, "timeout": 5, "async": True}]}],
    "Stop": [{"hooks": [{"type": "command", "command": old, "timeout": 5, "async": True}]}]}})
st = hooks.status("claude-code")
check("existing python3 -I lines count as installed", st["installed"], st)
before = json.dumps(load("claude-code"), sort_keys=True)
hooks.install("claude-code")
after = load("claude-code")
if hooks.command("claude-code") == old:
    check("install on the user's lines changes nothing", json.dumps(after, sort_keys=True) == before)
else:  # another python/folder: only the command is refreshed
    check("install refreshes only the command", after["hooks"]["Stop"][0]["hooks"][0]["command"] == hooks.command("claude-code")
          and after["hooks"]["Stop"][0]["hooks"][0]["timeout"] == 5 and after["theme"] == "dark")
check("a backup is made", os.path.exists(hooks.target("claude-code") + ".chip-bak"))
hooks.install("claude-code")
check("install is idempotent (one Chip entry per event)",
      all(len(load("claude-code")["hooks"][e]) == 1 for e in ("Notification", "Stop")))
hooks.remove("claude-code")
after = load("claude-code")
check("remove leaves everything else", after["theme"] == "dark" and after["hooks"]["PreToolUse"][0]["hooks"][0]["command"] == "echo hi"
      and "Notification" not in after["hooks"] and "Stop" not in after["hooks"], after)
check("not installed after remove", not hooks.status("claude-code")["installed"])
bak = open(hooks.target("claude-code") + ".chip-bak", encoding="utf-8").read()
check("the backup is the original (made once)", old in bak)
hooks.install("claude-code")
check("install after remove adds both events", hooks.status("claude-code")["installed"])
check("install adds the working hooks (Chip types along)", hooks.status("claude-code")["current"] and all(
    len(hooks._chip_entries(load("claude-code")["hooks"].get(e), "claude-code")) == 1
    for e in ("UserPromptSubmit", "PreToolUse", "PostToolUse")))
data = load("claude-code")
for e in ("UserPromptSubmit", "PreToolUse", "PostToolUse"):
    data["hooks"][e] = [g for g in data["hooks"][e] if not hooks._chip_entries([g], "claude-code")] or None
    if data["hooks"][e] is None:
        del data["hooks"][e]
put("claude-code", data)
st = hooks.status("claude-code")
check("an install without the working hooks is installed but not current", st["installed"] and not st["current"], st)
hooks.remove("claude-code")


def run_attention(agent, hook):
    sent = []
    with patch.object(attention, "post", lambda url, payload: sent.append((url.rsplit("/", 1)[1], payload))), \
            patch.object(sys, "stdin", StringIO(json.dumps(hook))), patch.object(sys, "argv", ["attention.py", agent]), \
            patch.object(sys, "stdout", StringIO()):
        attention.main()
    return sent


for ev in ("UserPromptSubmit", "PreToolUse", "PostToolUse"):
    sent = run_attention("claude-code", {"hook_event_name": ev, "cwd": "/w/proj", "prompt": "secret", "session_id": "s1"})
    check(f"Claude Code {ev} only says it is working, for its session",
          sent == [("agent", {"working": True, "session": "s1"})], sent)
sent = run_attention("claude-code", {"hook_event_name": "Stop", "cwd": "/w/proj", "session_id": "s1"})
check("Claude Code Stop ends working for its session, then alerts", [u for u, _ in sent] == ["agent", "attention"]
      and sent[0][1] == {"working": False, "session": "s1"} and sent[1][1]["kind"] == "done", sent)
sent = run_attention("claude-code", {"hook_event_name": "PreToolUse"})
check("a hook without a session id still works (shared session)", sent == [("agent", {"working": True, "session": ""})], sent)
sent = run_attention("codex", {"hook_event_name": "Stop"})
check("Codex hooks never touch working", all(u != "agent" for u, _ in sent), sent)

# a group shared with the user's own hook: only Chip's entry goes
put("gemini", {"hooks": {"AfterAgent": [{"matcher": "*", "hooks": [
    {"name": "mine", "type": "command", "command": "echo mine"},
    {"name": "deskbuddy-torch", "type": "command", "command": "python3 -I /x/attention.py gemini"}]}]}})
check("gemini line recognised under any path", hooks.status("gemini")["note"].startswith("Only some"), hooks.status("gemini"))
hooks.install("gemini")
g = load("gemini")
check("gemini: both events, user's hook kept", hooks.status("gemini")["installed"]
      and g["hooks"]["AfterAgent"][0]["hooks"][0]["command"] == "echo mine" and g["hooks"]["Notification"][0]["matcher"] == "*", g)
hooks.remove("gemini")
g = load("gemini")
check("gemini remove: only Chip's go, hooks key emptied", g["hooks"]["AfterAgent"][0]["hooks"] == [
    {"name": "mine", "type": "command", "command": "echo mine"}] and "Notification" not in g["hooks"], g)

# bad JSON is never overwritten
put("claude-code", "{ // comment\n}")
r = hooks.handle("install", "claude-code")[1]
check("invalid JSON refused, file untouched", not r["ok"] and open(hooks.target("claude-code")).read() == "{ // comment\n}", r)
check("bad request rejected", hooks.handle("install", "nope")[0] == 400 and hooks.handle("explode", "gemini")[0] == 400)

# opencode plugin
hooks.install("opencode")
check("opencode plugin written", hooks.status("opencode")["installed"] and hooks.status("opencode")["current"])
hooks.remove("opencode")
check("opencode plugin removed", not os.path.exists(hooks.target("opencode")))
put_path = hooks.target("opencode")
os.makedirs(os.path.dirname(put_path), exist_ok=True)
open(put_path, "w").write("// someone else's plugin\n")
r = hooks.handle("install", "opencode")[1]
hooks.handle("remove", "opencode")
check("a foreign opencode file is never overwritten or removed",
      not r["ok"] and open(put_path).read() == "// someone else's plugin\n", r)

# command form
cmd = hooks.command("gemini")
check("command shape", cmd.endswith("attention.py gemini") or cmd.endswith('attention.py" gemini'), cmd)
# the bridge's Typing tracker, on a fake clock: a long tool call keeps Chip typing, sessions are tracked apart
import bridge  # noqa: E402

clock = [1000.0]
with patch.object(bridge.time, "time", lambda: clock[0]):
    t = bridge.Typing.__new__(bridge.Typing)  # no key counter: only the agent half is under test
    t.lock, t.since, t.last, t.recent = bridge.threading.Lock(), 0.0, 0.0, bridge.collections.deque()
    t.agents, t.agent_since = {}, 0.0
    t.agent(True, "build")
    clock[0] += 120  # a two-minute build: no hooks while it runs
    check("a two-minute tool call keeps Chip typing", t.snapshot().get("agent") is True, t.snapshot())
    check("typing_for counts from the first hook", t.snapshot().get("typing_for") == 120, t.snapshot())
    t.agent(True, "a"), t.agent(True, "b")
    t.agent(False, "build"), t.agent(False, "a")
    check("one of three sessions still working: still typing", t.snapshot().get("agent") is True, t.snapshot())
    t.agent(False, "b")
    check("the last session finishing ends it", not t.snapshot().get("agent"), t.snapshot())
    t.agent(True, "crashed")
    clock[0] += bridge.Typing.AGENT_STALE + 1
    check("a session gone quiet past AGENT_STALE stops counting", not t.snapshot().get("agent"), t.snapshot())
    t.agent(True, "x")
    t.clear_agents()
    check("switching type-along off ends it at once", not t.snapshot().get("agent"), t.snapshot())

print("\nFAILED: " + ", ".join(fails) if fails else "\nall passed")
sys.exit(1 if fails else 0)
