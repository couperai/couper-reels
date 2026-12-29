# 16:9 compositor, game-film long (three.js frames in gk/wf/SHOT)
import sys,subprocess,json,os,math
import numpy as np,cv2
from PIL import Image,ImageDraw
from gfx import *
cv2.setNumThreads(1)
VF='/home/claude/odd/gk/wf/';J=json.load(open('../d30/t_long.json'));AL=json.load(open('../d30/al.json'))['long']['L'];CUTS=json.load(open('../d30/cuts.json'))
import glob
logo=Image.open('/home/claude/Odd_Stories_Explained_Logo.png').convert('RGB').resize((84,84),Image.LANCZOS);lm=Image.new('L',(336,336),0);ImageDraw.Draw(lm).ellipse((0,0,335,335),fill=235);lm=lm.resize((84,84),Image.LANCZOS)
Yl=(255,214,40);GR=(60,220,110);RDD=(224,30,36);SKY=(120,205,255)
l0=lambda l:AL[l][0][1]+.08
e0=lambda l:AL[l][-1][2]+.08
def w(l,q,n=0): return [x for x in AL[l] if x[0].lower().startswith(q)][n][1]+.08
R=lambda x,a,b:min(1,max(0,(x-a)/(b-a)));SM=lambda u:u*u*(3-2*u)
def glass(p,b,r=22,a=150):
    x0,y0,x1,y1=map(int,b);q=p.crop((x0,y0,x1,y1));o=Image.new('RGB',q.size,(8,20,26));m=Image.new('L',q.size,0);ImageDraw.Draw(m).rounded_rectangle((0,0,q.size[0]-1,q.size[1]-1),r,fill=a);q.paste(o,(0,0),m);p.paste(q,(x0,y0))
AP=[(0,41000),(l0('d2'),41000),(l0('d3'),40000),(e0('d3'),36500),(l0('d6')-.1,30500),(e0('d6'),25500),(l0('d8'),20200),(l0('d9'),15600),(w('d9','twelve'),12100),(w('d9','eleven'),11050),(l0('e2'),11000),(l0('e3'),10600),(l0('e4')+.4,9500),(l0('f1'),9500),(l0('f2'),9700),(e0('f3'),14500),(l0('f4'),19000)]
alt=lambda x:float(np.interp(x,*zip(*AP)))
def hud(p,d,x):
    if not(l0('b3')<=x<l0('f4')) or w('b4','so' if 0 else 'too')<=x<l0('c1') and x>=l0('b5')-.05: pass
    if not(l0('b3')<=x<l0('f4')): return
    v=alt(x);fall=l0('d2')+1<x<l0('e4')+.3;c=(RDD if int(x*5)%2 else CR) if fall else GR if x>l0('e4') else CR
    glass(p,(34,30,330,200));d.text((56,44),'ALTITUDE',font=F(30,600),fill=CR);d.text((56,78),f'{int(round(v/10)*10):,}',font=F(74),fill=c);d.text((58,164),'FEET',font=F(24,600),fill=CR)
    if fall: d.polygon([(278,52),(314,52),(296,82)],fill=RDD)
def spd(p,d,x):
    a,b=l0('c9'),l0('d1')+1.2
    if not a<=x<b: return
    v=int(np.interp(x,[w('c9','two'),w('c9','two')+.25,w('c9','two',1),w('c9','two',1)+.3,w('c9','two',2),w('c9','two',2)+.5],[254,250,250,240,240,225]));glass(p,(34,216,330,370));d.text((56,228),'SPEED',font=F(30,600),fill=CR);d.text((56,262),str(v),font=F(74),fill=RDD if v<241 else Yl);d.text((200,300),'KNOTS',font=F(24,600),fill=CR)
