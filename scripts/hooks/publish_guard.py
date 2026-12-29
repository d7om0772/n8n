#!/usr/bin/env python3
"""PreToolUse guard for every Schedulin write. Enforces the owner's safety rules in code, whatever an agent decides:

  * only the two TORBO accounts (settings.allowed_account_ids) – never karaza.966 or any other connected account
  * no publish_post, no delete_post, no update_post (nothing published can be changed or removed by the team)
  * create_post only with action "schedule" or "draft" (never "now"/"queue")
  * "schedule" only if: no PAUSE file in the project root, auto_publish is on, the account is not on hold
    (settings.publishing.account_holds, e.g. a TikTok posting restriction), the time is one of settings.publish_times
    (Riyadh) in the future, that account has fewer than settings.max_videos_per_day_hard_cap for that Riyadh date, the slot
    is not taken yet, the AI-generated label is on, and every media URL belongs to a clip that the fact-checker
    approved AND QA passed (pipeline/<date>/status.json, same publish date)
  * from settings.video.no_faces_or_heads.enforced_from on: QA must also have certified qa.no_faces_or_heads = true
    (owner's rule 2026-12-25: no eyes, faces or heads, not even on objects)
Blocks by exiting 2 with the reason on stderr (Claude Code shows it to the agent).
"""
import glob, json, os, sys
from datetime import datetime, timedelta, timezone

ROOT = os.environ.get("CLAUDE_PROJECT_DIR") or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RIYADH = timezone(timedelta(hours=3))
LEDGER = os.path.join(ROOT, "logs", "post_ledger.jsonl")


def deny(msg):
    os.makedirs(os.path.join(ROOT, "logs"), exist_ok=True)
    with open(os.path.join(ROOT, "logs", "guard_blocks.log"), "a", encoding="utf-8") as f:
        f.write(f"{datetime.now(RIYADH).isoformat(timespec='seconds')}  BLOCKED  {msg}\n")
    print(f"publish_guard: BLOCKED – {msg}", file=sys.stderr)
    sys.exit(2)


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
    S = json.load(open(os.path.join(ROOT, "config", "settings.json"), encoding="utf-8"))
    allowed = set(S["allowed_account_ids"])
    name = tool.split("__")[-1]

    if name in ("publish_post", "delete_post", "update_post", "update_post_tags", "delete_tag", "update_tag"):
        deny(f"{name} is not allowed for the TORBO team (no publishing outside the schedule, no deleting or editing posts)")
    if name != "create_post":
        return  # read-only or harmless tool

    acc = ti.get("socialAccountId")
    if acc not in allowed:
        deny(f"account {acc} is not a TORBO account (allowed: {sorted(allowed)})")
    action = ti.get("action") or "draft"
    if action == "draft":
        if ti.get("scheduledAt"):
            deny("a draft must not carry scheduledAt")
        return
    if action != "schedule":
        deny(f'action "{action}" is not allowed (only "schedule" or "draft")')

    if os.path.exists(os.path.join(ROOT, S["publishing"].get("pause_file", "PAUSE"))):
        deny("PAUSE file exists in the project root – publishing is paused")
    if not S["publishing"].get("auto_publish", True):
        deny("settings.publishing.auto_publish is false")
    hold = (S["publishing"].get("account_holds") or {}).get(acc)

    raw = ti.get("scheduledAt") or ""
    try:
        when = datetime.fromisoformat(raw.replace("Z", "+00:00"))
        if when.tzinfo is None:
            deny("scheduledAt must carry an offset, e.g. 2026-12-14T17:00:00+03:00")
    except ValueError:
        deny(f"bad scheduledAt {raw!r}")
    local = when.astimezone(RIYADH)
    if local.strftime("%H:%M") not in S["publish_times"]:
        deny(f"{local:%H:%M} Riyadh is not a publish slot {S['publish_times']}")
    if local <= datetime.now(RIYADH) + timedelta(minutes=10):
        deny("scheduledAt must be at least 10 minutes in the future")
    date = local.strftime("%Y-%m-%d")
    if isinstance(hold, dict) and hold.get("until"):
        until = datetime.fromisoformat(hold["until"])
        if local < until:
            deny(f"account {acc} is on hold until {hold['until']} ({hold.get('reason', '')}): skip this platform, keep the others")

    pc = ti.get("platformConfiguration") or {}
    if S["publishing"].get("ai_generated_label") and pc.get("is_ai_generated") is not True:
        deny("platformConfiguration.is_ai_generated must be true (the voice is AI-generated)")

    cap = int(S["max_videos_per_day_hard_cap"])
    same_day = [e for e in ledger() if e.get("account") == acc and e.get("action") == "schedule" and e.get("date") == date]
    if len(same_day) >= cap:
        deny(f"daily hard cap reached: {len(same_day)}/{cap} already scheduled on {date} for this account")
    if any(e.get("slot") == local.strftime("%H:%M") for e in same_day):
        deny(f"slot {local:%H:%M} on {date} is already used for this account")

    urls = [m.get("url") for m in (ti.get("media") or []) if isinstance(m, dict)]
    if not urls:
        deny("a scheduled post needs the clip's media URL")
    sp = os.path.join(ROOT, "pipeline", date, "status.json")
    if not os.path.exists(sp):
        deny(f"no batch for {date} (pipeline/{date}/status.json)")
    st = json.load(open(sp, encoding="utf-8"))
    for u in urls:
        hit = [c for c in st.get("clips", []) if c.get("media_url") == u]
        if not hit:
            deny(f"media URL is not the media_url of any clip in pipeline/{date}")
        c = hit[0]
        if (c.get("factcheck") or {}).get("status") != "approved":
            deny(f"{c['id']} is not approved by the fact-checker")
        if (c.get("qa") or {}).get("status") != "passed":
            deny(f"{c['id']} has not passed QA")
        since = (S["video"].get("no_faces_or_heads") or {}).get("enforced_from")
        if since and date >= since and (c.get("qa") or {}).get("no_faces_or_heads") is not True:
            deny(f"{c['id']}: QA has not certified qa.no_faces_or_heads = true (CLAUDE.md rule 11). Look at every frame in qa/contact.jpg "
                 "for eyes, faces or heads (people, animals, robots, silhouettes, faces on objects); if there is any, the clip is needs_fix")
        if c.get("slot") != local.strftime("%H:%M"):
            deny(f"{c['id']} belongs to slot {c.get('slot')}, not {local:%H:%M}")


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as e:  # fail closed for writes
        print(f"publish_guard: BLOCKED – guard error {e!r}", file=sys.stderr)
        sys.exit(2)
