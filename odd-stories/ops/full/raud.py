# builds reel audio + word timings; usage: raud.build(n)
import re,json,subprocess
src=open('aud.py').read();i=src.index("o=OFF;e=[");exec(src[:i])
from pocketsphinx import Decoder
import gfx
RL={1:dict(h=(0,4.42),c=(4.58,13.40),seg=(102.98,122.40),ht="This elevator button has been ignoring you since 1990.|This elevator button has been ignoring you since nineteen ninety",ct="So be honest. How many times do you press it? Tell me in the comments, send this to the person who won't stop pushing it, and follow for more odd stories."),
 2:dict(h=(13.72,16.95),c=(17.25,24.84),seg=(122.44,151.05),ht="Your office thermostat... might be fake.",ct="So, is yours real? Go check. Then tell me in the comments, share this with your coldest coworker, and follow for more odd stories.")}
def align(wav,text):
    pcm=subprocess.run(f'ffmpeg -v error -i {wav} -ar 16000 -ac 1 -f s16le -',shell=True,capture_output=True).stdout;d=Decoder(samprate=16000,loglevel='FATAL');ws=[re.sub(r"[^a-z']",'',w.lower()) for w in text.split()]
    for w in set(ws):
        if d.lookup_word(w) is None: d.add_word(w,{'thermostat':'TH ER M AH S T AE T','coworker':'K OW W ER K ER'}.get(w,'AH'),True);print('OOV',w)
    d.set_align_text(' '.join(ws));d.start_utt();d.process_raw(pcm,full_utt=True);d.end_utt()
    al=[(s.start_frame/100,s.end_frame/100) for s in d.seg() if s.word[0] not in '<[+'];assert len(al)==len(ws),(len(al),len(ws));return al
def build(n):
    global mu,mix;q=RL[n];out={};W_=[]
    def vo(r,k):
        a,b=r;f=f'/home/claude/odd/reel/v{n}{k}.wav';subprocess.run(f'ffmpeg -v error -y -ss {a} -to {b} -i /home/claude/odd/reel/new.wav -af "silenceremove=start_periods=1:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_threshold=-42dB,areverse,atempo={SP},highpass=f=70" -ar 48000 -ac 1 {f}',shell=True)
        y=rd(f'ffmpeg -v error -i {f} -f f32le -');return y/np.sqrt((y[np.abs(y)>.02]**2).mean())*.16,f
    y1,f1=vo(q['h'],'h');y2,f2=vo(q['c'],'c');t1=.08;s0=t1+len(y1)/SR+.22;a,b=q['seg'];c0=s0+(b-a)+.18;D=c0+len(y2)/SR+.55;N_=int(D*SR)
    V_=np.zeros(N_,np.float32);X=np.zeros(N_,np.float32);p=int(t1*SR);V_[p:p+len(y1)]+=y1;p=int(c0*SR);V_[p:p+len(y2)]+=y2
    ia,ib=int(a*SR),int(b*SR);p=int(s0*SR);V_[p:p+ib-ia]+=v[ia:ib];e=np.minimum(1,np.minimum(np.arange(ib-ia)/480,np.arange(ib-ia)[::-1]/2400));X[p:p+ib-ia]+=(fx[ia:ib]*.36+amb[ia:ib]*.55)*e
    def A2(t,x,g): p=int(max(t,0)*SR);x=x[:N_-p];X[p:p+len(x)]+=(x*g*.36).astype(np.float32)
    A2(0,boom(.9,120,45),.6);A2(.02,click(.6),.7);A2(s0-.12,whoosh(.26),.14);A2(c0-.14,whoosh(.26),.14)
    if n==1: A2(t1+.9,buzz(),.09)
    else: A2(t1+1.2,spring(),.10)
    al2=align(f2,q['ct'])
    hw=q['ht'].split('|');al1=align(f1,hw[-1]);wd=hw[0].split();
    if n==1: al1=al1[:8]+[(al1[8][0],al1[9][1])]
    CUE=[(w,t1+x,t1+z) for w,(x,z) in zip(wd,al1)]
    caps=[c for c in gfx.CAP if c[0][1]>=a-.05 and c[-1][2]<=b+.3]
    items=[[ (w,x-a+s0,z-a+s0) for w,x,z in c] for c in caps]
    CT=[(w,c0+x,c0+z) for w,(x,z) in zip(q['ct'].split(),al2)]
    def chunk(L):
        o=[];cur=[]
        for w in L:
            if cur and sum(len(x[0])+1 for x in cur)+len(w[0])>33: o.append(cur);cur=[]
            cur.append(w)
            if w[0][-1] in '.?!' or (w[0][-1]==',' and sum(len(x[0]) for x in cur)>14): o.append(cur);cur=[]
        if cur: o.append(cur)
        return o
    C=[]
    C=items
    ct=chunk(CT);C+=ct
    for w,t in ((w,x) for w,x,_ in CT):
        if w.startswith(('comments','follow','send','share')): A2(t,pop(),.3)
    mu=np.zeros(N_,np.float32);globals()['N']=N_
    P={1:(124,[(41,65,69,72),(38,62,65,69),(34,58,62,65),(36,60,64,67)],[0,1,2,None,3,2,1,None]),2:(112,[(38,62,65,69),(34,58,62,65),(36,60,64,67),(33,57,61,64)],[0,2,1,2,3,None,1,2])}[n]
    st=[(s0+TW('d2','Nothing')-a-.35,s0+T_('d3')-a-.1)] if n==1 else [(s0+T_('d6')-a-.05,s0+TW('d6','In')-a-.05)]
    groove(.0,D-.1,*P,sw=.6,dr=.85,stops=st)
    r=np.sqrt(np.convolve(V_**2,np.ones(4800)/4800,'same'));dk=1-.60*np.clip(r/.10,0,1);dk=np.convolve(dk,np.ones(4800)/4800,'same');m=V_+X+mu*dk*.24;f=int(.4*SR);m[-f:]*=np.linspace(1,0,f)
    w=wave.open(f'/home/claude/odd/reel/raw{n}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(m/np.abs(m).max()*.92,-1,1)*32767).astype('<i2').tobytes());w.close()
    subprocess.run(f'ffmpeg -v error -y -i /home/claude/odd/reel/raw{n}.wav -af "acompressor=threshold=-20dB:ratio=2.5:attack=8:release=140:makeup=2,loudnorm=I=-14:TP=-1.3:LRA=8,aresample=48000" -ac 2 /home/claude/odd/reel/a{n}.wav',shell=True)
    json.dump(dict(D=D,s0=s0,c0=c0,seg=[a,b],hook=CUE,caps=C,ctaw=CT),open(f'/home/claude/odd/reel/t{n}.json','w'));print(n,D,s0,c0,[' '.join(x[0] for x in c) for c in C],CUE)
build(1);build(2)
