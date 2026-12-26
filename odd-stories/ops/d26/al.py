import re,json,subprocess
from pocketsphinx import Decoder
from script import R
PR={'carmela':'K AA R M EH L AH','vitale':'V IH T AA L IY','buenos':'B W EY N OW S','aires':'EH R IY Z','dollhouse':'D AA L HH AW S','pizza':'P IY T S AH','sags':'S AE G Z','someones':'S AH M W AH N Z','theyre':'DH EH R'}
o={}
for k in R:
    subprocess.run(f'ffmpeg -v error -y -i {k}.wav -af "silenceremove=start_periods=1:start_threshold=-42dB:stop_periods=-1:stop_duration=0.20:stop_silence=0.20:stop_threshold=-40dB,atempo=1.10,highpass=f=70" -ar 48000 -ac 1 v_{k}.wav',shell=True)
    pcm=subprocess.run(f'ffmpeg -v error -i v_{k}.wav -ar 16000 -ac 1 -f s16le -',shell=True,capture_output=True).stdout
    W=[(l,w) for l,t in R[k] for w in t.split()];EX=[('nineteen eighty five'.split() if w.startswith('1985') else w.lower().replace('three-','three ').split()) for _,w in W];ws=[re.sub(r"[^a-z']",'',x) for e in EX for x in e];d=Decoder(samprate=16000,loglevel='FATAL')
    for w in dict.fromkeys(ws):
        if d.lookup_word(w) is None: print('OOV',w);d.add_word(w,PR.get(w,'AH'),True)
    d.set_align_text(' '.join(ws));d.start_utt();d.process_raw(pcm,full_utt=True);d.end_utt()
    al=[(s.start_frame/100,s.end_frame/100) for s in d.seg() if s.word[0] not in '<[+'];assert len(al)==len(ws)
    L={}
    q=0
    for (l,w),e in zip(W,EX): L.setdefault(l,[]).append([w,al[q][0],al[q+len(e)-1][1]]);q+=len(e)
    o[k]=dict(L=L,D=len(pcm)/32000);print(k,o[k]['D'],{l:round(x[0][1],2) for l,x in L.items()})
json.dump(o,open('al.json','w'))
