#!/usr/bin/env python3
"""PreToolUse guard for comment actions (reply_to_comment, hide_comment, delete_comment) on any Schedulin server name.

  * delete_comment is never allowed (we hide, we never delete)
  * settings.comments.enabled must be true
  * the comment must be in logs/comment_cache.json (filled by comment_ledger.py from list_comments), belong to one of
    the two TORBO accounts (settings.allowed_account_ids) and not be our own comment
  * reply only: no PAUSE file, text 1..max_reply_chars, no links, no recommendation wording (the owner's rule: never
    recommend; say "ما أقدر أوصيك بشي معين" and give each option's features), never twice to the same comment,
    at most max_replies_per_hour in any 60 minutes, and at most backlog_per_day replies per Riyadh day to comments
    that arrived before settings.comments.activated_at
Blocks by exiting 2 with the reason on stderr.
"""
import json, os, re, sys
from datetime import datetime, timedelta, timezone

ROOT = os.environ.get("CLAUDE_PROJECT_DIR") or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RIYADH = timezone(timedelta(hours=3))
CACHE = os.path.join(ROOT, "logs", "comment_cache.json")
LEDGER = os.path.join(ROOT, "logs", "comment_ledger.jsonl")

URL = re.compile(r"https?://|www\.|\b[\w-]+\.(com|net|org|sa|io|ly|gg|me|co)\b", re.I)
# recommendation wording; the negated form the owner asked for is removed first
ALLOWED_NEG = re.compile(r"ما\s*(أ|ا)قدر\s*(أ|ا)وصيك|ما\s*(أ|ا)قدر\s*(أ|ا)نصحك")
RECO = re.compile(r"(أ|ا)نصح|نصيحتي|(أ|ا)وصيك|(أ|ا)وصي\s|الأفضل لك|الافضل لك|(أ|ا)حسن لك|خذ\s+(ال|[A-Za-z0-9])|اشتر(ي|ِ)?\s+(ال|[A-Za-z0-9])")


def deny(msg):
    os.makedirs(os.path.join(ROOT, "logs"), exist_ok=True)
    with open(os.path.join(ROOT, "logs", "guard_blocks.log"), "a", encoding="utf-8") as f:
        f.write(f"{datetime.now(RIYADH).isoformat(timespec='seconds')}  BLOCKED  comment_guard: {msg}\n")
    print(f"comment_guard: BLOCKED – {msg}", file=sys.stderr)
    sys.exit(2)


def parse_time(s):
    try:
        return datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except ValueError:
        return None


def ledger():
    out = []
    if os.path.exists(LEDGER):
        for line in open(LEDGER, encoding="utf-8"):
            try:
                out.append(json.loads(line))
            except Exception:
                pass
    return out


def main():
    ev = json.load(sys.stdin)
    tool = ev.get("tool_name", ""); ti = ev.get("tool_input") or {}
    name = tool.split("__")[-1]
    if name == "delete_comment":
        deny("delete_comment is not allowed (hide offensive comments, never delete)")
    if name not in ("reply_to_comment", "hide_comment"):
        return
    S = json.load(open(os.path.join(ROOT, "config", "settings.json"), encoding="utf-8"))
    C = S.get("comments") or {}
    if not C.get("enabled"):
        deny("settings.comments.enabled is false")
    cid = ti.get("id")
    cache = json.load(open(CACHE, encoding="utf-8")) if os.path.exists(CACHE) else {}
    meta = cache.get(cid)
    if not meta:
        deny(f"comment {cid} is not in the cache: call list_comments first and use an id it returned")
    if meta.get("socialAccountId") not in set(S["allowed_account_ids"]):
        deny(f"comment {cid} belongs to account {meta.get('socialAccountId')}, not a TORBO account")
    if meta.get("isFromAccount"):
        deny("this comment is our own")
    if name == "hide_comment":
        return

    if os.path.exists(os.path.join(ROOT, (S.get("publishing") or {}).get("pause_file") or "PAUSE")):
        deny("PAUSE file exists in the project root – no replies")
    msg = (ti.get("message") or "").strip()
    if not msg:
        deny("empty reply")
    if len(msg) > int(C.get("max_reply_chars", 300)):
        deny(f"reply is {len(msg)} characters, the limit is {C.get('max_reply_chars', 300)}")
    if URL.search(msg):
        deny("no links in replies (rule 9: never invent links; Instagram replies do not need them)")
    if RECO.search(ALLOWED_NEG.sub("", msg)):
        deny("recommendation wording: never recommend. Write \"ما أقدر أوصيك بشي معين، بس A مميزاته كذا وB مميزاته كذا\"")

    L = [r for r in ledger() if r.get("action") == "reply" and r.get("ok")]
    if any(r.get("comment_id") == cid for r in L):
        deny(f"already replied to comment {cid}")
    now = datetime.now(RIYADH)
    recent = [r for r in L if (t := parse_time(r.get("at"))) and now - t < timedelta(hours=1)]
    if len(recent) >= int(C.get("max_replies_per_hour", 20)):
        deny(f"{len(recent)} replies in the last hour (limit {C.get('max_replies_per_hour', 20)}): stop and leave the rest for the next run")
    act, rec = parse_time(C.get("activated_at")), parse_time(meta.get("receivedAt"))
    if act and rec and rec < act:
        today = now.strftime("%Y-%m-%d")
        used = [r for r in L if r.get("backlog") and (parse_time(r.get("at")) or now).astimezone(RIYADH).strftime("%Y-%m-%d") == today]
        if len(used) >= int(C.get("backlog_per_day", 1)):
            deny("old comment (before activation): only one old comment per day, already used today. Mark nothing, leave it for tomorrow")


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as e:  # fail closed
        print(f"comment_guard: BLOCKED – guard error {e!r}", file=sys.stderr)
        sys.exit(2)
