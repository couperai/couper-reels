# vertical compositor for d28 reels
import sys,subprocess,json,os,math,random
import numpy as np,cv2
from PIL import Image,ImageDraw
import rcomp
from rcomp import *
rcomp.RN='/home/claude/odd/d28/rn/'
src=open('look.py').read();exec(src[src.index('def grade'):])
AL=json.load(open('../d28/al.json'))
L0=lambda k,l:AL[k]['L'][l][0][1]+.08
def Wd(k,l,s,n=0): return [x for x in AL[k]['L'][l] if x[0].lower().startswith(s)][n][1]+.08
CUT=dict(candy=[('KA',0),('KB',1.5),('KC',2.6),('KD','a'),('KE','b'),('KF','c'),('KG','d'),('KH','e'),('KI','f'),('KJ','g'),('KZ','z')],tree=[('TA',0),('TB',1.4),('TC','a'),('TD','b'),('TE','c'),('TF','d'),('TG','e'),('TH','f'),('TI','g'),('TZ','z')])
CUT={k:[(n,(L0(k,a)-.05 if isinstance(a,str) else a)) for n,a in v] for k,v in CUT.items()}
r_=lambda k,a,l,s,n=0:Wd(k,l,s,n)-L0(k,a)+.05
ZB=dict(KA=(1.16,.5,.52),KB=(1.12,.5,.55),KC=(1.18,.5,.52),KD=(1.10,.5,.55),KE=(1.05,.5,.5),KF=(1.22,.5,.66),KG=(1.28,.5,.72),KH=(1.24,.5,.68),KI=(1.16,.5,.55),KJ=(1.12,.5,.45),KZ=(1.10,.55,.46),TA=(1.10,.5,.45),TB=(1.06,.5,.45),TC=(1.12,.4,.55),TD=(1.12,.45,.5),TE=(1.05,.5,.35),TF=(1.28,.5,.62),TG=(1.18,.4,.58),TH=(1.12,.5,.55),TI=(1.14,.5,.55),TZ=(1.16,.45,.52))
PUN=dict(KD=(r_('candy','a','a','under'),1.55,.42,.40),KE=(r_('candy','b','b','boom')-.03,1.35,.55,.45),KF=(r_('candy','c','c','and')-.03,1.22,.5,.62),KG=(r_('candy','d','d','even')-.03,1.6,.95,.72),KH=(r_('candy','e','e','so')-.03,1.6,.6,.48),KI=(r_('candy','f','f','look')-.03,1.75,.5,.52),KJ=(r_('candy','g','g',"it's")-.03,1.5,.5,.24),
 TC=(r_('tree','a','a','but')-.03,1.45,.25,.45),TD=(1.35,1.6,.72,.45),TE=(r_('tree','c','c','but')-.03,1.45,.5,.40),TF=(r_('tree','d','d','pulls',1)-.03,1.75,.5,.55),TG=(r_('tree','e','e','sunscreen')-.03,1.7,.55,.50),TH=(r_('tree','f','f','so')-.03,1.35,.55,.42),TI=(r_('tree','g','g','in')-.03,1.6,.62,.55),TZ=(2.0,1.4,.35,.45))
