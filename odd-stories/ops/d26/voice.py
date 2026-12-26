import sys;sys.path.insert(0,'/home/claude/odd');import tts;from script import R
for k in R:
    t=' '.join(x for _,x in R[k])
    print(k,tts.tts("Say in a lively, curious, slightly mischievous American storyteller voice with a natural General American accent, brisk and conversational, building suspense:\n\n"+t,f'{k}.wav'))