T0=105
def P_():
    o=[];a=lambda s,t0,t1,bg=Yl,fg=DK,z=92,y=T0,xx=W/2:o.append((s,t0,t1,bg,fg,z,y,xx))
    a('10 FEET: RIPPED OFF',w('a1','ten'),e0('a1')+.25,RDD,CR);a('NO BOMB',w('a2','no'),w('a2','no',1)-.05,CR,DK,110);a('NO CRASH',w('a2','no',1),w('a2','just')-.05,CR,DK,110);a('1 BUTTON',w('a2','one'),w('a2','pressed')-1.24,Yl,DK,120)
    a('6 MILES DOWN',w('a2','six'),e0('a2')+.3,RDD,CR,110);a('HIDING SOMETHING',w('a3','hiding'),w('a3','right')-.05,Yl);a('CAN YOU SPOT IT?',w('a3','spot'),e0('a3')+.25,Yl,DK,110)
    a('FEB 19, 1985',l0('b1'),w('b1','taipei')-.05,Yl,DK,110);a('TAIPEI  >  LOS ANGELES',w('b1','taipei'),e0('b1')+.2,CR,DK,84);a('HOUR 10',l0('b2'),w('b2','and')-.1,CR);a('PUDDING!',w('b2','pudding')-.05,e0('b2')+.4,Yl,DK,120)
    a('41,000 FT: THIN AIR',w('b3','forty-one'),w('b3','wing')-.3,CR,DK,84);a('NEEDS SPEED',w('b3','speed'),e0('b3')+.2,Yl);a('TOO SLOW: IT DROPS',l0('b4'),w('b4','too',1)-.05,(20,100,200),CR,84);a('TOO FAST: IT SHAKES',w('b4','too',1),e0('b4')+.25,RDD,CR,84)
    a('HIGHER = NARROWER',w('b5','higher'),e0('b5')+.2,Yl);a('REMEMBER THE HALLWAY',w('b6','remember'),e0('b6')+.3,Yl,DK,84)
    a('EVEN NUMBER 4?',w('c2','four')-.3,w('c2','doesn')-.03,Yl) if 0 else None
    a('#4: NO POWER',w('c2',"doesn"),e0('c3')+.2,RDD,CR);a('3 ENGINES = OK',w('c4','jumbo'),e0('c4')+.2,GR);a('LEFT: 2',w('c5','two'),e0('c5'),GR,DK,84,300,300);a('RIGHT: 1',w('c5','only'),e0('c5'),RDD,CR,84,300,1620)
    a('RUDDER PEDALS',w('c6','rudder'),w('c6','but')-.05,CR);a('AUTOPILOT: ONLY THE WHEEL',w('c6','but')+.2,e0('c6')+.2,Yl,DK,76);a('LIMIT!',w('c7','limit'),e0('c7')+.5,RDD,CR,130);a('EYES ON THE DEAD ENGINE',w('c8','every'),e0('c8')+.1,CR,DK,80)
    a('CLOSING...',w('c9','hallway'),e0('c9')+.5,RDD,CR,110);a('WANTS CONTROL BACK',w('d1','he',2) if 0 else w('d1','control'),w('d1','reaches')-.3,CR,DK,84)
    a('WHICH WAY IS UP?',w('d4','which'),e0('d4')+.2,CR);a('IT WASN\'T THE INSTRUMENT',w('d5','investigators'),e0('d5')-1.8,Yl,DK,76);a('THE PLANE WAS ROLLING',w('d5','it',1) if 0 else e0('d5')-1.75,e0('d5')+.2,RDD,CR,84)
    a('5 G',w('d6','five'),w('d6','if')-.05,RDD,CR,150);a('150 LB',w('d6','one'),w('d6','right')-.05,CR,DK,120);a('750 LB',w('d6','seven'),e0('d6')+.3,RDD,CR,150);a('TAIL: COMING APART',w('d8','pieces'),w('d8','and')-.05,RDD,CR)
    a('THE HORIZON',w('e2','horizon'),e0('e2')+.2,Yl,DK,110);a('PULL!',w('e3','pulls')-.05,e0('e3')+.4,GR,DK,140);a('IT STOPS',w('e4','stops'),w('e4','six')-.05,GR,DK,120);a('6 MILES IN ~2.5 MINUTES',w('e4','six'),e0('e4')+.4,Yl,DK,84)
    a('IT... FLIES?!',w('f1','flies'),w('f1','the',1)-.1,Yl);a('"CONDITION NORMAL NOW"',w('f1','condition'),e0('f1')+.2,CR,DK,80);a('WHEELS: DOWN',w('f2','wheels'),e0('f2')+.2,RDD,CR);a('LOCKS TORN OFF',w('f3','tore'),e0('f3')+.2,RDD,CR);a('NEW PLAN: SAN FRANCISCO',w('f4','so'),e0('f4')+.2,Yl,DK,84)
    a('LANDED',w('f5','lands')+.3,w('f5','two')-.05,GR,DK,120);a('2 SERIOUSLY INJURED',w('f5','two'),w('f5','but')-.05,CR,DK,84);a('274 OF 274',w('f5','two',1),e0('f5')+.3,GR,DK,120)
    a('LEFT: ~10 FT GONE',w('f7','ten'),w('f7','a',1)-.05 if 0 else w('f7','big')-.2,RDD,CR);a('RIGHT: TORN TOO',w('f7','right'),w('f7','and')-.05,RDD,CR);a('WINGS BENT FOR GOOD',w('f7','bent'),e0('f7')+.2,Yl,DK,84)
    a('WATCHING THE BROKEN PART',w('g1','watching'),w('g1','and')-.05,CR,DK,76);a('NOBODY WATCHED THE PLANE',w('g1','nobody'),e0('g1')+.2,RDD,CR,80);a('IT HID THE PROBLEM',w('g2','hid'),e0('g2')+.2,Yl);a('KEEP IT ON',w('g3','keep'),e0('g3')+.3,GR,DK,120)
    a('WINDOW OR AISLE?',l0('g4'),w('g4','tell')-.05,Yl,DK,110)
    return o
