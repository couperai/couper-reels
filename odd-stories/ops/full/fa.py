import re,json,subprocess
from pocketsphinx import Decoder
from script import CH
CH2=[[("s","You press the button. You wait. The light changes. You didn't do that. In New York City, most of these buttons were switched off decades ago. The city knew. They left them up anyway. And the reason has a price tag.")]]
def cl(w): return re.sub(r"[^a-z']",'',w.lower().replace('-',' ').replace(' ',''))
W={}
for i,c in enumerate(CH):
    pcm=subprocess.run(f'ffmpeg -v error -i ch{i}.wav -ar 16000 -ac 1 -f s16le -',shell=True,capture_output=True).stdout
    d=Decoder(samprate=16000,loglevel='FATAL')
    toks=[];
    for lid,t in c:
        for w in t.split():
            ps=[re.sub(r"[^a-z']",'',p) for p in w.lower().replace('u.s.','us').split('-')];ps=[p for p in ps if p]
            for q,p in enumerate(ps): toks.append((lid,w if q==0 else None,p))
    add={'langer':'L AE NG ER','techs':'T EH K S','thermostat':'TH ER M AH S T AE T','ahh':'AA','commissioner':'K AH M IH SH AH N ER','us':'Y UW EH S','primeggia':'P R IH M'}
    for w in {p for _,_,p in toks}:
        if d.lookup_word(w) is None or w in('us',): 
            if w=='us': d.add_word('yues',add['us'],True)
            elif w in add: d.add_word(w,add[w],True)
            else: print('OOV',w)
    d.set_align_text(' '.join('yues' if p=='us' and lid=='d3' else p for lid,_,p in toks));d.start_utt();d.process_raw(pcm,full_utt=True);d.end_utt()
    if d.hyp() is None: print('fail',i);continue
    al=[(re.sub(r'\(\d+\)','',s.word),s.start_frame/100,s.end_frame/100) for s in d.seg() if s.word not in('<s>','</s>','<sil>') and not s.word.startswith('[') and not s.word.startswith('+')]
    print(i,len(al),len(toks))
    r=[]
    for (lid,w,p),(aw,a,b) in zip(toks,al):
        if w is None: r[-1][3]=b
        else: r.append([lid,w,a,b])
    for lid,w,a,b in r: W.setdefault(lid,[]).append([w,round(a,2),round(b,2)])
json.dump(dict(W=W,ch={l:i for i,c in enumerate(CH) for l,_ in c}),open('align.json','w'))
for l in W: print(l,W[l][0][1],W[l][-1][2],end=' | ')
