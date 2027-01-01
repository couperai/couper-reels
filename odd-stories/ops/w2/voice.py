import sys,wave,os,time;sys.path.insert(0,'/root/.odd_private');import vx;from script import CH
P="Say in a warm, curious, suspenseful American storyteller voice with a natural General American accent, like telling a friend an unbelievable true story, lively pace:\n\n"
for i,(n,L) in enumerate(CH):
    f=f'v/c{i}.wav'
    if i==0 or os.path.exists(f): continue
    for _ in range(4):
        a=vx.call('w2','AUDIO','gemini-3.1-flash-tts-preview',[{'text':P+'\n\n'.join(x[1] for x in L)}],{'speechConfig':{'voiceConfig':{'prebuiltVoiceConfig':{'voiceName':'Puck'}}}})
        if a: break
        time.sleep(20)
    w=wave.open(f,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes(a);w.close();print(i,n,round(len(a)/48000,1),round(vx.spent('w2'),1),flush=True)
