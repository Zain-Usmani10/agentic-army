---
description: Hand work to free models via `ai do` to save Claude usage. Use proactively for simple, well-defined steps (boilerplate, renames, formatting, small scripts, writing tests, summarizing long logs/output, exploratory browser testing), running them in the background while you keep working. Usage - /delegate [model] <task>
argument-hint: "[model] <task>   e.g. kimi refactor utils.py"
allowed-tools: Bash(ai do:*), Bash(ai ask:*), Bash(ai models:*), Bash(git diff:*), Bash(git status:*), Read
---
Delegate this to a free model instead of doing it yourself: $ARGUMENTS

## 1. Pick the model
If the first word above is a model nickname or chain from `ai models` (e.g. kimi, flash,
flash36, lite, gptoss, code, bulk, basic, free), use it and treat the rest as the task.
Otherwise the whole text is the task and you pick:
- trivial edits, formatting, boilerplate -> no model (default chain, free models first)
- real coding work -> `code`
- summarizing big logs / bulk text -> `bulk`
- anything needing a browser or screenshots -> `flash36`

## 2. Write ONE self-contained instruction
The free model cannot see this conversation. Name the exact files, the exact change,
and what "done" looks like. Keep it short and concrete.

## 3. Run it
    ai do [model] "<instruction>"
- If you have other work to do meanwhile, run it in the BACKGROUND and keep going;
  you will be notified when it finishes.
- Add `--readonly` when the free model should only look and run commands, not edit files:
  always for testers/reviewers that run while you are editing the same project.

## Delegating testing
- Running an existing test suite needs no model: run it yourself (in the background).
- Delegate: summarizing long test/log output, writing new tests, exploratory testing
  (e.g. clicking through a web UI with flash36).
- Testers must report EVIDENCE: the exact command run, its exit code, and failing test
  names with the error lines. Never accept "all tests pass" without that; re-run anything
  important yourself before relying on it.

## 4. Check and report
Look at the result (git status / git diff, or read the files). Fix small mistakes yourself.
If it failed, say so plainly. Report back in 2-3 lines: what was done, by which model.
Every run is logged in the dashboard (`ai dash`), linked to this Claude session.
