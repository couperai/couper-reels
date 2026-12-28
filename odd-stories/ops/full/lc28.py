# 16:9 compositor for the d28 long
import sys,subprocess,os,random
from gfx import *
cv2.setNumThreads(1);RNP='/home/claude/odd/d28/rn/'
s=open('final.py').read();exec(s[s.index('META={}'):s.index('smp=None')].replace("f'rn/{n}.json'","RNP+f'{n}.json'").replace("f'rn/{n}_plate.png'","RNP+f'{n}_plate.png'").replace("f'rn/{n}_{k:03d}.png'","RNP+f'{n}_{k:03d}.png'").replace('Zm=json.load(open(\'zoom.json\'))','Zm={}'))
s=open('look.py').read();exec(s[s.index('def grade'):])
J=json.load(open('../d28/t_long.json'));AL=json.load(open('../d28/al.json'))['long']['L'];CUTS=J['cuts'];Yl=(255,214,40);ACC="Source: M. Biersack, Cambridge University Press, 2025"
l0=lambda l:AL[l][0][1]+.08
def w(l,q,n=0): return [x for x in AL[l] if x[0].lower().startswith(q)][n][1]+.08
C0=dict(CUTS)
# second framings: shot -> [(start inside shot, zoom, cx, cy)]
def q_(n,l,s,k=0,o=-.03): return w(l,s,k)-C0[n]+o
PU=dict(L01=[(q_('L01','h1','box'),1.30,.50,.62),(q_('L01','h1','guard'),1.45,.30,.32),(q_('L01','h1','open'),1.12,.5,.5)],L02=[(q_('L02','h2','the',0),1.35,.58,.40)],L03=[(q_('L03','h3','those'),1.45,.66,.55),(q_('L03','h3','kitchen'),1.0,.5,.5),(q_('L03','h3','right'),1.6,.70,.60)],
 L05=[(q_('L05','a2','kings'),1.6,.22,.42),(q_('L05','a2','cardinals'),1.6,.5,.42),(q_('L05','a2','armies'),1.6,.78,.42)],L06=[(q_('L06','a3','and'),1.4,.5,.36)],L07=[(q_('L07','a4','seed',0,-.6),1.28,.52,.42),(q_('L07','a4','for'),1.15,.48,.42)],L08=[(q_('L08','a5','a',1),1.35,.5,.42)],
 L09=[(q_('L09','b1','what'),1.45,.5,.36)],L10=[(q_('L10','b2','what'),1.4,.5,.38)],L11=[(q_('L11','b3','loudly'),1.4,.5,.42),(q_('L11','b3','just'),1.0,.5,.5)],L12=[(q_('L12','b4','and',1),1.25,.6,.45),(q_('L12','b4','throw'),1.5,.62,.36)],L13=[(1.5,1.3,.55,.35)],L14=[(q_('L14','c1','now'),1.4,.5,.36)],
 L16=[(q_('L16','c2','there'),1.4,.60,.50)],L17=[(q_('L17','c3','what'),1.35,.32,.42),(l0('c4')-C0['L17'],1.6,.68,.40),(q_('L17','c4','for'),1.0,.5,.5)],L18=[(1.7,1.3,.5,.62)],L19=[(2.6,1.3,.80,.50)],L21=[(q_('L21','d3','and'),1.45,.32,.36)],L22=[(q_('L22','d4',"that's"),1.35,.34,.36),(q_('L22','d4','he',1),1.0,.5,.5)],
 L23=[(q_('L23','d5','he'),1.25,.5,.42)],L24=[(q_('L24','e1','and'),1.4,.64,.62)],L25=[(q_('L25','e2','one'),1.0,.5,.5),(q_('L25','e2',"isn't"),1.5,.70,.38)],L27=[(q_('L27','e4','he'),1.35,.45,.42),(q_('L27','e4','and'),1.0,.5,.5)],L28=[(q_('L28','f1','most'),1.35,.60,.62),(q_('L28','f1','are'),1.6,.60,.62)],
 L29=[(q_('L29','f2','the',1),1.35,.5,.55),(q_('L29','f2','he'),1.0,.5,.5)],L30=[(q_('L30','f3','and',1),1.3,.55,.62)],L31=[(q_('L31','g1','candy'),1.2,.5,.55),(q_('L31','g1','find'),1.5,.5,.55)],L32=[(q_('L32','g2','that'),1.0,.5,.5)],L33=[(q_('L33','g3','you'),1.2,.80,.45)],L34=[(q_('L34','g4','share'),1.3,.5,.45),(q_('L34','g4','and',1),1.0,.5,.5)])
def proj(P,cam,tg,lens):
    c=np.array(cam);f=np.array(tg)-c;f/=np.linalg.norm(f);r=np.cross(f,(0,0,1));r/=np.linalg.norm(r);u=np.cross(r,f);v=np.array(P)-c;z=v@f;k=lens*.8/36;return 960+1920*k*(v@r)/z,540-1920*k*(v@u)/z
