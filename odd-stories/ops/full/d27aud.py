import sys,os
_s=open('daud.py').read();_s=_s[:_s.index("if __name__=='__main__'")].replace('../d26/','../d27/');exec(_s)
def warm(ms,d,at=.5):   # soft pad
    t=T(d);return lp(sum(np.sin(2*np.pi*hz(m)*t+i)+.5*np.sin(2*np.pi*hz(m)*1.003*t) for i,m in enumerate(ms)),1400)*np.minimum(1,np.minimum(t/at,(d-t)/min(at*1.4,d/2)))
def buzzb(d,f=190): t=T(d);return lp(np.sign(np.sin(2*np.pi*np.cumsum(f+18*np.sin(2*np.pi*5*t))/SR)),1600)*np.minimum(1,np.minimum(t/.1,(d-t)/.2))
def tinybell(f=2637): t=T(.5);return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t))*np.exp(-t*11)
def thud(): return boom(.5,150,60)
def ho(A2,l0,w,D_):
    A2(0,boom(.6,120,45),.18);A2(.45,chime([84,79,74],.07),.10);A2(.1,buzzb(3.0),.012)
    for l in 'abcdefgiz': A2(l0(l)-.10,whoosh(.26,350,2600),.14)
    A2(l0('a')+.3,buzzb(3.0,170),.016);A2(w('a','bees')+.1,pop(),.35)
    A2(w('b','2012'),ding(1047),.14);A2(w('b','france'),pop(),.3);A2(w('b','hive'),chime([72,75,79],.08),.10)
    A2(w('c','sell'),buzz(.35),.10);A2(l0('d')+.1,chime([69,70],.12),.10);A2(w('d','what'),buzzb(1.6,230),.028)
    A2(l0('e')+.2,buzzb(3.2,210),.020);A2(w('e','two'),ding(1175),.12);A2(w('f','leftover'),chime([72,76,79,84,88],.05),.16)
    for q in range(10): A2(w('f','leftover')+.1+.07*q,click(1.2+.08*(q%4)),.12)
    A2(l0('f')+.4,buzzb(3.6,200),.020);A2(w('g','covered')+.14,boom(.9,160,45),.85);A2(w('g','covered')+.16,click(.5),.6);A2(w('g','party'),np.sin(2*np.pi*np.cumsum(500-300*T(.6)/.6)/SR)*np.exp(-T(.6)*3),.10)
    A2(w('i','tasted'),chime([76,79,84],.06),.14);A2(w('i','isnt') if any(x[0].lower().startswith('isnt') for x in L_('honey','i')) else w('i',"isn't"),thud(),.6);ui(A2,l0,w)
def L_(k,l): return AL[k]['L'][l]
def be(A2,l0,w,D_):
    A2(0,whoosh(.2,500,3000),.2);A2(l0('h')+.6,spring(),.10)
    for q in range(int(D_*2)):   # the ball, twice a second
        t=.5*q;A2(t,tinybell([2637,2349][q%2]),.030 if t<l0('g')-.1 else .010 if t<l0('z') else .028)
    for l in 'abcdefz': A2(l0(l)-.10,whoosh(.26,350,2600),.13)
    A2(w('a','1840'),ding(784),.16);A2(w('b','no'),pop(),.3);A2(w('b','no',1),pop(),.3)
    for q in range(12): A2(w('b','ten')-.4+.08*q,tick(1100+40*q),.12)
    A2(w('c','nobody'),boom(.7,110,45),.4);A2(w('d','oxford'),chime([67,71,74],.08),.10);A2(w('d','sealed'),thud(),.4)
    A2(w('e','kill'),boom(1.1,120,38),.7);A2(w('e','kill'),np.sin(2*np.pi*np.cumsum(420-300*T(.9)/.9)/SR)*np.exp(-T(.9)*2.5),.12);A2(l0('f')+.1,chime([72,71,67],.14),.08);ui(A2,l0,w)
