import sys,subprocess,json,os,math
import numpy as np,cv2
from PIL import Image,ImageDraw
import gfx
from gfx import F,CR,OR,DK,TL,RD,WH,back,SM,R,spr,put,txt,pill,TW,T
cv2.setNumThreads(2);W,H=1080,1920;RN='/home/claude/odd/reel/rn/';SEQL=json.load(open('seq.json'));S0={n:a for n,a,b in SEQL}
META={};CA={};FL={};DIS=cv2.DISOpticalFlow_create(1)
GX,GY=np.meshgrid(np.arange(720,dtype=np.float32),np.arange(1280,dtype=np.float32))
def meta(n):
    if n not in META: META[n]=json.load(open(RN+n+'.json'));META[n]['plate']=cv2.imread(RN+n+'_plate.png')
    return META[n]
def full(n,k):
    m=meta(n);k=max(m['i0'],min(m['i1'],k))
    if (n,k) in CA: return CA[(n,k)],k
    im=m['plate'].copy();b=m['box'].get(str(k))
    if b and k!=m['i0']:
        x0,y0,x1,y1=b;p=cv2.imread(f'{RN}{n}_{k:03d}.png');h,w=p.shape[:2];x0=min(x0,720-w);y0=min(y0,1280-h);L,T_,Rr,B=[0 if c else 6 for c in(x0==0,y0==0,x0+w>=720,y0+h>=1280)]
        msk=np.zeros((h+20,w+20),np.float32);cv2.rectangle(msk,(10+L if L else 0,10+T_ if T_ else 0),(w+9-Rr if Rr else w+19,h+9-B if B else h+19),1,-1);msk=cv2.GaussianBlur(msk,(0,0),2.5)[10:-10,10:-10,None]
        r=im[y0:y0+h,x0:x0+w];im[y0:y0+h,x0:x0+w]=(p*msk+r*(1-msk)).astype(np.uint8)
    if len(CA)>8: CA.clear();FL.clear()
    CA[(n,k)]=im;return im,k
def shotf(n,t):
    m=meta(n);u=max(0,t)*m['fps'];u=round(u) if n=='D7' and t<.45 else u;k=int(u);a=u-k;A,ka=full(n,k);B,kb=full(n,k+1)
    if ka==kb or a<.04: return A
    if (n,ka) not in FL:
        g0,g1=[cv2.cvtColor(cv2.resize(x,(360,640)),cv2.COLOR_BGR2GRAY) for x in(A,B)];FL[(n,ka)]=[cv2.resize(DIS.calc(p,q,None),(720,1280))*2 for p,q in((g0,g1),(g1,g0))]
    f,b=FL[(n,ka)];rm=lambda I,q,s:cv2.remap(I,GX-q[...,0]*s,GY-q[...,1]*s,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    w0=rm(A,f,a);w1=rm(B,b,1-a);e=cv2.GaussianBlur(cv2.absdiff(w0,w1).max(2),(0,0),2);bad=np.clip((e.astype(np.float32)-22)/22,0,1)[...,None]
    return (cv2.addWeighted(w0,1-a,w1,a,0)*(1-bad)+(w0 if a<.5 else w1)*bad).astype(np.uint8)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);rr=np.clip(np.sqrt(((xx-W/2)/W)**2+((yy-H*.42)/H)**2)*1.5,0,1)[...,None]
BGS={k:(np.array(a)*(1-rr)+np.array(b)*rr).astype(np.uint8) for k,(a,b) in dict(teal=((26,108,104),(8,48,48)),dark=((16,60,62),(5,24,27))).items()}
def bg(n,t):
    i=Image.fromarray(BGS[n].copy());d=ImageDraw.Draw(i);o=(t*26)%120;c={'teal':(34,120,116),'dark':(16,56,58)}[n]
    for y in range(-1,17):
        for x in range(-1,11): X=x*120+(y%2)*60+o;Y=y*120+o;d.ellipse((X-7,Y-7,X+7,Y+7),fill=c)
    return i