mp=lambda lon,lat:((lon-55)*.095,(lat-44)*.135)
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
    if n=='L01' and x<2.2: pill(d,W/2,120,'LIVE BUGS INSIDE',96,CR,(200,24,40),back(R(x+.3,0,.25)))
    if n=='L03': pill(d,W/2,115,'IN YOUR KITCHEN?',92,DK,Yl,K(w('h3','kitchen')))
    if n=='RW':
        if int(x*6)%2 or t>1.2: txt(d,(W/2,H/2-60),'<< REWIND',170,CR,18,ext=9)
    if n=='L05':
        pill(d,W/2,105,'1777',120,DK,Yl,K(w('a2',"it's")+.35)) if x<w('a2','kings')-.05 else None
        for s_,ky,xx in(('KINGS','kings',W/2),('CARDINALS','cardinals',W/2),('ARMIES','armies',W/2)):
            t0=w('a2',ky)
            if t0-.05<=x<t0+(1.15 if ky!='armies' else 9): pill(d,xx,115,s_,100,CR,(200,24,40),K(t0))
    if n=='L06': pill(d,W/2,110,'SPANISH MEXICO',84,DK,Yl,K(w('a3','spanish'))) if x<w('a3','and')-.03 else pill(d,W/2,110,'NOT SHARING',96,CR,(200,24,40),K(w('a3','not')))
    if n=='L07':
        if x<w('a4','for')-.03:
            for s_,ky,xx in(('SEED?','seed',560),('BERRY?','berry',1330)): pill(d,xx,130,s_,92,DK,Yl,K(w('a4',ky)))
        else: pill(d,W/2,115,'A ~100-YEAR MYSTERY',84,DK,CR,K(w('a4','century')));srcl(d,'Source: Linda Hall Library')
    if n=='L08': pill(d,W/2,110,'COCHINEAL: A CACTUS BUG',84,CR,(200,24,40),K(w('a5','a',1)))
    if n=='L09': pill(d,W/2,115,'N.-J. THIÉRY DE MENONVILLE',74,CR,TL,K(w('b1','thierry'))) if x<w('b1','what')-.2 else pill(d,W/2,115,'BAD IDEA',110,DK,Yl,K(w('b1','what')))
    if n=='L10':
        for s_,ky,xx,bg in(('MONEY','money',420,(20,120,70)),('MAGNIFIER','magnifying',960,(20,120,70))): pill(d,xx,120,s_,72,CR,bg,K(w('b2',ky)))
        pill(d,1490,120,'PERMISSION',72,CR,(200,24,24),K(w('b2','permission')));srcl(d,ACC) if x>w('b2','what') else None
    if n=='L12' and x>=w('b4','throw')-.05:
        k=back(R(x,w('b4','throw')-.05,w('b4','throw')+.15),2.2);c=Image.new('RGBA',(820,230),(0,0,0,0));q=ImageDraw.Draw(c);q.rounded_rectangle((10,10,810,220),22,fill=(255,243,220,235),outline=(200,26,22,255),width=16);q.text((410,114),'EXPELLED',font=F(132),fill=(200,26,22,255),anchor='mm')
        if k>.05: c=c.resize((int(820*k),int(230*k))).rotate(7,Image.BICUBIC,expand=True);put(p,c,560,250)
    if n=='L13': pill(d,W/2,105,'WRONG WAY',84,DK,Yl,K(w('b5','wrong')))
    if n=='L14': pill(d,W/2,105,'NEW IDENTITY: DOCTOR',80,DK,Yl,K(w('c1','now')));srcl(d,ACC)
    if n=='L15':
        v=1+int(9*R(x,a+.1,w('c1','mountains')+.2));pill(d,330,170,f'DAY {v}',110,DK,Yl,1)
    if n=='L16': pill(d,W/2,105,'OAXACA',96,DK,Yl,K(w('c2','oaxaca'))) if x<w('c2','there')-.05 else None
    if n=='L17' and x>=w('c4','for')-.05: pill(d,W/2,110,'"FOR GOUT"',120,CR,RD,K(w('c4','for')))
    if n=='L18':
        v=min(8,int(8*R(x,a+.6,a+2.3)+.01));pill(d,W/2,110,f'PADS: {v}',104,DK,Yl,1);srcl(d,ACC)
    if n=='L21': pill(d,W/2,105,'CUSTOMS CHECK',84,CR,RD,K(a+.1)) if x<w('d3','and')-.05 else None
    if n=='L22': pill(d,W/2,110,'JUST A CACTUS',100,DK,Yl,K(w('d4',"that's"))) if x<w('d4','he')-.05 else pill(d,W/2,110,'LOOKING FOR: TOBACCO',84,DK,CR,K(w('d4','smuggled')))
    if n=='L23' and x>=w('d5','he')-.05: txt(d,(W/2,150),'HE DID IT!',190*back(R(x,w('d5','he')-.05,w('d5','he')+.15),2.2),Yl,18,ext=10)
    if n=='L24': pill(d,W/2,110,'3 MONTHS AT SEA',92,DK,Yl,K(w('e1','three'))) if x<w('e1','and')-.03 else pill(d,W/2,110,'...DYING',104,CR,RD,K(w('e1','dying')))
    if n=='L25' and x>=w('e2',"isn't")-.05: pill(d,W/2,115,'"ISN\'T THAT ILLEGAL?"',96,CR,RD,K(w('e2',"isn't")))
    if n=='L27': pill(d,W/2,110,'FAKE LATIN RECIPE',88,DK,Yl,K(w('e4','latin')));srcl(d,ACC)
    if n=='L28': pill(d,W/2,105,'SEPT 1777: NOW HAITI',80,DK,Yl,K(a+.1)) if x<w('f1','but')-.03 else pill(d,W/2,105,'ALIVE!',130,DK,(120,220,90),K(w('f1','alive')))
    if n=='L29': pill(d,W/2,105,'ROYAL BOTANIST',92,DK,Yl,K(w('f2','title')));srcl(d,ACC)
    if n=='L30': pill(d,W/2,105,'1780',120,CR,(60,60,80),K(w('f3','three')))
    if n=='L31':
        if x<w('g1','find')-.05:
            for s_,ky,xx in(('CANDY','candy',430),('YOGURT','yogurt',960),('ICE CREAM','ice',1500)): pill(d,xx,120,s_,80,CR,(200,24,40),K(w('g1',ky)))
        elif x>=w('g1','carmine')-.05: txt(d,(W/2,160),'CARMINE',210*back(R(x,w('g1','carmine')-.05,w('g1','carmine')+.15),2.2),(255,70,80),20,ext=10)
    if n=='L32': srcl(d,'Source: U.S. FDA labeling rule (in force since Jan 2011)');pill(d,W/2,110,'LAW: NAME IT',88,DK,CR,K(w('g2','has'))) if x<w('g2','but')-.03 else pill(d,W/2,110,'NOT: "IT\'S A BUG"',88,CR,(200,24,40),K(w('g2',"it's")))
    if n=='L34':
        for q,(s_,ky,c) in enumerate((('COMMENT','tell',TL),('SHARE','share',(214,92,10)),('SUBSCRIBE','subscribe',(200,24,24)))):
            t0=w('g4',ky)
            if x>=t0: pill(d,(470,960,1480)[q],110,s_,72,WH,c,back(R(x,t0,t0+.25),2.4)*(1+(.03*math.sin(x*7) if q==2 else 0)))
