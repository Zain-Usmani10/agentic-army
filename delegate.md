---
description: Hand a simple task to a free model (via `ai do`) to save Claude usage
argument-hint: <task>
allowed-tools: Bash(ai do:*), Bash(git diff:*), Bash(git status:*), Read
---
Delegate this task to a free model instead of doing it yourself: $ARGUMENTS

1. Rewrite it as ONE self-contained instruction. The free model cannot see this
   conversation: name the exact files, the exact change, and what "done" looks like.
2. Run it from the current folder:  ai do "<instruction>"
   For coding work that needs a stronger model, use the code chain:  ai do code "<instruction>"
3. Check the result (git status / git diff, or read the files). Fix small mistakes
   yourself. If it failed, say so plainly. Report back in 2-3 lines.
