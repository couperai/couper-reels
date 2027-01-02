import alb,json,subprocess,numpy as np
from script import R
full=R['p3'];a,_=(None,None)
# one pass of the filter on the whole take, then align two pieces of it
fl='silenceremove=start_periods=1:start_threshold=-50dB:stop_periods=-1:stop_duration=0.16:stop_silence=0.16:stop_threshold=-50dB,atempo=1.13,highpass=f=70'
subprocess.run(['ffmpeg','-v','error','-y','-i','p3.wav','-af',fl,'-ar','48000','-ac','1','v_p3.wav'],check=True)
x=np.frombuffer(subprocess.run('ffmpeg -v error -i v_p3.wav -f f32le -',shell=True,capture_output=True).stdout,np.float32)
D=len(x)/48000
# quiet spots
n=480;e=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x)-n,n)]);q=[];i=0
while i<len(e):
    if e[i]<.006:
        j=i
        while j<len(e) and e[j]<.006: j+=1
        if j-i>=7: q.append(((i+j)/200,(j-i)/100))
        i=j
    i+=1
print(D,[(round(a,2),b) for a,b in q])
import sys
cut=float(sys.argv[1]) if len(sys.argv)>1 else 0
if cut:
    import soundfile as sf
    sf.write('/tmp/a.wav',x[:int(cut*48000)],48000);sf.write('/tmp/b.wav',x[int(cut*48000):],48000)
    o={}
    for f,L,t0 in(('/tmp/a.wav',full[:-1],0),('/tmp/b.wav',full[-1:],cut)):
        g=alb.subprocess.run;r,_=alb.run(f,L,'',1.0,9)
        for k,v in r.items(): o[k]=[[w,b+t0,c+t0] for w,b,c in v]
    json.dump({'p3':{'L':o,'D':D}},open('al.json','w'))
