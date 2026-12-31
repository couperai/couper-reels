import sys,os,json;os.chdir('/home/claude/odd/full');sys.path.insert(0,'.')
_q=open('d29aud.py').read()
try: exec(_q[:_q.index('def pn(')])
except Exception as e: print('prim',e)
import numpy as np,subprocess
SR=48000;W1='/home/claude/odd/w1/'
if W1 not in sys.path: sys.path.insert(0,W1)
import importlib.util
_s=importlib.util.spec_from_file_location('scr',W1+'script.py');_m=importlib.util.module_from_spec(_s);_s.loader.exec_module(_m);V=_m.V
al=json.load(open(W1+'al.json'))['p1'];LL=al['L'];order=list(LL);D0=al['D']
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
    a=o['h'][0];b,c,e,g,r,s=(o[k][0] for k in 'bcegrs')
    if 'x' in o: A(0,boom(.6,150,48),.55);A(0,ding(1175),.10);A(.0,pad([45,51,57],2.0),.06);A(.95,squeak(900,2),.05);[A(.12*i,click(1.4),.10) for i in range(14)];A(w('x','lying')-.02,snap(.35),.5)
    A(a,boom(.7,140,46),.6);A(a,prop(2.4,86),.10,.4);A(a+.1,whoosh(1.1,250,2600),.30,-.2);[A(a+.05+.46*i,ding(1568),.05) for i in range(4)]
    k=a+1.57;A(k-.02,np.sin(2*np.pi*np.cumsum(620-430*np.arange(int(.34*SR))/SR/.34)/SR)*env(.34,.01,.05),.12);A(k+.2,lp(nz(1.0),1700)*np.exp(-np.arange(int(1.0*SR))/SR*3.2),.75);A(k+.2,boom(.7,110,38),.7);A(k+.25,bp(nz(.9),1800,7000)*np.exp(-np.arange(int(.9*SR))/SR*4),.22)
    # alone: engine then the sound falls away into wind
    A(b,prop(1.7,74),.16);A(b+1.52,whoosh(.5,300,1800),.22);A(b+1.6,wind(2.6),.10);A(b+1.75,prop(2.2,74),.028,.3);[A(b+1.6+.62*i,note(m,2.4),.05) for i,m in enumerate((69,64,62,57))]
    # hope: small bright melody, the needle clicks in
    [A(c+.05+.045*i,click(1.2+.03*i),.12) for i in range(16)];A(c+1.02,ding(1319),.12);[A(c+1.1+.30*i,note(m,1.6),.055,(-1)**i*.25) for i,m in enumerate((69,72,76,72,77,76))];A(w('c','island')-.02,pop(),.35);A(w('c','so')-.05,whoosh(.5,400,3200),.3);A(w('c','so'),prop(1.1,96),.15,-.3)
    if 'd' in o: d=o['d'][0];A(d,wind(.62,200,900),.22);A(d+.02,note(57,1.2),.09);A(d+.67-.04,whoosh(.14,500,3000),.2);A(d+.67,wind(.85,200,900),.24);A(d+.69,note(53,1.4),.10)
    for i,(t,m) in enumerate(((.25,79),(.60,83),(.95,86))): A(e+t,pop(),.42);A(e+t,ding(440*2**((m-69)/12)),.07)
    u=np.arange(int(2.0*SR))/SR;A(e+1.35,np.sin(2*np.pi*np.cumsum(180+260*(u/2)**2)/SR)*(.3+.7*u/2)*env(2.0,.1,.01),.10);[A(e+1.35+x,click(1.5),.10+.05*x) for x in np.cumsum(np.linspace(.24,.05,15))];z=w('e','broken')-.03;A(z,snap(.5),1.1);A(z,boom(.9,170,40),.85);A(z+.03,bp(nz(.5),3500,11000)*np.exp(-np.arange(int(.5*SR))/SR*9),.35);A(z+.10,np.sin(2*np.pi*np.cumsum(330-190*np.arange(int(.6*SR))/SR/.6)/SR)*np.exp(-np.arange(int(.6*SR))/SR*4),.12)
    [A(g+.05+.085*i,click(1.0 if i%2 else 1.3),.22) for i in range(10)];A(w('g','burning')-.05,np.sin(2*np.pi*np.cumsum(700-420*np.arange(int(1.1*SR))/SR/1.1)/SR)*env(1.1,.05,.1),.06);A(w('g','gas')-.02,buzz(.3),.09);[A(g+.1+.62*i,heart(),.42) for i in range(7)]
    q=w('g','nobody');A(q-.05,pad([38,45,50,53],2.2),.10);[A(q+.35+.09*i,tick(2100-60*i),.10,.5*(-1)**i) for i in range(11)]
    # near silence before the punch
    q=w('g','not');A(q+.02,note(45,1.2,.4),.12);A(q+.42,boom(.6,80,38),.4)
    BP=60/104;ms=(57,64,60,64,56,64,59,64)
    i=0
    while r+.1+i*BP/2<D-.3: A(r+.1+i*BP/2,note(ms[i%8],.7),.05,(-1)**i*.3);i%2==0 and A(r+.1+i*BP/2,lp(nz(.09),500)*np.exp(-np.arange(int(.09*SR))/SR*45),.6);i+=1
    A(r-.05,whoosh(.3,350,2600),.16);A(w('r','where')-.03,pop(),.35);A(w('s','look')-.05,chime([76,81,84,88],.05),.20);A(w('s','sun')-.02,ding(1760),.10);A(w('s','part')-.03,pop(),.4);A(w('s','full')-.03,whoosh(.25,400,3200),.2);A(w('s','january')-.02,chime([81,85,88],.05),.16)
    y0=w('s','happy');A(y0-.12,whoosh(.3,600,4000),.22);[A(y0+t,lp(nz(.5),1400)*np.exp(-np.arange(int(.5*SR))/SR*9),.55,p_) for t,p_ in((-.04,-.5),(.18,.5),(.46,-.3),(.71,.4),(.91,-.5))];[A(y0+.05+t,bp(nz(.6),3000,9000)*np.exp(-np.arange(int(.6*SR))/SR*5),.10,p_) for t,p_ in((0,-.5),(.22,.5),(.5,0))];A(y0,chime([76,81,85,88,93],.06),.22)
    X*=.62;y=np.frombuffer(subprocess.run(f'ffmpeg -v error -i {W1}v_p1.wav -ar 48000 -ac 1 -f f32le -',shell=True,capture_output=True).stdout,np.float32)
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
