import subprocess,re,json,sys
from script import CH
import urllib.request
def sil(f,d=.13,n=-36):
    o=subprocess.run(f'ffmpeg -v info -i {f} -af silencedetect=noise={n}dB:d={d} -f null -',shell=True,capture_output=True,text=True).stderr
    s=[float(x) for x in re.findall(r'silence_start: ([-\d.]+)',o)];e=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',o)]
    return list(zip(s,e+[1e9]*(len(s)-len(e))))
def words(s): return max(1,sum(len(re.sub(r'[^A-Za-z]','',w))+1.6 for w in s.split()))
L={}
for i,c in enumerate(CH):
    f=f'ch{i}.wav';dur=float(subprocess.run(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {f}',shell=True,capture_output=True,text=True).stdout)
    out=subprocess.run(['python3','stt.py',f],capture_output=True,text=True).stdout
    st=[(w.rsplit('@',1)[0],float(w.rsplit('@',1)[1])) for w in out.split()[1:]]
    S=sil(f);sp0=S[0][1] if S and S[0][0]<=.05 else 0;last=S[-1][0] if S[-1][1]>dur-.1 else dur
    # monotone DP: choose silence for each boundary close to char-proportional+stt estimate
    first=[]
    nrm=lambda x:re.sub(r'[^a-z]','',x.lower())
    k=0
    for lid,t in c:
        fw=[nrm(w) for w in t.split()[:3]]
        j=next((q for q in range(k,len(st)) if nrm(st[q][0])==fw[0] and (q+1>=len(st) or len(fw)<2 or nrm(st[q+1][0])==fw[1] or not nrm(st[q+1][0]) )),None)
        first.append(st[j][1] if j is not None else None);k=(j+1) if j is not None else k
    sc=(last-sp0)/(st[-1][1]+.35-st[0][1])
    est=[sp0+(x-st[0][1])*sc if x is not None else None for x in first]
    cw=[0]
    for _,t in c: cw.append(cw[-1]+words(t))
    for q in range(len(c)):
        if est[q] is None:
            a=max(p for p in range(q) if est[p] is not None);z=next((p for p in range(q+1,len(c)) if est[p] is not None),None)
            e1=est[z] if z is not None else last;w1=cw[z] if z is not None else cw[-1]
            est[q]=est[a]+(e1-est[a])*(cw[q]-cw[a])/(w1-cw[a])
    b=[sp0]
    for q in range(1,len(c)):
        cand=[s for s in S if s[0]>b[-1]+.4 and s[1]<last+1e-3]
        s=min(cand,key=lambda s:abs(s[1]-est[q])-.9*min(s[1]-s[0],.6));b.append(s[1]);L[c[q-1][0]]=[i,b[-2],s[0]]
    L[c[-1][0]]=[i,b[-1],last]
    print(i,round(sc,3),[(c[q][0],round(L[c[q][0]][1],2),round(L[c[q][0]][2],2),None if est[q] is None else round(est[q],2)) for q in range(len(c))])
json.dump(L,open('lines.json','w'))
