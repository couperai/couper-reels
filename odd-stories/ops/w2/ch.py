# ch.py N [still t1 t2..|go] : compositor for bank film chapter index N (al.json key cN, frames gk/lf/<letter set>, sound A_cN.wav)
import sys,orc;from orc import *
from PIL import Image
I=int(sys.argv[1]);J=json.load(open(W2+'al.json'))[f'c{I}'];L=J['L'];D=J['D']+.45
if I==0: D=26.45
SHOT={0:{},3:dict(zip(['c1','c2','c3','c4','c5','c6','c7','c8','c9'],'KA KB KC KD KE KF KG KH KI'.split())),4:dict(zip(['d1','d2','d3','d4','d5','d6','d7','d7a','d8'],'ZA ZB ZC ZD ZE ZF ZG ZH ZI'.split())),5:dict(zip(['e1','e2','e3','e3a','e3b','e3c','e4','e5','e6','e7','e8','e9','e10','e11'],'YA YB YC YD YE YF YG YH YI YJ YK YL YM YN'.split())),11:dict(zip(['k1','k2','k3','k4','k5','k6'],'NA NB NC ND NE NF'.split()))}[I]
CUT=[(SHOT.get(l),q[0][1]-(.06 if k else 0)) for k,(l,q) in enumerate(L.items())];CUT[0]=(CUT[0][0],0)
OFF={}
if I==0:
    L={k:v for k,v in L.items() if k!='o7'};CUT=[('PA',0),('PB',5.97),('O1',8.09),('PC',10.86),('PD',13.94),('O4',17.70),('O5',19.92),('PF',21.84)];OFF={'O1':(.3,1),'O4':(3.0,1.15),'O5':(0,1)}
st=lambda l,s,q=0:[x for x in L[l] if x[0].lower().startswith(s)][q][1]
C=[]
for l,q in L.items():
    c=[]
    for i,x in enumerate(q):
        c.append(x)
        if x[0][-1] in '.,?!' or (len(c)>=5 and len(q)-i-1>1): C.append(c);c=[]
    if c: C.append(c)
def bk(x): x=min(1,max(0,x));c=1.7;return 1+(c+1)*(x-1)**3+c*(x-1)**2
def big(d,x,s,t0,t1,xy,z,c):
    if t0<=x<t1:
        k=bk((x-t0)/.2);k>.06 and d.text(xy,s,font=F(max(8,int(z*k))),fill=c,stroke_width=max(3,int(z*.09)),stroke_fill=DK,anchor='mm')
