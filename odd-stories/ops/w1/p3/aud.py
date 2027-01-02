import sys,os,json;os.chdir('/home/claude/odd/full');sys.path.insert(0,'.')
_q=open('d29aud.py').read()
try: exec(_q[:_q.index('def pn(')])
except Exception as e: print('prim',e)
import numpy as np,subprocess
SR=48000;W1='/home/claude/odd/w1/p3/'
if W1 not in sys.path: sys.path.insert(0,W1)
import importlib.util
_s=importlib.util.spec_from_file_location('scr',W1+'script.py');_m=importlib.util.module_from_spec(_s);_s.loader.exec_module(_m);V=_m.V
al=json.load(open(W1+'al.json'))['p3'];LL=al['L'];order=list(LL);D0=al['D']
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
    b,c,d,e,f_,i_,r,s=(o[k][0] for k in 'bcdefirs')
    def jet(d,g=1): t=np.arange(int(d*SR))/SR;return (lp(nz(d),900)*.8+bp(nz(d),1700,4200)*.22+np.sin(2*np.pi*(92*t+3*np.sin(2*np.pi*.3*t)))*.16)*env(d,.15,.35)*g
    def tone(f0,f1,d): t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*np.cumsum(f0+(f1-f0)*t/d)/SR)*env(d,.02,.05)
    def stat(d): return bp(nz(d),900,5200)*(.55+.45*np.sign(np.sin(2*np.pi*17*np.arange(int(d*SR))/SR+3*np.sin(2*np.pi*5*np.arange(int(d*SR))/SR))))*env(d,.02,.04)
    def surf(d): t=np.arange(int(d*SR))/SR;return bp(nz(d),300,2600)*(.45+.55*np.sin(2*np.pi*.32*t-.6)**2)*env(d,.1,.3)
    if 'x' in o:
        q=o['x'][0];A(q,prop(1.7,76),.13);A(q,pad([50,57,62],2.0),.09);[(A(q+.10+.24*k,pop(),.5,-.3),A(q+.12+.24*k,ding(880*2**(k*2/12)),.16,-.2)) for k in range(4)]
        A(w('x','that')-.05,boom(.7,110,40),.45);A(q+1.60,whoosh(.55,350,2400),.35);A(q+1.66,wind(1.9),.16);[A(w('x','save')-.05+.44*j,heart(),.40) for j in range(3)]
    if 'h' in o:
        q=o['h'][0];A(q,surf(3.0),.16);A(q,whoosh(.42,300,1800),.34,-.4);A(q,pad([57,64,69],2.6),.10);[(A(q+.42+.16*k,pop(),.42,-.2),A(q+.43+.16*k,ding(880*2**(k*2/12)),.14)) for k in range(4)]
        A(q+1.40,whoosh(.2,600,3000),.22);A(q+2.10,tone(1500,380,.34),.10);A(q+2.42,boom(.6,140,46),.75);A(q+2.44,squeak(900,1),.10);A(q+2.46,chime([76,83],.05),.14)
    A(b,prop(1.75,74),.16,-.2);A(b,wind(3.7),.12);[A(b+.05+.85*j,note(m,2.4),.055) for j,m in enumerate((69,64,62,57))];A(b+1.66,whoosh(.9,1700,200),.30);A(w('b','nobody')-.03,boom(.9,80,32),.45)
    A(c,lp(nz(1.3),420)*env(1.3,.05,.1),.10);A(c+.06,click(1.2),.4);A(c+.10,stat(.20),.10);A(c+1.18,whoosh(.9,300,1700),.28);A(c+1.22,prop(1.3,78),.14);A(w('c','stick')-.06,whoosh(.25,500,2600),.26);A(w('c','stick')+.2,snap(.2),.2)
    q=c+3.44;A(q-.03,whoosh(.18,600,2800),.18);A(q,surf(3.4),.10);[(A(q+.34+x_,tick(1500+120*k),.34),A(q+.34+x_,pop(),.20)) for k,x_ in enumerate((0,.28,.56,.86))];A(q+1.2,pad([45,52,57],1.5),.09)
    [A(d+.0+.06*k,ding(880*2**(m/12)),.15) for k,m in enumerate((0,4,7,12))];A(d,boom(.5,120,44),.45)
    A(e,lp(nz(1.3),420)*env(1.3,.05,.1),.09);A(e+.06,whoosh(.3,450,2200),.22);A(e+1.22,whoosh(.16,600,2800),.18);[A(e+1.24+x_,pop(),.38) for x_ in(.12,.64)];A(w('e','two')+.02,ding(622),.16);A(w('e','two')+.20,ding(466),.14);A(w('e','two')-.03,boom(.5,100,38),.4)
    A(f_-.10,snap(.12),.12);A(f_+.02,pad([45,48,52],1.0),.05);A(f_+.66,whoosh(.25,350,2400),.16);A(f_+.76,pad([50,57,62],3.0),.10);A(f_+1.14,tone(330,660,.45),.09,-.3);A(f_+2.0,tone(330,440,.4),.07,.3);[A(w('f','closer')-.05+.07*j,note(m,1.2),.08) for j,m in enumerate((69,73,76))];A(w('f','that')-.10,whoosh(.35,500,3200),.26);A(w('f','that')-.03,snap(.3),.35)
    A(i_,jet(1.05),.34,.4);A(i_+.05,whoosh(.85,220,2100),.42,-.3);A(i_+.05,boom(.7,130,38),.5);q=i_+.93;A(q,stat(.62),.10);A(q+.2,click(.9),.25);A(q+.5,click(1.0),.25);A(q+.72,click(1.3),.35);A(q+.74,tone(700,1100,.25),.08);[A(w('i','clear')+.02+.09*j,note(m,1.6),.085,(-1)**j*.3) for j,m in enumerate((69,76,81))]
    [A(r+.04+.07*j,pop(),.20,(-1)**j*.5) for j in range(5)];A(r,jet(1.4),.14);A(r+.3,squeak(700,2),.05);A(r+1.34,wind(1.3,200,1000),.16);A(w('r','nobody')-.03,boom(1.0,70,30),.55);A(w('r','nobody'),note(45,1.5,.4),.12)
    BP=60/104;ms=(57,64,60,64,56,64,59,64);j=0
    while s+.1+j*BP/2<D-.3: A(s+.1+j*BP/2,note(ms[j%8],.7),.05,(-1)**j*.3);j%2==0 and A(s+.1+j*BP/2,lp(nz(.09),500)*np.exp(-np.arange(int(.09*SR))/SR*45),.6);j+=1
    A(s-.05,whoosh(.3,350,2600),.16);A(w('s','part')-.12,pop(),.15);A(w('s','full')-.03,whoosh(.25,400,3200),.2);A(w('s','january')-.02,chime([81,85,88],.05),.16);A(D-.42,squeak(1300,1),.05)
    X*=.62;y=np.frombuffer(subprocess.run(f'ffmpeg -v error -i {W1}v_p3.wav -ar 48000 -ac 1 -f f32le -',shell=True,capture_output=True).stdout,np.float32)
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
