import os, sys, json, time, threading
import socketio

key = os.environ.get("HUMAIN_VOICE_API_KEY")
if not key:
    print("NO_KEY"); sys.exit(2)
URL = "https://api.voice.humain.com"
sio = socketio.Client(reconnection=False, logger=False, engineio_logger=False)
done = threading.Event()
result = {}

@sio.on("tts_voice_list_result")
def on_list(data):
    result["data"] = data
    done.set()

@sio.on("*")
def catch_all(event, *args):
    result.setdefault("other", []).append({"event": event, "args": str(args)[:500]})

try:
    sio.connect(URL, headers={"x-api-key": key, "Origin": URL}, transports=["websocket"], wait_timeout=20)
except Exception as e:
    print("CONNECT_ERROR", type(e).__name__, str(e)[:300]); sys.exit(1)
sio.emit("tts_voice_list", {})
done.wait(20)
sio.disconnect()
print(json.dumps(result, ensure_ascii=False, indent=1)[:6000])
