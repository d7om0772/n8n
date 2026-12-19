#!/usr/bin/env python3
"""PostToolUse hook for Schedulin comment tools (any server name).

  * list_comments  -> merges every returned comment's id, account, platform, post and times into logs/comment_cache.json
                      (local only, not committed: comment_guard.py checks replies against it)
  * reply_to_comment / hide_comment -> appends one line to logs/comment_ledger.jsonl (committed). comment_guard.py uses
                      it for "never twice", the hourly cap and the one-old-comment-per-day rule.
No usernames or comment text are stored (the repository is public).
"""
import json, os, re, sys
from datetime import datetime, timedelta, timezone

ROOT = os.environ.get("CLAUDE_PROJECT_DIR") or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RIYADH = timezone(timedelta(hours=3))
CACHE = os.path.join(ROOT, "logs", "comment_cache.json")
LEDGER = os.path.join(ROOT, "logs", "comment_ledger.jsonl")
KEEP = ("socialAccountId", "platform", "postId", "parentExternalCommentId", "isFromAccount", "receivedAt", "postedAt")


def response_text(resp):
    if isinstance(resp, str):
        return resp
    if isinstance(resp, list):
        return "\n".join(b.get("text", "") if isinstance(b, dict) else str(b) for b in resp)
    if isinstance(resp, dict):
        if isinstance(resp.get("content"), list):
            return response_text(resp["content"])
        return json.dumps(resp, ensure_ascii=False)
    return str(resp or "")


def failed(text):
    return bool(re.search(r'"isError"\s*:\s*true|HTTP [45]\d\d|Error [45]\d\d|"status"\s*:\s*[45]\d\d', text or ""))


def main():
    ev = json.load(sys.stdin)
    name = ev.get("tool_name", "").split("__")[-1]
    ti = ev.get("tool_input") or {}
    text = response_text(ev.get("tool_response"))
    os.makedirs(os.path.join(ROOT, "logs"), exist_ok=True)

    if name == "list_comments":
        if failed(text):
            return
        try:
            data = json.loads(text).get("data") or []
        except Exception:
            return
        cache = json.load(open(CACHE, encoding="utf-8")) if os.path.exists(CACHE) else {}
        for c in data:
            if isinstance(c, dict) and c.get("id"):
                cache[c["id"]] = {k: c.get(k) for k in KEEP}
        tmp = CACHE + ".tmp"
        json.dump(cache, open(tmp, "w", encoding="utf-8"), ensure_ascii=False)
        os.replace(tmp, CACHE)
        return

    if name not in ("reply_to_comment", "hide_comment"):
        return
    S = json.load(open(os.path.join(ROOT, "config", "settings.json"), encoding="utf-8"))
    cache = json.load(open(CACHE, encoding="utf-8")) if os.path.exists(CACHE) else {}
    meta = cache.get(ti.get("id")) or {}
    act = (S.get("comments") or {}).get("activated_at")
    backlog = False
    try:
        backlog = bool(act and meta.get("receivedAt") and
                       datetime.fromisoformat(meta["receivedAt"].replace("Z", "+00:00")) < datetime.fromisoformat(act))
    except ValueError:
        pass
    rec = {"at": datetime.now(RIYADH).isoformat(timespec="seconds"),
           "action": "reply" if name == "reply_to_comment" else ("hide" if ti.get("hidden", True) else "unhide"),
           "comment_id": ti.get("id"), "platform": meta.get("platform"), "account": meta.get("socialAccountId"),
           "post_id": meta.get("postId"), "backlog": backlog, "ok": not failed(text)}
    if name == "reply_to_comment":
        rec["reply"] = ti.get("message")
    with open(LEDGER, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"comment_ledger: {e!r}", file=sys.stderr)
