import sys,json,subprocess,wave,numpy as np
src=open('/home/claude/odd/d29/alb.py').read();src=src[:src.index("if __name__")].replace('/home/claude/odd/d29','/home/claude/odd/d30').replace('from script import R,L','from script import L')
exec(src)
PR.update({'taipei':'T AY P EY','theyll':'DH EH L','whos':'HH UW Z','heres':'HH IY R Z','cant':'K AE N T','wasnt':'W AA Z AH N T','seatbelt':'S IY T B EH L T','hydraulic':'HH AY D R AO L IH K','gonna':'G AH N AH','investigators':'IH N V EH S T AH G EY T ER Z','autopilot':'AO T OW P AY L AH T','flight':'F L AY T'})
T=0;out=[];LL={}
for i,g in zip(range(4),(.55,.30,.60,0)):
    ls=L[i];a,D=run(f'L{i}.wav',ls,'',(1.22,1.16,1.13,1.16)[i],(.26,.28,.34,.30)[i])
    y=np.frombuffer(subprocess.run('ffmpeg -v error -i /tmp/v.wav -f f32le -',shell=True,capture_output=True).stdout,np.float32).copy();y/=np.sqrt((y[np.abs(y)>.02]**2).mean());y*=.16
    s=max(0,a[ls[0][0]][0][1]-.06);y=y[int(s*48000):];n=720;y[:n]*=np.linspace(0,1,n)
    for l,_ in ls: LL[l]=[[w,round(b-s+T,3),round(e-s+T,3)] for w,b,e in a[l]]
    out+=[y,np.zeros(int(g*48000),np.float32)];T+=len(y)/48000+int(g*48000)/48000
y=np.concatenate(out);w=wave.open('v_long.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes());w.close()
json.dump({'long':dict(L=LL,D=len(y)/48000)},open('al.json','w'));print(len(y)/48000)
for l,x in LL.items(): print(l,x[0][1],x[-1][2])
