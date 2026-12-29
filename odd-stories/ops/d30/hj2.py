import json,sys,time,urllib.request
sys.path.insert(0,'/home/claude/odd')
from tts import keys
def ask(parts,js=True):
    b=json.dumps({"contents":[{"parts":parts}],"generationConfig":{"temperature":.9,**({"responseMimeType":"application/json"} if js else {})}}).encode()
    for r in range(4):
        for m in ('gemini-3.7-flash','gemini-3.8-flash','gemini-3.5-flash','gemini-flash-latest'):
            try:
                q=urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent',b,{'Content-Type':'application/json','x-goog-api-key':keys[0]})
                return m,json.loads(json.load(urllib.request.urlopen(q,timeout=90))['candidates'][0]['content']['parts'][0]['text'])
            except Exception as e: print(m,str(e)[:50],file=sys.stderr)
        time.sleep(12)
    return None,None
if __name__=='__main__':
    H={'OLD':"This jumbo jet just landed. Ten feet of its tail is gone. And everybody on board is alive. It started with one click. One button. And two hundred seventy-four people fell six miles. Here's the scary part. That button was the autopilot. And it wasn't broken. It was hiding something. And nobody on that flight deck noticed.",
'A':"This jumbo jet just landed. Ten feet of its tail is gone. Nothing hit it. Nothing exploded. The captain pressed one button, and it rolled upside down with two hundred seventy-four people inside. And here's the scary part. The autopilot wasn't broken. It was hiding something, right in front of them. See if you can spot it before the pilots do.",
'B':"Two hundred seventy-four people are upside down in this jumbo jet. Nothing hit it. Nothing exploded. The captain pressed one button. And here's the scary part. The autopilot wasn't broken. For minutes, it was hiding something from him. See if you can spot it before he does.",
'C':"In a few minutes, this jumbo jet will be upside down. The clue is already in this cockpit, and it's moving. The pilots are looking right past it. Can you see it?",
'D':"This jumbo jet flew home like this. Ten feet of its tail, ripped off. No bomb. No crash. Just one button. The captain thought that button would save them. It dropped them six miles. Because the autopilot was hiding something, right in front of his face. See if you can spot it before he does."}
    P="You simulate 40 different American YouTube viewers, ages 18-55, most tired and easily bored, who just clicked a 4-minute animated true story. For each opening (spoken in the first 20-25 s) estimate honestly the percent still watching at 5 s, 15 s and 30 s, what question they have in their head, the weakest sentence, and the percent who would stay until the END because of an unanswered question. Be strict and spread the scores. Return JSON list of {id,p5,p15,p30,to_end,question,weakest}.\n"+json.dumps(H)
    for _ in range(2):
        m,r=ask([{"text":P}]);print(m)
        for x in r or []: print(x)
