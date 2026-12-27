# vertical compositor for d27 reels
import sys,subprocess,json,os,math,random
import numpy as np,cv2
from PIL import Image,ImageDraw
import rcomp
from rcomp import *
rcomp.RN='/home/claude/odd/d27/rn/'
src=open('look.py').read();exec(src[src.index('def grade'):])
AL=json.load(open('../d27/al.json'))
L0=lambda k,l:AL[k]['L'][l][0][1]+.08
def Wd(k,l,s,n=0): return [x for x in AL[k]['L'][l] if x[0].lower().startswith(s)][n][1]+.08
CUT=dict(honey=[('HA',0),('HB','a'),('HC','b'),('HD','c'),('HE','d'),('HF','e'),('HG','f'),('HH','g'),('HI','i'),('HZ','z')],bell=[('BA',0),('BB','a'),('BC','b'),('BD','c'),('BE','d'),('BF','e'),('BG','f'),('BH','g'),('BZ','z')])
CUT={k:[(n,0 if a==0 else L0(k,a)-.05) for n,a in v] for k,v in CUT.items()}
r_=lambda k,a,l,s,n=0:Wd(k,l,s,n)-L0(k,a)+.05
PUN=dict(HA=(1.5,1.24,.5,.74),HB=(1.7,1.18,.5,.42),HC=(r_('honey','b','b','hive'),1.22,.62,.62),HE=(r_('honey','d','d','what'),1.18,.45,.40),HG=(r_('honey','f','f','the'),1.25,.5,.62),HI=(r_('honey','i','i','by'),1.25,.5,.40),HZ=(3.0,1.16,.5,.42),
 BA=(1.0,1.2,.5,.36),BB=(r_('bell','a','a','on'),1.30,.5,.30),BC=(r_('bell','b','b','about'),1.18,.55,.38),BE=(r_('bell','d','d','and'),1.5,.72,.36),BF=(r_('bell','e','e','but'),1.32,.5,.92),BG=(r_('bell','f','f','twice'),1.35,.72,.52),BH=(1.5,1.18,.45,.40),BZ=(3.6,1.18,.5,.42))