PL=P_()
ZC=dict(K1=(.5,.45),K1b=(.5,.45),K9=(.5,.45),K6=(.35,.45),B5=(.42,.45),B2=(.42,.45),B7=(.45,.55),B8=(.5,.45),B9=(.45,.45),K7=(.62,.45),K12=(.5,.45),X2=(.55,.5),E1=(.4,.4))
def kk(l,q,n=0,o=-.03): return w(l,q,n)+o
PUN=[(kk('a2','just'),1.0,.5,.5),(kk('b2','finally'),1.22,.45,.42),(kk('b5','higher'),1.12,.5,.45),(kk('b6','remember'),1.15,.5,.5),(kk('c3','it'),1.2,.5,.5),(kk('c5','so'),1.0,.5,.5),(kk('c6','rudder'),1.25,.35,.55),(kk('c7','a',0) if 0 else kk('c7','all'),1.25,.45,.5),(kk('c8','but'),1.22,.5,.45),(kk('d1','he',0),1.15,.62,.42),(kk('d2','lets'),1.12,.45,.5),(kk('d4','you'),1.2,.45,.45),(kk('d6','if'),1.18,.45,.42),(kk('d6','right'),1.35,.42,.42),(kk('e3','so'),1.18,.6,.42),(kk('f1','condition'),1.2,.40,.45),(kk('f3','the'),1.25,.55,.7),(kk('g1','investigators'),1.0,.5,.5),(kk('g2','it',1),1.1,.5,.5),(kk('g3','keep'),1.25,.45,.6),(kk('g4','follow'),1.15,.45,.42),(kk('g4','and'),1.0,.5,.5)]
SHK=[(w('a2','pressed'),16),(w('a1','ripped'),16),(w('a2','dropped'),10),(w('d1','click'),16),(w('d6','five'),22),(w('d8','ripping'),24),(w('d8','pieces')+.3,16),(l0('e1'),14),(w('f5','lands')+.55,12),(w('g5','found')-.02,12)]
LU=np.array([255*((v/255)**1.38*.80+.20*(v/255)) for v in range(256)]).clip(0,255).astype(np.uint8)
CN={};LAST=None
def base(x):
    i=max(k for k,(n,a) in enumerate(CUTS[:-1]) if a<=x+1e-6);n,a=CUTS[i];u=x-a
    if n not in CN: CN[n]=len(os.listdir(VF+n))
    return i,n,a,u,cv2.imread(f'{VF}{n}/f_{min(int(u*30+.5),CN[n]-1):05d}.jpg')
def cap(d,t):
    C=J['caps']
    for j,c in enumerate(C):
        a=c[0][1]-.05;e=c[-1][2]+.28
        if j+1<len(C): e=min(e,C[j+1][0][1]-.05)
        if a<=t<e:
            cur=max([k for k,x in enumerate(c) if t>=x[1]-.02] or [0]);z=int(76*(.9+.1*back((t-a)/.13)));f=F(z);ws=[x[0].upper() for x in c];sp=f.getlength(' ')*1.1;tw=sum(f.getlength(q) for q in ws)+sp*(len(ws)-1);x=W/2-tw/2
            for k,q in enumerate(ws): d.text((x,1012),q,font=f,fill=DK,stroke_width=9,stroke_fill=DK,anchor='ls');d.text((x,1006),q,font=f,fill=OR if k==cur else CR,stroke_width=9,stroke_fill=DK,anchor='ls');x+=f.getlength(q)+sp
            return
