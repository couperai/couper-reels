import numpy as np,cv2,json,os,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from tl import T,TW,TOTAL,W as AW,CHN,find
W,H=1920,1080;FO={}
def F(s,w=700): s=max(6,int(s));return FO.setdefault((s,w),ImageFont.truetype(f'/home/claude/odd/full/fr{w}.ttf',s))
CR=(255,243,220);OR=(255,140,32);DK=(8,30,32);TL=(15,76,74);RD=(176,24,24);GN=(40,160,80);WH=(255,255,255)
def back(x,c=1.7): x=min(max(x,0),1);return 1+(c+1)*(x-1)**3+c*(x-1)**2
def SM(x): x=min(max(x,0),1);return x*x*(3-2*x)
R=lambda t,a,b:min(max((t-a)/(b-a),0),1)
SP={}
def spr(n,h):
    k=(n,int(h))
    if k not in SP:
        i=Image.open(f'sp/{n}.png').convert('RGBA');bb=i.getbbox();i=i.crop(bb);SP[k]=i.resize((max(1,round(i.width*h/i.height)),int(h)),Image.LANCZOS)
    return SP[k]
def put(im,s,x,y,anchor='mm'):
    x0=int(x-(s.width/2 if anchor[0]=='m' else 0));y0=int(y-(s.height/2 if anchor[1]=='m' else s.height));im.paste(s,(x0,y0),s)
def txt(d,xy,s,z,fill=CR,sw=0,anchor='mm',w=700,ext=0):
    if z<6: return
    if ext: d.text((xy[0],xy[1]+ext),s,font=F(z,w),fill=DK,stroke_width=sw,stroke_fill=DK,anchor=anchor)
    d.text(xy,s,font=F(z,w),fill=fill,stroke_width=sw,stroke_fill=DK,anchor=anchor)
def pill(d,x,y,s,z,fg=CR,bg=TL,k=1,pad=.45):
    if k<=0.02: return
    z=z*k;w=F(z).getlength(s);d.rounded_rectangle((x-w/2-z*pad,y-z*.68,x+w/2+z*pad,y+z*.68),z*.34,fill=bg,outline=DK,width=6);d.text((x,y),s,font=F(z),fill=fg,anchor='mm')
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);r_=np.sqrt(((xx-W/2)/W)**2+((yy-H/2)/H)**2)
def grad(a,b): k=np.clip(r_*1.5,0,1)[...,None];return (np.array(a)*(1-k)+np.array(b)*k).astype(np.uint8)
BG=dict(teal=grad((26,108,104),(8,48,48)),warm=grad((214,120,70),(120,54,34)),cream=grad((255,246,226),(236,214,176)),dark=grad((16,60,62),(5,24,27)))
def bg(n,t,dots=True):
    i=Image.fromarray(BG[n].copy());d=ImageDraw.Draw(i);o=(t*26)%120
    if dots:
        c={'teal':(34,120,116),'warm':(206,114,68),'cream':(240,222,190),'dark':(16,56,58)}[n]
        for y in range(-1,11):
            for x in range(-1,18): X=x*120+(y%2)*60+o;Y=y*120+o;d.ellipse((X-7,Y-7,X+7,Y+7),fill=c)
    return i
