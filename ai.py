"""
ai.py - the `ai` command: one entry point for a tiered "army" of AI agents.

  Tier 1  Claude Code  (paid brain)              -> ai claude
  Tier 2  Antigravity  (free weekly quota)       -> ai ag
  Tier 3  OpenCode + free models (this file)     -> ai, ai <model>, ai do, ai ask

Sections:
  1. Paths and config      - find the repo, read .env and models.yaml
  2. Git sync              - pull at start, push usage in the background at the end
  3. Usage log             - one JSONL file per device per month (never stores prompts)
  4. Models and chains     - nickname -> provider/model, fallback order, cooldowns
  5. OpenCode setup        - registers providers + the browser tool in OpenCode's config
  6. Commands              - chat, do, ask, usage, dash, models, check, setup, sync, claude, ag
  7. Entry point           - reads what you typed and calls the right command
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

import yaml

# =============================================================================
# 1. PATHS AND CONFIG
# =============================================================================
HOME = Path(__file__).resolve().parent            # the agentic-army repo folder
STATE = HOME / ".state"                           # per-device scratch (gitignored)
USAGE_DIR = HOME / "usage"                        # synced usage logs
OPENCODE_CFG = Path.home() / ".config" / "opencode" / "opencode.json"

# Words/codes in an error that mean "out of quota or rate-limited" -> try the next model.
LIMIT_SIGNS = ("429", "402", "403", "529", "rate limit", "rate_limit", "ratelimit", "quota",
               "too many requests", "exhausted", "insufficient", "overloaded", "freetieronly")
COOLDOWN_MINUTES = 15                             # how long to skip a model after a limit hit
NO_WINDOW = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0


def load_env() -> None:
    """Copy KEY=value lines from .env into the environment (real env vars win)."""
    env_file = HOME / ".env"
    if not env_file.exists():
        return
    for line in env_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        value = value.strip().strip('"').strip("'")
        if value and key.strip() not in os.environ:
            os.environ[key.strip()] = value


def load_config() -> dict:
    return yaml.safe_load((HOME / "models.yaml").read_text(encoding="utf-8"))


def device() -> str:
    return os.environ.get("AI_DEVICE") or "device"


def exe(name: str) -> str:
    """Full path of a program. On Windows, unwrap npm's .cmd shim to the real .exe
    so task text with characters like & or | is passed through safely."""
    path = shutil.which(name)
    if not path:
        raise SystemExit(f"'{name}' is not installed or not on PATH.")
    if path.lower().endswith(".cmd"):
        match = re.search(r'"%dp0%\\([^"]+\.exe)"', Path(path).read_text(errors="ignore"))
        if match and (Path(path).parent / match.group(1)).exists():
            return str(Path(path).parent / match.group(1))
    return path


# =============================================================================
# 2. GIT SYNC
# =============================================================================
def git(*args: str, timeout: int = 20) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(HOME), *args], capture_output=True, text=True,
                          timeout=timeout, creationflags=NO_WINDOW)


def sync_log(message: str) -> None:
    STATE.mkdir(exist_ok=True)
    with (STATE / "sync.log").open("a", encoding="utf-8") as f:
        f.write(f"{datetime.now():%Y-%m-%d %H:%M:%S}  {message}\n")


def git_pull() -> None:
    """Get other devices' usage. Silent; if offline or conflicted, skip and log it."""
    try:
        result = git("pull", "--rebase", "--autostash", "-q", timeout=15)
        if result.returncode != 0:
            git("rebase", "--abort")
            sync_log("pull failed: " + result.stderr.strip())
    except Exception as e:  # offline, timeout, git missing...
        sync_log(f"pull skipped: {e}")


def git_push_now() -> None:
    """Commit ONLY the usage/ folder, rebase onto the latest, push."""
    try:
        git("add", "usage")
        if git("diff", "--cached", "--quiet", "--", "usage").returncode != 0:
            git("commit", "-q", "-m", f"usage: {device()} {datetime.now():%Y-%m-%d %H:%M}",
                "--", "usage")
        git_pull()
        result = git("push", "-q", timeout=30)
        if result.returncode != 0:
            sync_log("push failed: " + result.stderr.strip())
    except Exception as e:
        sync_log(f"push skipped: {e}")


