# vertical compositor for game-film reels (three.js frames in gk/vf/SHOT)
import sys,subprocess,json,os,math
import numpy as np,cv2
from PIL import Image,ImageDraw
import rcomp
from rcomp import *
VF='/home/claude/odd/gk/vf/';AL=json.load(open('../d29/al.json'))
CUT={k:[(n,a+(.08 if a else 0)) for n,a in json.load(open(f'../d29/cut_{k}.json'))] for k in('plane','battery')}
L0=lambda k,l:AL[k]['L'][l][0][1]+.08
def Wd(k,l,s,n=0): return [x for x in AL[k]['L'][l] if x[0].lower().startswith(s)][n][1]+.08
Yl=(255,214,40);GR=(60,220,110);RDD=(224,30,36);SK=(150,215,255)
cv2.setNumThreads(2)
def glass(p,b,r=22,a=150):
    x0,y0,x1,y1=map(int,b);q=p.crop((x0,y0,x1,y1));o=Image.new('RGB',q.size,(8,20,26));m=Image.new('L',q.size,0);ImageDraw.Draw(m).rounded_rectangle((0,0,q.size[0]-1,q.size[1]-1),r,fill=a);q.paste(o,(0,0),m);p.paste(q,(x0,y0))
def alt(x):
    w=lambda l,s,q=0:Wd('plane',l,s,q);e0,e1=w('h','pull'),w('a','seconds')+.3
    P=[(0,12600),(e0,12400),(w('a','three')-.05,11900),(e1,9200),(w('b','slow'),9100),(w('c','nine'),9000),(w('d','zero'),9000),(w('f','so'),6000),(L0('plane','g'),1200),(w('g','and...'),90),(w('g','down'),0),(L0('plane','z'),0)]
    return float(np.interp(x,*zip(*P)))
def hud_plane(p,d,x,n):
    v=alt(x);dv=(alt(x+.1)-v)/.1;red=dv<-500 and v>1500 or x<L0('plane','b');c=RDD if red else GR
    y=1130 if n in('P1','P2') else 1130
    glass(p,(34,y,300,y+166));d.text((54,y+16),'ALTITUDE',font=F(30,600),fill=CR);d.text((54,y+54),f'{int(round(v/10)*10):,}',font=F(64),fill=c if not(red and int(x*6)%2) else CR)
    d.text((56,y+128),'FEET',font=F(24,600),fill=CR)
    if red: d.polygon([(250,y+18),(284,y+18),(267,y+46)],fill=RDD)
def meter(p,d,v,t='PULL'):
    x0,y0=W-120,560;glass(p,(x0-14,y0-70,x0+84,y0+470));d.text((x0+35,y0-38),t,font=F(34),fill=CR,anchor='mm')
    for i in range(20):
        f=i/19;c=GR if f<.45 else Yl if f<.7 else RDD;on=f<=v;d.rounded_rectangle((x0,y0+440-i*22,x0+70,y0+456-i*22),5,fill=c if on else (40,54,60))
def slot(p,d,X,Y,s,c,k,sub=None):
    if k<.03: return
    a=95*k;glass(p,(X-a,Y-a,X+a,Y+a),int(20*k)+1,190);d.rounded_rectangle((X-a,Y-a,X+a,Y+a),int(20*k)+1,outline=c,width=6);z=78
    while F(z).getlength(s)>150: z-=4
    d.text((X,Y),s,font=F(max(8,int(z*k))),fill=c,anchor='mm')
_c=open('rcomp.py').read();_c=_c[_c.index('def cap('):_c.index('logo=Image')];_n=dict(globals());exec(_c.replace('y=1445','y=1640'),_n);capL=_n['cap']
ZC=dict(P1=(.5,.42),P4=(.5,.5),P5=(.5,.35),B1=(.5,.5))
PUN={'P7':[(Wd('plane','c','how')-.03,1.22,.5,.38)],'P8':[(Wd('plane','d','zero')-.03,1.14,.5,.42)],'P9':[(Wd('plane','e','never')-.03,1.16,.5,.40)],'P10':[(Wd('plane','f','from')-.03,1.12,.5,.5)],'P14':[(Wd('plane','i','how')-.03,1.10,.5,.42)],
 'B4':[(Wd('battery','b','quadruple')-.03,1.12,.55,.5)],'B7':[(Wd('battery','e','so')-.03,1.08,.5,.5)],'B8':[(Wd('battery','f','so')-.03,1.10,.5,.5)]}