Yl=(255,214,40)
def srcl(d,s): d.text((40,1610),s,font=F(28,600),fill=CR,stroke_width=3,stroke_fill=DK,anchor='ls')
def frame(k,J,N):
    cv_=f'../d27/cover_{k}.jpg'
    if N<2 and os.path.exists(cv_): return Image.open(cv_).convert('RGB')
    x=N/30;n,a=[c for c in CUT[k] if c[1]<=x+1e-6][-1];u=x-a;st=u;P=dict(HZ=2.4,BZ=2.0).get(n)
    if P: st=u%P
    if n=='BF': st=max(0,u-(r_('bell','e','e','but')-.9))   # sad reaction starts when it is opened
    im=shotf(n,st);z=1.015+.016*u;cx,cy=.5,.42
    if n=='BF': z=1.16+.016*u;cy=.92
    if n=='HA': z=1.08+.016*u;cy=.80
    if n=='HH': z=1.20+.01*u;cy=.80
    if n in PUN and u>=PUN[n][0]: _,q,cx,cy=PUN[n];z=q+.018*(u-PUN[n][0])
    z*=1+.05*max(0,1-u/.16)**2;sx=sy=0
    if n=='HH':
        s=x-Wd('honey','g','covered')-.2
        if 0<=s<.4: sy=22*math.exp(-9*s)*math.cos(s*85)
    sc=1.5*z;tx=W*cx-720*cx*sc+sx;ty=H*cy-1280*cy*sc+sy;tx=min(0,max(W-720*sc,tx));ty=min(0,max(H-1280*sc,ty))
    im=cv2.warpAffine(im,np.array([[sc,0,tx],[0,sc,ty]],np.float32),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);im=cv2.addWeighted(im,1.34,cv2.GaussianBlur(im,(0,0),2.2),-.34,0)
    im=grade(im,.8,.30,.90) if k=='honey' and n!='HI' else grade(im,.8,.9,1.12 if k=='bell' else 1)
    if n=='BF' and u<r_('bell','e','e','but'): im=cv2.addWeighted(im,.55,cv2.cvtColor(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.45,0)
    p=Image.fromarray(im[...,::-1].copy());d=ImageDraw.Draw(p);w=lambda l,s,q=0:Wd(k,l,s,q);K=lambda t0:back(R(x,t0-.05,t0+.2))
    if n=='HA': big(d,[('WHY IS MY',-.3,CR),('HONEY BLUE?',-.3,(110,180,255))],x,0,200)
    if n=='HC': pill(d,W/2,200,'FRANCE, 2012',92,DK,Yl,K(w('b','2012')));srcl(d,'Sources: National Geographic; Reuters, Oct. 2012')
    if n=='HD':
        k_=K(w('c','sell'));
        if k_>.05: c=Image.new('RGBA',(760,240),(0,0,0,0));q=ImageDraw.Draw(c);q.rounded_rectangle((10,10,750,230),24,outline=(214,30,24,255),width=16);q.text((380,118),"CAN'T SELL IT",font=F(96),fill=(214,30,24,255),stroke_width=5,stroke_fill=(255,243,220,255),anchor='mm');c=c.resize((int(760*k_),int(240*k_))).rotate(8,Image.BICUBIC,expand=True);put(p,c,W/2,1130)
    if n=='HE': pill(d,W/2,200,'CASE: THE BLUE BEES',74,DK,Yl,K(a+.3))
    if n=='HF': pill(d,W/2,200,'2.5 MILES AWAY',88,DK,Yl,K(w('e','two')));pill(d,W/2,330,'WASTE PLANT',66,CR,TL,K(w('e','waste')))
    if n=='HG': pill(d,W/2,190,'CANDY BUFFET',92,DK,Yl,K(w('f','candy')));srcl(d,'Source: National Geographic, Oct. 2012')
    if n=='HI':
        t1=w('i',"isn't")
        if x<t1: pill(d,W/2,200,'TASTES LIKE HONEY',72,CR,(40,140,70),K(w('i','tasted')))
        else: pill(d,W/2,200,'NOT "HONEY"',98,CR,RD,K(t1))
        srcl(d,'Sources: National Geographic; Smithsonian')
    if n=='BA': big(d,[("DON'T OPEN",-.3,CR),('THIS BATTERY',-.3,Yl)],x,0,200)
    if n=='BB': pill(d,W/2,200,'SINCE 1840',104,DK,Yl,K(w('a','1840')))
    if n=='BC':
        t1=w('b','ten')
        for q,(s,t0) in enumerate((('NO PLUG',w('b','no')),('NO CHARGER',w('b','no',1)))):
            if x<t1-.35: pill(d,W/2,190+q*125,s,76,CR,RD,K(t0))
        if x>=t1-.35: v=int(1e10*SM(R(x,t1-.35,t1+.7)));txt(d,(W/2,190),f'{v:,}',116,Yl,16,ext=8);txt(d,(W/2,310),'RINGS (ABOUT)',62,CR,10,ext=6)
        srcl(d,'Source: University of Oxford, Dept. of Physics')
    if n=='BD':
        for q,(xx_,yy_) in enumerate(((170,330),(905,300),(540,210))): txt(d,(xx_,yy_+10*math.sin(x*5+q)),'?',190*K(a+.25+.18*q),Yl,16,ext=8)
    if n=='BE': pill(d,W/2,200,'SEALED IN SULFUR',84,DK,Yl,K(w('d','sealed')));srcl(d,'Source: University of Oxford, Dept. of Physics')
    if n=='BF':
        t1=w('e','but');pill(d,W/2,200,'WHAT IF...',84,DK,CR,K(a+.1)) if x<t1 else pill(d,W/2,200,'BELL: DEAD',98,CR,RD,K(w('e','kill')))
    if n=='BG': pill(d,W/2,200,'2 HITS A SECOND',84,DK,Yl,K(w('f','twice')))
    if n=='BH': pill(d,W/2,200,'shhh...',96,DK,CR,K(a+.35))
    if n in('HZ','BZ'):
        for q,(s,key,c) in enumerate((('COMMENT','tell',TL),('SHARE','share' if k=='honey' else 'send',(214,92,10)),('FOLLOW','follow',(200,24,24)))):
            t0=w('z',key)
            if x>=t0: pill(d,[200,540,880][q],230,s,56,WH,c,back(R(x,t0,t0+.25),2.4)*(1+(.03*math.sin(x*7) if q==2 else 0)))
        txt(d,(W/2,330),'@OddStoriesExplained',54,CR,7)
    if n=='HH': o=Image.new('RGBA',(W,H),(0,0,0,0));cap(ImageDraw.Draw(o),x,J['caps']);p.paste(o,(0,165),o)
    else: cap(d,x,J['caps'])
    p.paste(logo,(W-120,40),lm);return p
if __name__=='__main__':
    k=sys.argv[1];J=json.load(open(f'../d27/t_{k}.json'))
    if sys.argv[2]=='still':
        ts=[float(q) for q in sys.argv[3:]];S=Image.new('RGB',(6*320,(len(ts)+5)//6*566))
        for i,t in enumerate(ts): S.paste(frame(k,J,round(t*30)).resize((316,562)),(i%6*320,i//6*566))
        S.save(f'../d27/sheet_{k}.jpg',quality=88)
    else:
        o=f'../d27/reel_{k}.mp4';q=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -i ../d27/a_{k}.wav -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -g 60 -c:a aac -b:a 192k -shortest -movflags +faststart {o}.tmp.mp4',shell=True,stdin=subprocess.PIPE)
        for i in range(int(J['D']*30)): q.stdin.write(frame(k,J,i).tobytes())
        q.stdin.close();assert q.wait()==0;os.rename(o+'.tmp.mp4',o);print('ok',o)
