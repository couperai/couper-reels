import sys,json;sys.path.insert(0,'/home/claude/odd/w1');import aud
from aud import *
W2='/home/claude/odd/w2/';A_=json.load(open(W2+'al.json'))['open'];L=A_['L'];D=43.0;n=int(D*SR);X=np.zeros((n,2),np.float32)
w=lambda l,s,q=0:[x for x in L[l] if x[0].lower().startswith(s)][q][1]
def A(t,x,g,p=0.):
    t=max(0,t);i=int(t*SR);x=np.asarray(x,np.float32)[:max(0,n-i)]*g;X[i:i+len(x),0]+=x*min(1,1-p);X[i:i+len(x),1]+=x*min(1,1+p)
T_=lambda d:np.arange(int(d*SR))/SR
hum=lambda d,f=50:(np.sin(2*np.pi*f*T_(d))+.5*np.sin(2*np.pi*f*2*T_(d)+1)+.2*rng_.standard_normal(int(d*SR)))*env(d,.3,.3)
def drop(m,d=.9): t=T_(d);return np.sin(2*np.pi*440*2**((m-69)/12)*t)*np.exp(-t*7)
def clunk(): t=T_(.5);return lp(rng_.standard_normal(len(t)),900)*np.exp(-t*16)*2+np.sin(2*np.pi*(70+60*np.exp(-t*30))*t)*np.exp(-t*9)
creak=lambda d:lp(np.sign(np.sin(2*np.pi*np.cumsum(46+18*np.sin(2*np.pi*.9*T_(d)))/SR)),500)*(.5+.5*np.sin(2*np.pi*11*T_(d)))*env(d,.2,.4)
# 1 vault, lasers: low pulse
A(0,boom(1.0,95,36),.75);A(0,pad([33,40,45],5.6),.10);A(0,hum(5.4,110),.02);[A(.55+.86*i,heart(),.40) for i in range(5)];A(w('a1','look')-.03,ding(1568),.05)
# 2 nothing touched: almost silent, one water drop per cut
for t,m in((5.36,81),(7.01,79),(8.78,76)): A(t-.05,whoosh(.18,400,2400),.12);A(t+.02,drop(m),.16)
A(5.4,wind(5.2,120,500),.04);A(9.4,pad([33,40],1.6),.05)
# 3 counter
A(10.6,clunk(),.35);[A(10.7+.5*i,note((45,45,48,45,51)[i%5],.6),.09) for i in range(5)]
u=T_(2.65);A(13.2,np.sin(2*np.pi*np.cumsum(160+420*(u/2.65)**2)/SR)*(.2+.8*u/2.65)*env(2.65,.1,.02),.09);[A(13.2+x,click(1.2+.02*i),.13) for i,x in enumerate(np.cumsum(np.linspace(.11,.035,37)))]
z=15.86;A(z,boom(1.1,120,36),.75);A(z,buzz(.4),.06);A(z+.02,pad([33,39,45],2.1),.10)
# 4 door: wheel, clunk, creak, then warm air of a full room
[A(18.3+.16*i,click(.7),.22) for i in range(8)];A(19.45,clunk(),.8);A(19.6,creak(2.6),.13);A(19.6,lp(rng_.standard_normal(int(2.6*SR)),160)*env(2.6,.4,.5),.35);[A(21.44+.22*i,note(m,2.6),.055,(-1)**i*.3) for i,m in enumerate((57,64,69,73,76,81))]
# 5 the number goes
[A(25.2+.075*i,tick(2400-110*i),.22) for i in range(11)];A(26.04,boom(.8,110,38),.7);A(26.04,np.sin(2*np.pi*np.cumsum(500-320*T_(.5)/.5)/SR)*env(.5,.01,.2),.10)
# 6 nine and the bag: sneaky pluck
ms=(57,60,64,60,56,59,64,59)
[A(26.6+.29*i,note(ms[i%8],.6),.07,(-1)**i*.25) for i in range(22) if not 28.8<26.6+.29*i<29.4];A(27.1,ding(1319),.05);A(28.95,whoosh(.35,300,1500),.22);A(29.3,lp(rng_.standard_normal(int(.25*SR)),700)*env(.25,.01,.15),.5);A(29.65,spring(),.10);A(29.9,ding(1760),.08);A(30.1,squeak(1500,2),.05)
# 7 atm
g=33.12;A(g-.06,whoosh(.25,400,3000),.18);[A(g+.6+.13*i,ding(1200+90*i),.05) for i in range(3)];A(g+1.22,chime([76,81,84],.05),.16);[A(g+1.5+.15*i,bp(rng_.standard_normal(int(.10*SR)),1500,7000)*env(.10,.005,.05),.28) for i in range(12)]
# 8 desk
a=36.37;A(a-.06,whoosh(.25,400,3000),.15);A(a+.6,whoosh(1.1,200,900),.22);A(a+1.65,thud(),.4);[A(a+2.0+.07*i,bp(rng_.standard_normal(int(.05*SR)),2500,7000)*env(.05,.005,.02),.16) for i in range(13)];[A(a+.5+.42*i,note(m,2.2),.06,(-1)**i*.3) for i,m in enumerate((57,64,69,72,71,64,68,71,69,76,81))];A(42.1,boom(.9,90,34),.45)
y=np.frombuffer(subprocess.run(f'ffmpeg -v error -i {W2}v_open.wav -ar 48000 -ac 1 -af "highpass=f=80,acompressor=threshold=-26dB:ratio=3.2:attack=5:release=140:makeup=3,equalizer=f=3200:t=q:w=1:g=2" -f f32le -',shell=True,capture_output=True).stdout,np.float32);vv=np.zeros(n,np.float32);vv[:min(n,len(y))]=y[:n];vv=vv/np.sqrt((vv[np.abs(vv)>.02]**2).mean())*.15
e_=np.convolve(np.abs(vv),np.ones(2400)/2400,'same');g_=np.clip(e_/.03,0,1);h=np.hanning(5760);g_=np.convolve(g_,h/h.sum(),'same');Y=.62*X*(10**(-6.5*g_/20))[:,None]+vv[:,None]*.95
subprocess.run(f'ffmpeg -v error -y -f f32le -ar 48000 -ac 2 -i - -af "loudnorm=I=-14.5:TP=-1.5:LRA=9,alimiter=limit=0.84:level=0" -ar 48000 {W2}A_open.wav',shell=True,input=Y.astype(np.float32).tobytes(),check=True)
