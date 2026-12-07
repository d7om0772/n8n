#!/bin/bash
# usage: tts.sh out.wav "text"
python3 -c 'import json,sys; print(json.dumps({"model":"nebula","input":sys.argv[1],"voice":{"id":"cabd361b-cb91-4eb6-8d35-c8660bf82e7a"},"response_format":"wav"}))' "$2" > req.json
curl -sS -X POST https://api.voice.humain.com/v1/audio/speech -H "x-api-key: $HUMAIN_VOICE_API_KEY" -H "content-type: application/json" --data @req.json -o "$1" -w "%{http_code}\n"
