import sys,wave,os;sys.path.insert(0,'/root/.odd_private');import vx;from script import L
P="Say in a gripping, suspenseful but playful American storyteller voice with a natural General American accent, like telling a friend an unbelievable true story, energetic, with real pauses at the dots:\n\n"
for i,x in enumerate(L):
    f=f'L{i}.wav'
    if os.path.exists(f): continue
    a=vx.call('d30','AUDIO','gemini-3.1-flash-tts-preview',[{'text':P+'\n\n'.join(t for _,t in x)}],{'speechConfig':{'voiceConfig':{'prebuiltVoiceConfig':{'voiceName':'Puck'}}}})
    w=wave.open(f,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes(a);w.close();print(f,round(len(a)/48000,1))
print('spent',vx.spent('d30'))