def G_survey(t,a):
    i=bg('teal',t);k=back(R(t,.05,.45),1.1);pg=Image.new('RGBA',(960,1010),(0,0,0,0));p=ImageDraw.Draw(pg);p.rounded_rectangle((8,8,952,1002),20,fill=(255,249,236),outline=DK,width=8);p.rectangle((12,12,948,130),fill=RD);p.text((480,72),'HEATING & COOLING TRADE NEWS',font=F(50),fill=CR,anchor='mm');p.text((50,165),'READER SURVEY, 2003',font=F(42,600),fill=(90,90,84))
    tq=TW('d6','Have')-a;ta=[tq,tq+.45,TW('d6','fake')-a,TW('d6','thermostat')-a]
    for q,(s,ts) in enumerate(zip(['Have you ever','installed a','FAKE','thermostat?'],ta)):
        if t>=ts: p.text((50,[240,350,460,690][q]),s,font=F([100,100,230,100][q]),fill=RD if q==2 else DK)
    if t<tq: [p.rounded_rectangle((50,270+q*100,50+w,308+q*100),12,fill=(226,214,190)) for q,w in enumerate((800,740,820,560))]
    s=spr('thm',300);pg.paste(s,(650,680),s);pg=pg.rotate(-1.8+.3*t,Image.BICUBIC,expand=True);put(i,pg,W/2,800+1400*(1-k));return i,None
