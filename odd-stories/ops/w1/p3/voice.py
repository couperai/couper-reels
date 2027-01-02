import sys,wave;sys.path.insert(0,'/root/.odd_private');import vx;from script import R
P="Say in a gripping, urgent American storyteller voice with a natural General American accent, fast and energetic from the very first word, dropping low on the short sentences:\n\n"
a=vx.call('w1','AUDIO','gemini-3.1-flash-tts-preview',[{'text':P+'\n\n'.join(x for _,x in R['p3'])}],{'speechConfig':{'voiceConfig':{'prebuiltVoiceConfig':{'voiceName':'Puck'}}}})
w=wave.open('p3.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes(a);w.close();print(len(a)/48000,vx.spent('w1'))
