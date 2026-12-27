# 16:9 compositor for the d27 long
import sys,subprocess,os,random
from gfx import *
cv2.setNumThreads(1);RNP='/home/claude/odd/d27/rn/'
s=open('final.py').read();exec(s[s.index('META={}'):s.index('smp=None')].replace("f'rn/{n}.json'","RNP+f'{n}.json'").replace("f'rn/{n}_plate.png'","RNP+f'{n}_plate.png'").replace("f'rn/{n}_{k:03d}.png'","RNP+f'{n}_{k:03d}.png'").replace('Zm=json.load(open(\'zoom.json\'))','Zm={}'))
s=open('look.py').read();exec(s[s.index('def grade'):])
J=json.load(open('../d27/t_long.json'));AL=json.load(open('../d27/al.json'))['long']['L'];CUTS=J['cuts'];Yl=(255,214,40);ACC="Source: Ibn Fadlan's own account, 922 AD"
l0=lambda l:AL[l][0][1]+.08
def w(l,q,n=0): return [x for x in AL[l] if x[0].lower().startswith(q)][n][1]+.08
C0=dict(CUTS)
# second framings: shot -> [(start inside shot, zoom, cx, cy)]
PU=dict(L04=[(w('a1','because')-C0['L04'],1.35,.52,.62)],L06=[(2.4,1.25,.5,.35)],L09=[(2.3,1.28,.5,.40)],L10=[(w('b1','comes')-C0['L10'],1.7,.12,.62)],L11=[(w('b2','he')-C0['L11'],1.45,.47,.45)],L13=[(w('b4','twenty.')-C0['L13'],1.45,.66,.45),(w('b4','nobody')-C0['L13'],1.5,.33,.45)],L15=[(w('c1','and')-C0['L15'],1.25,.5,.5)],L16=[(w('c2','he',1)-C0['L16'],1.6,.48,.25)],L17=[(w('c3','those')-C0['L17'],1.5,.27,.45)],L19=[(w('d1','the')-C0['L19'],1.0,.5,.5)],L22=[(w('d3','he')-C0['L22'],1.45,.68,.55)],L23=[(w('d4','i',2)-C0['L23'],1.22,.5,.42)],L24=[(w('d5','in')-C0['L24'],1.28,.42,.42)],L26=[(w('e1','and')-C0['L26'],1.35,.62,.55),(w('e1','what')-C0['L26'],1.7,.5,.18)],L27=[(w('e2','but')-C0['L27'],1.3,.5,.42)],L29=[(w('e4','gives')-C0['L29'],1.4,.62,.5)],L30=[(w('f1','and')-C0['L30'],1.0,.5,.5),(w('f1','strangers')-C0['L30'],1.55,.38,.45)],L31=[(w('f2','vikings')-C0['L31'],1.18,.5,.45)],L32=[(w('f3','then')-C0['L32'],1.35,.45,.42)],L33=[(w('f4','the')-C0['L33'],1.65,.24,.42),(w('f4','passes')-.15-C0['L33'],1.2,.36,.5)],L36=[(2.6,1.3,.5,.40)],L37=[(w('g3','and')-C0['L37'],1.35,.42,.45)],L38=[(w('g4','share')-C0['L38'],1.3,.5,.45),(w('g4','and')-C0['L38'],1.0,.5,.5)])
def proj(P,cam,tg,lens):
    c=np.array(cam);f=np.array(tg)-c;f/=np.linalg.norm(f);r=np.cross(f,(0,0,1));r/=np.linalg.norm(r);u=np.cross(r,f);v=np.array(P)-c;z=v@f;k=lens*.8/36;return 960+1920*k*(v@r)/z,540-1920*k*(v@u)/z
mp=lambda lon,lat:((lon-55)*.095,(lat-44)*.135)
D6=w('a2','he')-l0('a2')
def cam5(t): u=SM(R(t,.8,D6*.8));x=-.95+.45*u;y=-1.45+2.75*u;return (x+.25,y-1.35,1.45),(x,y+.12,.05),40
D8=w('a4','and')-l0('a4')
def cam8(t): u=SM(R(t,.5,D8*.8));x=-.95+1.75*u;y=-1.45+.75*u;return (x,y-1.45,1.35),(x+.05,y+.05,.05),42
def lab(d,pt,cm,s,k,fg=CR,bg=TL,dy=-95,z=46):
    if k<.05: return
    x,y=proj((*mp(*pt),.12),*cm)
    if -200<x<2120 and -100<y<1180: pill(d,x,max(70,y+dy),s,z,fg,bg,k)
rg=random.Random(6);SN=[(rg.uniform(-100,2020),rg.random(),rg.uniform(.5,1.6),rg.uniform(0,6)) for _ in range(190)]
def snow(im,t,g=1):
    o=np.zeros((540,960),np.uint8)
    for x,p,s_,q in SN: y=((p+t*.16*s_)%1.1)*560-20;xx=(x/2+18*math.sin(t*1.3+q)-t*26*s_)%980-10;cv2.circle(o,(int(xx*4),int(y*4)),int(4*(.8+1.3*s_)),int(210*g),-1,cv2.LINE_AA,2)
    return cv2.add(im,cv2.cvtColor(cv2.resize(cv2.GaussianBlur(o,(0,0),.8),(1920,1080)),cv2.COLOR_GRAY2BGR))
