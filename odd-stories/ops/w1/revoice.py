import sys,wave,json,subprocess,numpy as np;sys.path.insert(0,'/root/.odd_private');import vx;from script import R;import alb
P="Say in a gripping, urgent American storyteller voice with a natural General American accent, fast and energetic from the very first word, dropping low on the short sentences:\n\n"
ls=[x for x in R['p1'] if x[0] in 'grs']
a=vx.call('w1','AUDIO','gemini-3.1-flash-tts-preview',[{'text':P+'\n\n'.join(t for _,t in ls)}],{'speechConfig':{'voiceConfig':{'prebuiltVoiceConfig':{'voiceName':'Puck'}}}})
w=wave.open('s15.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes(a);w.close()
A,D=alb.run('s15.wav',ls,'',1.13,.16);rd=lambda f:np.frombuffer(subprocess.run(f'ffmpeg -v error -i {f} -ar 48000 -ac 1 -f f32le -',shell=True,capture_output=True).stdout,np.float32).copy()
n=rd('/tmp/v.wav');o=rd('old/v_p1_jan8.wav');J=json.load(open('old/al_jan8.json'));s0=J['p1']['L']['s'][0][1];t0=A['s'][0][1];rms=lambda y:np.sqrt((y[np.abs(y)>.02]**2).mean())
c=int((s0-.02)*48000);y=n[int((t0-.02)*48000):]*rms(o[c:])/rms(n[int((t0-.02)*48000):]);f=240;y[:f]*=np.linspace(0,1,f);o=o[:c];o[-f:]*=np.linspace(1,0,f);z=np.concatenate([o,y])
subprocess.run('ffmpeg -v error -y -f f32le -ar 48000 -ac 1 -i - v_p1.wav',shell=True,input=z.tobytes(),check=True)
J['p1']['L']['s']=[[w_,round(b-t0+s0,3),round(e-t0+s0,3)] for w_,b,e in A['s']];J['p1']['D']=len(z)/48000;json.dump(J,open('al.json','w'));print(J['p1']['L']['s'],J['p1']['D'],vx.spent('w1'))
