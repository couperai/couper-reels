import sys,json,base64,urllib.request
from tts import keys
b=json.dumps({"contents":[{"parts":[{"text":"Transcribe this audio exactly. Return JSON list of {word,start,end} with times in seconds to 2 decimals, for every spoken word."},{"inlineData":{"mimeType":"audio/wav","data":base64.b64encode(open(sys.argv[1],'rb').read()).decode()}}]}],"generationConfig":{"responseMimeType":"application/json"}}).encode()
for m in ('gemini-3.5-flash','gemini-3.1-flash','gemini-2.5-flash','gemini-flash-latest'):
    try:
        r=urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent',b,{'Content-Type':'application/json','x-goog-api-key':keys[0]})
        d=json.load(urllib.request.urlopen(r,timeout=90));t=d['candidates'][0]['content']['parts'][0]['text'];print(m,' '.join(f"{w['word']}@{w['start']}" for w in json.loads(t)));break
    except Exception as e: print(m,str(e)[:80])
