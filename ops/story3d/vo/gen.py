import sys,os,json,base64,urllib.request,re
sys.path.insert(0,'/home/claude/series');import voice
O='/home/claude/story3d/vo'
t=open(O+'/script.txt').read().split('\n\n')
parts=[t[0:5],t[5:9],t[9:]]   # story halves, same voice + same direction
lead="Say as a warm, emotional Indian documentary storyteller, natural conversational Hindi, clear pause between paragraphs:\n\n"
def one(tx,k):
    b={"contents":[{"parts":[{"text":tx}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":"Puck"}}}}}
    r=urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/models/gemini-3.1-flash-tts-preview:generateContent',data=json.dumps(b).encode(),headers={'Content-Type':'application/json','x-goog-api-key':k})
    try:j=json.load(urllib.request.urlopen(r,timeout=300))
    except Exception as e:return None,str(getattr(e,'code',e))
    c=j.get('candidates',[{}])[0]
    if 'content' in c and c['content'].get('parts'):return base64.b64decode(c['content']['parts'][0]['inlineData']['data']),None
    return None,json.dumps({k:v for k,v in j.items() if k!='usageMetadata'})[:200]
for i,p in enumerate(parts):
    if os.path.exists(f'{O}/part{i}.wav'):continue
    tx=lead+'\n\n'.join(p)
    for a in range(5):
        k=voice.keys('GEMINI')[(a+1)%2] if len(voice.keys('GEMINI'))>1 else voice.keys('GEMINI')[0]
        d,e=one(tx,k);print(i,a,e or len(d)/48000,flush=True)
        if d:
            open(f'{O}/r.pcm','wb').write(d);voice.sh(f'ffmpeg -y -f s16le -ar 24000 -ac 1 -i {O}/r.pcm {O}/part{i}.wav');break
        if a==2:tx=re.sub(r'\[[^\]]*\] ?','',tx)
