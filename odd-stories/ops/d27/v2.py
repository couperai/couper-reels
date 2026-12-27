import sys,json,base64,wave,urllib.request,urllib.error,re;sys.path.insert(0,'/home/claude/odd');import tts;from script import L
P="Say in a suspenseful, warm American storyteller voice with a natural General American accent:\n\n"
def go(t,out):
    b=json.dumps({"contents":[{"parts":[{"text":t}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":"Puck"}}}}}).encode()
    try:
        d=json.load(urllib.request.urlopen(urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/models/gemini-3.1-flash-tts-preview:generateContent',b,{'Content-Type':'application/json','x-goog-api-key':tts.keys[0]}),timeout=180))
        c=d.get('candidates',[{}])[0]
        if 'content' not in c: print(out,'NO',c.get('finishReason'),d.get('promptFeedback'));return False
        w=wave.open(out,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes(base64.b64decode(c['content']['parts'][0]['inlineData']['data']));w.close();print(out,'ok');return True
    except urllib.error.HTTPError as e: print(out,e.code,re.sub(r'AQ\.\S+','[key]',e.read().decode()[:300]))
if __name__=='__main__':
    for nm,c in (('L0a',L[0][:8]),('L0b',L[0][8:]),('L1a',L[1][:9]),('L1b',L[1][9:])):
        go(P+'\n\n'.join(x for _,x in c),nm+'.wav')
