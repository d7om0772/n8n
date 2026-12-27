#!/usr/bin/env python3
"""PostToolUse hook for mcp__schedulin__create_post: appends one line per created post to logs/post_ledger.jsonl.
The ledger is what publish_guard.py counts for the daily hard cap, so it is committed with every run."""
import json, os, re, sys
from datetime import datetime, timedelta, timezone

ROOT = os.environ.get("CLAUDE_PROJECT_DIR") or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RIYADH = timezone(timedelta(hours=3))


def main():
    ev = json.load(sys.stdin)
    ti = ev.get("tool_input") or {}
    resp = ev.get("tool_response")
    text = resp if isinstance(resp, str) else json.dumps(resp, ensure_ascii=False)
    if re.search(r'"isError"\s*:\s*true|HTTP [45]\d\d', text or ""):
        return
    pid = None
    m = re.search(r'\\?"id\\?"\s*:\s*\\?"([0-9a-fA-F-]{8,})', text or "")
    if m:
        pid = m.group(1)
    action = ti.get("action") or "draft"
    date = slot = None
    if ti.get("scheduledAt"):
        try:
            loc = datetime.fromisoformat(ti["scheduledAt"].replace("Z", "+00:00")).astimezone(RIYADH)
            date, slot = loc.strftime("%Y-%m-%d"), loc.strftime("%H:%M")
        except ValueError:
            pass
    rec = {"logged_at": datetime.now(RIYADH).isoformat(timespec="seconds"), "account": ti.get("socialAccountId"),
           "action": action, "scheduledAt": ti.get("scheduledAt"), "date": date, "slot": slot,
           "media": [m.get("url") for m in ti.get("media") or [] if isinstance(m, dict)], "post_id": pid}
    os.makedirs(os.path.join(ROOT, "logs"), exist_ok=True)
    with open(os.path.join(ROOT, "logs", "post_ledger.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"post_ledger: {e!r}", file=sys.stderr)
