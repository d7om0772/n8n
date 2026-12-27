#!/usr/bin/env python3
"""Upload a local file to Cloudinary with credentials signed by the Cloudinary MCP tool `sign-upload`.

  1) call mcp__Cloudinary__sign-upload with uploads=[{"public_id": "torbo/<date>/<clip>", "overwrite": true}]
  2) save the tool's JSON answer verbatim to a file, e.g. <clip>/upload_sign.json
  3) python3 scripts/cloudinary_upload.py <clip>/upload_sign.json <clip>/final.mp4 [--type video]

Prints JSON {ok, secure_url, public_id, bytes, duration}. The secure_url is the ONLY media URL the team may give
Schedulin (never build or guess a URL). The sign file holds no secret (signature is one-time, bound to the params),
but delete it after use anyway.
"""
import json, sys, argparse, requests


def fmt(v):
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (list, dict)):
        return json.dumps(v, separators=(",", ":"), ensure_ascii=False)
    return str(v)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("sign_json"); ap.add_argument("file")
    ap.add_argument("--type", default="video", choices=["video", "image", "raw", "auto"])
    a = ap.parse_args()
    s = json.load(open(a.sign_json, encoding="utf-8"))
    if isinstance(s, list):
        s = s[0]
    data = {k: fmt(v) for k, v in s["upload_params"].items()}
    data["api_key"] = str(s["api_key"]); data["signature"] = s["signature"]
    url = f"https://{s.get('host', 'api.cloudinary.com')}/v1_1/{s['cloud_name']}/{a.type}/upload"
    last = None
    for attempt in range(3):
        try:
            with open(a.file, "rb") as f:
                r = requests.post(url, data=data, files={"file": f}, timeout=600)
            if r.status_code == 200:
                j = r.json()
                print(json.dumps({"ok": True, "secure_url": j.get("secure_url"), "public_id": j.get("public_id"),
                                  "bytes": j.get("bytes"), "duration": j.get("duration"), "format": j.get("format")}))
                return
            last = f"HTTP {r.status_code}: {r.text[:300]}"
            if r.status_code in (400, 401, 403):
                break
        except Exception as e:  # network
            last = str(e)
    print(json.dumps({"ok": False, "error": last}))
    sys.exit(1)


if __name__ == "__main__":
    main()