def src(d,s): txt(d,(40,1056),s,27,CR,3,'ls',600)
def road(d,y): d.rectangle((0,y,W,y+150),fill=(44,54,58));[d.rectangle((x,y+70,x+70,y+80),fill=(240,226,190)) for x in range(20,W,150)]
def G_cars(t,D,a):
    i=bg('teal',t);d=ImageDraw.Draw(i);pill(d,W/2,86,'CARS INTO MANHATTAN, EVERY DAY',58,DK,CR,back(R(t,0,.35)))
    tb=TW('b2','By')-a;t7=TW('b2','seven')-a;t1=TW('b2','one')-a
    road(d,250);k=SM(R(t,.5,1.4+.0));n=7.5
    for q in range(8):
        x=430+q*190-(1-SM(R(t,.35+.12*q,1.0+.12*q)))*2200;s=spr('c64',112)
        if q==7: s=s.crop((s.width//2,0,s.width,s.height));x+=-s.width/2+0
        put(i,s,x,360,'mb')
    pill(d,170,325,'1975',72,CR,(214,92,10),back(R(t,.25,.5)))
    v=int(750000*SM(R(t,t7-.2,t7+1.2)));
    if v: txt(d,(W/2,490),f'{v:,}',130,CR,10,ext=6)
    if t>tb-.1:
        road(d,600);
        for q in range(11): s=spr('cab',120);x=400+q*139-(1-SM(R(t,tb+.12*q,tb+.7+.12*q)))*2300;put(i,s,x+math.sin(t*16+q)*1.5,710,'mb')
        pill(d,170,675,'2000s',66,CR,RD,back(R(t,tb,tb+.25)));
        v=int(1100000*SM(R(t,t1-.5,t1+.9)))
        if v: txt(d,(W/2,830),f'{v:,}'+('+' if v>=1100000 else ''),130,(255,196,60),10,ext=6)
        if t>tb+2: txt(d,(W-60,800),'holiday rush',44,CR,5,'rm',600)
    return i,'Source: The New York Times, 2004'
def G_grid(t,D,a):
    i=bg('dark',t,False);d=ImageDraw.Draw(i);z=1+.06*t
    xs=[W/2+(x-960)*z for x in range(60,1920,150)];ys=[H/2+(y-540)*z for y in range(40,1080,125)]
    for x in xs: d.line((x,0,x,H),fill=(34,82,84),width=30)
    for y in ys: d.line((0,y,W,y),fill=(34,82,84),width=22)
    for ix,x in enumerate(xs):
        for iy,y in enumerate(ys):
            ph=(t*1.15-ix*.075-iy*.02)%1.0;c=(60,235,120) if ph<.5 else (255,84,40);d.ellipse((x-24,y-24,x+24,y+24),fill=(6,20,22));d.ellipse((x-17,y-17,x+17,y+17),fill=c)
        for q in range(2): yq=((t*420+ix*170+q*540)%1200)-60;d.rounded_rectangle((x-9,yq-20,x+9,yq+20),6,fill=(255,196,60))
    pill(d,W/2,330,'EVERY CORNER, TIMED',92,CR,TL,back(R(t,.0,.3)));cx,cy=W/2,590;k=back(R(t,.25,.55));rr=150*k
    if rr>5:
        d.ellipse((cx-rr-12,cy-rr-12,cx+rr+12,cy+rr+12),fill=DK);d.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),fill=CR);ang=int(t*6)/6*2*math.pi*.5
        for q in range(12): A=q*math.pi/6;d.line((cx+rr*.82*math.sin(A),cy-rr*.82*math.cos(A),cx+rr*.94*math.sin(A),cy-rr*.94*math.cos(A)),fill=DK,width=8)
        d.line((cx,cy,cx+rr*.74*math.sin(ang),cy-rr*.74*math.cos(ang)),fill=RD,width=14);d.ellipse((cx-14,cy-14,cx+14,cy+14),fill=DK)
    return i,None
