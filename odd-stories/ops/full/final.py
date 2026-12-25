import sys,subprocess,glob,threading
from gfx import *
import gfx
from tl import OFF
cv2.setNumThreads(2)
SEQL=json.load(open('seq.json'));VID=['A2','A3','A4','A5','A6','A7','A8']
Zm=json.load(open('zoom.json'));META={};CA={}
def meta(n):
    if n not in META: META[n]=json.load(open(f'rn/{n}.json'));META[n]['plate']=cv2.imread(f'rn/{n}_plate.png')
    return META[n]
def full(n,k):
    m=meta(n);k=max(m['i0'],min(m['i1'],k))
    if (n,k) in CA: return CA[(n,k)],k
    im=m['plate'].copy();b=m['box'].get(str(k))
    if b and k!=m['i0']:
        x0,y0,x1,y1=b;p=cv2.imread(f'rn/{n}_{k:03d}.png');h,w=p.shape[:2];x0=min(x0,1280-w);y0=min(y0,720-h);msk=np.zeros((h,w),np.float32);cv2.rectangle(msk,(0 if x0==0 else 6,0 if y0==0 else 6),(w-1 if x0+w>=1280 else w-7,h-1 if y0+h>=720 else h-7),1,-1);msk=cv2.GaussianBlur(msk,(0,0),2.5)[...,None]
        if x0==0: msk[:, :8]=np.maximum(msk[:, :8],msk[:,8:9])
        r=im[y0:y0+h,x0:x0+w];im[y0:y0+h,x0:x0+w]=(p*msk+r*(1-msk)).astype(np.uint8)
    if len(CA)>8: CA.clear();FL.clear()
    CA[(n,k)]=im;return im,k
FL={};DIS=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
GX,GY=np.meshgrid(np.arange(1280,dtype=np.float32),np.arange(720,dtype=np.float32))
def shotf(n,t):
    m=meta(n);u=t*m['fps'];k=int(u);a=u-k;A,ka=full(n,k);B,kb=full(n,k+1)
    if ka==kb or a<.04: return A
    if (n,ka) not in FL:
        g0=cv2.cvtColor(cv2.resize(A,(640,360)),cv2.COLOR_BGR2GRAY);g1=cv2.cvtColor(cv2.resize(B,(640,360)),cv2.COLOR_BGR2GRAY);f=DIS.calc(g0,g1,None);b=DIS.calc(g1,g0,None);FL[(n,ka)]=(cv2.resize(f,(1280,720))*2,cv2.resize(b,(1280,720))*2)
    f,b=FL[(n,ka)]
    w0=cv2.remap(A,GX-f[...,0]*a,GY-f[...,1]*a,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);w1=cv2.remap(B,GX-b[...,0]*(1-a),GY-b[...,1]*(1-a),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    e=cv2.GaussianBlur(cv2.absdiff(w0,w1).max(2),(0,0),2);bad=np.clip((e.astype(np.float32)-22)/22,0,1)[...,None]
    mix=cv2.addWeighted(w0,1-a,w1,a,0);nr=w0 if a<.5 else w1;return (mix*(1-bad)+nr*bad).astype(np.uint8)
logo=Image.open('/home/claude/Odd_Stories_Explained_Logo.png').convert('RGB').resize((84,84),Image.LANCZOS);lm=Image.new('L',(336,336),0);ImageDraw.Draw(lm).ellipse((0,0,335,335),fill=255);lm=lm.resize((84,84))
smp=None
def sample(n):
    global smp
    if smp is None: smp=[cv2.VideoCapture('/home/claude/odd/Odd_Stories_Sample.mp4'),0]
    if smp[1]!=n: smp[0].set(cv2.CAP_PROP_POS_FRAMES,n);smp[1]=n
    ok,im=smp[0].read();smp[1]+=1;return im
GR=[np.random.default_rng(q).normal(0,3.6,(270,480)).astype(np.float32) for q in range(6)];GR=[cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR)[...,None] for g in GR]
VG=np.clip(1.10-.95*r_**1.7*1.5,.55,1)[...,None].astype(np.float32)
CHS=[OFF[c]-.12 for c in range(6)]
def overlay(n,d,i,t,tt):
    if n=='A2': pill(d,W/2,140,'NEW YORK, 1964',96,CR,(214,92,10),back(R(t,.05,.3)))
    if n=='A3' and tt>TW('a2','Henry'): k=back(R(tt,TW('a2','Henry'),TW('a2','Henry')+.25));pill(d,430,700,'HENRY BARNES',74,CR,TL,k);pill(d,430,802,'Traffic Commissioner',44,DK,CR,k)
    if n=='A6': pill(d,W/2-520,540,f'{int(90*SM(t/1.25))} sec',120,CR,DK,back(R(t,0,.2)))
    if n=='C2': src(d,'Source: The New York Times, 2004')
    if n=='B5' and t>.8: pill(d,W-500,110,'R.I.P.',70,CR,DK,back(R(t,.8,1.05)))
    if n=='D3': pill(d,W/2-120,110,'AMERICANS WITH DISABILITIES ACT, 1990',56,CR,TL,back(R(t,.35,.6)));src(d,'Source: National Elevator Industry, Inc., via The New York Times, 2016')
    if n=='D9' and tt>TW('d6','about')+.1: pill(d,820,800,'CONNECTED TO: NOTHING',62,CR,RD,back(R(tt,TW('d6','about')+.1,TW('d6','about')+.35)))
    if n=='D10':
        src(d,'Source: Air Conditioning, Heating & Refrigeration News, 2003');q=tt-TW('d8','hiss')
        if -.1<q<1.3: txt(d,(1010+4*math.sin(t*60),170),'HISSSSS',110*back(R(q,-.1,.15)),WH,10,ext=6)
    if n=='E2': pill(d,380,130,'EXPERIMENT, 1975',62,CR,RD,back(R(t,.25,.5)))
    if n=='E3': 
        pill(d,520,130,'HANDED A TICKET',56,CR,(8,110,106),back(R(tt,TW('e3','handed'),TW('e3','handed')+.25)));pill(d,1400,130,'PICKED THEIR OWN',56,CR,RD,back(R(tt,TW('e3','pick'),TW('e3','pick')+.25)))
    if n=='E6' and tt>TW('e6','illusion')-.1: pill(d,W/2,130,'THE ILLUSION OF CONTROL',88,CR,TL,back(R(tt,TW('e6','illusion')-.1,TW('e6','illusion')+.2)))
    if n in('F2','F3'): src(d,'Source: NYC Department of Transportation')
    if n=='F2':
        tk=TW('f2','tick');tv=TW('f2','vibrates');ta=TW('f2','talks')
        for q in range(12):
            a=(tt-tk-.42*q)
            if 0<a<.7 and tt<tv+1.5: rr=70+a*560;L=Image.new('L',(W,H),0);ImageDraw.Draw(L).ellipse((W*.455-rr,H*.70-rr,W*.455+rr,H*.70+rr),outline=int(210*(1-a/.7)),width=12);i.paste(Image.new('RGB',(W,H),(255,206,80)),(0,0),L)
        d=ImageDraw.Draw(i)
        for s,x,y,ts in(('TICK',420,300,tk),('"WAIT."',1480,330,ta),('BZZZ',420,560,tv)):
            if tt>ts: txt(d,(x+(5*math.sin(tt*70) if s=='BZZZ' else 0),y),s,104*back(R(tt,ts,ts+.2)),(255,214,110),10,ext=6)
    if n=='F7':
        q=TW('f6','Leave');s=TW('f6','subscribe')
        if tt>q: pill(d,1420,200,'WHICH BUTTON IS LYING TO YOU?',46,DK,CR,back(R(tt,q,q+.25)))
        if tt>s: k=back(R(tt,s,s+.3),2.4)*(1+.03*math.sin(tt*7));pill(d,1420,330,'SUBSCRIBE',92,WH,(200,24,24),k)
