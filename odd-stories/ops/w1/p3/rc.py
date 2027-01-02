import sys,os,json,math,subprocess
os.chdir('/home/claude/odd/full');sys.path.insert(0,'.');sys.path.insert(0,'/home/claude/odd/w1/p3')
import rcomp
from rcomp import *
import aud
from aud import tl,wt,LL,V
VF='/home/claude/odd/gk/vf/';W1='/home/claude/odd/w1/p3/';Y=(255,214,40);RR=(235,48,40);cv2.setNumThreads(1)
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
class Film:
    def __init__(s,v):
        s.v=v;s.o,s.D=tl(v);s.C=chunks(v,s.o);s.cut=[(l,s.o[l][0]-(.0 if i==0 else .06)) for i,l in enumerate(V[v])]
        w=lambda l,q,n=0:wt(s.o,l,q,n);s.w=w;A=lambda l:s.o[l][0]
        s.P={'b':[(w('b','pacific')-.03,1.06,.5,.45)],'c':[(w('c','him')-.03,1.06,.55,.40)],'d':[(A('d'),1.05,.5,.40)],'e':[(w('e','two')-.03,1.07,.5,.42)],'f':[(w('f','that')-.03,1.08,.5,.45)],'i':[(w('i','clear')-.03,1.07,.5,.40)],'r':[(w('r','nobody')-.03,1.06,.5,.40)],'s':[(w('s','voice')-.03,1.07,.62,.45)]}
        s.Q={'b':[(w('b','nobody')-.03,12)],'d':[(A('d')+.02,16)],'e':[(w('e','two')-.03,18)],'f':[(A('f')+.02,10)],'i':[(A('i')+.12,16)],'r':[(w('r','nobody')-.03,16)]}
        if 'x' in s.o: s.P['x']=[(w('x','save')-.03,1.06,.5,.45)];s.Q['x']=[(w('x','save')-.03,16)]
        if 'h' in s.o: s.P['h']=[(w('h','sun')-.03,1.05,.5,.30)];s.Q['h']=[(A('h')+2.44,20)]
    def frame(s,N):
        x=N/30;cv_=f'{W1}cover_{s.v}.jpg'
        if N<1: return Image.open(cv_).convert('RGB')
        n,a=[c for c in s.cut if c[1]<=x+1e-6][-1];u=x-a;L=x-s.o[n][0]
        def im_(S,t):
            S='L3'+S
            if S not in CN: CN[S]=len(os.listdir(VF+S))
            return cv2.imread(f'{VF}{S}/f_{min(max(0,int(t*30+.5)),CN[S]-1):05d}.jpg')
        cu=0
        if n=='c':
            if L<1.22: im=im_('C',u)
            elif L<3.44: im=im_('T',L-1.22);cu=L-1.22 if L<2.55 else L-2.55
            else: im=im_('F',L-3.44);cu=L-3.44
            if L<1.22: cu=u
        elif n=='d': im=im_('F',2.27+max(0,L));cu=1
        elif n=='f':
            if L<.76:
                p_,q_=im_('F',2.95+L),im_('E',2.0+L*.6)
                def half(m,y0):
                    q=cv2.resize(m,(720,1280),interpolation=cv2.INTER_AREA)[y0:y0+960];g=cv2.GaussianBlur(cv2.resize(q,(1080,960)),(0,0),28);g[:,180:900]=q;return g
                im=np.vstack([half(p_,120),half(q_,200)]);im[957:963]=(20,214,255);k=back(R(L,0,.2),1.3);z0=int(70*(1-k));im=np.roll(im,z0,1);cu=L
            else: im=im_('G',L-.76);cu=L-.76
        else: im=im_(n.upper(),u);cu=u
        if n=='h' and L>=1.42: cu=L-1.42
        if n=='x' and L>=1.62: cu=L-1.62
        if n=='e' and L>=1.24: cu=L-1.24
        if n=='b' and L>=1.72: cu=L-1.72
        if n in 'ir' and L>={'i':.93,'r':1.36}[n]: cu=L-{'i':.93,'r':1.36}[n]
        z=1+.05*max(0,1-cu/.16)**2;cx,cy=.5,.45;sx=sy=0
        for t0,q,qx,qy in s.P.get(n,[]):
            if x>=t0: e=back(R(x,t0,t0+.16),1.6);z,cx,cy=1+(q-1)*e+.012*(x-t0),qx,qy
        for t0,am in s.Q.get(n,[]):
            k=x-t0
            if 0<=k<.6: sx+=am*math.exp(-6*k)*math.sin(k*70);sy+=am*math.exp(-6*k)*math.cos(k*88);z=max(z,1.03)
        if z>1.001:
            tx=min(0,max(W-W*z,W*cx*(1-z)+sx));ty=min(0,max(H-H*z,H*cy*(1-z)+sy));im=cv2.warpAffine(im,np.array([[z,0,tx],[0,z,ty]],np.float32),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        im=cv2.addWeighted(im,1.22,cv2.GaussianBlur(im,(0,0),2),-.22,3)
        p=Image.fromarray(im[...,::-1].copy());d=ImageDraw.Draw(p);w=s.w;K=lambda t0,q=2.0:back(R(x,t0,t0+.18),q) if x>=t0 else 0
        if n=='x': top(d,'HOW MANY FINGERS?',150,Y,1) if x<w('x','that')-.05 else tag(d,'1 MAN. 1 QUESTION.',104,DK,CR,K(w('x','that')-.05)) if x<w('x','save')-.05 else top(d,'IT SAVES HIM',170,CR,K(w('x','save')-.05))
        if n=='h': top(d,'TRY THIS',190,Y,1) if L<1.42 else top(d,'FOUND YOU.',170,CR,K(a+2.40))
        if n=='b': (top(d,'LOST.',190,CR,K(w('b','lost')-.05)) if x<w('b','nobody')-.05 else tag(d,'NOBODY CAN SEE HIM',104,CR,RR,K(w('b','nobody')-.05)))
        if n=='c':
            t1,t2,t3=w('c','turn')-.05,w('c','stick')-.05,w('c','how')-.05
            if x<t1: tag(d,'THE CAPTAIN CALLS',100,DK,CR,K(a+.1))
            elif x<t2: tag(d,'1. FACE THE SUN',110,DK,Y,K(t1))
            elif x<t3: tag(d,'2. ARM OUT',116,DK,Y,K(t2))
            else: tag(d,'3. COUNT FINGERS',108,DK,Y,K(t3))
        if n=='d': top(d,'FOUR.',230,Y,K(a))
        if n=='e': tag(d,"THE CAPTAIN'S TURN",104,DK,CR,K(a+.05)) if x<w('e','two')-.05 else top(d,'ONLY TWO?!',190,Y,K(w('e','two')-.05))
        if n=='f':
            if L<.76: pill(d,W/2-25,175,'HIM: 4',96,DK,Y,1);pill(d,W/2,1120,'CAPTAIN: 2',96,DK,(120,235,225),1)
            elif x<w('f','closer')-.35: tag(d,'HIGHER SUN FOR HIM',104,DK,Y,K(a+.95))
            elif x<w('f','that')-.05: top(d,'= CLOSER TO IT',150,CR,K(w('f','closer')-.05))
            else: top(d,'THAT WAY!',200,(255,110,80),K(w('f','that')-.05))
        if n=='i': top(d,'TURN!',210,CR,K(a+.1)) if L<.93 else tag(d,'STATIC...',110,DK,(255,170,70),K(a+.95)) if x<w('i','clear')-.05 else top(d,'LOUD AND CLEAR',150,(110,245,165),K(w('i','clear')-.05))
        if n=='r': tag(d,'88 PAIRS OF EYES',104,DK,CR,K(a+.1)) if L<1.36 else top(d,'NOBODY.',200,CR,K(w('r','nobody')-.05))
        if n=='s':
            t1,t2=w('s','part')-.05,w('s','full')-.05
            if x<t1: top(d,'JUST A VOICE?',160,Y,K(a+.35))
            elif x<t2: tag(d,'PART 4: TOMORROW',104,CR,TL,K(t1))
            else:
                k=K(t2);top(d,'FULL STORY: JANUARY 15',120,Y,k,y=165);k2=K(t2+.35);k2>.06 and pill(d,W/2-25,290,'YouTube: @OddStoriesExplained',46,CR,(205,20,20),k2)
        if n not in('s',) or x<s.w('s','full')-.05: d.text((40,1800),'THE NEEDLE LIED  |  PART 3 OF 7',font=F(32,600),fill=CR,stroke_width=4,stroke_fill=DK,anchor='ls')
        else: d.text((40,1800),'True story. Sources in the description',font=F(32,600),fill=CR,stroke_width=4,stroke_fill=DK,anchor='ls')
        Yc=1650 if (n=='h' and L<1.42) or (n=='c' and L>=3.44) or n=='d' or (n=='e' and L>=1.24) else 962 if n=='f' and L<.76 else 1470;capn(d,x,s.C,[c[1] for c in s.cut],s.v=='fb',Yc);p.paste(logo,(W-120,40),lm);return p
def covers():
    for v,L,ys in(('yt',[('4 FINGERS',Y),('SAVED HIS LIFE',CR)],(150,325)),('fb',[('HOW MANY',CR),('FINGERS?',Y)],(170,345))):
        im=cv2.imread(f'{W1}raw_cover_{v}.png');s=1920/im.shape[0];im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC);o=(im.shape[1]-1080)//2;im=cv2.resize(im[:,max(0,o):][:,:1080],(1080,1920));im=cv2.convertScaleAbs(im,alpha=1.12,beta=6)
        p=Image.fromarray(im[...,::-1]);d=ImageDraw.Draw(p)
        for q,(t,c) in enumerate(L):
            z=175
            while F(z).getlength(t)>930: z-=4
            txt(d,(540,ys[q]),t,z,c,24,ext=12)
        pill(d,540,1500,'THE NEEDLE LIED',64,DK,CR,1);pill(d,540,1625,'PART 3 OF 7',84,CR,RR,1);p.save(f'{W1}cover_{v}.jpg',quality=93)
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
