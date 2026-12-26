import json,re,subprocess
src=open('aud.py').read();i=src.index("o=OFF;e=[");exec(src[:i])
AL=json.load(open('../d26/al.json'))
def chunk(L):
    S=[];cur=[]
    for w in L:
        cur.append(w)
        if w[0][-1] in '.?!': S.append(cur);cur=[]
    if cur: S.append(cur)
    o=[]
    for c in S:
        n=-(-sum(len(x[0])+1 for x in c)//30);tot=sum(len(x[0])+1 for x in c);acc=0;q=[];k=1
        for i,w in enumerate(c):
            q.append(w);acc+=len(w[0])+1
            if k<n and (acc>=tot*k/n-3 or (w[0][-1]==',' and acc>=tot*k/n-9)): o.append(q);q=[];k+=1
        if q: o.append(q)
    return o
def build(k,sfx,P,stops,seed):
    global mu,N,noise
    y=rd(f'ffmpeg -v error -i ../d26/v_{k}.wav -f f32le -');y=y/np.sqrt((y[np.abs(y)>.02]**2).mean())*.16;D_=.08+len(y)/SR+.55;N=int(D_*SR);V_=np.zeros(N,np.float32);p=int(.08*SR);V_[p:p+len(y)]+=y;X=np.zeros(N,np.float32);mu=np.zeros(N,np.float32)
    def A2(t,x,g): p=int(max(t,0)*SR);x=x[:max(0,N-p)];X[p:p+len(x)]+=(x*g*.36).astype(np.float32)
    L=AL[k]['L'];l0=lambda l:L[l][0][1]+.08;w=lambda l,s,n=0:[x for x in L[l] if x[0].lower().startswith(s)][n][1]+.08
    sfx(A2,l0,w,D_)
    groove(0,D_-.1,*P,sw=.6,dr=.85,stops=[q(l0,w) for q in stops])
    r=np.sqrt(np.convolve(V_**2,np.ones(4800)/4800,'same'));dk=1-.62*np.clip(r/.10,0,1);dk=np.convolve(dk,np.ones(4800)/4800,'same');m=V_+X+mu*dk*.24;f=int(.4*SR);m[-f:]*=np.linspace(1,0,f)
    q=wave.open(f'../d26/raw_{k}.wav','wb');q.setnchannels(1);q.setsampwidth(2);q.setframerate(SR);q.writeframes((np.clip(m/np.abs(m).max()*.92,-1,1)*32767).astype('<i2').tobytes());q.close()
    subprocess.run(f'ffmpeg -v error -y -i ../d26/raw_{k}.wav -af "acompressor=threshold=-20dB:ratio=2.5:attack=8:release=140:makeup=2,loudnorm=I=-14:TP=-1.3:LRA=8,aresample=48000" -ac 2 ../d26/a_{k}.wav',shell=True)
    caps=[]
    for l in L: caps+=chunk([(a,b+.08,c+.08) for a,b,c in L[l]])
    json.dump(dict(D=D_,caps=caps),open(f'../d26/t_{k}.json','w'));print(k,D_,[' '.join(x[0] for x in c) for c in caps])
def sz(d): t=T(d);return bp(nz(d),1200,7000)*np.minimum(1,np.minimum(t/.2,(d-t)/.4))
def crackle(d,n=26):
    o=np.zeros(int(d*SR))
    for _ in range(n): p=int(rng.uniform(0,d-.05)*SR);c=click(rng.uniform(.5,1.6));o[p:p+len(c)]+=c[:len(o)-p]*rng.uniform(.3,1)
    return o
def rainy(d): t=T(d);return (bp(nz(d),900,9000)+.4*lp(nz(d),500))*np.minimum(1,np.minimum(t/.25,(d-t)/.25))
def ui(A2,l0,w):
    for s in('tell','share','send','follow'):
        try: A2(w('z',s),pop(),.35)
        except IndexError: pass
def pz(A2,l0,w,D_):
    A2(0,boom(.8,120,45),.5);A2(.35,whoosh(.25),.16);A2(.62,pop(),.4)
    for l in 'abdefgiz': A2(l0(l)-.10,whoosh(.26,350,2600),.14)
    A2(l0('a')+.05,chime([79,84],.06),.12);A2(l0('b')+.1,sz(3.4),.035);A2(l0('c')+.02,spring(),.13);A2(w('c','steals'),whoosh(.4,200,1500),.3);A2(w('c','steals')+.08,np.sin(2*np.pi*np.cumsum(500-300*T(.5)/.5)/SR)*np.exp(-T(.5)*4),.12)
    A2(l0('d')+.5,pop(),.35);A2(w('d','1985'),ding(1047),.14);A2(l0('e')+.38,boom(.5,140,60),.45);A2(l0('e')+.95,chime([72,76,79,84],.05),.16)
    A2(w('f','nope'),buzz(.28),.09);A2(l0('g'),rainy(w('i','both')-l0('g')),.028);A2(l0('g')+.15,np.sin(2*np.pi*np.cumsum(900-700*T(.6)/.6)/SR)*np.exp(-T(.6)*3),.10);A2(l0('g')+1.5,pop(),.35);A2(w('g','buenos'),chime([69,72,76],.09),.10)
    A2(w('i','lapsed'),boom(.5,150,60),.6);A2(w('i','lapsed')+.16,boom(.5,150,60),.5)
    for q in range(16): A2(l0('i')+.1+.14*q,click(.9+.05*(q%5)),.14)
    ui(A2,l0,w)
def wk(A2,l0,w,D_):
    A2(0,boom(.9,110,40),.6);A2(.05,crackle(1.0,20),.35)
    for l in 'abdefgz': A2(l0(l)-.10,whoosh(.26,350,2600),.14)
    A2(l0('a')+.9,crackle(1.5,30),.28);A2(l0('a')+1.6,spring(),.10);A2(w('a','trap'),buzz(.25),.07)
    A2(l0('b')+.5,whoosh(.4,200,1200),.2);A2(w('b','ground'),pop(),.3);t=T(w('c','snap')-l0('c'));d=len(t)/SR;A2(l0('c'),lp(np.sign(np.sin(2*np.pi*np.cumsum(46+70*(t/d)**2)/SR)),500)*(t/d),.14);A2(w('c','snap'),boom(1.1,170,45),.85);A2(w('c','snap'),crackle(.35,26),.8);A2(w('c','snap')+.05,bp(nz(.4),500,5000)*np.exp(-T(.4)*9),.5)
    A2(l0('d')+.25,bp(nz(2.4),250,1500)*np.sin(np.pi*T(2.4)/2.4),.10);A2(w('d','choose'),chime([76,81],.07),.12)
    s=T(1.0);A2(l0('e')+.15,(bp(nz(1.0),1800,7000)+.5*np.sign(np.sin(2*np.pi*190*s)))*np.sin(np.pi*s/1.0),.09);A2(w('e','quarter'),ding(1319),.16);A2(w('f','crack'),crackle(1.0,22),.3);A2(w('f','inside'),chime([74,79,83],.07),.13)
    A2(l0('g')+.05,boom(.6,110,45),.4)
    for q in range(7): A2(l0('z')+.05+1.2*q,step(),.28)
    ui(A2,l0,w)
if __name__=='__main__':
    build('pizza',pz,(122,[(45,69,72,76),(38,65,69,74),(40,64,68,71),(45,69,72,76)],[0,2,1,3,2,None,1,2]),[lambda l0,w:(l0('c')+.9,w('c','steals')),lambda l0,w:(w('f','nope')-.15,l0('g')-.05)],1)
    build('walk',wk,(108,[(43,62,67,70),(36,63,67,72),(41,60,65,69),(38,62,66,69)],[0,None,2,1,None,3,2,None]),[lambda l0,w:(w('c','snap')-.25,l0('d')-.05)],2)