def G_x(t,D,a):
    i=bg('teal',t);d=ImageDraw.Draw(i);tt=TW('b6','tested')-a;tw=TW('b6','Buttons')-a;to=TW('b6','One')-a
    pill(d,W/2,86,'THE BUTTON TEST, 2004',60,DK,CR,back(R(t,0,.3)));z=SM(R(t,to-.05,to+.3));good=19
    for q in range(32):
        cx=250+(q%8)*203;cy=235+(q//8)*172;k=back(R(t,.25+.035*q,.5+.035*q))
        if k<.05: continue
        s=spr('btn',max(2,int(138*k)));put(i,s,cx,cy)
        kx=back(R(t,tt+.3+.055*q,tt+.45+.055*q))
        if q!=good and kx>.05:
            w=52*kx;[d.line((cx-w,cy-w*sg,cx+w,cy+w*sg),fill=DK,width=30) for sg in(1,-1)];[d.line((cx-w+3,cy-(w-3)*sg,cx+w-3,cy+(w-3)*sg),fill=RD,width=19) for sg in(1,-1)]
    if z>0:
        i=Image.blend(i,Image.fromarray(BG['dark']),.72*z);d=ImageDraw.Draw(i);k=back(R(t,to,to+.28));put(i,spr('btn',max(2,int(430*k))),W/2-230,470);txt(d,(W/2+190,470),'1',430*k,(90,230,130),14,ext=8);txt(d,(W/2,770),'out of 30+ intersections',72*min(k,1),CR,6,ext=4)
    return i,'Source: The New York Times, Feb 27, 2004'
def G_survey(t,D,a):
    i=bg('teal',t);d=ImageDraw.Draw(i);k=back(R(t,.05,.45),1.1);y=H+700-(H+700-500)*k;ang=-2.2+.35*t
    pg=Image.new('RGBA',(1180,800),(0,0,0,0));p=ImageDraw.Draw(pg);p.rounded_rectangle((8,8,1172,792),18,fill=(255,249,236),outline=DK,width=8);p.rectangle((12,12,1168,130),fill=RD);p.text((590,72),'HEATING & COOLING TRADE NEWS',font=F(56),fill=CR,anchor='mm');p.text((60,168),'READER SURVEY, 2003',font=F(40,600),fill=(90,90,84))
    tq=TW('d6','Have')-a;ws=['Have you ever','installed a','FAKE','thermostat?'];ta=[tq,tq+.45,TW('d6','fake')-a,TW('d6','thermostat')-a]
    for q,s in enumerate(ws):
        if t>=ta[q]: p.text((70,250+q*122),s,font=F(150 if q==2 else 96),fill=RD if q==2 else DK)
    if t<tq: [p.rounded_rectangle((70,270+q*90,70+w,304+q*90),12,fill=(226,214,190)) for q,w in enumerate((620,560,600,420))]
    pg.paste(spr('thm',430),(790,300),spr('thm',430));pg=pg.rotate(ang,Image.BICUBIC,expand=True);put(i,pg,W/2,y-20);return i,None
def G_5170(t,D,a):
    i=bg('dark',t);d=ImageDraw.Draw(i);t5=TW('d7','Fifty')-a;t7=TW('d7','Seventy')-a
    n=int(51*SM(R(t,t5-.1,t5+1.1)))
    for q in range(70):
        k=back(R(t,t7+.012*q,t7+.25+.012*q))
        if k<.05: continue
        cx=165+(q%14)*122.5;cy=140+(q//14)*118;w=43*k;on=q<n;d.rounded_rectangle((cx-w,cy-w*1.18,cx+w,cy+w*1.18),12,fill=(255,140,32) if on else (120,140,138),outline=DK,width=5);d.rectangle((cx-w*.66,cy-w*.86,cx+w*.66,cy-w*.25),fill=DK);d.ellipse((cx-w*.42,cy+w*.02,cx+w*.42,cy+w*.86),fill=CR)
        if on: d.text((cx,cy-w*.55),'FAKE',font=F(20*k),fill=(255,120,90),anchor='mm')
    if t>t7: txt(d,(W/2,812),f'{n} of 70 said YES' if n else '70 answered',120*min(1,back(R(t,t7+.2,t7+.5))),(255,196,60) if n else CR,10,ext=6)
    return i,'Informal web survey, Air Conditioning, Heating & Refrigeration News, 2003'
def G_bars(t,D,a):
    i=bg('warm',t);d=ImageDraw.Draw(i);t2=TW('e4','two')-a;tp=TW('e4','picked')-a;t8=TW('e4','Eight')-a;s1=T('e5')-a;s2=TW('e5','Same',1)-a;s3=TW('e5','More')-a;base=820
    d.rectangle((0,base,W,H),fill=(74,36,26));sc=62
    put(i,spr('rteal',520),330,base+6-(1-SM(R(t,0,.35)))*-700,'mb');h1=196/100*sc*SM(R(t,t2-.2,t2+.4));x=720
    if h1>2: d.rounded_rectangle((x-105,base-h1,x+105,base),14,fill=(90,190,180),outline=DK,width=8);txt(d,(x,base-h1-62),'$1.96',92,CR,8,ext=5)
    pill(d,x-190,130,'HANDED A TICKET',46,CR,(8,110,106),back(R(t,.2,.5)))
    if t>tp-.6:
        put(i,spr('rred',520),1610+(1-SM(R(t,tp-.5,tp-.1)))*700,base+6,'mb');pill(d,1480,130,'PICKED THEIR OWN',46,CR,RD,back(R(t,tp-.1,tp+.2)))
    h2=867/100*sc*SM(R(t,t8-.1,t8+.9));x=1200
    if h2>2: d.rounded_rectangle((x-105,base-h2,x+105,base),14,fill=(255,140,32),outline=DK,width=8);txt(d,(x,base-h2-62),'$8.67',116,(255,220,90),9,ext=6)
    for q,(s,ts) in enumerate((('SAME ODDS',s1),('SAME $1 TICKET',s2))):
        if t>ts: pill(d,860,300+q*100,s,54,DK,CR,back(R(t,ts,ts+.25)))
    if t>s3: k=back(R(t,s3,s3+.3),2.6);pill(d,890,528,'4x THE PRICE!',96,CR,RD,k)
    return i,'Source: Ellen Langer, "The Illusion of Control", 1975'
rng=np.random.default_rng(2);PX,PY=np.meshgrid(np.arange(125),np.arange(80));RK=(np.hypot(PX-62,(PY-40)*1.2)+rng.uniform(0,16,PX.shape));RK=RK.argsort(axis=None).argsort().reshape(PX.shape)
def G_10k(t,D,a):
    im=np.array(bg('dark',t,False));tn=TW('f3','ten')-a;n=int(10000*SM(R(t,.6,tn+.5)));on=RK<n;px=(35+PX*14.9).astype(int);py=(25+PY*11.3).astype(int);tw=(np.sin(t*7+RK*1.7)*.5+.5)
    for dx in range(-3,4):
        for dy in range(-3,4):
            if dx*dx+dy*dy<=10:
                col=np.where(on[...,None],np.stack([255*np.ones_like(tw),170+50*tw,40+40*tw],-1),np.array([24,70,72])[None,None]);im[np.clip(py+dy,0,H-1),np.clip(px+dx,0,W-1)]=col.astype(np.uint8)
    i=Image.fromarray(im);d=ImageDraw.Draw(i);d.rounded_rectangle((440,340,1480,720),50,fill=(6,28,31),outline=(255,196,60),width=8);txt(d,(W/2,480),f'{n:,}',210,(255,196,60),8,ext=6);txt(d,(W/2,640),'INTERSECTIONS',86,CR,0);return i,'Federal court order, American Council of the Blind of New York v. City of New York'
# captions
SUB={('a2',1):(2,'1964.'),('a5',1):(1,'90'),('b2',1):(2,'1975,'),('b2',4):(4,'750,000'),('b2',find('b2','two')):(2,'2000s,'),('b2',find('b2','one')):(4,'1.1 million.'),('b6',1):(3,'2004,'),('b6',find('b6','thirty')):(1,'30'),('c2',0):(5,'$300 to $400'),('d3',1):(2,'1990,'),('d6',find('d6','two')):(3,'2003,'),('d7',0):(1,'70'),('d7',find('d7','Fifty')):(1,'51'),('e2',1):(2,'1975,'),('e2',find('e2','One')):(2,'$1'),('e4',find('e4','two')):(2,'$2.'),('e4',find('e4','Eight')):(5,'$8.67.'),('e5',find('e5','one')):(2,'$1 ticket.'),('f3',find('f3','ten')):(2,'10,000')}
def build():
    P=[]
    from tl import OFF,SP as SPD
    for l,ws in AW.items():
        o=OFF[CHN[l]];it=[];q=0
        while q<len(ws):
            if (l,q) in SUB: n,s=SUB[(l,q)];it.append((s,o+ws[q][1]/SPD,o+ws[q+n-1][2]/SPD));q+=n
            else: it.append((ws[q][0],o+ws[q][1]/SPD,o+ws[q][2]/SPD));q+=1
        sen=[];cur=[]
        for x in it:
            cur.append(x);L=sum(len(c[0])+1 for c in cur)
            if x[0][-1] in '.?!' or (x[0][-1]==',' and L>=12): sen.append(cur);cur=[]
        if cur: sen.append(cur)
        mg=[]
        for c in sen:
            if mg and mg[-1][-1][0][-1]==',' and sum(len(x[0])+1 for x in mg[-1]+c)<=30: mg[-1]=mg[-1]+c
            else: mg.append(c)
        for c in mg:
            L=sum(len(x[0])+1 for x in c);n=max(1,math.ceil(L/30));best=None
            import itertools
            for cut in itertools.combinations(range(1,len(c)),n-1):
                b=[0,*cut,len(c)];ls=[sum(len(x[0])+1 for x in c[p:q]) for p,q in zip(b,b[1:])];sc=max(ls)*3-min(ls)+sum(4 for p in cut if c[p-1][0].lower() in('the','a','an','to','of','in','on','at','for','and'))
                if best is None or sc<best[0]: best=(sc,b)
            for p,q in zip(best[1],best[1][1:]): P.append(c[p:q])
    return P
CAP=build();S0=[("You press the button.",.10,1.15),("You wait.",1.40,1.98),("The light changes.",2.50,3.47)]
def cap(d,t):
    for j,c in enumerate(CAP):
        a=c[0][1]-.05;e=c[-1][2]+.22
        if j+1<len(CAP): e=min(e,CAP[j+1][0][1]-.05)
        if a<=t<e:
            cur=max([k for k,x in enumerate(c) if t>=x[1]-.02] or [0]);z=int(84*(.88+.12*back((t-a)/.13)));f=F(z)
            ws=[x[0].upper() for x in c];sp=f.getlength(' ')*1.1;tw=sum(f.getlength(w) for w in ws)+sp*(len(ws)-1)
            if tw>1760: z=int(z*1760/tw);f=F(z);sp=f.getlength(' ')*1.1;tw=sum(f.getlength(w) for w in ws)+sp*(len(ws)-1)
            x=W/2-tw/2
            for k,w in enumerate(ws):
                d.text((x,1006),w,font=f,fill=DK,stroke_width=9,stroke_fill=DK,anchor='ls');d.text((x,1000),w,font=f,fill=OR if k==cur else CR,stroke_width=9,stroke_fill=DK,anchor='ls');x+=f.getlength(w)+sp
            return
if __name__=='__main__':
    print([' '.join(x[0] for x in c) for c in CAP])
    G=dict(G_cars=(3.6,9.5),G_grid=(1.2,),G_x=(4.0,6.8),G_survey=(6.0,),G_5170=(3.6,),G_bars=(6.0,11.2),G_10k=(2.5,));S=[('G_cars','b2'),('G_x','b6'),('G_5170','d7'),('G_bars','e4'),('G_10k','f3')];A={g:T(l) for g,l in S};A['G_grid']=TW('b3','Every');A['G_survey']=TW('d6','trade')-.35
    ims=[]
    for g,ts in G.items():
        for t in ts:
            i,s=globals()[g](t,8,A[g]);d=ImageDraw.Draw(i);cap(d,A[g]+t)
            if s: src(d,s)
            ims.append(i.resize((638,359)))
    Z=Image.new('RGB',(1920,4*362));[Z.paste(m,(k%3*640,k//3*362)) for k,m in enumerate(ims)];Z.save('gsheet.png')
