# 5+ hook test: a panel of simulated US viewers. A guess, not data: log it next to the real stayed% later.
import sys,json,urllib.request,time;sys.path.insert(0,'/home/claude/odd');import tts
def ask(t,temp=.9):
    b=json.dumps({"contents":[{"parts":[{"text":t}]}],"generationConfig":{"responseMimeType":"application/json","temperature":temp}}).encode()
    for m in('gemini-3.8-flash','gemini-3.7-flash','gemini-3.1-flash-lite','gemini-3-flash-preview'):
        try: return json.loads(json.load(urllib.request.urlopen(urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent',b,{'Content-Type':'application/json','x-goog-api-key':tts.keys[0]}),timeout=120))['candidates'][0]['content']['parts'][0]['text'])
        except Exception as e: print(m,str(e)[:80]);time.sleep(12)
def judge(name,H):
    txt='\n'.join(f'{i+1}. PICTURE: {p} | TEXT ON SCREEN: {t} | FIRST SPOKEN LINE: {s}' for i,(p,t,s) in enumerate(H))
    P=f"""You simulate 20 different US adults (18-65) flicking fast through YouTube Shorts, bored, thumb moving, sound sometimes off. For each opening below decide how many of the 20 would still be watching at 3 seconds. Be harsh: an average Short keeps 10-12 of 20. Calibration from this channel's real data: 'Who put a tiny table in your pizza?' kept 60%, 'This sidewalk is broken on purpose' kept 56%, 'Your office thermostat might be fake' 21%, a glass jar with bells and 'Put the screwdriver down' 4%.
Also score 0-10: fomo = 'if I skip I will miss something others know / that could matter to me'; clear = understood with sound off in 1 second; honest = does not overpromise.
Openings:
{txt}
Return JSON list: [{{"n":1,"stay":0-20,"fomo":0-10,"clear":0-10,"honest":0-10,"why_swipe":"short"}}]"""
    A={}
    for k in range(3):
        for r in ask(P) or []: A.setdefault(r['n'],[]).append(r)
    out=[]
    for n,r in A.items(): m=lambda k:round(sum(x[k] for x in r)/len(r),1); out.append((m('stay')*5,m('fomo'),m('clear'),m('honest'),n,H[n-1][2],r[0]['why_swipe']))
    out.sort(reverse=True);print('##',name)
    for o in out: print(f'stay {o[0]:.0f}% fomo {o[1]} clear {o[2]} honest {o[3]} | {o[4]}. {o[5]} | {o[6]}')
    return out
if __name__=='__main__':
    pl='airplane cockpit seen from the seat, pilot slumps sideways, nose drops, ocean fills the windshield, altitude number falling fast'
    judge('PLANE',[(pl,"PILOT'S OUT","Your pilot just passed out. You're flying now."),
    (pl,"DON'T PULL HARD","Your pilot just passed out. Pull hard, and the wings come off."),
    ('small plane in a steep dive toward the sea, a passenger grabbing the controls',"ZERO TRAINING","He never flew a plane. He has sixteen seconds."),
    (pl,"YOU HAVE 1 MOVE","If your pilot passes out, most people do the wrong thing first."),
    ('small plane touching down, smoke from the tires','NOT A PILOT','The man landing this plane is not a pilot.'),
    (pl,'COULD YOU LAND IT?','Could you land a plane with zero training? He had to.'),
    (pl,'3,600 FT IN 16 SECONDS',"This plane is falling. And you're the only one awake up front.")])
    b9='a 9-volt battery held in close-up, its metal shell pops open and six skinny batteries jump out'
    judge('BATTERY',[(b9,'NOT 1 BATTERY',"This isn't one battery. It's six."),
    (b9,"IT'S 6 BATTERIES","You've had six secret batteries in your house this whole time."),
    ('AAA and AA battery side by side, then an empty glowing slot shaped like a battery','WHERE IS A?',"Double A. Triple A. So where's the A?"),
    (b9,'NOBODY TOLD YOU?',"Nobody told you what's inside a nine-volt?"),
    ('store shelf of batteries, one hook empty with a question mark','THEY SKIPPED ONE',"Stores stopped selling one battery size, and nobody noticed."),
    (b9,'STOP CALLING IT A BATTERY',"Your smoke alarm is hiding six tiny batteries.")])
