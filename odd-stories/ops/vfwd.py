# voice forward: python3 vfwd.py MIX.wav VOICE.wav OUT.wav [duck_db=6] [voice_gain=1]
# ducks the finished mix under speech and lays the clean voice back on top, in phase
import sys,subprocess,numpy as np
from scipy.signal import fftconvolve,butter,sosfiltfilt
SR=48000
def rd(f,ch): return np.frombuffer(subprocess.run(f'ffmpeg -v error -i {f} -ac {ch} -ar {SR} -f f32le -',shell=True,capture_output=True).stdout,np.float32).reshape(-1,ch).copy()
def go(mix,voice,out,duck=6.,vg=1.):
    m=rd(mix,2);v=rd(voice,1)[:,0];s=butter(3,[300,4000],'bandpass',fs=SR,output='sos');v=v/np.sqrt((v[np.abs(v)>.02]**2).mean())*.13
    a=sosfiltfilt(s,m.mean(1))[::4];b=sosfiltfilt(s,v)[::4];n=min(len(a),SR//4*12);c=fftconvolve(a[:n],b[:n-SR//8][::-1],'full');z=n-SR//8-1;w=c[z:z+SR//8];k0=int(np.argmax(w))*4
    q=sosfiltfilt(s,m.mean(1));vb=sosfiltfilt(s,v);N=min(len(vb),SR*10);k=max(range(max(0,k0-6),k0+7),key=lambda d:float(np.dot(q[d:d+N][:len(q)-d],vb[:len(q[d:d+N])])))
    V=np.zeros(len(m),np.float32);e=min(len(v),len(m)-k);V[k:k+e]=v[:e];V=sosfiltfilt(butter(2,90,'highpass',fs=SR,output='sos'),V)
    env=np.convolve(np.abs(V),np.ones(int(.05*SR))/int(.05*SR),'same');g=np.clip(env/.02,0,1);h=int(.12*SR);g=np.convolve(g,np.hanning(h)/np.hanning(h).sum(),'same')
    o=m*(10**(-duck*g/20))[:,None]+vg*V[:,None];o=o.astype(np.float32)
    p=subprocess.run(f'ffmpeg -v error -y -f f32le -ar {SR} -ac 2 -i - -af "acompressor=threshold=-18dB:ratio=2:attack=6:release=120:makeup=1.5,alimiter=limit=0.8:level=0,volume=1" -ar {SR} -t {len(m)/SR} {out}',shell=True,input=o.tobytes());print(out,'offset',k/SR)
if __name__=='__main__': go(*sys.argv[1:4],*map(float,sys.argv[4:]))
