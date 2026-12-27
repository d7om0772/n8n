#!/usr/bin/env python3
"""PreToolUse guard for Bash: the Google AI Studio key lives only in the environment. No command may print, echo,
write or send it. scripts/tts_gemini.py reads it itself, so no command ever needs to name it."""
import json, re, sys

ev = json.load(sys.stdin)
cmd = (ev.get("tool_input") or {}).get("command", "")
bad = [r"\bGEMINI_API_KEY\b", r"\bGOOGLE_API_KEY\b", r"(^|[;&|]\s*)(printenv|env|set|export -p|declare -x)\s*($|[;&|>])",
       r"/proc/\S*/environ", r"\bos\.environ\b(?!\.get\(\s*['\"](TZ|HOME|PATH|CLAUDE_PROJECT_DIR)['\"])"]
for p in bad:
    if re.search(p, cmd):
        print("secret_guard: BLOCKED – this command could expose environment secrets (the Gemini key). "
              "Use scripts/tts_gemini.py, which reads the key itself without printing it.", file=sys.stderr)
        sys.exit(2)