def frame(N):
    x=N/30;i,n,a,u,im=base(x);z=1+.012*u*.6;cx,cy=ZC.get(n,(.5,.45));z*=1+.045*max(0,1-u/.16)**2
    if i==0: z=1.0+.42*SM(min(1,u/1.6));cx,cy=.62,.10
    b=CUTS[i+1][1]
    for t0,q,qx,qy in PUN:
        if a<=t0<=x<b: z,cx,cy=q*(1+.010*(x-t0)+.04*max(0,1-(x-t0)/.14)**2),qx,qy
    sx=sy=0
    for t0,am in SHK:
        s=x-t0
        if 0<=s<.6: sx+=am*math.exp(-6*s)*math.sin(s*70);sy+=am*math.exp(-6*s)*math.cos(s*88);z=max(z,1.03)
    if z>1.001:
        tx=min(0,max(W-W*z,W*cx*(1-z)+sx));ty=min(0,max(H-H*z,H*cy*(1-z)+sy));im=cv2.warpAffine(im,np.array([[z,0,tx],[0,z,ty]],np.float32),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if n[0] in 'XCEDTSR' : im=cv2.LUT(im,LU);g_=cv2.cvtColor(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);im=cv2.addWeighted(im,1.22,g_,-.22,0)
    im=cv2.addWeighted(im,1.20,cv2.GaussianBlur(im,(0,0),2),-.20,2)
    q=x-l0('e1')
    if -.05<q<.7: im=cv2.convertScaleAbs(im,alpha=1+1.6*max(0,1-abs(q)/.7)**2,beta=70*max(0,1-abs(q)/.6))
    p=Image.fromarray(im[...,::-1].copy());d=ImageDraw.Draw(p);hud(p,d,x);spd(p,d,x);d=ImageDraw.Draw(p)
    if n=='E1' and x<w('c2','doesn')+1:
        pos=[(1210,190),(1490,190)]
        for s_,ky,c in(('1','one',GR),('2','two',GR),('3','three',GR),('4','four',RDD)):
            t0=w('c2',ky)
            if x>=t0-.04: xx=[640,860,1080,1300]['1234'.index(s_)];pill(d,xx,110,'#'+s_,86,DK if s_!='4' else CR,c,back(R(x,t0-.04,t0+.18),2.2))
    if n in('K14','K3') and l0('c7')<x<e0('c8'):
        v=SM(R(x,l0('c7'),w('c7','limit')));bx=560;glass(p,(W/2-bx/2-20,170,W/2+bx/2+20,250));d=ImageDraw.Draw(p);d.rounded_rectangle((W/2-bx/2,192,W/2+bx/2,228),12,fill=(40,54,60));d.rounded_rectangle((W/2-bx/2,192,W/2-bx/2+max(20,bx*v),228),12,fill=GR if v<.55 else Yl if v<.9 else RDD);txt(d,(W/2,150),'WHEEL LEFT',44,CR,6)
    act=None
    tc=w('d1','click')
    if l0('b1')+.1<=x<tc:
        r_=tc-x;k_=min(1,(x-l0('b1')-.1)/.25);glass(p,(W-470,140,W-34,228),20,170);d=ImageDraw.Draw(p);d.text((W-452,160),'BUTTON IN',font=F(40),fill=CR);d.text((W-54,152),f'{int(r_//60)}:{int(r_%60):02d}',font=F(58),fill=RDD if r_<10 and int(x*4)%2 else Yl,anchor='ra')
    for s,t0,t1,bg,fg,zz,y,xx in PL:
        if t0-.05<=x<t1: pill(d,xx,y if not(n in('K14','K3') and l0('c7')<x<e0('c7')) or y!=T0 else 78,s,zz if not(n in('K14','K3') and l0('c7')<x<e0('c7')) else min(zz,76),fg,bg,back(R(x,t0-.05,t0+.2)))
    if l0('g1')<=x<e0('g1') or l0('f7')<=x<e0('f7') or l0('c6')<=x<e0('c6'): txt(d,(36,1056) if 0 else (36,30 if x>l0('f4') else 230),'Source: NTSB/AAR-86/03',28,CR,3,'lm',600)
    if n=='B8' and x>=w('g4','tell')-.05:
        for q_,(s,ky,c) in enumerate((('COMMENT','tell',TL),('FOLLOW','follow',(200,24,24)),('SHARE','send',(214,92,10)))):
            t0=w('g4',ky)
            if x>=t0: pill(d,(470,960,1450)[q_],110,s,76,WH,c,back(R(x,t0,t0+.25),2.4)*(1+(.03*math.sin(x*7) if q_==1 else 0)))
    if i<9 and x<l0('b1') and x>l0('a2'): pass
    cap(d,x);p.paste(logo,(W-84-36,32),lm);return p
if __name__=='__main__':
    if sys.argv[1]=='still':
        ts=[float(q) for q in sys.argv[3:]];S=Image.new('RGB',(4*482,-(-len(ts)//4)*272))
        for i,t in enumerate(ts): S.paste(frame(round(t*30)).resize((480,270),Image.LANCZOS),(i%4*482,i//4*272))
        S.save(sys.argv[2],quality=88)
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];b=min(b,int(CUTS[-1][1]*30));q=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -g 60 {o}.tmp.mp4',shell=True,stdin=subprocess.PIPE)
        for n in range(a,b): q.stdin.write(frame(n).tobytes())
        q.stdin.close();assert q.wait()==0;os.rename(o+'.tmp.mp4',o);print('ok',o,flush=True)