Yl=(255,214,40)
def srcl(d,s): d.text((40,1610),s,font=F(28,600),fill=CR,stroke_width=3,stroke_fill=DK,anchor='ls')
def frame(k,J,N):
    cv_=f'../d28/cover_{k}.jpg'
    if N<1 and os.path.exists(cv_): return Image.open(cv_).convert('RGB')
    x=N/30;n,a=[c for c in CUT[k] if c[1]<=x+1e-6][-1];u=x-a;st=u;P=dict(KZ=2.4,TZ=2.4).get(n)
    if P: st=u%P
    im=shotf(n,st);z,cx,cy=ZB[n];hook=n in('KA','KB','KC','TA','TB');z*=1+(.055 if hook else .016)*u
    if n in PUN and u>=PUN[n][0]: _,q,cx,cy=PUN[n];z=q*(1+.016*(u-PUN[n][0]))
    z*=1+.06*max(0,1-u/.16)**2;sx=sy=0
    shk=[(.05,26)] if n=='TA' else [(.08,20)] if n=='KA' else [(r_('candy','b','b','boom'),18)] if n=='KE' else [(TFB-a,30)] if n=='TF' else []
    for s0,am in shk:
        s=u-s0
        if 0<=s<.6: sx=am*math.exp(-6*s)*math.sin(s*70);sy=am*math.exp(-6*s)*math.cos(s*88);z*=1.02
    sc=1.5*z;tx=W*.5-720*cx*sc+sx;ty=H*.47-1280*cy*sc+sy;tx=min(0,max(W-720*sc,tx));ty=min(0,max(H-1280*sc,ty))
    im=cv2.warpAffine(im,np.array([[sc,0,tx],[0,sc,ty]],np.float32),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);im=cv2.addWeighted(im,1.34,cv2.GaussianBlur(im,(0,0),2.2),-.34,0)
    im=grade(im,.8,.55,1.04) if n in('KA','KC','KF','KG','KH','KI','KJ','KZ') else grade(im,.8,.22,.90) if n in('KB','KD','KE') else grade(im,.6,.7,1.12) if n in('TE','TF') else grade(im,.5,.16,.82)
    if n in('TE','TF') or n in('TA','TB'):
        o=np.zeros((960,540),np.uint8)
        for X_,p_,s_,q_ in SN: yq=((p_+x*.14*s_)%1.1)*1000-20;xx_=(X_/3.5+16*math.sin(x*1.3+q_))%560-10;cv2.circle(o,(int(xx_*4),int(yq*4)),int(4*(1+1.5*s_)),200,-1,cv2.LINE_AA,2)
        im=cv2.add(im,cv2.cvtColor(cv2.resize(cv2.GaussianBlur(o,(0,0),.8),(W,H)),cv2.COLOR_GRAY2BGR))
    p=Image.fromarray(im[...,::-1].copy());d=ImageDraw.Draw(p);w=lambda l,s,q=0:Wd(k,l,s,q);K=lambda t0:back(R(x,t0-.05,t0+.2))
    if n in('KA','KB','KC'): big(d,[('BUGS IN',-.3,CR),('YOUR CANDY?',-.3,Yl)],x,0,190)
    if n in('TA','TB'): big(d,[('THE SUN',-.3,Yl),('DID THIS',-.3,CR)],x,0,190)
    if n=='KD': pill(d,W/2,200,'COCHINEAL BUGS',88,DK,Yl,K(w('a','cactus')))
    if n=='KE' and x>=w('b','boom')-.03: txt(d,(W/2,240),'SPLAT!',200*back(R(x,w('b','boom')-.05,w('b','boom')+.15),2.4),(255,60,60),20,ext=9)
    if n=='KF':
        t1=w('c','seventy');v=int(70000*SM(R(x,t1-.2,t1+1.0)))
        if x<w('c','and') and v: txt(d,(W/2,190),f'~{v:,}',170,Yl,18,ext=9);txt(d,(W/2,320),'BUGS',80,CR,12,ext=7)
        if x>=w('c','and'): pill(d,W/2,200,'= 1 POUND OF DYE',92,DK,Yl,K(w('c','and')))
    if n=='KG':
        for q,(s,ky) in enumerate((('CANDY','candy'),('YOGURT','yogurt'),('LIPSTICK','lipstick'))):
            if x<w('d','even')-.03 or q==2: pill(d,W/2,190+(q*125 if x<w('d','even')-.03 else 0),s,88,CR,(200,24,40),K(w('d',ky)))
    if n=='KH': pill(d,W/2,200,'NOT EVERY RED FOOD',76,DK,CR,K(l0_(k,'e')+.2)) if x<w('e','so')-.03 else pill(d,W/2,200,'HOW DO YOU CATCH IT?',74,DK,Yl,K(w('e','so')))
    if n=='KI' and x>=w('f','carmine')-.05: pill(d,W/2,200,'"CARMINE"',130,CR,(200,24,40),K(w('f','carmine')))
    if n=='KJ': srcl(d,'Source: U.S. FDA labeling rule (in force since Jan 2011)');pill(d,W/2,190,'LAW: NAME IT',88,DK,CR,K(w('g','has'))) if x<w('g',"it's")-.03 else pill(d,W/2,1290,"IT'S A BUG",120,CR,(200,24,40),K(w('g',"it's")))
    if n=='KF': srcl(d,'About 70,000 dried insects per pound of dye')
    if n=='TC': pill(d,W/2,200,'"LIKE A GUNSHOT"',88,DK,Yl,K(w('a','gunshot'))) if x<w('a','but')-.03 else pill(d,W/2,200,'BUT... HOW?',104,CR,RD,K(w('a','but')));srcl(d,'Sources: Univ. of Illinois and Purdue Extension')
    if n=='TD': pill(d,W/2,200,'DAY: ONE SIDE HEATS UP',72,DK,Yl,K(w('b','warms')))
    if n=='TE':
        if x>=w('c','drops'): pill(d,W/2,190,'OUTSIDE: FREEZING',78,DK,(150,215,255),K(w('c','outside')))
        if x>=w('c','inside'): pill(d,W/2,315,'INSIDE: STILL WARM',78,CR,(224,92,10),K(w('c','inside')))
    if n=='TF' and x>=TFB: txt(d,(W/2,240),'CRACK!',210*back(R(x,TFB-.02,TFB+.13),2.4),CR,20,ext=9)
    if n=='TG': pill(d,W/2,200,'SUNSCREEN. FOR TREES.',78,DK,Yl,K(w('e','sunscreen'))) if x>=w('e','sunscreen')-.05 else None
    if n=='TH': pill(d,W/2,200,'WHITE REFLECTS THE SUN',72,DK,CR,K(w('f','bounces')));srcl(d,'Sources: Univ. of Maryland and Utah State Extension')
    if n=='TI': pill(d,W/2,200,'NOT DECORATION',92,CR,RD,K(w('g','decorated'))) if x<w('g',"they're")-.03 else pill(d,W/2,200,'WINTER SUNSCREEN',88,DK,Yl,K(w('g',"they're")))
    if n in('KZ','TZ'):
        for q,(s,ky,c) in enumerate((('COMMENT','comment',TL),('FOLLOW','follow',(200,24,24)),('SHARE','send',(214,92,10)))):
            t0=w('z',ky)
            if x>=t0: pill(d,[200,540,880][q],150,s,56,WH,c,back(R(x,t0,t0+.25),2.4)*(1+(.03*math.sin(x*7) if q==1 else 0)))
        txt(d,(W/2,245),'@OddStoriesExplained',54,CR,7)
    if n=='KJ' and x>=w('g',"it's")-.03: pass
    else: cap(d,x,J['caps'])
    p.paste(logo,(W-120,40),lm);return p
