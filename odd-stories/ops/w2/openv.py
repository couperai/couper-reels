import sys,wave,json,subprocess;sys.path.insert(0,'/root/.odd_private');import vx
O=[('o1',"Watch his hands. He's about to steal eighty-one million dollars... without touching a single bill."),
('o2',"No gun. No getaway car. The vault is locked, and it stays locked."),
('o3',"He types one number. He presses one key."),
('o4',"And on the other side of the world, a bank says... okay."),
('o5',"Every dollar is still in the vault. And eighty-one million is gone."),
('o6',"It works because of a secret about your money. Yes, yours."),
('o7',"But he's got a problem. You can't spend a number. Somebody has to turn it into cash.")]
if __name__=='__main__':
    P="Say in a low, tense, suspenseful American storyteller voice with a natural General American accent, like you are whispering what you see through a keyhole, quick pace:\n\n"
    a=vx.call('w2','AUDIO','gemini-3.1-flash-tts-preview',[{'text':P+'\n\n'.join(x[1] for x in O)}],{'speechConfig':{'voiceConfig':{'prebuiltVoiceConfig':{'voiceName':'Puck'}}}})
    w=wave.open('v/c0.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes(a);w.close();open('v/c0.txt','w').write(' '.join(x[1] for x in O));print(len(a)/48000,vx.spent('w2'))
