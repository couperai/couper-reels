"""palign.py: word times from Parakeet + energy snapping. align(wav48, [(key,text)]) -> {key:[[word,start,end]]}"""
import sys,re,difflib,subprocess,numpy as np
sys.path.insert(0,'/home/claude/odd/ear');import ear
NUMS={'88':['eighty','eight'],'81':['eighty','one'],'4s':['fours'],'5s':['fives'],'6s':['sixs'],'7s':['sevens'],'15th':['fifteenth'],'4':['four'],'5':['five'],'2':['two']}
def nz(w): return re.sub(r"[^a-z0-9]",'',w.lower())
def align(f,lines):
    x=ear.load(f);D=len(x)/16000;H=[]
    for w,a,b in ear.words(x):
        k=NUMS.get(nz(w),[p for p in re.split('-',w) if nz(p)]);n=len(k)
        for i,p in enumerate(k): H.append([nz(p),a+(b-a)*i/n,a+(b-a)*(i+1)/n])
    S=[(l,w,nz(p)) for l,t in lines for w in t.replace('...','... ').split() for p in (w.split('-') if '-' in w else [w])]
    sm=difflib.SequenceMatcher(None,[s[2] for s in S],[h[0] for h in H],autojunk=False);st=[None]*len(S)
    for o,i0,i1,j0,j1 in sm.get_opcodes():
        if o=='equal' or (o=='replace' and i1-i0==j1-j0):
            for i,j in zip(range(i0,i1),range(j0,j1)): st[i]=H[j][1]
        elif o=='replace':
            for i in range(i0,i1): st[i]=H[min(j1-1,j0+(i-i0)*(j1-j0)//(i1-i0))][1]+.001*(i-i0)
    miss=[S[i][1] for i,v in enumerate(st) if v is None]
    for i,v in enumerate(st):
        if v is None:
            p=next((st[k] for k in range(i-1,-1,-1) if st[k] is not None),0);q=next((st[k] for k in range(i+1,len(st)) if st[k] is not None),D);st[i]=(p+q)/2
    h=160;e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)])   # 10 ms
    o={};prev=None;L=[]
    for (l,w,_),t in zip(S,st):
        if L and prev==(l,w) and '-' in w: prev=None;continue
        L.append([l,w,t]);prev=(l,w)
    for i,(l,w,t) in enumerate(L):
        k=int(t*100)   # snap a start that sits in or beside silence to the first sound
        z=[q for q in range(max(0,k-18),min(len(e),k+14)) if e[q]<.006]
        if z and (i==0 or L[i-1][1][-1] in '.,?!'):
            q=z[-1]
            while q<len(e) and e[q]<.008: q+=1
            L[i][2]=q/100
    for i in range(1,len(L)): L[i][2]=max(L[i][2],L[i-1][2]+.08)
    for i,(l,w,t) in enumerate(L):
        n=L[i+1][2] if i+1<len(L) else D;q=int(n*100)-1
        while q>int(t*100)+6 and q<len(e)+1 and e[min(q,len(e)-1)]<.008: q-=1
        o.setdefault(l,[]).append([w,round(t,3),round(max(t+.06,(q+1)/100),3)])
    return o,D,miss
