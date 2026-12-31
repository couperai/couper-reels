import sys,os,json,math,subprocess
os.chdir('/home/claude/odd/full');sys.path.insert(0,'.');sys.path.insert(0,'/home/claude/odd/w1')
import rcomp
from rcomp import *
import aud
from aud import tl,wt,LL,V
VF='/home/claude/odd/gk/vf/';W1='/home/claude/odd/w1/';Y=(255,214,40);RR=(235,48,40);cv2.setNumThreads(1)
CN={}
def chunks(v,o):
    C=[];mx=4 if v=='yt' else 3
    for l in V[v]:
        cur=[]
        for i,q in enumerate(LL[l]):
            cur.append([q[0].strip(),q[1]-o[l][1]+o[l][0],q[2]-o[l][1]+o[l][0]])
            rem=len(LL[l])-i-1
            if q[0].rstrip()[-1] in '.,?!' or len(cur)>=mx and rem!=1: C.append(cur);cur=[]
        if cur: C.append(cur)
    return C
def capn(d,t,C,cuts,big_,Y0=1470):
    for j,c in enumerate(C):
        a=c[0][1]-.04;e=c[-1][2]+.22
        if j+1<len(C): e=min(e,C[j+1][0][1]-.04)
        for q in cuts:
            if c[0][1]+.05<q<e and q>c[-1][2]-.12: e=q
        if a<=t<e:
            ws=[x[0].upper() for x in c];cur=max([k for k,x in enumerate(c) if t>=x[1]-.02] or [0]);n=len(ws);ln=[list(range(n))]
            if sum(len(w)+1 for w in ws)>(13 if big_ else 17) and n>1:
                b=min(range(1,n),key=lambda q:abs(sum(len(w)+1 for w in ws[:q])-sum(len(w)+1 for w in ws[q:])));ln=[list(range(b)),list(range(b,n))]
            z=122 if big_ else 100
            while max(F(z).getlength(' '.join(ws[k] for k in l)) for l in ln)>900: z-=4
            f=F(z);sp=f.getlength(' ')
            for q,l in enumerate(ln):
                y=Y0+(q-(len(ln)-1)/2)*z*1.26;x=W/2-(sum(f.getlength(ws[k]) for k in l)+sp*(len(l)-1))/2
                for k in l:
                    w_=f.getlength(ws[k])
                    if k==cur and t<c[k][2]+.25: d.rounded_rectangle((x-14,y-z*.56,x+w_+14,y+z*.56),16,fill=Y);d.text((x,y),ws[k],font=f,fill=DK,anchor='lm')
                    elif k<=cur: d.text((x,y),ws[k],font=f,fill=CR,stroke_width=11,stroke_fill=DK,anchor='lm')
                    x+=w_+sp
            return
def top(d,s,z,c,k,y=175,mx=800,x=W/2-25):
    if k<.06: return
    while F(z).getlength(s)>mx: z-=2
    txt(d,(x,y),s,z*k,c,16,ext=8)
def tag(d,s,z,fg,bg,k,y=175,mx=800,x=W/2-25):
    if k<.06: return
    while F(z).getlength(s)>mx-70: z-=2
    pill(d,x,y,s,z,fg,bg,k)
