#!/usr/bin/env python3
"""Automated technical QA for a finished TORBO clip + review sheets for the visual check.

  python3 scripts/qa_video.py <final.mp4> <qa_dir> [--voice voice.wav] [--page video/video.html]

Writes into <qa_dir>:
  auto.json        machine checks (resolution, fps, codecs, duration, loudness, A/V length match, silence at start)
  frames/*.jpg     one frame per second (+ first 3 s every 0.5 s for the hook)
  contact.jpg      all frames tiled (for the RTL / legibility / glass review)
  safezones.jpg    the same frames with the danger zones tinted red (top 300 px, bottom 380 px, left/right 146 px; settings.video.safe_zones_px)
  phone.jpg        5x3 tile at 360 px wide (phone legibility test from glass-motion-skill)
  textcheck.json   (with --page) overlay-text boxes checked against the safe zones on every 0.25 s
Exit code 0 always; read auto.json["pass"] and the sheets.
"""
import argparse, glob, json, os, re, subprocess, sys
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(os.path.join(ROOT, "config", "settings.json"), encoding="utf-8"))
V = S["video"]


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def probe(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels",
             "-of", "json", path])
    return json.loads(r.stdout)


def loudness(path):
    r = run(["ffmpeg", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"])
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    p = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r.stderr)
    return (float(m[-1]) if m else None), (float(p[-1]) if p else None)


def lead_silence(path):
    r = run(["ffmpeg", "-i", path, "-af", "silencedetect=n=-40dB:d=0.3", "-f", "null", "-"])
    st = re.findall(r"silence_start: (-?[\d.]+)", r.stderr); en = re.findall(r"silence_end: ([\d.]+)", r.stderr)
    if st and float(st[0]) <= 0.05 and en:
        return float(en[0])
    return 0.0


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("qa_dir")
    ap.add_argument("--voice"); ap.add_argument("--page")
    a = ap.parse_args()
    os.makedirs(os.path.join(a.qa_dir, "frames"), exist_ok=True)
    pr = probe(a.video)
    vs = [s for s in pr["streams"] if s["codec_type"] == "video"]; au = [s for s in pr["streams"] if s["codec_type"] == "audio"]
    dur = float(pr["format"]["duration"])
    checks = {}
    if vs:
        v = vs[0]; num, den = map(int, v["r_frame_rate"].split("/"))
        checks["resolution"] = {"value": f"{v['width']}x{v['height']}", "pass": v["width"] == V["width"] and v["height"] == V["height"]}
        checks["fps"] = {"value": round(num / den, 2), "pass": abs(num / den - V["fps"]) < 0.5}
        checks["video_codec"] = {"value": v["codec_name"], "pass": v["codec_name"] == "h264"}
    else:
        checks["video_stream"] = {"value": None, "pass": False}
    checks["audio_stream"] = {"value": au[0]["codec_name"] if au else None, "pass": bool(au) and au[0]["codec_name"] == "aac"}
    checks["duration_s"] = {"value": round(dur, 2), "target": V["target_duration_s"], "pass": V["min_duration_s"] <= dur <= V["max_duration_s"]}  # 25–35 s ± 3 (owner, 2026-12-17)
    lufs, peak = loudness(a.video)
    lo, hi = S["qa"]["loudness_lufs"]
    checks["loudness_lufs"] = {"value": lufs, "pass": lufs is not None and lo <= lufs <= hi}
    checks["true_peak_dbfs"] = {"value": peak, "pass": peak is not None and peak <= -0.5}
    ls = lead_silence(a.video)
    checks["voice_starts_within_s"] = {"value": round(ls, 2), "pass": ls <= 0.6}
    if a.voice and os.path.exists(a.voice):
        vd = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.voice]).stdout)
        # no end card (owner, 2026-12-17): the video must hold the whole talk and stop soon after the last word.
        # The talk's end comes from align/lines.json next to voice.wav (TTS files can carry trailing silence).
        lj = os.path.join(os.path.dirname(os.path.abspath(a.voice)), "align", "lines.json")
        try:
            talk = max(float(x["end"]) for x in json.load(open(lj, encoding="utf-8"))["lines"])
        except Exception:
            talk = vd
        checks["voice_fits_video"] = {"value": f"talk ends {talk:.2f}s / video {dur:.2f}s", "pass": talk <= dur + 0.05}
        checks["ends_with_talk"] = {"value": round(dur - talk, 2), "pass": dur - talk <= 1.2,
                                    "note": "the clip ends right after the last word (no end card, no tail)"}
    # frames
    fdir = os.path.join(a.qa_dir, "frames")
    for f in glob.glob(os.path.join(fdir, "*.jpg")):
        os.remove(f)
    times = sorted(set([round(x * 0.5, 2) for x in range(0, 6)] + [float(t) for t in range(3, int(dur) + 1)] + [round(dur - 0.3, 2)]))
    for t in times:
        run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(t), "-i", a.video, "-frames:v", "1", "-vf", "scale=540:-1",
             os.path.join(fdir, f"{t:06.2f}.jpg")])
    fs = sorted(glob.glob(os.path.join(fdir, "*.jpg")))
    cols, tw, th = 8, 270, 480
    sheet = Image.new("RGB", (cols * tw, th * ((len(fs) + cols - 1) // cols)), "black")
    zones = Image.new("RGB", sheet.size, "black")
    sz = V["safe_zones_px"]; k = tw / V["width"]
    for i, f in enumerate(fs):
        im = Image.open(f).convert("RGB").resize((tw, th)); lab = os.path.basename(f)[:-4] + "s"
        d = ImageDraw.Draw(im); d.rectangle((3, 3, 12 + 7 * len(lab), 21), fill="black"); d.text((7, 6), lab, fill="white")
        sheet.paste(im, ((i % cols) * tw, (i // cols) * th))
        z = im.copy(); ov = Image.new("RGBA", z.size, (0, 0, 0, 0)); dz = ImageDraw.Draw(ov)
        dz.rectangle((0, 0, tw, sz["top"] * k), fill=(255, 0, 0, 70)); dz.rectangle((0, th - sz["bottom"] * k, tw, th), fill=(255, 0, 0, 70))
        dz.rectangle((tw - sz["right"] * k, 0, tw, th), fill=(255, 0, 0, 70))
        if sz.get("left"): dz.rectangle((0, 0, sz["left"] * k, th), fill=(255, 0, 0, 70))
        z = Image.alpha_composite(z.convert("RGBA"), ov).convert("RGB"); zones.paste(z, ((i % cols) * tw, (i // cols) * th))
    sheet.save(os.path.join(a.qa_dir, "contact.jpg"), quality=82)
    zones.save(os.path.join(a.qa_dir, "safezones.jpg"), quality=82)
    run(["ffmpeg", "-loglevel", "error", "-y", "-i", a.video, "-vf", f"fps={15/max(dur,1):.4f},scale=360:-1,tile=5x3", "-frames:v", "1",
         os.path.join(a.qa_dir, "phone.png")])
    if a.page:
        r = run(["node", os.path.join(ROOT, "scripts", "page_tools.cjs"), "check", a.page, os.path.join(a.qa_dir, "textcheck.json")])
        try:
            tc = json.loads(r.stdout.strip().splitlines()[-1])
            checks["overlay_text_safe_zones"] = {"value": tc, "pass": bool(tc.get("pass"))}
        except Exception:
            checks["overlay_text_safe_zones"] = {"value": (r.stderr or r.stdout)[-300:], "pass": False}
    ok = all(c["pass"] for c in checks.values())
    res = {"video": a.video, "pass": ok, "checks": checks, "frames": len(fs),
           "sheets": ["contact.jpg", "safezones.jpg", "phone.png"]}
    json.dump(res, open(os.path.join(a.qa_dir, "auto.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps({"pass": ok, "failed": [k for k, c in checks.items() if not c["pass"]]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