SHK=dict(P1=[(.08,14)],P2=[(.02,16)],P3=[(Wd('plane','h','snap'),34)],P4=[(.05,12)],P13=[(Wd('plane','g','down'),18)],B1=[(.05,18)],B8=[(Wd('battery','f','dropped')+.35,18)],B6=[(Wd('battery','d','batteries')+.02+.3*i,9) for i in range(4)])
def srcl(d,s): d.text((40,1610),s,font=F(28,600),fill=CR,stroke_width=3,stroke_fill=DK,anchor='ls')
CN={}
def frame(k,J,N):
    cv_=f'../d29/cover_{k}.jpg'
    if N<1 and os.path.exists(cv_): return Image.open(cv_).convert('RGB')
    x=N/30;n,a=[c for c in CUT[k] if c[1]<=x+1e-6][-1]
    if n=='END': n,a=CUT[k][-2]
    u=x-a
    if n not in CN: CN[n]=len(os.listdir(VF+n))
    im=cv2.imread(f'{VF}{n}/f_{min(int(u*30+.5),CN[n]-1):05d}.jpg')
    z=1.0+.05*max(0,1-u/.16)**2;cx,cy=ZC.get(n,(.5,.45));sx=sy=0
    for t0,q,qx,qy in PUN.get(n,[]):
        if x>=t0: z,cx,cy=q*(1+.012*(x-t0)),qx,qy
    for t0,am in SHK.get(n,[]):
        s=x-t0 if t0>.2 else u-t0
        if 0<=s<.6: sx+=am*math.exp(-6*s)*math.sin(s*70);sy+=am*math.exp(-6*s)*math.cos(s*88);z=max(z,1.03)
    if z>1.001:
        tx=min(0,max(W-W*z,W*cx*(1-z)+sx));ty=min(0,max(H-H*z,H*cy*(1-z)+sy));im=cv2.warpAffine(im,np.array([[z,0,tx],[0,z,ty]],np.float32),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    im=cv2.addWeighted(im,1.22,cv2.GaussianBlur(im,(0,0),2),-.22,3)
    p=Image.fromarray(im[...,::-1].copy());d=ImageDraw.Draw(p);w=lambda l,s,q=0:Wd(k,l,s,q);K=lambda t0:back(R(x,t0-.05,t0+.2));A=lambda l:L0(k,l)
    if k=='plane':
        if x<w('i','everyone')-.03 and n not in('P9','P10','P2'): hud_plane(p,d,x,n)
        if n in('P1','P2'): big(d,[("DON'T",-.3,CR),('PULL HARD',-.3,Yl)],x,0,190)
        if n=='P2': meter(p,d,R(x,w('h','pull'),w('h','hard'))*1.0)
        if n=='P3': txt(d,(W/2,230),'SNAP!' if x>=w('h','snap')-.03 else 'TOO HARD',(230 if x>=w('h','snap')-.03 else 150)*back(R(x,(w('h','snap') if x>=w('h','snap')-.03 else a)-.04,(w('h','snap') if x>=w('h','snap')-.03 else a)+.14),2.2),(255,60,50),20,ext=9)
        if n=='P4':
            t1=w('a','three');v=int(3600*SM(R(x,t1,t1+1.5)))
            if v: txt(d,(W/2,215),f'-{v:,} FT',170,(255,70,60),18,ext=9)
            if x>=w('a','sixteen')-.03: pill(d,W/2,360,'IN 16 SECONDS',84,DK,Yl,K(w('a','sixteen')))
        if n=='P5':
            pv=.25+.5*R(x,w('b','controls'),w('b','pull')+.1)-.42*SM(R(x,w('b','slow'),w('b','slow')+.7));meter(p,d,pv+.02*math.sin(x*9))
            if x>=w('b','slow')-.04: pill(d,W/2,200,'SLOW' if x<w('b','gentle')-.04 else 'GENTLE',130,DK,GR,K(w('b','slow') if x<w('b','gentle')-.04 else w('b','gentle')))
        if n=='P6': pill(d,W/2,200,'9,000 FT: LEVEL',92,DK,GR,K(w('c','level')))
        if n=='P7': txt(d,(W/2,215),'NOW LAND IT.',150*K(w('c','how')),Yl,18,ext=9)
        if n=='P8':
            if x<w('d','a ' if 0 else 'passenger')-.15: pill(d,W/2,190,'TRUE STORY',110,CR,RD,K(A('d')+.1));pill(d,W/2,330,'FLORIDA, MAY 2022',70,DK,CR,K(w('d','florida')))
            else: pill(d,W/2,190,'PASSENGER',92,DK,CR,K(w('d','passenger')));pill(d,W/2,330,'TRAINING: 0 HOURS',88,CR,RD,K(w('d','zero')))
        if n=='P9':
            if x<w('e','never')-.05: pill(d,W/2,200,'CONTROL TOWER',88,DK,CR,K(A('e')+.1))
            else: pill(d,W/2,190,'NEVER FLOWN',112,CR,RD,K(w('e','never')));pill(d,W/2,330,'THIS PLANE',90,CR,RD,K(w('e','that')))
        if n=='P10': pill(d,W/2,200,'A PRINTED PICTURE',86,DK,Yl,K(w('f','printed')));srcl(d,'Sources: FAA, NPR, AOPA')
        if n=='P11': 
            if x<w('g','power')-.04: pill(d,W/2,200,'TOO FAST!',130,CR,RD,K(A('g')+.05))
            elif x<w('g','eyes')-.04: pill(d,W/2,200,'POWER BACK',110,DK,GR,K(w('g','power')))
            else: pill(d,W/2,200,'EYES ON THE FAR END',78,DK,Yl,K(w('g','eyes')))
        if n=='P12' and w('i','everyone')-.03>x>=w('g','down')-.03: txt(d,(W/2,235),'DOWN!',220*back(R(x,w('g','down')-.03,w('g','down')+.13),2.3),GR,20,ext=9)
        if n in('P12','P13') and x>=w('i','everyone')-.03: pill(d,W/2,200,'ALL 3 SURVIVED',98,DK,GR,K(w('i','everyone')))
        if n=='P14': pill(d,W/2,200,'"HOW DO I TURN IT OFF?"',72,DK,CR,K(w('i','how')))
    else:
        if n=='B1': big(d,[("IT'S",-.3,CR),('6 BATTERIES',-.3,Yl)],x,0,190)
        if n=='B2': c=max(1,min(6,int((u-.0)*5.2)+1));txt(d,(W/2,225),f'{c}',260*(1+.12*max(0,1-((u*5.2)%1)*3) if c<6 else 1),Yl,22,ext=10);d.text((W/2,390),'CELLS INSIDE',font=F(70),fill=CR,stroke_width=9,stroke_fill=DK,anchor='mm')
        if n=='B3': pill(d,W/2,200,'INSIDE A 9-VOLT',96,DK,CR,K(A('a')+.3)) if x<w('a','six')-.04 else pill(d,W/2,200,'6 TINY CELLS',112,DK,Yl,K(w('a','six')))
        if n=='B4' and x>=w('b','quadruple')-.05: pill(d,W/2,190,'RARE SIZE',72,CR,RD,K(w('b','quadruple')));txt(d,(W/2,330),'AAAA',190*K(w('b','quadruple')),Yl,18,ext=9)
        if n=='B5':
            for i,(s,q) in enumerate((('AAAA','quadruple'),('AAA','triple'),('AA','double'))): slot(p,d,[405,675,945][i]-0,220,s,GR,K(w('c',q)))
            if x>=w('c','where')-.05: slot(p,d,135,220,'A?' if int(x*5)%2 else '?',(255,80,70),K(w('c','where')))
            else: slot(p,d,135,220,'?',(120,130,136),K(w('c','double')))
            if x>=w('c','a?')-.05: txt(d,(W/2,420),'WHERE IS "A"?',120*K(w('c','a?')),Yl,16,ext=8)
        if n=='B6':
            pill(d,W/2,190,'1924',150,DK,Yl,K(w('d','nineteen')))
            if x>=w('d','small')-.05: pill(d,W/2,345,'SMALL  >  BIG',74,DK,CR,K(w('d','small')))
        if n=='B7': pill(d,W/2,200,'NOTHING COMES BEFORE A',68,DK,CR,K(w('e','already'))) if x<w('e','so')-.04 else pill(d,W/2,200,"SO: JUST ADD MORE A's",74,DK,Yl,K(w('e','so')))
        if n=='B8':
            t2=w('f','dropped')
            if x<w('f','and')-.04: pill(d,W/2,200,'AA WON',130,DK,GR,K(A('f')+.1))
            elif x<t2-.05: pill(d,W/2,200,'"A": NO BUYERS',92,CR,RD,K(w('f','nobody')))
            else: txt(d,(W/2,215),'DROPPED',190*back(R(x,t2-.05,t2+.12),2.3),(255,70,60),18,ext=9)
        if n=='B9': pill(d,W/2,200,'EVER HELD ONE?',98,DK,Yl,K(A('g')+.1))
    if n in('P15','B10'):
        for q,(s,ky,c) in enumerate((('COMMENT','comment',TL),('FOLLOW','follow',(200,24,24)),('SHARE','send',(214,92,10)))):
            t0=w('z',ky)
            if x>=t0: pill(d,[200,540,880][q],150,s,56,WH,c,back(R(x,t0,t0+.25),2.4)*(1+(.03*math.sin(x*7) if q==1 else 0)))
        txt(d,(W/2,245),'@OddStoriesExplained',54,CR,7)
        if n=='P15' and x<w('z','comment')-.05: pill(d,W/2,390,'COULD YOU LAND IT?',88,DK,Yl,K(A('z')+.1))
    (capL if n=='B6' and x>=Wd('battery','d','batteries')-.05 else cap)(d,x,J['caps']);p.paste(logo,(W-120,40),lm);return p
if __name__=='__main__':
    k=sys.argv[1];J=json.load(open(f'../d29/t_{k}.json'))
    if sys.argv[2]=='still':
        ts=[float(q) for q in sys.argv[3:]];S=Image.new('RGB',(8*240,(len(ts)+7)//8*428))
        for i,t in enumerate(ts): S.paste(frame(k,J,round(t*30)).resize((238,424)),(i%8*240,i//8*428))
        S.save(f'../d29/sheet_{k}.jpg',quality=90)
    else:
        o=f'../d29/reel_{k}.mp4';q=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -i ../d29/a_{k}.wav -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -g 60 -c:a aac -b:a 192k -shortest -movflags +faststart {o}.tmp.mp4',shell=True,stdin=subprocess.PIPE)
        for i in range(int(J['D']*30)): q.stdin.write(frame(k,J,i).tobytes())
        q.stdin.close();assert q.wait()==0;os.rename(o+'.tmp.mp4',o);print('ok',o)