_r=np.random.default_rng(2027);CF=[(_r.uniform(0,1080),_r.uniform(-500,-20),_r.uniform(420,900),_r.uniform(0,6.3),_r.uniform(4,11),int(_r.integers(0,6)),_r.uniform(13,24)) for _ in range(150)]
CC=[(255,214,40),(235,48,40),(40,170,160),(255,250,240),(245,140,40),(90,200,120)]
BU=[(0.0,190,640,CC[0]),(.22,905,560,CC[4]),(.5,330,300,CC[3]),(.75,860,860,CC[1]),(.95,150,900,CC[2])]
def newyear(p,u):
    if u<0: return
    G=np.zeros((H//2,W//2,3),np.uint8)
    for t0,cx,cy,c in BU:
        k=u-t0
        if 0<=k<.95:
            r1=250*(1-math.exp(-5*k));r0=max(0,r1-90*(1-k));b=1-(k/.95)**2
            for i in range(20):
                a=i/20*6.283+t0*9;l=1 if i%2 else .72;P=lambda r:(int((cx+math.cos(a)*r*l)/2),int((cy+math.sin(a)*r*l+150*k*k)/2))
                cv2.line(G,P(r0),P(r1),tuple(int(q*b) for q in c),4,cv2.LINE_AA);cv2.circle(G,P(r1),5,tuple(int(q*b) for q in c),-1,cv2.LINE_AA)
    G=cv2.addWeighted(G,1,cv2.GaussianBlur(G,(0,0),7),1.1,0);G=cv2.resize(G,(W,H));A=np.asarray(p).astype(np.int16);p.paste(Image.fromarray(np.clip(A+G,0,255).astype(np.uint8)));d=ImageDraw.Draw(p)
    for x0,y0,v,a,sp,c,z in CF:
        y=y0+v*u*1.9;x=x0+40*math.sin(a+u*4)
        if -30<y<H+30:
            q=a+sp*u;f=abs(math.cos(sp*u+a))*.8+.2;ca,sa=math.cos(q),math.sin(q);d.polygon([(x+dx*z*ca-dy*z*f*.6*sa,y+dx*z*sa+dy*z*f*.6*ca) for dx,dy in((-1,-1),(1,-1),(1,1),(-1,1))],fill=CC[c])
class Film:
    def __init__(s,v):
        s.v=v;s.o,s.D=tl(v);s.C=chunks(v,s.o);s.cut=[(l,s.o[l][0]-(.0 if i==0 else .06)) for i,l in enumerate(V[v])]
        w=lambda l,q,n=0:wt(s.o,l,q,n);s.w=w;A=lambda l:s.o[l][0]
        s.P={'h':[(A('h')+1.60,1.13,.5,.45)],'c':[(w('c','island')-.04,1.10,.5,.42)],'e':[(w('e','broken')-.04,1.16,.5,.42)],'g':[(w('g','not')-.02,1.14,.5,.42)],'r':[(w('r','where')-.03,1.08,.5,.45)],'s':[(w('s','sun')-.03,1.07,.6,.35)]}
        if 'x' in s.o: s.P['x']=[(w('x','lying')-.03,1.14,.5,.45)]
        s.Q={'h':[(A('h')+1.78,24)],'e':[(w('e','broken')-.03,34)],'g':[(w('g','not'),14)]}
        if 'x' in s.o: s.Q['x']=[(w('x','lying')-.03,20)]
    def frame(s,N):
        x=N/30;cv_=f'{W1}cover_{s.v}.jpg'
        if N<1: return Image.open(cv_).convert('RGB')
        n,a=[c for c in s.cut if c[1]<=x+1e-6][-1];u=x-a;S='L1'+n.upper() if n!='h' else 'L1A'
        if S not in CN: CN[S]=len(os.listdir(VF+S))
        im=cv2.imread(f'{VF}{S}/f_{min(int(u*30+.5),CN[S]-1):05d}.jpg');z=1+.05*max(0,1-u/.16)**2;cx,cy=.5,.45;sx=sy=0
        for t0,q,qx,qy in s.P.get(n,[]):
            if x>=t0: e=back(R(x,t0,t0+.16),1.6);z,cx,cy=1+(q-1)*e+.012*(x-t0),qx,qy
        for t0,am in s.Q.get(n,[]):
            k=x-t0
            if 0<=k<.6: sx+=am*math.exp(-6*k)*math.sin(k*70);sy+=am*math.exp(-6*k)*math.cos(k*88);z=max(z,1.03)
        if z>1.001:
            tx=min(0,max(W-W*z,W*cx*(1-z)+sx));ty=min(0,max(H-H*z,H*cy*(1-z)+sy));im=cv2.warpAffine(im,np.array([[z,0,tx],[0,z,ty]],np.float32),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        im=cv2.addWeighted(im,1.22,cv2.GaussianBlur(im,(0,0),2),-.22,3)
        p=Image.fromarray(im[...,::-1].copy());d=ImageDraw.Draw(p);w=s.w;K=lambda t0,q=2.0:back(R(x,t0,t0+.18),q) if x>=t0 else 0
        if n=='x': tag(d,'THE NEEDLE SAYS: ISLAND',90,DK,CR,1) if x<w('x','lying')-.05 else top(d,'A LIE.',230,(255,80,60),K(w('x','lying')-.05))
        if n=='h': tag(d,'MAP: ISLAND HERE',96,DK,CR,1) if u<1.62 else top(d,'NO ISLAND.',190,(255,80,60),K(a+1.62))
        if n=='b':
            if x<w('b','over')-.05: tag(d,'DECEMBER 1978',90,DK,CR,K(a+.1))
            else: top(d,'BIGGEST OCEAN ON EARTH',130,Y,K(w('b','over')-.05))
        if n=='c':
            if x<w('c','so')-.05: tag(d,'NEEDLE SAYS: THIS WAY',92,DK,Y,K(w('c','points')-.05))
            else: top(d,'HE FOLLOWS IT',140,CR,K(w('c','so')-.03))
        if n=='d': top(d,'WATER.' if u<.67 else 'MORE WATER.',170,(150,215,255),K(a+.03 if u<.67 else a+.67))
        if n=='e':
            if x<w('e','broken')-.05:
                c=1+sum(u>=q for q in(.60,.95));u>=.25 and tag(d,'ANOTHER ISLAND?' if c==1 else 'ANOTHER ONE?' if c==2 else 'IT POINTS EVERYWHERE?',96,DK,CR if c<3 else Y,K(a+(.25,.60,.95)[c-1]))
            else: top(d,'BROKEN.',230,(255,80,60),K(w('e','broken')-.05))
        if n=='g':
            b,q,z_=w('g','burning')-.05,w('g','nobody')-.05,w('g','not')-.02
            if x<b: tag(d,'2 HOURS LATE',108,CR,RR,K(a+.12))
            elif x<q: tag(d,'GAS: ALMOST GONE',100,CR,RR,K(b))
            elif x<z_: top(d,'NOBODY KNOWS WHERE',130,Y,K(q))
            else: top(d,'NOT EVEN HIM.',165,CR,K(z_))
        if n=='r': top(d,'WHERE IS HE?',165,Y,K(w('r','where')-.05)) if x>=w('r','where')-.05 else tag(d,'HOW DO YOU FIND HIM?',94,DK,CR,K(a+.1))
        if n=='s':
            newyear(p,x-(w('s','happy')-.06));d=ImageDraw.Draw(p)
            t1,t2=w('s','part')-.05,w('s','full')-.05
            if x<t1: tag(d,'LOOK AT THE SUN...',98,DK,Y,K(a+.1))
            elif x<t2: tag(d,'PART 2: TOMORROW',104,CR,TL,K(t1))
            else:
                k=K(t2);top(d,'FULL STORY: JANUARY 15',120,Y,k,y=165);k2=K(t2+.35);k2>.06 and pill(d,W/2-25,290,'YouTube: @OddStoriesExplained',46,CR,(205,20,20),k2)
        if n not in('s',) or x<s.w('s','full')-.05: d.text((40,1800),'THE NEEDLE LIED  |  PART 1 OF 7',font=F(32,600),fill=CR,stroke_width=4,stroke_fill=DK,anchor='ls')
        else: d.text((40,1800),'True story. Sources in the description',font=F(32,600),fill=CR,stroke_width=4,stroke_fill=DK,anchor='ls')
        if n=='s': K2=K(w('s','happy')-.06);K2>.06 and txt(d,(W/2,420),'HELLO 2027!',122*K2,Y,18,ext=9)
        capn(d,x,s.C,[c[1] for c in s.cut],s.v=='fb',1650 if n=='g' and s.w('g','burning')-.05<=x<s.w('g','nobody')-.05 else 1470);p.paste(logo,(W-120,40),lm);return p
def covers():
    for v,L,ys in(('yt',[('THE NEEDLE LIED',CR),('NO ISLAND.',Y)],(250,420)),('fb',[('THIS NEEDLE',CR),('IS LYING',(255,120,40))],(235,415))):
        im=cv2.imread(f'{W1}raw_cover_{v}.png');s=1920/im.shape[0];im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC);o=(im.shape[1]-1080)//2;im=cv2.resize(im[:,max(0,o):][:,:1080],(1080,1920));im=cv2.convertScaleAbs(im,alpha=1.12,beta=6)
        p=Image.fromarray(im[...,::-1]);d=ImageDraw.Draw(p)
        for q,(t,c) in enumerate(L):
            z=190
            while F(z).getlength(t)>930: z-=4
            txt(d,(540,ys[q]),t,z,c,24,ext=12)
        pill(d,540,1560,'PART 1 OF 7',84,CR,RR,1);p.save(f'{W1}cover_{v}.jpg',quality=93)
def seg(a):
    v,i,n=a;f=Film(v);N=int(f.D*30);r=range(N*i//n,N*(i+1)//n);o=f'{W1}seg_{v}_{i}.mp4'
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -g 30 {o}',shell=True,stdin=subprocess.PIPE)
    for k in r: p.stdin.write(f.frame(k).tobytes())
    p.stdin.close();p.wait();return o
if __name__=='__main__':
    v=sys.argv[1]
    if v=='covers': covers();sys.exit()
    if sys.argv[2]=='still':
        f=Film(v);ts=[float(q) for q in sys.argv[3:]];S=Image.new('RGB',(8*270,(len(ts)+7)//8*480))
        for i,t in enumerate(ts): S.paste(f.frame(round(t*30)).resize((268,476)),(i%8*270,i//8*480))
        S.save(f'{W1}sheet_{v}.jpg',quality=90)
    else:
        from multiprocessing import Pool
        n=os.cpu_count() or 4
        with Pool(n) as P: L=P.map(seg,[(v,i,n) for i in range(n)])
        open(f'{W1}l_{v}.txt','w').write(''.join(f"file '{q}'\n" for q in L))
        subprocess.run(f'ffmpeg -v error -y -f concat -safe 0 -i {W1}l_{v}.txt -i {W1}A_{v}.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart {W1}{v}.mp4',shell=True,check=True);print('ok',v)