l0_=L0
rg=random.Random(6);SN=[(rg.uniform(-100,2020),rg.random(),rg.uniform(.5,1.6),rg.uniform(0,6)) for _ in range(120)]
TFB=[x for x in AL['tree']['L']['d'] if x[0].lower().startswith('and...')][-1][1]+.55
if __name__=='__main__':
    k=sys.argv[1];J=json.load(open(f'../d28/t_{k}.json'))
    if sys.argv[2]=='still':
        ts=[float(q) for q in sys.argv[3:]];S=Image.new('RGB',(6*320,(len(ts)+5)//6*566))
        for i,t in enumerate(ts): S.paste(frame(k,J,round(t*30)).resize((316,562)),(i%6*320,i//6*566))
        S.save(f'../d28/sheet_{k}.jpg',quality=88)
    else:
        o=f'../d28/reel_{k}.mp4';q=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -i ../d28/a_{k}.wav -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -g 60 -c:a aac -b:a 192k -shortest -movflags +faststart {o}.tmp.mp4',shell=True,stdin=subprocess.PIPE)
        for i in range(int(J['D']*30)): q.stdin.write(frame(k,J,i).tobytes())
        q.stdin.close();assert q.wait()==0;os.rename(o+'.tmp.mp4',o);print('ok',o)