def srcl(d,s): txt(d,(36,40),s,28,CR,3,'lm',600)
def cap(d,t):
    C=J['caps']
    for j,c in enumerate(C):
        a=c[0][1]-.05;e=c[-1][2]+.28
        if j+1<len(C): e=min(e,C[j+1][0][1]-.05)
        if a<=t<e:
            cur=max([k for k,x in enumerate(c) if t>=x[1]-.02] or [0]);z=int(78*(.9+.1*back((t-a)/.13)));f=F(z);ws=[x[0].upper() for x in c];sp=f.getlength(' ')*1.1;tw=sum(f.getlength(q) for q in ws)+sp*(len(ws)-1);x=W/2-tw/2
            for k,q in enumerate(ws): d.text((x,1006),q,font=f,fill=DK,stroke_width=9,stroke_fill=DK,anchor='ls');d.text((x,1000),q,font=f,fill=OR if k==cur else CR,stroke_width=9,stroke_fill=DK,anchor='ls');x+=f.getlength(q)+sp
            return
def ov(n,d,p,t,x):
    K=lambda t0:back(R(x,t0-.05,t0+.2));a=x-t
    if n=='L04': pill(d,400,150,'A TRUE STORY',70,DK,Yl,K(w('a1','really')));srcl(d,ACC) if x>w('a1','because') else None
    if n=='L05':
        c=cam5(t);lab(d,(44.4,33.4),c,'BAGHDAD, 921',K(w('a2','june')),DK,Yl,-120,58);lab(d,(49,55),c,"THE KING",K(w('a2','king')),CR,(120,40,140),-150,58);lab(d,(47.2,51.6),c,'VOLGA RIVER',K(w('a2','volga')),CR,(30,110,130),0,40)
    if n=='L06': pill(d,W/2,110,'WANTED: ONE FORT',78,DK,Yl,K(w('a2','fort')))
    if n=='L07':
        t0=w('a3','four');v=int(4000*SM(R(x,t0-.1,t0+.8)))
        if v: txt(d,(W/2,130),f'{v:,} GOLD COINS',116*min(1,K(t0)),Yl,14,ext=8)
        srcl(d,ACC)
    if n=='L08':
        c=cam8(t);lab(d,(44.4,33.4),c,'BAGHDAD',K(a+.1),DK,Yl,-120,56);lab(d,(64.4,39.8),c,'BUKHARA',K(a+1.6),CR,TL,-130,50);lab(d,(59.2,42.3),c,'THE GOLD',K(w('a4','picked')),DK,Yl,-120,56)
    if n=='L09': pill(d,W/2,120,'AHMAD IBN FADLAN',84,CR,TL,K(w('a4','ahmad')))
    if n=='L10': pill(d,620,250,'5 DAYS BEHIND',64,DK,Yl,K(w('b1','five'))) if x<w('b1','comes') else pill(d,W/2,140,'THE COLLECTOR',84,DK,Yl,K(w('b1','one')))
    if n=='L11': pill(d,380,150,'THE AGENT',72,CR,RD,K(a+.3))
    if n=='L12':
        k=K(l0('b3')-.12)
        if k>.05: c=Image.new('RGBA',(820,230),(0,0,0,0));q=ImageDraw.Draw(c);q.rounded_rectangle((10,10,810,220),22,fill=(255,243,220,235),outline=(200,26,22,255),width=16);q.text((410,114),'ARRESTED',font=F(132),fill=(200,26,22,255),anchor='mm');c=c.resize((int(820*k),int(230*k))).rotate(7,Image.BICUBIC,expand=True);put(p,c,W/2,740)
        srcl(d,ACC)
    if n=='L13':
        v=round(10*R(x,w('b4','ten')-.3,w('b4','ten')+.3)+10*R(x,w('b4','twenty.')-.1,w('b4','twenty.')+.35)+8*R(x,w('b4','twenty-eight')-.1,w('b4','twenty-eight')+.5))
        if v and x<w('b4','nobody'): pill(d,1500,800,f'DAY {v}',110,DK,Yl,1)
    if n=='L15': srcl(d,ACC)
    if n=='L18': pill(d,W/2,120,'"RELAX."',110,DK,Yl,K(w('c4','relax')))
    if n=='L19': pill(d,W/2,110,'MAY 922: THE VOLGA',78,DK,Yl,K(w('d1','may')))
    if n=='L21': pill(d,W/2,150,'3 DAYS LATER',96,DK,Yl,K(a+.1))
    if n=='L24' and x>w('d5','in'): srcl(d,ACC)
    if n=='L25': pill(d,W/2,120,'STILL ASKING...',70,DK,Yl,K(a+.1))
    if n=='L26':
        tb=w('e1','and')
        if x<tb: pill(d,330,240,'THE SENDER',52,CR,(120,40,140),K(w('e1','say')+.3));pill(d,1540,240,'PEOPLE IN DANGER',52,CR,RD,K(w('e1','people')))
        elif x<w('e1','what'): pill(d,W/2,120,'THE MESSENGERS',72,DK,OR,K(tb))
    if n=='L27' and x>w('e2','bad'): srcl(d,ACC)
    if n=='L29': pill(d,W/2,115,'"THE TRUTHFUL"',110,DK,Yl,K(w('e4','truthful')))
    if n=='L31':
        for q,(s_,ky) in enumerate((('TALL','tall'),('TATTOOED','tattooed'),('ARMED','every'))):
            if x<w('f2','vikings')-.1: pill(d,(420,960,1500)[q],110,s_,68,DK,Yl,K(w('f2',ky)))
        if x>=w('f2','vikings')-.1: txt(d,(W/2,130),'VIKINGS',190*back(R(x,w('f2','vikings')-.08,w('f2','vikings')+.12),2.2),CR,18,ext=10)
        srcl(d,ACC+' (he calls them the Rus)') if x<w('f2','vikings')-.1 and 0 else None
    if n=='L33':
        pill(d,1500,130,'1 BOWL',92,DK,Yl,K(w('f4','one')));
        for s_,ky,xx_,yy_ in(('SPLASH','washes',900,330),('HOOONK','blows',930,360)):
            t0=w('f4',ky);
            if t0-.05<x<t0+.95: txt(d,(xx_+4*math.sin(x*60),yy_),s_,110*back(R(x,t0-.05,t0+.12)),WH,12,ext=7)
    if n=='L34': pill(d,W/2,110,'"THE FILTHIEST OF ALL GOD\'S CREATURES"',58,DK,CR,K(a+.05));srcl(d,'') 
    if n=='L35': pill(d,W/2,120,'...AND IT STOPS HERE',72,CR,RD,K(w('g1','breaks')));srcl(d,'The fullest copy was found in Mashhad, Iran, in 1923')
    if n=='L38':
        for q,(s_,ky,c) in enumerate((('COMMENT','tell',TL),('SHARE','share',(214,92,10)),('SUBSCRIBE','subscribe',(200,24,24)))):
            t0=w('g4',ky)
            if x>=t0: pill(d,(470,960,1480)[q],110,s_,72,WH,c,back(R(x,t0,t0+.25),2.4)*(1+(.03*math.sin(x*7) if q==2 else 0)))
