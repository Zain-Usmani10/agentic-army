"""
dashboard/build.py - collects every agent's activity into one page and opens it.

Data sources, merged:
  1. usage/<device>/*.jsonl             every call made through `ai` (all devices, synced by git)
  2. ~/.claude/projects/**/*.jsonl      Claude Code's own logs: tokens per Claude session.
                                        Summarized into usage/<device>/claude-sessions.json
                                        so your other devices see Claude's numbers too.
  3. .state/tasks/*.json                full task text: instruction, output, tools, errors
                                        (this device only - the repo is public)

Output: .state/dashboard.html (gitignored, since it contains your task text).
Run with `ai dash`, or directly: python dashboard/build.py
"""
import json
import sys
import time
import webbrowser
from datetime import datetime, timedelta, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
import ai  # noqa: E402  - reuse ai.py's paths and helpers (device, read_usage, ...)

CLAUDE_LOGS = Path.home() / ".claude" / "projects"
KEEP_DAYS = 30


def claude_sessions() -> list[dict]:
    """Read Claude Code's logs: one summary per session (numbers only, no conversation text)."""
    cutoff = datetime.now(timezone.utc) - timedelta(days=KEEP_DAYS)
    seen, sessions = set(), {}
    for file in CLAUDE_LOGS.glob("**/*.jsonl"):
        if datetime.fromtimestamp(file.stat().st_mtime, timezone.utc) < cutoff:
            continue
        with file.open(encoding="utf-8", errors="ignore") as f:
            for line in f:
                if '"usage"' not in line:            # fast skip: only model replies carry usage
                    continue
                try:
                    record = json.loads(line)
                except json.JSONDecodeError:
                    continue
                msg = record.get("message") or {}
                usage = msg.get("usage")
                if record.get("type") != "assistant" or not isinstance(usage, dict):
                    continue
                key = msg.get("id") or record.get("uuid")   # one reply can span several lines
                if key in seen:
                    continue
                seen.add(key)
                ts = record.get("timestamp", "")
                sid = record.get("sessionId") or file.stem
                s = sessions.setdefault(sid, {
                    "session": sid, "device": ai.device(),
                    "project": Path(record.get("cwd") or "").name,
                    "start": ts, "end": ts, "requests": 0, "in": 0, "cache_read": 0, "out": 0,
                    "subagent_requests": 0, "models": {}, "hours": {}})
                tokens_in = usage.get("input_tokens", 0) + usage.get("cache_creation_input_tokens", 0)
                tokens_out = usage.get("output_tokens", 0)
                s["start"], s["end"] = min(s["start"], ts), max(s["end"], ts)
                s["requests"] += 1
                s["in"] += tokens_in
                s["out"] += tokens_out
                s["cache_read"] += usage.get("cache_read_input_tokens", 0)
                model = msg.get("model", "?")
                s["models"][model] = s["models"].get(model, 0) + 1
                if record.get("isSidechain"):        # Claude's own subagents
                    s["subagent_requests"] += 1
                hour = s["hours"].setdefault(ts[:13], [0, 0, 0])   # per UTC hour, for 5h/day windows
                hour[0] += 1
                hour[1] += tokens_in
                hour[2] += tokens_out
    return sorted(sessions.values(), key=lambda s: s["start"])


def build(open_browser: bool = True) -> Path:
    ai.load_env()

    # 1. Refresh this device's Claude summary (only rewrite if it changed -> fewer git commits).
    mine = ai.USAGE_DIR / ai.device() / "claude-sessions.json"
    mine.parent.mkdir(parents=True, exist_ok=True)
    fresh = json.dumps(claude_sessions())
    if not mine.exists() or mine.read_text(encoding="utf-8") != fresh:
        mine.write_text(fresh, encoding="utf-8")

    # 2. Gather everything.
    claude = [s for f in ai.USAGE_DIR.glob("*/claude-sessions.json")
              for s in json.loads(f.read_text(encoding="utf-8"))]
    details = {}
    for f in (ai.STATE / "tasks").glob("*.json"):
        d = json.loads(f.read_text(encoding="utf-8"))
        details[d["task"]] = d
    data = {"generated": datetime.now().astimezone().isoformat(timespec="seconds"),
            "device": ai.device(), "usage": ai.read_usage(), "claude": claude, "details": details,
            "limits": json.loads(ai.LIMITS_FILE.read_text(encoding="utf-8")) if ai.LIMITS_FILE.exists() else {}}

    # 3. Put the data into the page template and open it.
    template = (Path(__file__).parent / "template.html").read_text(encoding="utf-8")
    page = template.replace("/*DATA*/null", json.dumps(data).replace("</", "<\\/"))
    out = ai.STATE / "dashboard.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page, encoding="utf-8")
    if open_browser:
        webbrowser.open(out.as_uri())
    if open_browser:
        print(f"Dashboard: {out}")
    return out


def live(every: int = 10) -> None:
    """Rebuild every few seconds; the page (with Live on) reloads itself to pick it up."""
    build(open_browser=True)
    print(f"Live mode: rebuilding every {every}s. Ctrl+C to stop.")
    try:
        while True:
            time.sleep(every)
            ai.git_pull()                            # other devices' activity too
            build(open_browser=False)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    if "--live" in sys.argv:
        live()
    else:
        build(open_browser="--no-open" not in sys.argv)