# overlays per chapter: (text, from, to, (x,y), size, colour)
OV={0:lambda:[('NO GUN',st('o2','no')-.05,st('o2','no',1)-.06,(960,150),130,CR),('NO GETAWAY CAR',st('o2','no',1)-.05,st('o2','the')-.1,(960,150),130,CR),('LOCKED',st('o2','locked')-.05,st('o3','he')-.1,(960,140),150,(255,120,90)),('ALL STILL HERE',st('o5','still')-.05,st('o5','and')-.1,(960,140),130,(110,245,165)),('GONE',st('o5','gone')-.05,st('o6','it')-.1,(960,150),170,(255,90,70))],3:lambda:[('THE COOKIE JAR',st('c1','think')-.05,st('c2','there')-.1,(960,170),150,Yl),("A PROMISE,",st('c7','promise')-.1,D if 0 else st('c8','and')-.1,(520,250),120,Yl),("WRITTEN DOWN",st('c7','written')-.05,st('c8','and')-.1,(520,390),120,CR),('CASH: 4%',st('c8','four')-.05,st('c8','the')-.1,(960,130),120,Yl),('JUST LINES: 96%',st('c8','just')-.05,st('c9','so')-.1,(960,130),120,(110,245,165)),('THE JAR?',st('c9','jar')-.15,st('c9','pencil')-.35,(480,170),130,CR),('THE PENCIL?',st('c9','pencil')-.05,D,(1330,170),130,Yl)],4:lambda:[("BILLIONAIRE!",st('d1','congrat')-.03,st('d2','but')-.1,(960,140),150,Yl),('CAME IN',st('d2','came')-.05,st('d2','what',1)-.06,(960,140),110,CR),('WENT OUT',st('d2','went')-.05,st('d2',"what's")-.06,(960,140),110,CR),("WHAT'S LEFT",st('d2',"what's")-.05,st('d2','and')-.1,(960,140),110,CR),('FROM WHERE?',st('d2','come')-.05,st('d3','a')-.1,(960,140),140,(255,120,90)),('ALARM',st('d3','alarm')-.05,st('d3','so')+.3,(960,140),170,(255,90,70)),('LOOKS NORMAL',st('d3','looks')-.05,st('d4','and')-.1,(960,120),110,(110,245,165)),('THEY TAKE 9,000',st('d5','nine')-.35,st('d6',"what's")-.1,(1390,800),104,(255,120,90)),('STILL RIGHT?',st('d6','yep')-.05,st('d7','you')-.1,(1420,160),110,Yl),('NOT YOU',st('d7','robbed')-.2,st('d7','the')-.1,(480,150),130,(110,245,165)),('THE BANK',st('d7','bank')-.05,st('d7','and')+.5,(960,130),150,(255,120,90)),('BILL PAYS',st('d7a','comes')-.05,st('d7a',"that's")-.1,(1380,140),130,(255,120,90)),('SAFE',st('d7a','line')-.25,st('d7a','its')-.08,(1500,300),120,(110,245,165)),('LOST',st('d7a','own')-.1,st('d8','kas')-.1,(1500,300),120,(255,90,70)),('UP TO 100 BANKS',st('d8','hundred')-.05,st('d8','up')-.1,(960,120),120,Yl),("WHERE'S THE CASH?",st('d8',"where's")-.05,D,(660,170),130,Yl)],5:lambda:[('NUMBER IN, PAPER OUT',st('e1','turns')-.05,st('e1','and')-.1,(960,110),100,Yl),('NO MASK',st('e3','no')-.05,st('e3','no',1)-.06,(420,170),120,CR),('NO GUN',st('e3','no',1)-.05,st('e3','no',2)-.06,(420,170),120,CR),('NO YELLING',st('e3','no',2)-.05,st('e3a','but')-.1,(420,170),120,CR),('NOPE.',st('e3b','nope')-.05,st('e3b','the')-.1,(960,160),180,(255,120,90)),('-5',st('e3b','down')-.05,st('e3b','and')-.1,(330,190),170,(255,120,90)),('+5',st('e3b','up')-.05,st('e3c','nobody')-.1,(1570,190),170,(110,245,165)),('NOT ONE COOKIE MOVED',st('e3c','nobody')-.05,st('e3c','but')-.1,(960,110),100,CR),('FEBRUARY 2013',st('e5','feb')-.05,st('e5','a')-.1,(960,140),130,Yl),('1. MORE BALANCE',st('e5','pump')-.05,st('e5','and',1)-.1,(960,120),110,Yl),('2. NO LIMIT',st('e5','switch')-.05,st('e6','then')-.1,(960,110),110,(255,120,90)),('GO',st('e7','go')-.03,st('e8','twenty')-.1,(960,260),300,Yl),('24 COUNTRIES',st('e8','twenty')-.03,st('e8','about')-.1,(960,140),130,CR),('36,000 WITHDRAWALS',st('e8','about')-.03,st('e8','forty')-.1,(960,140),130,CR),('$40,000,000',st('e8','forty')-.03,st('e8','in')-.1,(960,150),180,Yl),('ABOUT 10 HOURS',st('e8','in')-.03,st('e9','in')-.1,(960,140),130,CR),('NEW YORK',st('e9','new')-.05,st('e9','u.s')-.1,(960,130),130,Yl),('ALMOST 3,000 WITHDRAWALS',st('e9','almost')-.05,st('e10','and')-.1,(960,120),110,Yl),('NEVER TOUCHES A NOTE',st('e10','never')-.05,st('e10','he')-.1,(960,120),110,CR),("SOMEBODY ELSE'S HANDS",st('e10','somebody')-.05,st('e11','but')-.1,(960,110),100,Yl),('7 ARRESTED',st('e11','seven')-.05,st('e11','so')-.1,(960,130),140,(255,120,90)),],11:lambda:[('WHY NOT ERASE THE LOANS?',st('k1','why')-.05,st('k1','why',1)-.1 if 0 else st('k1','just')-.1,(960,150),110,Yl),('1. NOTHING TO CARRY',st('k3','and')-.1,st('k3','there')-.1,(960,140),110,CR),('CRUMBS.',st('k3','there')-.05,st('k4','and')-.1,(960,140),140,(255,120,90)),('2. THERE ARE COPIES',st('k4','copy')-.1,st('k5','erase')-1.9,(960,140),110,CR),('MOVE IT. FAST.',st('k6','move')-.05,st('k6','before')-.1,(960,140),130,Yl),('BEFORE BILL WAKES UP',st('k6','before')-.05,st('k6','always')-.3,(960,140),110,CR)]}[I]()
GR=np.ones((H,1,1),np.float32);GR[870:,0,0]=1-.45*np.minimum(1,(np.arange(H-870)/90));SRC=(960,1040);CN={}
def frame(N):
    x=N/30;n,a=[c for c in CUT if c[1]<=x+1e-6][-1];u=x-a
    if n not in CN: CN[n]=len(os.listdir(VF+n+'v'))
    im=cv2.imread(f'{VF}{n}v/f_{min(int((OFF.get(n,(0,1))[0]+u*OFF.get(n,(0,1))[1])*30+.5),CN[n]-1):05d}.jpg');z=1+.03*max(0,1-u/.16)**2
    if z>1.001: im=cv2.warpAffine(im,np.array([[z,0,W*.5*(1-z)],[0,z,H*.5*(1-z)]],np.float32),(W,H))
    im=cv2.addWeighted(im,1.18,cv2.GaussianBlur(im,(0,0),1.6),-.18,2);im=(im*GR).astype(np.uint8);p=Image.fromarray(im[...,::-1].copy());d=ImageDraw.Draw(p)
    for s,t0,t1,xy,sz,c in OV: big(d,x,s,t0,t1,xy,sz,c)
    for j,c in enumerate(C):
        t0=c[0][1]-.04;e=c[-1][2]+.25
        if j+1<len(C): e=min(e,C[j+1][0][1]-.04)
        if t0<=x<e:
            f=F(64);ws=[q[0].replace('...','') for q in c];sp=f.getlength(' ');X=W/2-(sum(f.getlength(s) for s in ws)+sp*(len(ws)-1))/2;cur=max([k for k,q in enumerate(c) if x>=q[1]-.02] or [0])
            for k,s in enumerate(ws): d.text((X,985),s,font=f,fill=Yl if k==cur else CR,stroke_width=8,stroke_fill=DK,anchor='lm');X+=f.getlength(s)+sp
    p.paste(logo,(W-120,32),lm);return p
if __name__=='__main__':
    if sys.argv[2]=='still':
        ts=[float(q) for q in sys.argv[3:]];S=Image.new('RGB',(4*480,(len(ts)+3)//4*270))
        for i,t in enumerate(ts): S.paste(frame(round(t*30)).resize((478,268)),(i%4*480,i//4*270))
        S.save(f'/tmp/ch{I}.jpg',quality=90)
    else:
        N=int(D*30);p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 30 -i - -i {W2}A_c{I}.wav -c:v libx264 -preset medium -b:v 9M -maxrate 12M -bufsize 18M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart {W2}ch{I}.mp4',shell=True,stdin=subprocess.PIPE)
        for k in range(N): p.stdin.write(frame(k).tobytes())
        p.stdin.close();p.wait();print('ok',I)
