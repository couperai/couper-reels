import sys,json,base64,urllib.request,subprocess;sys.path.insert(0,'/home/claude/odd');import tts
def go(fs):
    P=[{"text":"Transcribe each audio clip exactly, in order, writing numbers as words. Return a JSON list of strings, one per clip."}]
    for f in fs: subprocess.run(f'ffmpeg -v error -y -i {f} -ar 16000 -ac 1 /tmp/g.mp3',shell=True);P.append({"inlineData":{"mimeType":"audio/mp3","data":base64.b64encode(open('/tmp/g.mp3','rb').read()).decode()}})
    b=json.dumps({"contents":[{"parts":P}],"generationConfig":{"responseMimeType":"application/json"}}).encode()
    for m in('gemini-3.5-flash','gemini-3.5-flash','gemini-2.5-flash'):
        try: return json.loads(json.load(urllib.request.urlopen(urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent',b,{'Content-Type':'application/json','x-goog-api-key':tts.keys[0]}),timeout=180))['candidates'][0]['content']['parts'][0]['text'])
        except Exception as e: print(m,str(e)[:90])
if __name__=='__main__':
    for f,x in zip(sys.argv[1:],go(sys.argv[1:]) or []): print('##',f,x)