def run_in_background(*args: str, cwd: Path | str = HOME) -> None:
    """Start `python ai.py <args>` as a hidden, separate process; `ai` exits without waiting."""
    flags = (subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP) if os.name == "nt" else 0
    subprocess.Popen([sys.executable, str(HOME / "ai.py"), *args], cwd=cwd,
                     stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                     stderr=subprocess.DEVNULL, creationflags=flags, close_fds=True)


def git_push_background() -> None:
    run_in_background("_push")


# =============================================================================
# 3. USAGE LOG
# =============================================================================
_logged_something = False


def log_usage(mode: str, model: str, tokens_in: int = 0, tokens_out: int = 0,
              requests: int = 1, status: str = "ok", **extra) -> None:
    """Append one line to usage/<device>/<YYYY-MM>.jsonl. Numbers only - no prompt text, ever.
    `extra` holds task info: task id, attempt number, seconds, who asked (by/parent)."""
    global _logged_something
    record = {"t": datetime.now().astimezone().isoformat(timespec="seconds"), "device": device(),
              "mode": mode, "model": model, "requests": requests,
              "in": tokens_in, "out": tokens_out, "status": status, **extra}
    file = USAGE_DIR / device() / f"{datetime.now():%Y-%m}.jsonl"
    file.parent.mkdir(parents=True, exist_ok=True)
    with file.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")
    _logged_something = True


def caller() -> dict:
    """Who asked for this work. Claude Code marks every command it runs with CLAUDECODE=1
    and its session id, so delegated tasks link back to the exact Claude session."""
    if os.environ.get("CLAUDECODE"):
        return {"by": "claude", "parent": os.environ.get("CLAUDE_CODE_SESSION_ID", "")}
    return {"by": "you", "parent": ""}


def new_task_id() -> str:
    return f"{datetime.now():%Y%m%d-%H%M%S}-{os.urandom(2).hex()}"


def save_task_details(task_id: str, details: dict) -> None:
    """Full task record WITH text (instruction, output, tools). Stays on this device:
    .state/ is gitignored because the repo is public. The dashboard shows it locally."""
    folder = STATE / "tasks"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"{task_id}.json").write_text(json.dumps(details, indent=1), encoding="utf-8")


def read_usage() -> list[dict]:
    records = []
    for file in USAGE_DIR.glob("*/*.jsonl"):
        for line in file.read_text(encoding="utf-8").splitlines():
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    return records


# =============================================================================
# 4. MODELS AND CHAINS
# =============================================================================
def model_ref(cfg: dict, alias: str) -> str:
    m = cfg["models"][alias]
    return f"{m['provider']}/{m['id']}"          # the "provider/model" form OpenCode uses


def free_models() -> list[str]:
    """Today's OpenCode free models, asked from OpenCode once a day and cached."""
    cache = STATE / "free_models.json"
    today = datetime.now().strftime("%Y-%m-%d")
    if cache.exists():
        data = json.loads(cache.read_text())
        if data.get("date") == today:
            return data["models"]
    try:
        out = subprocess.run([exe("opencode"), "models", "opencode"], capture_output=True,
                             text=True, timeout=60, creationflags=NO_WINDOW).stdout
    except Exception:
        return []
    models = [line.strip() for line in out.splitlines() if line.strip().endswith("-free")]
    STATE.mkdir(exist_ok=True)
    cache.write_text(json.dumps({"date": today, "models": models}))
    return models


def is_target(cfg: dict, word: str) -> bool:
    return word in cfg["models"] or word in cfg["chains"] or word == "free" or "/" in word


def expand(cfg: dict, target: str) -> list[str]:
    """Turn a nickname, chain name, 'free', or raw provider/model into a list of refs."""
    if target in cfg["chains"]:
        return [ref for item in cfg["chains"][target] for ref in expand(cfg, item)]
    if target == "free":
        return free_models()
    if target in cfg["models"]:
        return [model_ref(cfg, target)]
    if "/" in target:
        return [target]
    raise SystemExit(f"Unknown model or chain: '{target}'. See `ai models`.")


def cooldowns() -> dict:
    file = STATE / "cooldowns.json"
    return json.loads(file.read_text()) if file.exists() else {}