def frame(N):
    tt=N/30
    if tt<14.93: im=sample(N);p=Image.fromarray(im[...,::-1].copy());d=ImageDraw.Draw(p);n='S';wipe(p,tt);return p
    n,a,b=[x for x in SEQL if x[1]<=tt+1e-6][-1] if tt>=SEQL[0][1] else SEQL[0];t=max(0,tt-a);D=b-a;s_=None
    if n[0]=='G':
        p,s_=getattr(gfx,n)(t,D,a);k=t
        z=1+.05*max(0,1-t/.16)**2
        if z>1.001: im=cv2.warpAffine(np.array(p),cv2.getRotationMatrix2D((W/2,H/2),0,z),(W,H),borderMode=cv2.BORDER_REFLECT);p=Image.fromarray(im)
    else:
        im=shotf(n,t);z0,z1,cx,cy=Zm[n];u=t/D;z=z0+(z1-z0)*(u*u*(3-2*u)*.5+u*.5);z=max(1,z)*(1+.05*max(0,1-t/.16)**2);s=1.5*z;tx=W/2-cx*1280*s;ty=H/2-cy*720*s;tx=min(0,max(W-1280*s,tx));ty=min(0,max(H-720*s,ty))
        im=cv2.warpAffine(im,np.array([[s,0,tx],[0,s,ty]],np.float32),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);im=cv2.addWeighted(im,1.38,cv2.GaussianBlur(im,(0,0),2.2),-.38,0)
        if n in VID:
            f=im.astype(np.float32);g=f@np.array([.114,.587,.299],np.float32);se=np.stack([g*.72,g*.92,g*1.10],-1);f=f*.62+se*.38;f=(f*VG*1.03+GR[N%6]);im=np.clip(f,0,255).astype(np.uint8)
        p=Image.fromarray(im[...,::-1].copy())
    d=ImageDraw.Draw(p);overlay(n,d,p,t,tt);d=ImageDraw.Draw(p)
    if s_: src(d,s_)
    cap(d,tt);p.paste(logo,(W-84-36,32),lm);wipe(p,tt);return p
def wipe(p,tt):
    for c in CHS:
        q=(tt-c+.20)/.40
        if 0<q<1:
            d=ImageDraw.Draw(p);x=-900+q*(W+1800);
            for o,cc in((0,OR),(150,TL),(620,OR)): w=160 if cc==OR else 480;d.polygon([(x-o,0),(x-o-w,0),(x-o-w-320,H),(x-o-320,H)],fill=cc)
if __name__=='__main__':
    if sys.argv[1]=='still':
        ts=[float(x) for x in sys.argv[2:]];S=Image.new('RGB',(1920,(len(ts)+2)//3*362))
        for i,t in enumerate(ts): S.paste(frame(round(t*30)).resize((638,359)),(i%3*640,i//3*362))
        S.save('fsheet.png')
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        q=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -g 60 {o}.tmp.mp4',shell=True,stdin=subprocess.PIPE)
        for n in range(a,b): q.stdin.write(frame(n).tobytes())
        q.stdin.close();assert q.wait()==0;os.rename(o+'.tmp.mp4',o);print('ok',o,flush=True)
