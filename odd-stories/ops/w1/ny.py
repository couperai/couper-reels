import sys,wave,json,subprocess,numpy as np;sys.path.insert(0,'/root/.odd_private');import vx;from script import R;import alb
P="Say in a warm, cheerful American storyteller voice with a natural General American accent, quick and energetic, ending with a big happy smile:\n\n"
ls=[x for x in R['p1'] if x[0]=='s']
a=vx.call('w1','AUDIO','gemini-3.1-flash-tts-preview',[{'text':P+ls[0][1]}],{'speechConfig':{'voiceConfig':{'prebuiltVoiceConfig':{'voiceName':'Puck'}}}})
w=wave.open('ny.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes(a);w.close()
A,D=alb.run('ny.wav',ls,'',1.08,.16);rd=lambda f:np.frombuffer(subprocess.run(f'ffmpeg -v error -i {f} -ar 48000 -ac 1 -f f32le -',shell=True,capture_output=True).stdout,np.float32).copy()
n=rd('/tmp/v.wav');o=rd('old/v_p1_j15.wav');J=json.load(open('old/al_j15.json'));h=[x for x in A['s'] if x[0].lower().startswith('happy')][0][1]
rms=lambda y:np.sqrt((y[np.abs(y)>.02]**2).mean());y=n[int((h-.03)*48000):];y=y*rms(o[-240000:])/rms(y);f=300;y[:f]*=np.linspace(0,1,f)
e=J['p1']['L']['s'][-1][2]+.10;c=int(e*48000);o=o[:c];o[-f:]*=np.linspace(1,0,f);z=np.concatenate([o,np.zeros(int(.08*48000),np.float32),y]);t0=e+.08+.03-h
J['p1']['L']['s']+=[[a_,round(b+t0,3),round(q+t0,3)] for a_,b,q in A['s'] if b>=h-.01];J['p1']['D']=len(z)/48000
subprocess.run('ffmpeg -v error -y -f f32le -ar 48000 -ac 1 -i - v_p1.wav',shell=True,input=z.tobytes(),check=True);json.dump(J,open('al.json','w'));print(J['p1']['L']['s'][-6:],J['p1']['D'],vx.spent('w1'))