def start_cooldown(ref: str) -> None:
    data = cooldowns()
    data[ref] = time.time() + COOLDOWN_MINUTES * 60
    STATE.mkdir(exist_ok=True)
    (STATE / "cooldowns.json").write_text(json.dumps(data))


def has_key(cfg: dict, ref: str) -> bool:
    key_env = cfg["providers"].get(ref.split("/", 1)[0], {}).get("key_env")
    return key_env is None or bool(os.environ.get(key_env))


def usable(cfg: dict, refs: list[str]) -> list[str]:
    """Drop duplicates, models without an API key, and models cooling down."""
    now, cool, seen, out = time.time(), cooldowns(), set(), []
    for ref in refs:
        if ref in seen or not has_key(cfg, ref) or cool.get(ref, 0) > now:
            continue
        seen.add(ref)
        out.append(ref)
    return out


def is_limit_error(text: str) -> bool:
    return any(sign in text.lower() for sign in LIMIT_SIGNS)


# =============================================================================
# 5. OPENCODE SETUP
# =============================================================================
def ensure_opencode_config(cfg: dict) -> None:
    """Write our providers, models and the browser tool into OpenCode's global config.
    Runs every time but only writes when something changed; your own settings are kept."""
    conf = (json.loads(OPENCODE_CFG.read_text(encoding="utf-8")) if OPENCODE_CFG.exists()
            else {"$schema": "https://opencode.ai/config.json"})
    before = json.dumps(conf, sort_keys=True)

    providers = conf.setdefault("provider", {})
    for name, p in cfg["providers"].items():
        if name == "opencode":                      # OpenCode's own free models need nothing
            continue
        entry = providers.setdefault(name, {})
        if p.get("opencode") == "custom":           # OpenCode doesn't know it: describe it
            entry.update({"npm": "@ai-sdk/openai-compatible", "name": name,
                          "options": {"baseURL": p["base_url"].rstrip("/"),
                                      "apiKey": "{env:%s}" % p["key_env"]}})
        models = entry.setdefault("models", {})
        for alias, m in cfg["models"].items():
            if m["provider"] == name:
                models.setdefault(m["id"], {"name": f"{m['id']} ({alias})"})

    # Browser tool: Playwright MCP in extension mode = drives YOUR real Chrome.
    # Prefer the global install (starts in <1s); npx works too but re-checks npm (~5s).
    shell = ["cmd", "/c"] if os.name == "nt" else []
    browser = (["playwright-mcp"] if shutil.which("playwright-mcp")
               else ["npx", "-y", "@playwright/mcp@latest"])
    conf.setdefault("mcp", {})["browser"] = {
        "type": "local", "enabled": True, "command": shell + browser + ["--extension"]}

    if json.dumps(conf, sort_keys=True) != before:
        OPENCODE_CFG.parent.mkdir(parents=True, exist_ok=True)
        OPENCODE_CFG.write_text(json.dumps(conf, indent=2), encoding="utf-8")


# =============================================================================
# 6. COMMANDS
# =============================================================================
def cmd_chat(cfg: dict, target: str, prompt: str | None = None) -> int:
    """`ai`, `ai <model>`, `ai "task"`: open OpenCode interactively in this folder."""
    refs = usable(cfg, expand(cfg, target))
    if not refs:
        print(f"No usable model for '{target}' (missing key or cooling down). Using a free model.")
        refs = usable(cfg, free_models())
    if not refs:
        raise SystemExit("No models available. Run `ai setup` to check keys.")
    ref = refs[0]
    print(f"-> OpenCode with {ref}   (switch inside with /models)")
    started_ms, task_id = time.time() * 1000, new_task_id()
    log_usage("chat", ref, requests=0, status="started", task=task_id, attempt=0, **caller())
    args = [exe("opencode"), "-m", ref] + (["--prompt", prompt] if prompt else [])
    try:
        subprocess.run(args)
    except KeyboardInterrupt:
        pass
    # Counting tokens takes a few seconds (OpenCode export), so do it + the push in the
    # background from this folder (OpenCode lists sessions per folder).
    run_in_background("_after_chat", str(started_ms), task_id, cwd=os.getcwd())
    return 0


