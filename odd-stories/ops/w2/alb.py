import re,json,subprocess
from pocketsphinx import Decoder
import sys;sys.path.insert(0,"/home/claude/odd/w2");from script import CH;R={'open':[(i,t) for i,t,_p in CH[0][1]]}
PR={'youtube':'Y UW T UW B','two\'s':'T UW Z','twos':'T UW Z','hes':'HH IY Z','squish':'S K W IH SH','carmine':'K AA R M AY N','oaxaca':'W AH HH AA K AH','youre':'Y UH R','thierry':'T Y EH R IY','rosary':'R OW Z ER IY','gout':'G AW T','ointment':'OY N T M AH N T','viceroy':'V AY S R OY','wont':'W OW N T','arent':'AA R AH N T','doesnt':'D AH Z AH N T','didnt':'D IH D AH N T','theyre':'DH EH R','spains':'S P EY N Z','sunscreen':'S AH N S K R IY N','yogurt':'Y OW G ER T','ibn':'IH B AH N','fadlan':'F AA D L AA N','ahmad':'AA M AA D','ems':'EH M Z','isnt':'IH Z AH N T','whats':'W AH T S','thats':'DH AE T S','youd':'Y UW D','youre':'Y UH R','wholl':'HH UW L','dont':'D OW N T','theyve':'DH EY V','eyewitness':'AY W IH T N AH S','fadlans':'F','tattooed':'T AE T UW D','screwdriver':'S K R UW D R AY V ER','bathhouse':'B AE TH HH AW S','judged':'JH AH JH D','caravan':'K EH R AH V AE N','theres':'DH EH R Z','its':'IH T S','hes':'HH IY Z','weirdest':'W IH R D AH S T','sulfur':'S AH L F ER'}
NUM={'1777':'seventeen seventy seven','2012':'twenty twelve','1840':'eighteen forty',"m&m's":'em and ems'}
def ex(w): q=w.lower().strip('.,?!"');return NUM[q].split() if q in NUM else [x for x in re.split(r'[- ]',q) if x]
def run(src,lines,pre='',tempo=1.10,sil=.20):
    fl=f'silenceremove=start_periods=1:start_threshold=-50dB:stop_periods=-1:stop_duration={sil}:stop_silence={sil}:stop_threshold=-50dB,atempo={tempo},highpass=f=70'
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-af',fl,'-ar','48000','-ac','1','/tmp/v.wav'],check=True)
    pcm=subprocess.run('ffmpeg -v error -i /tmp/v.wav -ar 16000 -ac 1 -f s16le -',shell=True,capture_output=True).stdout
    W=[('_',w) for w in pre.split()]+[(l,w) for l,t in lines for w in t.replace('...','... ').split()];EX=[ex(w) for _,w in W];ws=[re.sub(r"[^a-z']",'',x) for e in EX for x in e];best=None
    for bm in((None),(1e-80,1e-60),(1e-120,1e-90),(1e-150,1e-120)):
        kw={} if bm is None else dict(beam=bm[0],pbeam=bm[0],wbeam=bm[1]);d=Decoder(samprate=16000,loglevel='FATAL',**kw);m=[]
        for x in ws:
            y=x
            if d.lookup_word(x) is None:
                y=x.replace("'",'')
                if d.lookup_word(y) is None: print('OOV',x);d.add_word(y,PR[y],True)
            m.append(y)
        d.set_align_text(' '.join(m));d.start_utt();d.process_raw(pcm+bytes(12800),full_utt=True);d.end_utt();al=[(s.start_frame/100,s.end_frame/100) for s in (d.seg() or []) if s.word[0] not in '<[+'];
        if len(al)==len(m): break
    if len(al)!=len(m): print([ (s.word) for s in d.seg()],m)
    assert len(al)==len(m),(len(al),len(m))
    o={};q=0
    for (l,w),e in zip(W,EX): o.setdefault(l,[]).append([w,al[q][0],al[q+len(e)-1][1]]);q+=len(e)
    return o,len(pcm)/32000

if __name__=='__main__':
    import numpy as np,wave
    o={}
    for k in R: a,D=run(k+'.wav',R[k],'',1.06,.34);subprocess.run(f'cp /tmp/v.wav v_{k}.wav',shell=True);o[k]=dict(L=a,D=D);print(k,round(D,2),{l:round(x[0][1],2) for l,x in a.items()})
    json.dump(o,open('al.json','w'));sys.exit()
    T=0;out=[];LL={}
    for i,g in zip(range(3),(.45,.12,0)):
        ls=L[i];a,D=run(f'L{i}.wav',ls,'',1.16,.26)
        y=np.frombuffer(subprocess.run('ffmpeg -v error -i /tmp/v.wav -f f32le -',shell=True,capture_output=True).stdout,np.float32).copy();y/=np.sqrt((y[np.abs(y)>.02]**2).mean());y*=.16
        s=max(0,a[ls[0][0]][0][1]-.06);y=y[int(s*48000):];n=int(.015*48000);y[:n]*=np.linspace(0,1,n)
        for l,_ in ls: LL[l]=[[w,round(b-s+T,3),round(e-s+T,3)] for w,b,e in a[l]]
        out+=[y,np.zeros(int(g*48000),np.float32)];T+=len(y)/48000+int(g*48000)/48000
    y=np.concatenate(out);w=wave.open('v_long.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes());w.close()
    o['long']=dict(L=LL,D=len(y)/48000);print('long',o['long']['D'],{l:round(x[0][1],2) for l,x in LL.items()});json.dump(o,open('al.json','w'))