def lng():
    global mu,N,noise,X
    y=rd('ffmpeg -v error -i ../d27/v_long.wav -f f32le -');D_=.08+len(y)/SR+1.1;N=int(D_*SR);V_=np.zeros(N,np.float32);p=int(.08*SR);V_[p:p+len(y)]+=y;X=np.zeros(N,np.float32);mu=np.zeros(N,np.float32)
    L=AL['long']['L'];l0=lambda l:L[l][0][1]+.08;w=lambda l,s,n=0:[x for x in L[l] if x[0].lower().startswith(s)][n][1]+.08
    def A2(t,x,g): p=int(max(t,0)*SR);x=x[:max(0,N-p)];X[p:p+len(x)]+=(x*g*.36).astype(np.float32)
    M=lambda t,x,g:add(mu,t,x,g)
    def heart(a,b,per=1.0,g=.5):
        t=a
        while t<b-.3: M(t,kick(),g);M(t+.22,kick(),g*.55);t+=per
    def drone(a,b,ms,g=.05): M(a,warm(ms,b-a,.8),g)
    def frame_drum(a,b,bpm,g=.4,pat=(1,0,.5,0,1,.5,0,.5)):
        B=60/bpm/2;t=a;i=0
        while t<b-.1:
            q=pat[i%len(pat)]
            if q: M(t,boom(.28,170 if q==1 else 240,70),g*q);M(t,bp(nz(.05),900,3500)*np.exp(-T(.05)*70),g*.18*q)
            t+=B;i+=1
    def arp(a,b,bpm,ch,g=.13,oc=0):
        B=60/bpm/2;t=a;i=0
        while t<b-.1:
            c=ch[(i//8)%len(ch)]
            if i%8 in(0,2,3,5,6): M(t,pl(c[(i*2+i//3)%len(c)]+oc,.5,7),g)
            t+=B;i+=1
    e=len(y)/SR+.08
    drone(0,l0('a1')-.1,[38,45,50],.055);heart(0,w('h4','is')-.1,.95,.42)
    arp(l0('a1'),l0('b2')-.1,100,[(50,57,62,65),(48,55,60,64),(46,53,58,62),(45,52,57,61)],.14);frame_drum(l0('a2'),l0('b2')-.1,100,.36);drone(l0('a1'),l0('b2'),[38,50],.022)
    drone(l0('b2')-.05,l0('b4'),[37,44,49,52],.05);frame_drum(l0('b2'),l0('b3')-.2,84,.30,(1,0,0,.5,0,0,.5,0))
    for q in range(10): M(l0('b4')+.5*q,tick(900 if q%2 else 1200),.20)
    drone(l0('b4'),l0('b5'),[45,52,57],.03);drone(l0('b5')-.05,l0('c3'),[45,52,59,64],.05);arp(l0('c1'),l0('c3')-.1,76,[(69,72,76,81),(67,71,76,79)],.09)
    arp(l0('c3'),w('c4','he')-.05,92,[(50,57,62,65),(46,53,58,62)],.11);drone(l0('c3'),l0('d1'),[38,45],.03)
    arp(l0('d1'),l0('d2')-.3,112,[(50,57,62,66),(55,59,62,67),(57,61,64,69),(50,57,62,66)],.15,0);frame_drum(l0('d1'),l0('d2')-.3,112,.40)
    drone(l0('d2'),l0('d5')+.2,[37,44,49],.06);heart(l0('d3'),w('d5','in')-.1,1.0,.45);drone(w('d5','he'),l0('e1'),[45,48,52],.03)
    arp(l0('e1'),l0('e2')-.4,88,[(49,56,61,64),(48,55,60,63)],.11);frame_drum(w('e1','say'),l0('e2')-.4,88,.28,(1,0,0,.5,.5,0,0,0));heart(l0('e2'),w('e2','bad')-.3,.7,.5)
    arp(w('e4','and',0)+.1,l0('f1')-.3,104,[(53,57,60,65),(50,57,62,65),(46,53,58,62),(48,55,60,64)],.15);drone(l0('e4'),l0('f1'),[53,60,65],.035)
    drone(l0('f1')-.1,w('f2','vikings'),[38,45,50],.05);frame_drum(w('f1','and'),w('f2','vikings')-.35,76,.55,(1,0,0,0,1,0,.5,0));frame_drum(l0('f3'),w('f3','then')-.15,96,.36);arp(l0('f3'),w('f3','then')-.15,96,[(50,57,62,66),(55,59,62,67)],.13)
    arp(l0('f4'),l0('f5')-.05,120,[(48,52,55,58),(48,51,54,57)],.12);
    drone(l0('g1'),l0('g3'),[46,53,58,62],.045);arp(l0('g2'),l0('g3'),80,[(58,62,65,70),(55,58,62,67)],.09)
    drone(l0('g3')-.05,l0('g4')+.3,[53,57,60,65],.055);arp(l0('g4'),e,104,[(53,57,60,65),(50,57,62,65),(46,53,58,62),(48,55,60,64)],.15);frame_drum(l0('g4'),e,104,.36)
    cuts=[a for _,a in LC(l0,w)]
    for a in cuts[1:]: A2(a-.09,whoosh(.26,300,2400),.12)
    A2(.45,whoosh(.45,300,3000),.45);A2(.95,paper(),.5);A2(.98,thud(),.45);A2(l0('h2')+.45,np.sin(2*np.pi*np.cumsum(160+90*np.sin(np.pi*T(.3)/.3))/SR)*np.exp(-T(.3)*6),.25)
    A2(l0('h4')+1.1,bp(nz(1.1),700,3500)*(np.abs(np.sin(2*np.pi*4*T(1.1)))),.16);A2(l0('h4')+2.3,bp(nz(1.6),2000,6000)*np.abs(np.sin(2*np.pi*20*T(1.6)))*np.exp(-T(1.6)*1.2),.05);A2(w('h4','is'),boom(1.2,110,36),.5)
    for a,b in((l0('a1')+.2,l0('a2')-.3),(l0('b2')+.2,w('b2','watch')-.1),(l0('f5'),l0('g1')-.1),(l0('g2')+.1,l0('g2')+2.6)):
        t=a
        while t<b: A2(t,bp(nz(.13),2500,8000)*np.sin(np.pi*T(.13)/.13),.10);t+=.19
    A2(w('a2','nine'),chime([62,69],.09),.10);A2(w('a2','volga'),chime([74,79],.08),.10)
    for q in range(12): A2(w('a2','fort')-1.6+.09*q,click(.55),.25)
    A2(l0('a3')+.15,spring(),.05);A2(w('a3','four'),chime([81,86,88,93],.05),.16)
    for q in range(14): A2(w('a3','four')+.06*q,click(1.6+.1*(q%3)),.13)
    A2(w('a4','picked'),chime([79,84,88],.06),.12);A2(w('a4','ahmad'),pop(),.3)
    for q in range(11): A2(l0('b1')+.1+.45*q,step(),.16)
    A2(w('b1','five'),pop(),.35);A2(w('b2','hold'),thud(),.4);A2(l0('b3')-.22,click(.5),.9);A2(l0('b3')-.20,boom(.7,170,50),.6);A2(l0('b3')-.18,ding(523),.12)
    for wd,n in(('ten',10),('twenty.',10),('twenty-eight',8)):
        for q in range(6): A2(w('b4',wd)+.07*q,bp(nz(.05),900,4000)*np.exp(-T(.05)*50),.35)
    wind=lambda d:lp(nz(d),700)*(.6+.4*np.sin(2*np.pi*.23*T(d)))*np.minimum(1,np.minimum(T(d)/.6,(d-T(d))/.6));A2(l0('b5'),wind(l0('c3')-l0('b5')+.4),.085);A2(l0('c3'),wind(l0('d1')-l0('c3')),.035);A2(l0('d2'),wind(3.2),.04);A2(w('c1','block')-.25,chime([96,91,88],.03),.14);A2(w('c1','block')-.2,crackle(.5,18),.35)
    A2(l0('c3'),crackle(l0('d1')-l0('c3'),70),.10);A2(l0('g4'),crackle(e-l0('g4'),70),.10)
    for q in range(5): A2(l0('c2')+.1+.55*q,step(),.16)
    ha=lambda f:np.concatenate([lp(np.sign(np.sin(2*np.pi*(f-12*k)*T(.11))),900)*np.exp(-T(.11)*16) for k in range(5)]);A2(w('c4','relax')+.55,ha(170),.07);A2(w('c4','relax')+.62,ha(215),.05);A2(w('e4','the')+.0,ha(120),.09)
    for q in range(26): A2(w('d1','king')+.15+.16*q,chime([93+(q*5)%7],.01),.035)
    A2(w('d2','three'),ding(440),.14)
    for q in range(6): A2(l0('d2')+.2+.46*q,step(),.2)
    A2(l0('d3')-.02,thud(),.5);A2(l0('d4')-.02,boom(.9,120,40),.4);A2(w('d4','i',1),boom(.8,100,36),.45);A2(w('d5','terrified'),boom(1.4,80,32),.4)
    for t in(w('e1','say')+.3,w('e1','help'),w('e1','betray')): A2(t,click(.6),.45)
    A2(w('e1','betray')+.1,whoosh(.4,300,2000),.3);A2(w('e2','bad')-.05,thud(),.5);A2(l0('e3')+.45,bp(nz(.06),900,4000)*np.exp(-T(.06)*50),.8);A2(w('e4','truthful'),chime([65,69,72,77,81],.07),.18)
    wat=lambda d:bp(nz(d),250,1300)*(.6+.4*np.sin(2*np.pi*.4*T(d)))*np.minimum(1,np.minimum(T(d)/.5,(d-T(d))/.5));A2(l0('f1'),wat(l0('g1')-l0('f1')),.045);A2(w('f1','strangers'),lp(np.sign(np.sin(2*np.pi*98*T(1.5))),700)*np.sin(np.pi*T(1.5)/1.5),.10)
    for k,t in enumerate((l0('f2'),w('f2','tattooed'),w('f2','every'))): A2(t,thud(),.45)
    A2(w('f2','vikings')-.03,boom(1.4,130,36),.9);A2(w('f2','vikings'),lp(np.sign(np.sin(2*np.pi*73*T(1.6)))+np.sign(np.sin(2*np.pi*110*T(1.6))),800)*np.exp(-T(1.6)*1.6),.10);A2(w('f3','then')-.05,np.sin(2*np.pi*np.cumsum(520-300*T(.7)/.7)/SR)*np.exp(-T(.7)*3),.10)
    A2(w('f4','washes')-.2,bp(nz(.8),500,3000)*np.abs(np.sin(2*np.pi*3.5*T(.8))),.28);A2(w('f4','combs'),bp(nz(.6),2500,7000)*np.abs(np.sin(2*np.pi*5*T(.6))),.10);A2(w('f4','blows')-.05,lp(np.sign(np.sin(2*np.pi*np.cumsum(150+30*np.sin(2*np.pi*22*T(.7)))/SR)),1100)*np.sin(np.pi*T(.7)/.7),.18);A2(w('f4','passes'),whoosh(.6,250,1200),.2);A2(w('f4','next'),pop(),.4)
    A2(w('g1','nobody'),boom(.9,100,38),.4);A2(w('g1','breaks')-.05,paper(),.6);A2(w('g3','truth'),chime([69,72],.1),.10);A2(w('g3','and'),chime([65,69,72,77],.12),.14);ui2=[('g4','tell'),('g4','share'),('g4','subscribe')]
    for l,s in ui2: A2(w(l,s),pop(),.35)
    r=np.sqrt(np.convolve(V_**2,np.ones(4800)/4800,'same'));dk=1-.60*np.clip(r/.10,0,1);dk=np.convolve(dk,np.ones(4800)/4800,'same');hi=mu-lp(mu,1500);m=V_+X+(lp(mu,1500)*dk+hi*dk**2)*.55
    ec=np.zeros(N);d=int(.09*SR);ec[d:]+=X[:-d]*.22;ec[2*d:]+=X[:-2*d]*.10;m=m+lp(ec,3000)   # short tail on effects
    f=int(.7*SR);m[-f:]*=np.linspace(1,0,f);q=wave.open('../d27/raw_long.wav','wb');q.setnchannels(1);q.setsampwidth(2);q.setframerate(SR);q.writeframes((np.clip(m/np.abs(m).max()*.92,-1,1)*32767).astype('<i2').tobytes());q.close()
    subprocess.run('ffmpeg -v error -y -i ../d27/raw_long.wav -af "acompressor=threshold=-20dB:ratio=2.2:attack=8:release=160:makeup=2,loudnorm=I=-14:TP=-1.3:LRA=9,aresample=48000" -ac 2 ../d27/a_long.wav',shell=True)
    caps=[]
    for l in L: caps+=chunk([(a,b+.08,c+.08) for a,b,c in L[l]])
    json.dump(dict(D=D_,caps=caps,cuts=LC(l0,w)),open('../d27/t_long.json','w'));print('long',D_,len(caps))
def LC(l0,w):
    c=[('L01',0),('L02',l0('h2')),('L03',l0('h4')),('L04',l0('a1')),('L05',l0('a2')),('L06',w('a2','he')),('L07',l0('a3')),('L08',l0('a4')),('L09',w('a4','and')),('L10',l0('b1')),('L11',l0('b2')),('L12',l0('b3')-.5),('L13',l0('b4')),('L14',l0('b5')),('L15',l0('c1')),('L16',l0('c2')),('L17',l0('c3')),('L18',l0('c4')),('L19',l0('d1')),('L20',w('d1','and')),('L21',l0('d2')),('L22',l0('d3')),('L23',l0('d4')),('L24',l0('d5')),('L25',l0('e1')),('L26',w('e1','say')),('L27',l0('e2')),('L28',l0('e3')),('L29',l0('e4')),('L30',l0('f1')),('L31',l0('f2')),('L32',l0('f3')),('L33',l0('f4')),('L34',l0('f5')),('L35',l0('g1')),('L36',l0('g2')),('L37',l0('g3')),('L38',l0('g4'))]
    return [(n,round(max(0,a-(.05 if a else 0)),3)) for n,a in c]
if __name__=='__main__':
    k=sys.argv[1:] or ['honey','bell','long']
    if 'honey' in k: build('honey',ho,(118,[(41,65,69,72),(38,62,65,69),(46,62,65,70),(36,60,64,67)],[0,2,None,1,3,None,2,1]),[lambda l0,w:(l0('c')-.05,l0('d')-.05),lambda l0,w:(w('g','covered')-.2,l0('i')-.05)],1)
    if 'bell' in k: build('bell',be,(120,[(45,64,69,72),(41,60,65,69),(38,62,65,69),(40,59,64,68)],[0,None,1,2,None,3,1,None]),[lambda l0,w:(w('e','but')-.05,l0('f')-.05),lambda l0,w:(l0('g')-.05,l0('z')-.05)],2)
    if 'long' in k: lng()