def log_session_usage(started_ms: float, task_id: str) -> None:
    """After an interactive session, read token counts back from OpenCode's own records."""
    try:
        listing = subprocess.run([exe("opencode"), "session", "list"], capture_output=True,
                                 text=True, timeout=30, creationflags=NO_WINDOW).stdout
    except Exception:
        return
    totals: dict[str, list[int]] = {}               # ref -> [requests, in, out]
    for session_id in re.findall(r"^(ses_\S+)", listing, re.M)[:3]:   # newest first
        try:
            data = json.loads(subprocess.run([exe("opencode"), "export", session_id],
                                             capture_output=True, text=True, timeout=30,
                                             creationflags=NO_WINDOW).stdout)
        except Exception:
            continue
        for msg in data.get("messages", []):
            info = msg.get("info", {})
            if info.get("role") != "assistant" or info.get("time", {}).get("created", 0) < started_ms:
                continue
            ref = f"{info.get('providerID', '?')}/{info.get('modelID', '?')}"
            tokens = info.get("tokens", {})
            t = totals.setdefault(ref, [0, 0, 0])
            t[0] += 1
            t[1] += tokens.get("input", 0) + tokens.get("cache", {}).get("read", 0)
            t[2] += tokens.get("output", 0) + tokens.get("reasoning", 0)
    seconds = int(time.time() - started_ms / 1000)
    for ref, (reqs, tin, tout) in totals.items():
        log_usage("chat", ref, tin, tout, reqs, task=task_id, attempt=1, secs=seconds, **caller())
    if not totals:                                   # closed without sending anything
        log_usage("chat", "-", requests=0, status="empty", task=task_id, attempt=1, secs=seconds)


def run_opencode_once(ref: str, task: str, auto: bool, readonly: bool) -> dict:
    """One-shot OpenCode run. Streams progress to the screen and returns what happened:
    status, tokens, requests, seconds, the model's text output, tools it used, any error."""
    args = ([exe("opencode"), "run", "-m", ref, "--format", "json"]
            + (["--auto"] if auto else [])
            + (["--agent", "plan"] if readonly else [])   # plan = OpenCode's no-edit agent
            + [task])
    started = time.time()
    proc = subprocess.Popen(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            text=True, encoding="utf-8", errors="replace")
    result = {"model": ref, "in": 0, "out": 0, "requests": 0, "output": [], "tools": [], "error": ""}
    last_reason = ""                                # why the model's last step ended
    for line in proc.stdout:
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            result["error"] += line                 # non-JSON output = usually an error message
            continue
        part = event.get("part", {})
        kind = event.get("type")
        if kind == "text":
            print(part.get("text", ""), flush=True)
            result["output"].append(part.get("text", ""))
        elif kind == "tool_use" or part.get("type") == "tool":
            tool = part.get("tool", "?")
            print(f"   [tool] {tool}", flush=True)
            result["tools"].append(tool)
        elif kind == "step_finish":
            tok = part.get("tokens", {})
            result["in"] += tok.get("input", 0) + tok.get("cache", {}).get("read", 0)
            result["out"] += tok.get("output", 0) + tok.get("reasoning", 0)
            result["requests"] += 1
            last_reason = part.get("reason", "")
        elif kind == "error":
            result["error"] += json.dumps(event.get("error", event))
    proc.wait()
    # A run only counts as done if the model finished normally ("stop") AND said something.
    # Otherwise it was cut off (e.g. hit its output limit mid-way) - a silent failure.
    if not result["error"] and (last_reason not in ("stop", "end_turn", "") or not result["output"]):
        result["error"] = (f"model stopped without finishing (last step ended: "
                           f"'{last_reason or 'unknown'}', final message: "
                           f"{'yes' if result['output'] else 'none'}) - likely cut off")
    failed = result["error"] or (proc.returncode != 0 and not result["output"])
    result["status"] = ("limit" if is_limit_error(result["error"]) else "error") if failed else "ok"
    result["secs"] = round(time.time() - started, 1)
    result["output"] = "\n".join(result["output"])
    result["error"] = result["error"].strip()[:2000]
    return result


