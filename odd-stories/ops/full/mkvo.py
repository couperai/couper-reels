from tts import tts
from script import CH
import os,sys,time
for i,c in enumerate(CH):
    o=f'ch{i}.wav'
    if os.path.exists(o): continue
    t="Say in a dry, suspenseful, slightly amused American storyteller voice with a natural General American accent, at a brisk pace:\n\n"+"\n\n".join(x for _,x in c)
    for k in range(3):
        if tts(t,o): break
        time.sleep(20)
