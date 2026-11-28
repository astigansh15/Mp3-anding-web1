"""Extract audio + URL from a saved Speko synthesize result. usage: speko_extract.py <tool-result.txt> <out.wav>"""
import json, base64, sys
for item in json.load(open(sys.argv[1])):
    try:
        j = json.loads(item['text'])
    except Exception:
        continue
    open(sys.argv[2], 'wb').write(base64.b64decode(j['audio_base64']))
    print(j['duration_seconds'], j['expires_at'])
    print(j['url'])