def cmd_do(cfg: dict, targets: list[str], task: str, auto: bool, readonly: bool) -> int:
    """`ai do [models/chains...] "task"`: one-shot, falls over to the next model on limits.
    Every attempt is logged under one task id, linked to whoever asked (you or a Claude session)."""
    refs = usable(cfg, [r for t in (targets or [cfg["default_chain"]]) for r in expand(cfg, t)])
    if not refs:
        raise SystemExit("No usable models (missing keys or all cooling down). Try `ai models`.")
    task_id, who = new_task_id(), caller()
    details = {"task": task_id, "mode": "do", "instruction": task, "readonly": readonly,
               "folder": os.getcwd(), "started": datetime.now().astimezone().isoformat(timespec="seconds"),
               **who, "attempts": []}
    # "started" marker (0 requests, 0 tokens): lets the dashboard show the task as running,
    # or as unfinished if it never gets a final status (crash, closed terminal...).
    log_usage("do", refs[0], requests=0, status="started", task=task_id, attempt=0,
              readonly=readonly, **who)
    save_task_details(task_id, {**details, "status": "running"})
    prompt, final = task, "failed"
    for attempt, ref in enumerate(refs, 1):
        print(f"-> {ref}")
        r = run_opencode_once(ref, prompt, auto, readonly)
        details["attempts"].append(r)
        log_usage("do", ref, r["in"], r["out"], max(r["requests"], 1), r["status"],
                  task=task_id, attempt=attempt, secs=r["secs"], readonly=readonly, **who)
        save_task_details(task_id, {**details, "status": "running"})   # progress so far
        if r["status"] == "ok":
            final = "ok"
            break
        if r["status"] == "limit":
            start_cooldown(ref)
            print(f"   limit reached; cooling down {COOLDOWN_MINUTES} min, trying next model")
        else:
            print(f"   failed: {r['error'][:200]}; trying next model")
        prompt = ("(A previous attempt may have partly done this task. Check the current "
                  "state first and only do what is left.)\n\n" + task)
    details["status"] = final
    save_task_details(task_id, details)
    if final != "ok":
        print("All models failed.")
    return 0 if final == "ok" else 1