def frame(N):
    x=N/30;i=max(k for k,(n,a) in enumerate(CUTS) if a<=x+1e-6);n,a=CUTS[i];t=x-a;st=t%2.4 if n=='L38' else t;im=shotf(n,st);z,cx,cy,s0=1.0,.5,.46,0
    for q in PU.get(n,[]):
        if t>=q[0]: s0,z,cx,cy=q
    v=t-s0;z=z*(1.012+.013*v)*(1+.045*max(0,1-v/.16)**2);sx=sy=0
    for n_,t0 in(('L01',.95),('L12',.5)):
        if n==n_ and 0<=t-t0<.5: q=t-t0;sx=26*math.exp(-8*q)*math.sin(q*70);sy=16*math.exp(-8*q)*math.cos(q*80);z*=1.03
    s_=1.5*z;tx=W*cx-1280*cx*s_+sx;ty=H*cy-720*cy*s_+sy;tx=min(0,max(W-1280*s_,tx));ty=min(0,max(H-720*s_,ty))
    im=cv2.warpAffine(im,np.array([[s_,0,tx],[0,s_,ty]],np.float32),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);im=cv2.addWeighted(im,1.34,cv2.GaussianBlur(im,(0,0),2.2),-.34,0)
    day=n in('L07','L09','L10','L14','L15','L16','L19','L20','L30','L31','L32','L33','L34');im=grade(im,.7,.14,.96) if n in('L05','L08') else grade(im,.8,.28,.92) if day else grade(im,.7,.55,1.02)
    if n in('L14','L15','L16','L17','L18','L38'): im=snow(im,x,1 if n in('L14','L15','L16') else .7)
    p=Image.fromarray(im[...,::-1].copy());d=ImageDraw.Draw(p);ov(n,d,p,t,x);d=ImageDraw.Draw(p);cap(d,x);p.paste(logo,(W-84-36,32),lm);return p
if __name__=='__main__':
    if sys.argv[1]=='still':
        ts=[float(q) for q in sys.argv[3:]];S=Image.new('RGB',(4*482,-(-len(ts)//4)*272))
        for i,t in enumerate(ts): S.paste(frame(round(t*30)).resize((480,270),Image.LANCZOS),(i%4*482,i//4*272))
        S.save(sys.argv[2],quality=88)
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];b=min(b,int(J['D']*30));q=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -g 60 {o}.tmp.mp4',shell=True,stdin=subprocess.PIPE)
        for n in range(a,b): q.stdin.write(frame(n).tobytes())
        q.stdin.close();assert q.wait()==0;os.rename(o+'.tmp.mp4',o);print('ok',o,flush=True)