def G_5170(t,a):
    i=bg('dark',t);d=ImageDraw.Draw(i);t5=TW('d7','Fifty')-a;t7=TW('d7','Seventy')-a;n=int(51*SM(R(t,t5-.1,t5+1.1)))
    if t>t7: txt(d,(W/2,300),f'{n} of 70 said YES' if n else '70 answered',118*min(1,back(R(t,t7+.2,t7+.5))),(255,196,60) if n else CR,12,ext=7)
    for q in range(70):
        k=back(R(t,t7+.012*q,t7+.25+.012*q))
        if k<.05: continue
        cx=135+(q%10)*90;cy=440+(q//10)*118;w=38*k;on=q<n;d.rounded_rectangle((cx-w,cy-w*1.25,cx+w,cy+w*1.25),10,fill=OR if on else (120,140,138),outline=DK,width=5);d.rectangle((cx-w*.72,cy-w*.95,cx+w*.72,cy-w*.25),fill=DK);d.ellipse((cx-w*.45,cy,cx+w*.45,cy+w*.9),fill=CR)
        if on: d.text((cx,cy-w*.6),'FAKE',font=F(21*k),fill=(255,120,90),anchor='mm')
    return i,'Informal web survey, ACHR News, 2003'
def cap(d,t,C):
    for j,c in enumerate(C):
        a=c[0][1]-.05;e=c[-1][2]+.25
        if j+1<len(C): e=min(e,C[j+1][0][1]-.05)
        if a<=t<e:
            cur=max([k for k,x in enumerate(c) if t>=x[1]-.02] or [0]);ws=[x[0].upper() for x in c];n=len(ws);ln=[list(range(n))]
            if sum(len(w)+1 for w in ws)>16 and n>1:
                b=min(range(1,n),key=lambda q:abs(sum(len(w)+1 for w in ws[:q])-sum(len(w)+1 for w in ws[q:])));ln=[list(range(b)),list(range(b,n))]
            z=104
            while max(F(z).getlength(' '.join(ws[k] for k in l)) for l in ln)>930: z-=4
            z=int(z*(.88+.12*back((t-a)/.13)));f=F(z);sp=f.getlength(' ')
            for q,l in enumerate(ln):
                y=1445+(q-(len(ln)-1)/2)*z*1.22;x=W/2-(sum(f.getlength(ws[k]) for k in l)+sp*(len(l)-1))/2
                for k in l: d.text((x,y+7),ws[k],font=f,fill=DK,stroke_width=12,stroke_fill=DK,anchor='lm');d.text((x,y),ws[k],font=f,fill=OR if k==cur else CR,stroke_width=12,stroke_fill=DK,anchor='lm');x+=f.getlength(ws[k])+sp
            return
logo=Image.open('/home/claude/Odd_Stories_Explained_Logo.png').convert('RGB').resize((92,92),Image.LANCZOS);lm=Image.new('L',(368,368),0);ImageDraw.Draw(lm).ellipse((0,0,367,367),fill=255);lm=lm.resize((92,92))
def big(d,ls,t,ts,y=300):
    for q,(s,t0,c) in enumerate(ls):
        if t>=t0:
            z=170
            while F(z).getlength(s)>940: z-=4
            txt(d,(W/2,y+q*165),s,z*back(R(t,t0,t0+.18),2.2),c,18,ext=10)
def frame(n,J,N):
    if N<2 and os.path.exists(f'/home/claude/odd/reel/cover{n}.jpg'): return Image.open(f'/home/claude/odd/reel/cover{n}.jpg').convert('RGB')
    x=N/30;s0,c0=J['s0'],J['c0'];a,b=J['seg'];sr=None;hk=J['hook']
    if x<s0: sh_={1:'D4',2:'D9'}[n];u=x;mode='h'
    elif x<c0-.02: tt=x-s0+a;sh_,sa,_=[q for q in SEQL if q[1]<=tt+1e-6][-1];u=tt-sa;mode='s'
    else: sh_={1:'E1',2:'D8'}[n];u=x-c0;mode='c'
    st=u
    if mode=='h': st=u+(TW('d4',"can't")-T('d4')-.72 if n==1 else 1.05)
    if sh_[0]=='G': p,sr=globals()[sh_](u,S0[sh_])
    else:
        im=shotf(sh_,st);z=(1.02+.022*u)*(1+.05*max(0,1-u/.16)**2);sc=1.5*z;tx=W/2-360*sc;ty=H*.42-1280*.42*sc
        im=cv2.warpAffine(im,np.array([[sc,0,tx],[0,sc,ty]],np.float32),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);im=cv2.addWeighted(im,1.38,cv2.GaussianBlur(im,(0,0),2.2),-.38,0);p=Image.fromarray(im[...,::-1].copy())
    d=ImageDraw.Draw(p)
    if mode=='h':
        if n==1: big(d,[('THIS BUTTON',-.3,CR),('IGNORES YOU',hk[5][1]-.05,(255,214,40))],x,0,260);cap(d,x,[hk[:4],hk[4:7],hk[7:]])
        else: big(d,[('YOUR THERMOSTAT',-.3,CR),('IS FAKE?',hk[5][1]-.05,(255,214,40))],x,0,260);cap(d,x,[hk[:3],hk[3:]])
    else: cap(d,x,J['caps'])
    if mode=='s':
        if sh_=='D3': pill(d,W/2,250,'AMERICANS WITH DISABILITIES ACT',50,CR,TL,back(R(u,.35,.6)));pill(d,W/2,350,'1990',76,DK,(255,214,40),back(R(u,.5,.75)));sr='Source: National Elevator Industry, via NY Times, 2016'
        if sh_=='D5' and tt>TW('d4','They')-.05: pill(d,W/2,300,'THEY GET A KEY',84,DK,(255,214,40),back(R(tt,TW('d4','They')-.05,TW('d4','They')+.2)))
        if sh_=='D9' and tt>TW('d6','about')+.1: pill(d,W/2,300,'CONNECTED TO: NOTHING',66,CR,RD,back(R(tt,TW('d6','about')+.1,TW('d6','about')+.35)))
        if sh_=='D10':
            q=tt-TW('d8','hiss');sr='Source: Air Conditioning, Heating & Refrigeration News, 2003'
            if -.1<q<1.3: txt(d,(W/2+4*math.sin(u*60),330),'HISSSSS',170*back(R(q,-.1,.15)),WH,14,ext=8)
    if mode=='c':
        w=J['ctaw'];g=lambda s:[q[1] for q in w if q[0].lower().startswith(s)][0]
        L=[('COMMENT',g('tell'),TL),('SHARE',g('send' if n==1 else 'share'),(214,92,10)),('FOLLOW',g('follow'),(200,24,24))]
        for q,(s,t0,c) in enumerate(L):
            if x>=t0: pill(d,[200,540,880][q],300,s,56,WH,c,back(R(x,t0,t0+.25),2.4)*(1+(.03*math.sin(x*7) if q==2 else 0)))
    if sr: d.text((40,1610),sr,font=F(28,600),fill=CR,stroke_width=3,stroke_fill=DK,anchor='ls')
    p.paste(logo,(W-128,120),lm)
    if mode=='c': txt(d,(W/2,400),'@OddStoriesExplained' ,54,CR,7)
    return p
if __name__=='__main__':
    n=int(sys.argv[1]);J=json.load(open(f'/home/claude/odd/reel/t{n}.json'))
    if sys.argv[2]=='still':
        ts=[float(q) for q in sys.argv[3:]];S=Image.new('RGB',(6*320,(len(ts)+5)//6*566))
        for i,t in enumerate(ts): S.paste(frame(n,J,round(t*30)).resize((316,562)),(i%6*320,i//6*566))
        S.save(f'/home/claude/odd/reel/sheet{n}.png')
    else:
        o=f'/home/claude/odd/reel/reel{n}.mp4';q=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -i /home/claude/odd/reel/a{n}.wav -c:v libx264 -crf 19 -preset fast -pix_fmt yuv420p -g 60 -c:a aac -b:a 192k -shortest -movflags +faststart {o}.tmp.mp4',shell=True,stdin=subprocess.PIPE)
        for k in range(int(J['D']*30)): q.stdin.write(frame(n,J,k).tobytes())
        q.stdin.close();assert q.wait()==0;os.rename(o+'.tmp.mp4',o);print('ok',o)