def frame(N):
    x=N/30;i=max(k for k,(n,a) in enumerate(CUTS) if a<=x+1e-6);n,a=CUTS[i];t=x-a;st=t%2.4 if n=='L34' else t;im=shotf('L01',max(0,5.0-t*2.45)) if n=='RW' else shotf('L01',3.1+t) if n=='L21' else shotf(n,st);z,cx,cy,s0=1.0,.5,.46,0
    for q in PU.get(n,[]):
        if t>=q[0]: s0,z,cx,cy=q
    v=t-s0;z=z*(1.012+.013*v)*(1+.045*max(0,1-v/.16)**2);sx=sy=0
    for n_,t0 in(('L12',w('b4','throw')-C0['L12']),('L06',w('a3','spain')-C0['L06']),('L31',w('g1','carmine')-C0['L31'])):
        if n==n_ and 0<=t-t0<.5: q=t-t0;sx=26*math.exp(-8*q)*math.sin(q*70);sy=16*math.exp(-8*q)*math.cos(q*80);z*=1.03
    s_=1.5*z;tx=W*cx-1280*cx*s_+sx;ty=H*cy-720*cy*s_+sy;tx=min(0,max(W-1280*s_,tx));ty=min(0,max(H-720*s_,ty))
    im=cv2.warpAffine(im,np.array([[s_,0,tx],[0,s_,ty]],np.float32),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);im=cv2.addWeighted(im,1.34,cv2.GaussianBlur(im,(0,0),2.2),-.34,0)
    wm=n in('L05','L07','L09','L03','L31','L32','L33','L34');im=grade(im,.7,.55,1.02) if wm else grade(im,.8,.24,.92)
    if n=='RW':
        g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);im=cv2.addWeighted(im,.35,cv2.merge([cv2.add(g,18),g,cv2.subtract(g,20)]),.65,0);im[::4]=im[::4]//2;y0=int((t*900)%1080);im[y0:y0+70]=np.roll(im[y0:y0+70],90,1);y1=int((t*1700+400)%1080);im[y1:y1+26]=np.roll(im[y1:y1+26],-140,1)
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
