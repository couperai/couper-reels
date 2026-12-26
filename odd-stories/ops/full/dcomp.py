import sys,subprocess,json,os,math,random
import numpy as np,cv2
from PIL import Image,ImageDraw
import rcomp
from rcomp import *
rcomp.RN='/home/claude/odd/d26/rn/'
src=open('look.py').read();exec(src[src.index('def grade'):])
AL=json.load(open('../d26/al.json'))
def L0(k,l): return AL[k]['L'][l][0][1]+.08
def Wd(k,l,s,n=0): return [x for x in AL[k]['L'][l] if x[0].lower().startswith(s)][n][1]+.08
CUT=dict(pizza=[('PA',0),('PB','a'),('PC','b'),('PE','d'),('PF','e'),('PG','f'),('PH','g'),('PI','i'),('PZ','z')],walk=[('WA',0),('WB','a'),('WC','b'),('WE','d'),('WF','e'),('WB2','g'),('WZ','z')])
CUT={k:[(n,0 if a==0 else L0(k,a)-.05) for n,a in v] for k,v in CUT.items()}
PUN=dict(PA=(1.7,1.22,.5,.36),PC=(L0('pizza','c')-L0('pizza','b')+.05,1.16,.5,.42),PE=(Wd('pizza','d','named')-L0('pizza','d'),1.28,.55,.36),PH=(Wd('pizza','g','had')-L0('pizza','g')-.2,1.28,.56,.42),PZ=(3.0,1.18,.52,.40),WA=(1.6,1.20,.55,.42),WC=(L0('walk','c')-L0('walk','b'),1.0,.5,.4),WE=(1.9,1.2,.5,.42),WZ=(4.2,1.22,.5,.45))
rg=random.Random(5);RN_=[(rg.uniform(-60,1140),rg.uniform(0,1),rg.uniform(.7,1.5),rg.uniform(26,70)) for _ in range(150)]
def rain2d(im,t):
    o=np.zeros_like(im)
    for x,p,s,l in RN_:
        y=((p+t*1.55*s)%1.15)*2080-120;cv2.line(o,(int(x-y*.05),int(y)),(int(x-(y+l*s)*.05),int(y+l*s)),(150,150,140),1 if s<1.1 else 2,cv2.LINE_AA)
    return cv2.add(im,cv2.convertScaleAbs(cv2.GaussianBlur(o,(0,0),.9),alpha=.75))
def steam(im,t,x0,x1,y0,h,g=1.0,n=11):
    o=np.zeros((480,270),np.uint8);r=random.Random(3)
    for k in range(n):
        ph=r.random();sp=r.uniform(.28,.5);u=(ph+t*sp)%1;x=(x0+(x1-x0)*r.random()+18*math.sin(6*u+k))/4;y=(y0-h*u)/4;cv2.circle(o,(int(x),int(y)),int(9+15*u),int(95*math.sin(math.pi*u)),-1,cv2.LINE_AA)
    m=cv2.resize(cv2.GaussianBlur(o,(0,0),7),(1080,1920)).astype(np.float32)[...,None]/255*g;return (im*(1-m)+m*np.array([225,238,245])).astype(np.uint8)
def capt(d,t,C,sh_):
    if sh_ in('WC','WF'):
        for j,c in enumerate(C):
            a=c[0][1]-.05;e=c[-1][2]+.25
            if j+1<len(C): e=min(e,C[j+1][0][1]-.05)
            if a<=t<e:
                cur=max([k for k,x in enumerate(c) if t>=x[1]-.02] or [0]);ws=[x[0].upper() for x in c];z=92
                while F(z).getlength(' '.join(ws))>980 and z>50: z-=2
                f=F(z);sp=f.getlength(' ');x=W/2-(sum(f.getlength(w) for w in ws)+sp*(len(ws)-1))/2
                for k,w in enumerate(ws): d.text((x,257),w,font=f,fill=DK,stroke_width=12,stroke_fill=DK,anchor='lm');d.text((x,250),w,font=f,fill=OR if k==cur else CR,stroke_width=12,stroke_fill=DK,anchor='lm');x+=f.getlength(w)+sp
                return
    else: cap(d,t,C)
