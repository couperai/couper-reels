import json,base64,urllib.request,subprocess,time,sys
from tts import keys
def go(jobs):
    parts=[{"text":"Transcribe each audio clip exactly, in order. Return a JSON list of strings, one per clip."}]
    for c,a,b in jobs:
        subprocess.run(f'ffmpeg -v error -y -ss {max(0,a-.04)} -to {b+.06} -i ch{c}.wav g.wav',shell=True);parts.append({"inlineData":{"mimeType":"audio/wav","data":base64.b64encode(open('g.wav','rb').read()).decode()}})
    b=json.dumps({"contents":[{"parts":parts}],"generationConfig":{"responseMimeType":"application/json"}}).encode()
    for k in range(3):
        try:
            r=urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash:generateContent',b,{'Content-Type':'application/json','x-goog-api-key':keys[0]})
            return json.loads(json.load(urllib.request.urlopen(r,timeout=120))['candidates'][0]['content']['parts'][0]['text'])
        except Exception as e: print(str(e)[:80]);time.sleep(15)
