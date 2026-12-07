import os, sys, json, uuid, time
import requests

key = os.environ.get("HUMAIN_VOICE_API_KEY")
if not key:
    print("NO_KEY"); sys.exit(2)
VOICE = "cabd361b-cb91-4eb6-8d35-c8660bf82e7a"  # mul_abdullah (male, ars)
STYLE = sys.argv[2] if len(sys.argv) > 2 else "[conversational]"
outdir = sys.argv[1]
lines = [
 "أرابيكا ولا روبوستا؟ وش الفرق بينهم صدق؟",
 "شوف الشكل… الأرابيكا بيضاوية وشقّها متعرّج، والروبوستا مدوّرة وشقّها مستقيم.",
 "الأرابيكا تحب المرتفعات والجو المعتدل، والروبوستا تتحمل الحر والأراضي المنخفضة.",
 "والروبوستا فيها كافيين تقريبًا ضعف الأرابيكا.",
 "طعم الأرابيكا فيه حلاوة وحموضة لطيفة، والروبوستا أقوى وأمرّ وقوامها أثقل.",
 "اختر محصولك من متجرنا… وأنت تعرف وش تشرب.",
]
only = os.environ.get("ONLY")
for i, text in enumerate(lines, 1):
    if only and str(i) not in only.split(","):
        continue
    body = {"model": "nebula", "input": f"{STYLE} {text}".strip(), "voice": {"id": VOICE}, "response_format": "wav", "speed": 1.0}
    for attempt in range(3):
        try:
            r = requests.post("https://api.voice.humain.com/v1/audio/speech",
                              headers={"x-api-key": key, "content-type": "application/json",
                                       "Idempotency-Key": f"coffee-vo-{i}-{uuid.uuid4().hex[:12]}"},
                              data=json.dumps(body, ensure_ascii=False).encode("utf-8"), timeout=120)
        except Exception as e:
            print(i, "request error", type(e).__name__); time.sleep(2); continue
        if r.status_code == 200:
            p = os.path.join(outdir, f"vo_{i}.wav")
            open(p, "wb").write(r.content)
            print(i, "ok", r.headers.get("content-type"), len(r.content), "bytes")
            break
        else:
            print(i, "HTTP", r.status_code, r.text[:300])
            if r.status_code < 500: break
            time.sleep(2)
