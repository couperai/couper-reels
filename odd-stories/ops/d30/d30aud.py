import sys,json
sys.argv=[sys.argv[0]];_q=open('d28aud.py').read();exec(_q[:_q.index('def cd(')].replace('../d28/','../d30/').replace("_l=_q[_q.index('def lng():')","_l=_q0[_q0.index('def lng():')") if 0 else _q[:_q.index('def cd(')].replace('../d28/','../d30/'))
_e=open('d29aud.py').read();exec(_e[_e.index('def eng('):_e.index('def pn(')])
_q0=open('d27aud.py').read();_l=_q0[_q0.index('def lng():'):_q0.index('def LC(')].replace('../d27/','../d30/')
_h=_l[:_l.index("    drone(0,l0('a1')-.1")];_t=_l[_l.index("    r=np.sqrt(np.convolve(V_**2"):]
CT=json.load(open('../d30/cuts.json'))
def LC(l0,w): return CT[:-1]
_m='''
    fade=lambda x,d,a=.4:x*np.minimum(1,np.minimum(T(d)/a,(d-T(d))/a))
    jet=lambda a,b,g,f0=150,f1=150:A2(a,fade(lp(nz(b-a),900)*.8+.10*np.sin(2*np.pi*np.cumsum(np.linspace(f0,f1,len(T(b-a))))/SR*3)+.10*lp(np.sign(np.sin(2*np.pi*np.cumsum(np.linspace(f0,f1,len(T(b-a))))/SR)),500),b-a,.12),g)
    wind=lambda a,b,g:A2(a,fade(bp(nz(b-a),250,1500)*(.7+.3*np.sin(2*np.pi*1.7*T(b-a)))+.5*lp(nz(b-a),220),b-a,.3),g)
    creak=lambda d:lp(np.sign(np.sin(2*np.pi*np.cumsum(70+40*np.sin(2*np.pi*3*T(d))+60*T(d))/SR)),1400)*(.5+.5*np.sign(np.sin(2*np.pi*17*T(d))))*np.sin(np.pi*T(d)/d)
    screech=lambda d:bp(nz(d),1700,5200)*np.exp(-T(d)*5)
    tear=lambda d:bp(nz(d),500,6500)*(.5+.5*np.sign(np.sin(2*np.pi*(38+30*T(d))*T(d))))*np.exp(-T(d)*3.2)
    # music: cold open pulse / warm cruise / sneaky / closing dread / drop (no beat, sub + heart) / bloom / relief / strange / reveal / closing
    m0=[(38,57,62,65),(38,56,62,65),(34,58,62,65),(33,57,61,64)]
    arp(0,l0('a2')-.05,116,m0,.16);frame_drum(0,l0('a2')-.05,116,.42);drone(0,l0('a2'),[38,50],.03)
    drone(l0('a2')+.2,l0('b1')-.25,[37,44,49],.055);heart(w('a2','and'),w('a3','see')-.1,.72,.5);arp(l0('a3'),w('a3','see')-.1,116,m0,.12);[A2(w('a3','see')+.4*q,tick(900+60*q),.22) for q in range(4)]
    A=[(50,57,62,66),(47,54,59,62),(43,50,55,59),(45,52,57,61)];arp(l0('b1'),l0('b4')-.05,104,A,.15);frame_drum(l0('b1'),l0('b3')-.1,104,.34)
    arp(l0('b4'),l0('b5')-.05,120,[(50,57,62,65),(48,55,60,64)],.14);frame_drum(l0('b4'),l0('b5')-.05,120,.30)
    arp(l0('b5'),w('b6','remember')-.1,96,[(53,57,60,65),(50,57,62,65),(46,53,58,62),(48,55,60,64)],.14);drone(l0('b5'),l0('c1')-.2,[50,57],.03);frame_drum(l0('b5'),w('b6','remember')-.1,96,.28)
    sn=(1,0,0,.5,0,.5,0,0);S1=[(50,57,62,65),(45,52,57,61),(46,53,58,62),(45,52,57,61)]
    arp(l0('c1'),w('c2','and')-.05,112,S1,.14);frame_drum(l0('c1'),w('c2','and')-.05,112,.34,sn);drone(w('c2','and'),l0('c4')-.05,[44,50,53],.05)
    arp(l0('c4'),l0('c5')-.05,104,A,.13);arp(l0('c5'),l0('c7')-.05,108,S1,.13);frame_drum(l0('c5'),l0('c7')-.05,108,.30,sn)
    drone(l0('c7'),l0('d1'),[37,44,49,52],.05)
    t=l0('c7');g=.22
    while t<w('d1','and')-.1: M(t,tick(1100),g);t+=max(.24,.62-.012*(t-l0('c7')));g=min(.42,g+.006)
    heart(l0('c9'),w('d1','so',1)-.1,.62,.5);drone(l0('d1'),w('d1','and'),[36,43,48,51],.06)
    drone(l0('d2')-.05,l0('d5'),[31,38,43],.075);drone(l0('d5'),l0('d9'),[32,39,44],.075);heart(l0('d3'),l0('d9'),.5,.6);arp(l0('d6'),l0('d9'),138,[(44,50,56,59),(43,50,55,58)],.10)
    drone(l0('d9')-.05,l0('e1')-.02,[33,40,45,46],.085);heart(l0('d9'),l0('e1')-.1,.36,.6)
    drone(l0('e1'),l0('e3')+.5,[50,57,62,66,69],.085);arp(l0('e2')+.3,l0('e4')-.05,92,[(62,66,69,74),(59,62,67,71)],.12)
    arp(l0('e4'),l0('f1')-.2,112,[(50,54,57,62),(55,59,62,67),(57,61,64,69),(50,57,62,66)],.17);frame_drum(l0('e4'),l0('f1')-.2,112,.42)
    arp(l0('f1'),l0('f3')-.05,100,[(50,57,62,65),(49,56,61,64)],.13);frame_drum(l0('f1'),l0('f3')-.05,100,.28,sn);arp(l0('f3'),l0('f5')-.05,108,S1,.14);frame_drum(l0('f3'),l0('f5')-.05,108,.36)
    arp(l0('f5')+.8,l0('f6')-.15,112,[(50,54,57,62),(55,59,62,67)],.16);drone(l0('f6')-.1,l0('g1')-.05,[38,45,50,53],.06);heart(l0('f7'),l0('f8'),.8,.4)
    arp(l0('g1'),l0('g3')-.05,96,[(50,57,62,65),(46,53,58,62),(53,57,60,65),(48,55,60,64)],.14);drone(l0('g1'),l0('g3'),[38,50],.03);frame_drum(w('g2','it',1) if 0 else l0('g2'),l0('g3')-.05,96,.30)
    P=[(53,57,60,65),(50,57,62,65),(46,53,58,62),(48,55,60,64)];arp(l0('g3'),l0('g5')-.15,110,P,.16);frame_drum(l0('g3'),l0('g5')-.15,110,.38)
    for _,a in CT[1:-1]: A2(a-.09,whoosh(.26,300,2400),.11)
    tc=w('d1','click');[A2(tc-n_,tick(1500 if n_>10 else 1900),.05 if n_>10 else .13) for n_ in range(1,int(tc-l0('b1'))) if n_>10 and n_%10<3 or n_<=10]
    # beds
    for (n,a),(_,b) in zip(CT,CT[1:]):
        k=n[0]
        if k=='C' or n in('T1','D1'): jet(a,b,.10 if n!='C4' else .15)
        if k=='E': jet(a,b,.12,150,150 if n=='E1' else 60)
        if k=='K' and not l0('d2')<=a<l0('e4'): A2(a,fade(lp(nz(b-a),420),b-a,.08),.10)
        if k=='B' and not l0('d2')<=a<l0('e4'): A2(a,fade(lp(nz(b-a),600),b-a,.08),.07)
        if n=='S3' or n=='S4' or n=='S5': jet(a,b,.10)
        if n in('X2','X3','X4','X5','X6'): wind(a,b,.05)
    A2(0,boom(.9,150,40),.8);jet(CT[1][1],CT[2][1],.26,170,80);A2(CT[1][1],screech(.8),.30);A2(.02,tear(.5),.30);A2(w('a1','ten')-.05,tear(.6),.22);A2(w('a1','ripped')-.45,tear(.42),.45);A2(w('a1','flew')-.25,creak(.9),.07);[A2(w('a2','no',q)-.12,thud(),.55) for q in(0,1)];A2(w('a2','button')-.05,pop(),.4)
    for t_ in(w('a2','pressed'),w('d1','click')): A2(t_-.02,click(.5),1.1);A2(t_-.02,snap(.18),.35);A2(t_+.14,ding(330),.14)
    A2(w('a2','and'),boom(1.2,110,30),.8);wind(w('a2','and'),l0('a3'),.20);A2(w('a3','hiding'),boom(.7,100,36),.4);A2(w('a3','hiding'),creak(2.2),.05);A2(w('a3','spot')-.04,ding(988),.16)
    A2(l0('b1'),chime([74,78,81,86],.06),.14);A2(w('b2','pudding')-.05,pop(),.5);A2(w('b2','pudding'),chime([76,81,84,88],.05),.18);A2(w('b2','finally'),spring(),.07)
    A2(l0('b4')+.4,np.sin(2*np.pi*np.cumsum(420-250*T(1.2)/1.2)/SR)*np.minimum(1,(1.2-T(1.2))/.3),.07);A2(w('b4','too',1),fade(lp(np.sign(np.sin(2*np.pi*19*T(2.2))),300)*lp(nz(2.2),900),2.2,.2),.8)
    A2(l0('b5')+.2,chime([69,74,78],.08),.12);A2(w('b5','narrower') if any(x[0].startswith('narrower') for x in L['b5']) else w('b5','gets'),creak(.7),.07);A2(w('b6','remember')-.04,ding(784),.2)
    for q in range(6): A2(l0('c1')+.55+.42*q,boom(.22,190,80),.35);A2(l0('c1')+.6+.42*q,squeak(1300+60*q,1),.05)
    A2(w('c1','ease'),click(.6),.5);A2(w('c1','push'),click(.7),.5)
    for i,s in enumerate(('one','two','three')): A2(w('c2',s)-.04,pop(),.35);A2(w('c2',s)-.02,eng(.7,60+12*i,130+14*i),.22);A2(w('c2',s),chime([72+3*i],.05),.16)
    A2(w('c2','doesn')-.05,np.sin(2*np.pi*np.cumsum(300-190*T(.7)/.7)/SR)*np.exp(-T(.7)*3),.18);A2(w('c2','doesn'),buzz(.35),.12)
    A2(w('c4','okay') if any(x[0].startswith('okay') for x in L['c4']) else l0('c4')+.8,ding(880),.12)
    for i,s in enumerate(('two','only')): A2(w('c5',s)-.03,pop(),.4)
    A2(w('c5','so'),creak(1.6),.06);A2(w('c6','rudder'),click(.5),.4);A2(w('c6','but')+.2,buzz(.25),.08)
    A2(l0('c7')+.3,creak(4.6),.055);A2(w('c7','limit')-.02,thud(),.8);A2(w('c7','limit')-.02,click(.4),.6)
    for q in range(3): A2(w('c9','two',q),ding(620-90*q),.16)
    A2(w('c9','hallway'),creak(1.4),.09);A2(w('c9','hallway'),boom(1.2,90,32),.5)
    A2(l0('d2')-.02,boom(1.6,120,28),1.0);A2(l0('d2')+.1,creak(2.4),.08);jet(l0('d3'),e_('d3'),.16,150,260);wind(l0('d2')+1,l0('e1')-.1,.24);wind(l0('e1')+.5,l0('e4')-.1,.13)
    for a in(l0('d4')+.2,l0('d8')): pass
    t=l0('d3')
    while t<l0('e4')-.6: A2(t,alarm(.8),.030);t+=2.1
    A2(w('d3','clouds')-.1,whoosh(.9,200,1600),.5);A2(l0('d4')+.5,squeak(1500,2),.06);A2(l0('d5'),creak(1.0),.06);A2(w('d6','five')-.03,boom(1.6,140,26),1.1);A2(w('d6','five'),creak(3.5),.10)
    for q in range(9): A2(w('d6','right')+.05*q,tick(700+110*q),.25)
    A2(l0('d7')+.05,squish(),.7);A2(w('d8','pieces')+.25,tear(1.0),.55);A2(w('d8','pieces')+.25,snap(.7),.9);A2(w('d8','ripping')+.3,tear(1.2),.6);A2(w('d8','ripping')+.3,boom(1.0,170,40),.8)
    for s in('fifteen','twelve','eleven'): A2(w('d9',s),boom(.4,200,70),.6)
    A2(l0('e1')-.75,whoosh(.6,300,5000),.35);A2(l0('e1')-.42,boom(.9,160,34),.6);A2(l0('e1')+.5,chime([74,78,81,86,90],.07),.22);A2(w('e2','horizon')-.03,ding(1175),.2)
    A2(w('e3','pulls')-.05,creak(1.6),.10);A2(l0('e4')-1.0,whoosh(.85,2500,300),.25);A2(w('e4','stops')-.03,boom(.8,130,45),.6);A2(w('e4','stops'),chime([72,76,79,84],.06),.2)
    A2(w('f1','flies')-.03,ding(988),.18);A2(w('f1','condition')-.15,static(.2),.12);A2(w('f1','condition'),static(1.9),.03);A2(w('f2','light')-.02,ding(1319),.22);A2(w('f2','light')+.25,ding(1319),.18);A2(w('f3','tore')-.02,tear(.8),.4);A2(w('f3','tore'),thud(),.6)
    A2(w('f4','empty') if any(x[0].startswith('empty') for x in L['f4']) else l0('f4')+1,buzz(.4),.10);b=CT[[i for i,c in enumerate(CT) if c[0]=='R1'][0]][1]+1.5;A2(b,screech(.9),.55);A2(b,boom(.8,130,42),.8);jet(b-1.5,b+1.9,.20,170,90);A2(w('f5','came')-.05,chime([72,76,79,84,88],.06),.2)
    A2(l0('f6')+.1,boom(.9,100,34),.45);A2(w('f7','gone')-.03,boom(.8,110,36),.6);A2(l0('f7'),creak(1.5),.07);A2(w('f7','bent') if any(x[0].startswith('bent') for x in L['f7']) else l0('f7')+5,creak(.9),.08);A2(l0('f8')+.1,ding(440),.12)
    A2(w('g1','nobody')-.03,boom(.8,110,36),.5);A2(w('g2','hid')-.03,thud(),.6);A2(l0('g3')+2.25,ding(988),.18);A2(l0('g3')+2.4,ding(784),.16);A2(l0('g3')+3.43,click(.5),.9);A2(l0('g3')+3.46,snap(.12),.2)
    f=l0('g5')-.05+1.5;A2(f-.5,np.sin(2*np.pi*np.cumsum(1300-900*T(.5)/.5)/SR)*np.sin(np.pi*T(.5)/.5),.08);A2(f-.18,squish()[:int(.2*SR)],.6);A2(f-.16,pop(),.35);A2(f+.45,chime([64,63],.14),.16);A2(f+.95,spring(),.10)
    ui(A2,l0,lambda l,q,n=0:w('g4',{'comment':'tell','share':'send'}.get(q,q),n))
'''
i=_h.index("    A2=" ) if "    A2=" in _h else 0
exec(_h.replace("    def heart(","    e_=lambda l:L[l][-1][2]+.08\n    def heart(",1)+_m+_t)
lng()
