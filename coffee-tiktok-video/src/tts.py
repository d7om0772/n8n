import os, sys, json
from humain_voice.tts.client import TTSClient
from humain_voice.tts.constants import get_sample_rate
lines = json.load(open(sys.argv[1]))
out = sys.argv[2]
print("sr", get_sample_rate(None))
with TTSClient(api_key=os.environ["HUMAIN_VOICE_API_KEY"]) as c:
    for i, t in enumerate(lines):
        b = c.synthesize_sync(t, "cabd361b-cb91-4eb6-8d35-c8660bf82e7a", timeout_seconds=60)
        open(f"{out}/l{i+1}.pcm","wb").write(b)
        print(i+1, len(b), b[:4])