def stamp(p,cx,cy,l1,l2,t,ts,rot):
    k=back(R(t,.0,.25));c=Image.new('RGBA',(430,300),(0,0,0,0));q=ImageDraw.Draw(c);q.rounded_rectangle((8,8,422,292),18,fill=(255,249,236),outline=DK,width=8);q.text((215,62),l1,font=F(62),fill=TL,anchor='mm');q.text((215,122),l2,font=F(34,600),fill=(90,90,84),anchor='mm')
    for y in(175,205,235): q.rounded_rectangle((50,y,380,y+12),6,fill=(226,214,190))
    if t>=ts:
        z=1+1.2*max(0,1-(t-ts)/.12);s=Image.new('RGBA',(430,300),(0,0,0,0));w=ImageDraw.Draw(s);f=F(int(74*z));w.rounded_rectangle((215-165*z,190-52*z,215+165*z,190+52*z),14,outline=(214,30,24,235),width=9);w.text((215,190),'LAPSED',font=f,fill=(214,30,24,235),anchor='mm');c.alpha_composite(s.rotate(9,Image.BICUBIC))
    put(p,c.rotate(rot,Image.BICUBIC,expand=True),cx,cy-260*(1-k))
Yl=(255,214,40)
def frame(k,J,N):
    cv_=f'../d26/cover_{k}.jpg'
    if N<2 and os.path.exists(cv_): return Image.open(cv_).convert('RGB')
    x=N/30;n,a=[c for c in CUT[k] if c[1]<=x+1e-6][-1];u=x-a;st=u;m=n
    if n=='WB2': m='WB';st=1.9+u*.5
    if n in('PZ','WZ'): st=u%2.4
    im=shotf(m,st);z=1.015+.016*u;cx,cy=.5,.42
    if n in PUN and u>=PUN[n][0]: _,q,cx,cy=PUN[n];z=q+.016*(u-PUN[n][0])
    if n=='WF': z=1.0
    z*=1+.05*max(0,1-u/.16)**2;sx=sy=0
    if k=='walk' and n=='WC':
        s=x-Wd('walk','c','snap')
        if 0<=s<.4: sx=22*math.exp(-9*s)*math.sin(s*70);sy=16*math.exp(-9*s)*math.cos(s*85)
    sc=1.5*z;tx=W*cx-720*cx*sc+sx;ty=H*cy-1280*cy*sc+sy;tx=min(0,max(W-720*sc,tx));ty=min(0,max(H-1280*sc,ty))
    im=cv2.warpAffine(im,np.array([[sc,0,tx],[0,sc,ty]],np.float32),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);im=cv2.addWeighted(im,1.34,cv2.GaussianBlur(im,(0,0),2.2),-.34,0);im=grade(im,.8) if k=='pizza' else grade(im,.8,.30,.86)
    if n=='PH': im=rain2d(im,x)
    if n in('PA','PZ','PE'): im=steam(im,x,330,750,1130,420,.40)
    if n=='PB': im=steam(im,x,200,900,900,600,.45)
    if n=='PC':
        b=L0('pizza','c')-L0('pizza','b')
        im=steam(im,x,260,820,1235,170,.95*min(1,u/.5),16) if u<b+.5 else steam(im,x,260,820,1200,520,.6)
    p=Image.fromarray(im[...,::-1].copy());d=ImageDraw.Draw(p);w=lambda l,s,q=0:Wd(k,l,s,q);src_=None;ts=R
    if n=='PA': big(d,[('WHO PUT A TABLE',-.3,CR),('IN MY PIZZA?',-.3,Yl)],x,0,190)
    if n=='PE':
        t0=w('d','1985');pill(d,W/2,190,'1985',92,DK,Yl,back(R(x,t0-.05,t0+.2)));t1=w('d','carmela');pill(d,W/2,310,'CARMELA VITALE',64,CR,TL,back(R(x,t1-.05,t1+.2)));src_='Source: Inventors Digest; U.S. patent issued Feb. 12, 1985'
    if n=='PF': t0=L0(k,'e')+.95;pill(d,W/2,250,'CHEESE BODYGUARD',72,DK,Yl,back(R(x,t0,t0+.25)))
    if n=='PH':
        t0=L0(k,'g');pill(d,W/2,190,'11 YEARS EARLIER',72,DK,Yl,back(R(x,t0+.05,t0+.3)));t1=w('g','buenos');pill(d,W/2,300,'CLAUDIO TROGLIA, 1974',58,CR,TL,back(R(x,t1-.1,t1+.2)));src_='Source: Inventors Digest (Argentine patent, Feb. 28, 1974)'
    if n=='PI': t1=w('i','lapsed')-a;stamp(p,285,330,'1974','ARGENTINA',u,t1,5);stamp(p,795,330,'1985','UNITED STATES',u-.08,t1+.08,-5)
    if n=='WA': big(d,[('THIS SIDEWALK IS',-.3,CR),('BROKEN ON PURPOSE',-.3,Yl)],x,0,190)
    if n=='WB': t0=w('a','trap');pill(d,W/2,230,'CRACK TRAP',92,DK,Yl,back(R(x,t0-.05,t0+.2)))
    if n=='WC':
        t0=w('b','shrinks');t1=w('b','ground')
        if x<L0(k,'c'): pill(d,W/2,1085,'CONCRETE SHRINKS',50,CR,OR,back(R(x,t0-.05,t0+.2)));pill(d,W/2,1655,'GROUND HOLDS ON',50,CR,TL,back(R(x,t1-.05,t1+.2)))
        src_=None
    if n=='WE': t0=w('d','choose');pill(d,W/2,230,'"CONTROL JOINT"',76,DK,Yl,back(R(x,t0-.05,t0+.2)));src_='Source: Portland Cement Association'
    if n=='WF':
        t0=w('e','quarter')-.1;kk=back(R(x,t0,t0+.25))
        if kk>.05:
            for q in((610,1128,610,1206),(588,1128,632,1128),(588,1206,632,1206)): d.line(q,fill=DK,width=20)
            d.line([(610,1128),(610,1206)],fill=Yl,width=9);d.line([(590,1128),(630,1128)],fill=Yl,width=9);d.line([(590,1206),(630,1206)],fill=Yl,width=9)
            pill(d,740,1166,'1/4',74,DK,Yl,kk)
        t1=w('f','weak');pill(d,300,1300,'WEAK SPOT',50,CR,RD,back(R(x,t1-.05,t1+.2)))
        src_='Sources: Portland Cement Association; JLC'
    if n in('PZ','WZ'):
        for q,(s,key,c) in enumerate((('COMMENT','tell',TL),('SHARE','share' if k=='pizza' else 'send',(214,92,10)),('FOLLOW','follow',(200,24,24)))):
            t0=w('z',key)
            if x>=t0: pill(d,[200,540,880][q],230,s,56,WH,c,back(R(x,t0,t0+.25),2.4)*(1+(.03*math.sin(x*7) if q==2 else 0)))
        txt(d,(W/2,330),'@OddStoriesExplained',54,CR,7)
    capt(d,x,J['caps'],n)
    if src_: d.text((40,1610),src_,font=F(28,600),fill=CR,stroke_width=3,stroke_fill=DK,anchor='ls')
    p.paste(logo,(W-120,40),lm);return p
if __name__=='__main__':
    k=sys.argv[1];J=json.load(open(f'../d26/t_{k}.json'))
    if sys.argv[2]=='still':
        ts=[float(q) for q in sys.argv[3:]];S=Image.new('RGB',(6*320,(len(ts)+5)//6*566))
        for i,t in enumerate(ts): S.paste(frame(k,J,round(t*30)).resize((316,562)),(i%6*320,i//6*566))
        S.save(f'../d26/sheet_{k}.png')
    else:
        o=f'../d26/reel_{k}.mp4';q=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -i ../d26/a_{k}.wav -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -g 60 -c:a aac -b:a 192k -shortest -movflags +faststart {o}.tmp.mp4',shell=True,stdin=subprocess.PIPE)
        for i in range(int(J['D']*30)): q.stdin.write(frame(k,J,i).tobytes())
        q.stdin.close();assert q.wait()==0;os.rename(o+'.tmp.mp4',o);print('ok',o)