def call_api(cfg: dict, ref: str, messages: list[dict], max_tokens: int | None = None) -> dict:
    """Plain chat request to a provider's OpenAI-compatible endpoint (no OpenCode)."""
    provider, model_id = ref.split("/", 1)
    p = cfg["providers"][provider]
    body = {"model": model_id, "messages": messages}
    if max_tokens:
        body["max_tokens"] = max_tokens
    request = urllib.request.Request(
        p["base_url"].rstrip("/") + "/chat/completions", data=json.dumps(body).encode(),
        headers={"Authorization": f"Bearer {os.environ[p['key_env']]}",
                 "Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=120) as response:
        return json.load(response)


def cmd_ask(cfg: dict, targets: list[str], question: str) -> int:
    """`ai ask [model] "question"`: quick answer, no files/browser, cheapest option."""
    chosen = targets or ["flash", "gptoss", "lite"]
    refs = [r for r in usable(cfg, [r for t in chosen for r in expand(cfg, t)])
            if cfg["providers"].get(r.split("/", 1)[0], {}).get("base_url")]
    if not refs:
        raise SystemExit("No API model available for `ask` (add keys to .env).")
    task_id, who = new_task_id(), caller()
    details = {"task": task_id, "mode": "ask", "instruction": question, "folder": os.getcwd(),
               "started": datetime.now().astimezone().isoformat(timespec="seconds"),
               **who, "attempts": [], "status": "failed"}
    for attempt, ref in enumerate(refs, 1):
        started = time.time()
        try:
            data = call_api(cfg, ref, [{"role": "user", "content": question}])
        except urllib.error.HTTPError as e:
            body = e.read().decode(errors="ignore")
            limited = e.code in (402, 403, 429, 529) or is_limit_error(body)
            status = "limit" if limited else "error"
            log_usage("ask", ref, status=status, task=task_id, attempt=attempt,
                      secs=round(time.time() - started, 1), **who)
            details["attempts"].append({"model": ref, "status": status, "error": body[:2000]})
            if limited:
                start_cooldown(ref)
            print(f"-> {ref}: HTTP {e.code}, trying next")
            continue
        except Exception as e:
            details["attempts"].append({"model": ref, "status": "error", "error": str(e)})
            print(f"-> {ref}: {e}, trying next")
            continue
        usage, answer = data.get("usage", {}), data["choices"][0]["message"]["content"]
        secs = round(time.time() - started, 1)
        log_usage("ask", ref, usage.get("prompt_tokens", 0), usage.get("completion_tokens", 0),
                  task=task_id, attempt=attempt, secs=secs, **who)
        details["attempts"].append({"model": ref, "status": "ok", "secs": secs, "output": answer,
                                    "in": usage.get("prompt_tokens", 0),
                                    "out": usage.get("completion_tokens", 0)})
        details["status"] = "ok"
        print(f"[{ref}]\n{answer}")
        break
    save_task_details(task_id, details)
    return 0 if details["status"] == "ok" else 1


def usage_table() -> list[dict]:
    """Per model: requests and tokens in the last 5h, today, 7 days, 30 days."""
    now = datetime.now().astimezone()
    windows = {"5h": now - timedelta(hours=5), "today": now.replace(hour=0, minute=0, second=0),
               "7d": now - timedelta(days=7), "30d": now - timedelta(days=30)}
    rows: dict[str, dict] = {}
    for r in read_usage():
        when = datetime.fromisoformat(r["t"])
        row = rows.setdefault(r["model"], {"model": r["model"], "limits_hit": 0,
                                           **{w: [0, 0] for w in windows}})
        for name, since in windows.items():
            if when >= since:
                row[name][0] += r.get("requests", 1)
                row[name][1] += r.get("in", 0) + r.get("out", 0)
        if r.get("status") == "limit" and when >= windows["today"]:
            row["limits_hit"] += 1
    return sorted(rows.values(), key=lambda row: -row["30d"][1])


def fmt(n: int) -> str:
    return f"{n / 1e6:.1f}M" if n >= 1e6 else f"{n / 1e3:.0f}k" if n >= 1e3 else str(n)


REMINDERS = ["Claude Code (5-hour + weekly limits): type /usage inside `claude`",
             "Antigravity (weekly quota): shown inside the Antigravity app"]


def cmd_usage() -> int:
    rows = usage_table()
    print(f"{'model':<48}{'5h':>12}{'today':>12}{'7 days':>12}{'30 days':>12}  limits today")
    print("-" * 110)
    for r in rows:
        cells = "".join(f"{r[w][0]:>5} {fmt(r[w][1]):>6}" for w in ("5h", "today", "7d", "30d"))
        print(f"{r['model'][:47]:<48}{cells}  {r['limits_hit'] or ''}")
    if not rows:
        print("(no usage logged yet)")
    print("\nEach cell = requests and tokens, summed across all your devices.")
    for line in REMINDERS:
        print("  * " + line)
    return 0


def cmd_dash(rest: list[str]) -> int:
    """The dashboard lives in dashboard/build.py; this just runs it (`ai dash --live` = auto-refresh)."""
    global _logged_something
    try:
        subprocess.run([sys.executable, str(HOME / "dashboard" / "build.py"), *rest], check=False)
    except KeyboardInterrupt:
        pass
    _logged_something = True                         # build.py refreshed claude-sessions.json -> push it
    return 0


def cmd_models(cfg: dict) -> int:
    now, cool = time.time(), cooldowns()
    print(f"{'nickname':<10}{'model':<42}{'tier':<6}{'good for':<40}status")
    for alias, m in cfg["models"].items():
        ref = model_ref(cfg, alias)
        status = ("no key" if not has_key(cfg, ref) else
                  f"cooling {int((cool[ref] - now) / 60) + 1}m" if cool.get(ref, 0) > now else "ready")
        print(f"{alias:<10}{ref:<42}{m.get('tier', ''):<6}{', '.join(m.get('good_for', [])):<40}{status}")
    print(f"\nfree      {len(free_models())} OpenCode free models today: "
          + ", ".join(r.split('/')[1] for r in free_models()))
    print("\nchains:  " + "   ".join(f"{k} = {' > '.join(v)}" for k, v in cfg["chains"].items()))
    return 0


def cmd_check(cfg: dict) -> int:
    """Send a tiny request to every API model and report which ones work."""
    for alias in cfg["models"]:
        ref = model_ref(cfg, alias)
        if not has_key(cfg, ref):
            print(f"  -  {alias:<10}{ref}  (no key)")
            continue
        try:
            data = call_api(cfg, ref, [{"role": "user", "content": "Reply OK"}], max_tokens=16)
            usage = data.get("usage", {})
            log_usage("check", ref, usage.get("prompt_tokens", 0), usage.get("completion_tokens", 0))
            print(f"  OK {alias:<10}{ref}")
        except urllib.error.HTTPError as e:
            print(f"  XX {alias:<10}{ref}  HTTP {e.code}: {e.read().decode(errors='ignore')[:120]}")
        except Exception as e:
            print(f"  XX {alias:<10}{ref}  {e}")
    (STATE / "free_models.json").unlink(missing_ok=True)   # force a fresh free-model list
    print(f"  {len(free_models())} OpenCode free models listed today.")
    return 0


def cmd_setup(cfg: dict) -> int:
    print(f"Repo:            {HOME}")
    print(f"Device name:     {device()}   (AI_DEVICE in .env)")
    print(f"OpenCode config: {OPENCODE_CFG}  (providers + browser tool written)")
    for name, p in cfg["providers"].items():
        if p.get("key_env"):
            print(f"Key {p['key_env']:<32}{'set' if os.environ.get(p['key_env']) else 'MISSING'}")
    print(f"Browser tool:    {'fast (global playwright-mcp)' if shutil.which('playwright-mcp') else 'slow via npx - run: npm i -g @playwright/mcp'}")
    commands_dir = Path.home() / ".claude" / "commands"       # Claude Code's global slash commands
    commands_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy(HOME / "delegate.md", commands_dir / "delegate.md")
    print(f"Claude Code:     /delegate installed ({commands_dir / 'delegate.md'})")
    print("\nBrowser, one time: install the 'Playwright MCP Bridge' extension in Chrome.\n"
          "The first browser task asks you to pick/allow a tab; after that it just works.")
    return 0


def cmd_passthrough(cfg: dict, tool: str, rest: list[str]) -> int:
    program = cfg["tools"][tool]
    if not shutil.which(program):
        raise SystemExit(f"'{program}' is not installed.")
    return subprocess.run([shutil.which(program), *(rest or (["."] if tool == "antigravity" else []))]).returncode


LIMITS_FILE = USAGE_DIR / "limits.json"           # shared by all devices (synced with usage/)
WINDOWS = {"5h": 5, "day": 24, "week": 24 * 7, "month": 24 * 30}   # rolling windows, in hours


def claude_tokens_since(hours: float) -> int:
    """Claude tokens (in+out, all devices) in the last `hours`, from dashboard/build.py's summaries."""
    since = (datetime.now(timezone.utc) - timedelta(hours=hours)).strftime("%Y-%m-%dT%H")
    total = 0
    for f in USAGE_DIR.glob("*/claude-sessions.json"):
        for s in json.loads(f.read_text(encoding="utf-8")):
            total += sum(v[1] + v[2] for hour, v in s.get("hours", {}).items() if hour >= since)
    return total


def cmd_limit(cfg: dict, rest: list[str]) -> int:
    """Set a usage budget so the dashboard can show '% used'. Two forms:
         ai limit claude 5h 42%      calibrate: Claude's /usage says 42% of the 5h limit is used now
         ai limit <model> day 1000   a plain budget, in requests per window (free models)"""
    global _logged_something
    if len(rest) != 3 or rest[1] not in WINDOWS:
        limits = json.loads(LIMITS_FILE.read_text(encoding="utf-8")) if LIMITS_FILE.exists() else {}
        print("Usage:  ai limit claude 5h|week <percent>%    (read the % from /usage inside Claude Code)")
        print("        ai limit <model> 5h|day|week|month <requests>")
        print("Current budgets:", json.dumps(limits, indent=1) if limits else "none")
        return 1
    who, window, value = rest
    limits = json.loads(LIMITS_FILE.read_text(encoding="utf-8")) if LIMITS_FILE.exists() else {}
    if who == "claude":
        if not value.endswith("%"):
            raise SystemExit("For Claude give the percent shown by /usage in Claude Code, e.g. 42%")
        subprocess.run([sys.executable, str(HOME / "dashboard" / "build.py"), "--no-open"], check=False)
        used, percent = claude_tokens_since(WINDOWS[window]), float(value.rstrip("%"))
        if used <= 0 or percent <= 0:
            raise SystemExit(f"Need some Claude usage in the last {window} and a percent above 0.")
        budget = {"tokens": round(used * 100 / percent)}
        print(f"Claude used {fmt(used)} tokens in the last {window} = {percent:g}%  ->  "
              f"budget ~ {fmt(budget['tokens'])} tokens per {window}")
    else:
        ref = ("opencode" if who in ("free", "opencode")          # all OpenCode free models together
               else model_ref(cfg, who) if who in cfg.get("models", {}) else who)
        budget = {"requests": int(value)}
        who = ref
        print(f"{who}: budget {value} requests per {window}")
    limits.setdefault(who, {})[window] = budget
    LIMITS_FILE.parent.mkdir(parents=True, exist_ok=True)
    LIMITS_FILE.write_text(json.dumps(limits, indent=1), encoding="utf-8")
    _logged_something = True                         # push it so other devices get it
    return 0


HELP = """ai - one command for your agent army

  ai                       interactive agent here, default model (AI_DEFAULT_MODEL)
  ai <model|chain>         interactive agent with that model, e.g. ai kimi
  ai "task"                interactive agent that starts on this task right away
  ai do [models] "task"    one-shot; falls over to the next model on limits
                           --yes = auto-approve   --readonly = may run commands, can't edit files
  ai ask [model] "q"       quick answer, no files or browser
  ai claude | ai ag        open Claude Code (tier 1) / Antigravity (tier 2) here
  ai usage | ai dash       usage table in the terminal / full agent dashboard in the browser
                           ai dash --live = keeps refreshing (shows running tasks)
  ai limit claude 5h 42%   tell the dashboard your real limit (% from /usage in Claude)
  ai models | ai check     list nicknames / test every model
  ai setup | ai sync       first-time checks / manual git pull+push
"""


# =============================================================================
# 7. ENTRY POINT
# =============================================================================
def dispatch(cfg: dict, args: list[str]) -> int:
    default = os.environ.get("AI_DEFAULT_MODEL") or cfg.get("default_model") or "free"
    if not args:
        return cmd_chat(cfg, default)
    command, rest = args[0], args[1:]
    if command in ("help", "-h", "--help"):
        print(HELP)
        return 0
    if command in ("do", "ask"):
        auto, readonly = "--yes" in rest, "--readonly" in rest
        rest = [a for a in rest if a not in ("--yes", "--readonly")]
        if not rest:
            raise SystemExit(f'Usage: ai {command} [models...] "your text"')
        if command == "do":
            return cmd_do(cfg, rest[:-1], rest[-1], auto, readonly)
        return cmd_ask(cfg, rest[:-1], rest[-1])
    simple = {"usage": cmd_usage, "dash": lambda: cmd_dash(rest), "models": lambda: cmd_models(cfg),
              "check": lambda: cmd_check(cfg), "limit": lambda: cmd_limit(cfg, rest), "setup": lambda: cmd_setup(cfg),
              "sync": lambda: (git_pull(), git_push_now(), print("Synced."))[-1] or 0}
    if command in simple:
        return simple[command]()
    if command == "claude":
        return cmd_passthrough(cfg, "claude", rest)
    if command == "ag":
        return cmd_passthrough(cfg, "antigravity", rest)
    if is_target(cfg, command):
        return cmd_chat(cfg, command, " ".join(rest) or None)
    if " " in command:                               # ai "some task in plain English"
        return cmd_chat(cfg, default, command)
    raise SystemExit(f"Unknown command or model: '{command}'. Try `ai help`.")


def main() -> None:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    load_env()
    args = sys.argv[1:]
    if args[:1] == ["_push"]:                        # internal: the background push process
        git_push_now()
        return
    if args[:1] == ["_after_chat"]:                  # internal: count chat tokens, then push
        log_session_usage(float(args[1]), args[2])
        git_push_now()
        return
    STATE.mkdir(exist_ok=True)
    cfg = load_config()
    puller = threading.Thread(target=git_pull, daemon=True)
    puller.start()
    if args[:1] and args[0] in ("usage", "dash"):    # these need other devices' data first
        puller.join(timeout=20)
    ensure_opencode_config(cfg)
    code = 1
    try:
        code = dispatch(cfg, args)
    finally:
        if _logged_something:
            puller.join(timeout=20)
            git_push_background()
    sys.exit(code)


if __name__ == "__main__":
    main()
