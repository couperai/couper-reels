import re,glob,json,base64,urllib.request,urllib.error,wave,sys
t=open(sorted(glob.glob('/mnt/user-data/uploads/f38b64b7*'))[0]).read()
keys=[re.search(r'Free Gemini Api key \((AQ\.[\w-]+)\)',t).group(1),re.search(r'GEMINI=your-(AQ\.[\w-]+)',t).group(1)]
def tts(text,out,voice='Puck'):
    b=json.dumps({"contents":[{"parts":[{"text":text}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":voice}}}}}).encode()
    for i,k in enumerate(keys):
        r=urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/models/gemini-3.1-flash-tts-preview:generateContent',b,{'Content-Type':'application/json','x-goog-api-key':k})
        try:
            d=json.load(urllib.request.urlopen(r,timeout=120));p=d['candidates'][0]['content']['parts'][0]['inlineData']['data']
            w=wave.open(out,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes(base64.b64decode(p));w.close();print(out,'ok key',i);return True
        except urllib.error.HTTPError as e: print('key',i,e.code,re.sub(r'AQ\.\S+','[key]',e.read().decode()[:250]))
        except Exception as e: print('key',i,type(e).__name__,str(e)[:200])
    return False
S="""You press the button. You wait. The light changes.

[low voice] You didn't do that.

In New York City, most of these buttons were switched off decades ago. The city knew. They left them up anyway.

[whispering] And the reason... has a price tag."""
if __name__=='__main__':
    tts("Say in a dry, suspenseful, slightly amused American storyteller voice with a natural General American accent, at a brisk pace:\n\n"+S,'vo1.wav')
