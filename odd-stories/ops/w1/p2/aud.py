import sys,os,json;os.chdir('/home/claude/odd/full');sys.path.insert(0,'.')
_q=open('d29aud.py').read()
try: exec(_q[:_q.index('def pn(')])
except Exception as e: print('prim',e)
import numpy as np,subprocess
SR=48000;W1='/home/claude/odd/w1/p2/'
if W1 not in sys.path: sys.path.insert(0,W1)
import importlib.util
_s=importlib.util.spec_from_file_location('scr',W1+'script.py');_m=importlib.util.module_from_spec(_s);_s.loader.exec_module(_m);V=_m.V
al=json.load(open(W1+'al.json'))['p2'];LL=al['L'];order=list(LL);D0=al['D']
st={l:LL[l][0][1] for l in order};en={l:(st[order[i+1]] if i+1<len(order) else D0) for i,l in enumerate(order)}
def tl(v):
    t=.0;o={}
    for l in V[v]: o[l]=(t,st[l]);t+=en[l]-st[l]
    return o,t+.35
def wt(o,l,s,n=0):
    x=[w for w in LL[l] if w[0].lower().startswith(s)][n];return x[1]-o[l][1]+o[l][0]
rng_=np.random.default_rng(5)
def env(d,a=.02,r=.05): t=np.arange(int(d*SR))/SR;return np.minimum(1,np.minimum(t/a,(d-t)/r))
def note(m,d=1.6,b=1.): t=np.arange(int(d*SR))/SR;f=440*2**((m-69)/12);return sum(np.sin(2*np.pi*f*h*t*(1+.0004*h*h))*g*np.exp(-t*(1.6+1.3*h)) for h,g in((1,1),(2,.35*b),(3,.16*b),(4,.07*b)))*np.minimum(1,t/.004)
def pad(ms,d): t=np.arange(int(d*SR))/SR;return sum(np.sin(2*np.pi*440*2**((m-69)/12)*t*(1+e))*(.8+.2*np.sin(2*np.pi*.13*t+m)) for m in ms for e in(-.0016,.0013))/len(ms)*env(d,.5,.5)
def prop(d,f=74,g=1): t=np.arange(int(d*SR))/SR;p=2*np.pi*f*t+1.2*np.sin(2*np.pi*.31*t);x=np.sign(np.sin(p))*.5+np.sin(p*2)*.5+rng_.standard_normal(len(t))*.25;return lp(x,520)*(.8+.2*np.sin(p/3))*env(d,.12,.2)*g
def wind(d,lo=250,hi=1300): t=np.arange(int(d*SR))/SR;return bp(rng_.standard_normal(len(t)),lo,hi)*(.6+.4*np.sin(2*np.pi*.4*t+1))*env(d,.25,.25)
def heart(): return np.concatenate([boom(.26,95,44),np.zeros(int(.02*SR)),boom(.3,80,40)*.7])
def build(v):
    o,D=tl(v);n=int(D*SR);X=np.zeros((n,2),np.float32);w=lambda l,s,q=0:wt(o,l,s,q)
    def A(t,x,g,p=0.):
        t=max(0,t);i=int(t*SR);x=np.asarray(x,np.float32)[:max(0,n-i)]*g;X[i:i+len(x),0]+=x*min(1,1-p);X[i:i+len(x),1]+=x*min(1,1+p)
    b,c,d,e,i_,r,s=(o[k][0] for k in 'bcdeirs')
    def jet(d,g=1): t=np.arange(int(d*SR))/SR;return (lp(nz(d),900)*.8+bp(nz(d),1700,4200)*.22+np.sin(2*np.pi*(92*t+3*np.sin(2*np.pi*.3*t)))*.16)*env(d,.15,.35)*g
    def tone(f0,f1,d): t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*np.cumsum(f0+(f1-f0)*t/d)/SR)*env(d,.02,.05)
    def stat(d): return bp(nz(d),900,5200)*(.55+.45*np.sign(np.sin(2*np.pi*17*np.arange(int(d*SR))/SR+3*np.sin(2*np.pi*5*np.arange(int(d*SR))/SR))))*env(d,.02,.04)
    def rust(d): return bp(nz(d),1500,6000)*np.exp(-((np.arange(int(d*SR))/SR-d*.35)/(d*.22))**2)
    if 'x' in o:
        A(0,pad([45,52,57],2.2),.07);A(0,jet(2.1),.05);A(0,note(69,1.6),.06);A(.55,note(72,1.6),.05,.3);A(1.1,note(64,1.6),.05,-.3)
        q=w('x','now')-.06;A(q,rust(.5),.45);A(q,ding(880),.16);A(q+.14,ding(698),.14);A(q+.12,boom(.7,120,42),.55);A(w('x','search')-.03,snap(.3),.35);A(q+.3,pad([45,48,51],1.5),.09)
    else:pass
    if 'h' in o:
        a=o['h'][0];A(a,jet(1.25),.34,-.4);A(a+.05,whoosh(1.05,220,1900),.42,.35);A(a,boom(.8,130,38),.65);A(a+.1,tone(300,170,.95),.06);q=a+1.10;A(q-.03,ding(880),.17);A(q+.16,ding(698),.15);A(q,pad([45,48,51],2.3),.10);A(a+1.55,rust(.55),.5);A(w('h','eyes')-.03,boom(.6,100,40),.5)
    A(b,prop(3.9,74),.15,-.2);A(b,wind(3.9),.10);[A(b+.05+.85*j,note(m,2.4),.055) for j,m in enumerate((69,64,62,57))];A(w('b','alone')-.02,whoosh(.5,1600,250),.14);A(w('b','gas')-.45,tone(660,420,.9),.05);[A(w('b','running')+.42*j,heart(),.36) for j in range(3)]
    A(c,lp(nz(3.7),420)*env(3.7,.1,.2),.10);[A(c+.02+.48*j,ding(1319),.11,.3) for j in range(4)];A(c+.3,stat(.4),.07);A(c+2.46,pop(),.45);A(c+2.50,click(1.3),.35);A(w('c','can')-.1,pad([50,53,57],1.8),.09)
    A(d+.10,click(1.2),.3);A(d+.84,stat(.46),.035);A(d+1.30,stat(.34),.34);A(d+1.55,stat(.45),.09);q=d+1.98;A(q,stat(.10),.2);[A(d+2.08+.11*j,note(m,1.8),.075,(-1)**j*.3) for j,m in enumerate((69,76,81))];A(d+2.38,whoosh(.16,500,3000),.22);A(d+2.42,prop(1.3,80),.10)
    A(e,whoosh(.4,350,2400),.22);[A(e+.30+.0452*j,click(.9+.025*j),.15,-.02*j) for j in range(22)];A(w('e','miles')-.02,boom(.6,90,36),.45);A(w('e','theirs')-.03,ding(1175),.12);A(w('e','theirs'),whoosh(.9,250,1400),.14);A(w('e','only')-.03,snap(.25),.3)
    A(i_,jet(1.5),.28,.4);q=w('i','turns');A(q-.25,whoosh(1.0,220,2100),.42,-.3);A(q-.05,boom(.8,130,38),.55);q=i_+1.36;[A(q+.03+.085*j,pop(),.20,(-1)**j*.5) for j in range(6)];A(w('i','presses')-.03,squeak(700,2),.07);A(w('i','glass')-.03,snap(.2),.16);A(i_+3.5,whoosh(.25,500,2600),.16);A(i_+3.5,pad([45,52,56],2.0),.10);[A(i_+3.7+.16*j,tick(1900-50*j),.09,.4*(-1)**j) for j in range(10)]
    A(r,wind(3.4,200,1000),.16);A(r+.02,whoosh(1.9,1900,160),.26);A(r,tone(110,52,2.0),.16);A(w('r','how')-.03,boom(1.1,70,30),.6);q=w('r','where');A(q-.03,note(45,1.4,.4),.12)
    BP=60/104;ms=(57,64,60,64,56,64,59,64);j=0
    while s+.1+j*BP/2<D-.3: A(s+.1+j*BP/2,note(ms[j%8],.7),.05,(-1)**j*.3);j%2==0 and A(s+.1+j*BP/2,lp(nz(.09),500)*np.exp(-np.arange(int(.09*SR))/SR*45),.6);j+=1
    A(s-.05,whoosh(.3,350,2600),.16);A(w('s','hand')-.05,pop(),.35);A(w('s','sun')-.45,chime([76,81,84,88],.05),.20);A(w('s','sun')-.02,ding(1760),.10);A(w('s','part')-.03,pop(),.4);A(w('s','full')-.03,whoosh(.25,400,3200),.2);A(w('s','january')-.02,chime([81,85,88],.05),.16);A(D-.42,squeak(1300,1),.05)
    X*=.62;y=np.frombuffer(subprocess.run(f'ffmpeg -v error -i {W1}v_p2.wav -ar 48000 -ac 1 -f f32le -',shell=True,capture_output=True).stdout,np.float32)
    vv=np.zeros(n,np.float32)
    for l in V[v]:
        a0=int((st[l]-.0)*SR);b0=int(en[l]*SR);z=y[a0:b0].copy();f=int(.006*SR);z[:f]*=np.linspace(0,1,f);z[-f:]*=np.linspace(1,0,f);i=int(o[l][0]*SR);z=z[:n-i];vv[i:i+len(z)]+=z
    vv=vv/np.sqrt((vv[np.abs(vv)>.02]**2).mean())*.15
    # steady the voice level (takes were 18 LU apart)
    p=subprocess.run(f'ffmpeg -v error -f f32le -ar 48000 -ac 1 -i - -af "highpass=f=80,acompressor=threshold=-24dB:ratio=3:attack=5:release=140:makeup=2,equalizer=f=3200:t=q:w=1:g=2" -f f32le -ar 48000 -ac 1 -',shell=True,input=vv.tobytes(),capture_output=True).stdout;vv=np.frombuffer(p,np.float32)[:n];vv=np.pad(vv,(0,n-len(vv)))
    en_=np.convolve(np.abs(vv),np.ones(2400)/2400,'same');g_=np.clip(en_/.03,0,1);h=np.hanning(5760);g_=np.convolve(g_,h/h.sum(),'same');Y=X*(10**(-7*g_/20))[:,None]+vv[:,None]*.95
    f=f'{W1}M_{v}.wav';subprocess.run(f'ffmpeg -v error -y -f f32le -ar 48000 -ac 2 -i - -af "alimiter=limit=0.85:level=0" {f}',shell=True,input=Y.astype(np.float32).tobytes(),check=True)
    I=float([q for q in subprocess.run(f'ffmpeg -hide_banner -i {f} -af ebur128 -f null -',shell=True,capture_output=True,text=True).stderr.split('\n') if ' I: ' in q][-1].split()[1])
    subprocess.run(f'ffmpeg -v error -y -i {f} -af "volume={-14.5-I}dB,alimiter=limit=0.84:level=0" -ar 48000 {W1}A_{v}.wav',shell=True,check=True);print(v,D,I)
if __name__=='__main__':
    for v in V: build(v)
