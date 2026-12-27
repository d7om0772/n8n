#!/usr/bin/env python3
"""Production helper around glass-motion-skill for one clip folder (pipeline/<date>/<clip>/).

  python3 scripts/build_clip.py prep   <clip_dir>                  copy template + skill fonts into <clip_dir>/video/
  python3 scripts/build_clip.py stills <clip_dir> t1 t2 ...        render stills + storyboard sheet (video/stills, video/sheet.jpg)
  python3 scripts/build_clip.py check  <clip_dir>                  overlay text vs safe zones + fonts + page errors (video/check.json)
  python3 scripts/build_clip.py final  <clip_dir>                  cues -> sound mix (voice.wav + SFX) -> final.mp4

The skill folder is located automatically (any installed copy of glass-motion-skill) or via GLASS_SKILL_DIR.
"""
import glob, json, os, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(os.path.join(ROOT, "config", "settings.json"), encoding="utf-8"))


def skill_dir():
    d = os.environ.get("GLASS_SKILL_DIR")
    if d and os.path.isdir(d):
        return d
    pats = [os.path.expanduser("~/.claude/plugins/**/glass-motion-skill/skills/glass-motion-skill"),
            os.path.expanduser("~/.claude/skills/**/glass-motion-skill"),   # cloud runner: ~/.claude/skills/synced/<id>/glass-motion-skill
            os.path.expanduser("~/.claude/**/glass-motion-skill"),
            "/root/.claude/plugins/**/skills/glass-motion-skill", "/root/.claude/skills/**/glass-motion-skill"]
    for p in pats:
        hits = [h for h in glob.glob(p, recursive=True) if os.path.exists(os.path.join(h, "scripts", "render.mjs"))]
        if hits:
            return hits[0]
    sys.exit("glass-motion-skill not found: set GLASS_SKILL_DIR or install the plugin")


def sh(cmd, **kw):
    print("+", " ".join(cmd)[:200], flush=True)
    r = subprocess.run(cmd, **kw)
    if r.returncode:
        sys.exit(f"failed ({r.returncode}): {cmd[0]} {cmd[1] if len(cmd) > 1 else ''}")
    return r


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    mode, clip = sys.argv[1], os.path.abspath(sys.argv[2])
    sk = skill_dir(); vid = os.path.join(clip, "video"); page = os.path.join(vid, "video.html")
    if mode == "prep":
        os.makedirs(os.path.join(vid, "fonts"), exist_ok=True)
        if not os.path.exists(page):
            shutil.copy(os.path.join(ROOT, S["video"]["template"]), page)
        for f in glob.glob(os.path.join(sk, "assets", "fonts", "*.woff2")):
            shutil.copy(f, os.path.join(vid, "fonts"))
        print(json.dumps({"page": page, "skill": sk}))
    elif mode == "stills":
        ts = sys.argv[3:] or ["0.5", "2", "5", "10"]
        out = os.path.join(vid, "stills"); shutil.rmtree(out, ignore_errors=True)
        sh(["node", os.path.join(sk, "scripts", "render.mjs"), "stills", page, out, *ts])
        sh(["python3", os.path.join(sk, "scripts", "contact_sheet.py"), out, os.path.join(vid, "sheet.jpg"), "--cols", str(min(5, len(ts)))])
        print(os.path.join(vid, "sheet.jpg"))
    elif mode == "check":
        sh(["node", os.path.join(ROOT, "scripts", "page_tools.cjs"), "check", page, os.path.join(vid, "check.json")])
    elif mode == "final":
        voice = os.path.join(clip, "voice.wav")
        if not os.path.exists(voice):
            sys.exit("voice.wav missing")
        cues = os.path.join(clip, "cues.json"); mix = os.path.join(clip, "mix.wav"); out = os.path.join(clip, "final.mp4")
        r = sh(["node", os.path.join(ROOT, "scripts", "page_tools.cjs"), "cues", page, cues], capture_output=True, text=True)
        total = json.loads(r.stdout.strip().splitlines()[-1]).get("total")
        cmd = ["python3", os.path.join(sk, "scripts", "sound.py"), cues, voice, mix]
        if total:
            cmd += ["--len", str(total)]
        sh(cmd)
        sh(["node", os.path.join(sk, "scripts", "render.mjs"), "video", page, out, "--fps", str(S["video"]["fps"]), "--scale", "1", "--audio", mix])
        p = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out], capture_output=True, text=True)
        print(json.dumps({"final": out, "duration_s": round(float(p.stdout or 0), 2)}))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
