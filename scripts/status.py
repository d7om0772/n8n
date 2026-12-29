#!/usr/bin/env python3
"""Batch state for one publish date: pipeline/<YYYY-MM-DD>/status.json. Every agent reads it first and updates it.

  python3 scripts/status.py date tomorrow|today          Riyadh date (YYYY-MM-DD) – evening batch = tomorrow, night batch = today
  python3 scripts/status.py init <date>                  create the batch folder + status.json (settings: videos_per_day, publish_times)
  python3 scripts/status.py show <date>                  compact summary of every clip
  python3 scripts/status.py get  <date> <clip> [path]    print a clip (or one dotted field)
  python3 scripts/status.py set  <date> <clip> <path> <json-value>   e.g. set 2026-12-14 clip1 factcheck.status '"approved"'
  python3 scripts/status.py log  <date> <agent> <message>
  python3 scripts/status.py ready <date> production|publish        clips allowed into the next stage (JSON list)

Experiment (config/settings.json -> experiment): init tags every clip with "experiment": the experiment slot gets the
experiment name (e.g. "amd-recipe"), the other slots get "explore". No tag before start, for trial batches, or for batches
dated after split_end (one clip a day from 2026-12-31: the idea-researcher sets the tag itself when it picks a recipe idea).

Clip stages: idea -> scripted -> checked (factcheck approved|rejected) -> produced -> qa (passed|needs_fix|failed) -> scheduled|draft|not_published
"""
import json, os, re, sys
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(os.path.join(ROOT, "config", "settings.json"), encoding="utf-8"))
RIYADH = timezone(timedelta(hours=3))  # Asia/Riyadh has no DST


def path(date):
    return os.path.join(ROOT, "pipeline", date, "status.json")


def load(date):
    return json.load(open(path(date), encoding="utf-8"))


def save(date, d):
    d["updated_at"] = datetime.now(RIYADH).isoformat(timespec="seconds")
    tmp = path(date) + ".tmp"
    json.dump(d, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    os.replace(tmp, path(date))


def experiment_role(date, slot):
    """Experiment tag for a new clip in batch `date` at `slot`, or None (see docstring)."""
    e = S.get("experiment") or {}
    if not e.get("name") or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date) or date < e.get("start", "9999"):
        return None
    if e.get("split_end") and date > e["split_end"]:
        return None
    if e.get("decision") == "revert" and date > (e.get("decided_on") or e.get("end", "")):
        return None
    return e["name"] if slot == e.get("slot") else e.get("other_clips", "explore")


def clip(d, cid):
    for c in d["clips"]:
        if c["id"] == cid:
            return c
    sys.exit(f"no clip {cid}")


def setp(obj, dotted, val):
    ks = dotted.split(".")
    for k in ks[:-1]:
        obj = obj.setdefault(k, {})
    obj[ks[-1]] = val


def getp(obj, dotted):
    for k in dotted.split("."):
        obj = obj.get(k) if isinstance(obj, dict) else None
    return obj


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    cmd = a[0]
    if cmd == "date":
        now = datetime.now(RIYADH)
        print((now + timedelta(days=1 if a[1] == "tomorrow" else 0)).strftime("%Y-%m-%d"))
    elif cmd == "init":
        date = a[1]; os.makedirs(os.path.dirname(path(date)), exist_ok=True)
        if os.path.exists(path(date)):
            print("exists"); return
        n = int(S["videos_per_day"]); times = S["publish_times"]
        d = {"publish_date": date, "timezone": S["timezone"], "batch_state": "planning", "clips": [], "log": []}
        for i in range(min(n, S["max_videos_per_day_hard_cap"])):
            d["clips"].append({"id": f"clip{i+1}", "slot": times[i], "stage": "idea", "slug": None, "title": None, "pillar": None,
                               "idea": {}, "script": {}, "factcheck": {"status": "pending"},
                               "production": {"status": "pending"}, "qa": {"status": "pending", "rounds": 0, "issues": []},
                               "media_url": None, "captions": {}, "posts": {}})
            role = experiment_role(date, times[i])
            if role:
                d["clips"][-1]["experiment"] = role
        save(date, d); print(path(date))
    elif cmd == "show":
        d = load(a[1])
        print(f"{d['publish_date']}  batch={d['batch_state']}")
        for c in d["clips"]:
            print(f"  {c['id']} {c['slot']} stage={c['stage']:<13} fc={c['factcheck'].get('status'):<9} prod={c['production'].get('status'):<8} "
                  f"qa={c['qa'].get('status')}(r{c['qa'].get('rounds',0)})  " + (f"[{c['experiment']}] " if c.get("experiment") else "") + (c.get("title") or ""))
    elif cmd == "get":
        d = load(a[1]); c = clip(d, a[2])
        print(json.dumps(getp(c, a[3]) if len(a) > 3 else c, ensure_ascii=False, indent=1))
    elif cmd == "set":
        d = load(a[1]); c = clip(d, a[2])
        try:
            v = json.loads(a[4])
        except json.JSONDecodeError:
            v = a[4]
        if a[3] == "batch_state":
            d["batch_state"] = v
        else:
            setp(c, a[3], v)
        save(a[1], d); print("ok")
    elif cmd == "log":
        d = load(a[1])
        d["log"].append({"at": datetime.now(RIYADH).isoformat(timespec="seconds"), "agent": a[2], "msg": " ".join(a[3:])})
        save(a[1], d); print("ok")
    elif cmd == "ready":
        d = load(a[1]); stage = a[2]
        if stage == "production":
            ok = [c["id"] for c in d["clips"] if c["factcheck"].get("status") == "approved"]
        else:
            ok = [c["id"] for c in d["clips"] if c["factcheck"].get("status") == "approved" and c["qa"].get("status") == "passed"
                  and c.get("media_url")]
        print(json.dumps(ok))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
