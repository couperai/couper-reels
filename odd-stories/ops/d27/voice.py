import sys,os;sys.path.insert(0,'/home/claude/odd');import tts;from script import R,L
P="Say in a lively, curious, slightly mischievous American storyteller voice with a natural General American accent, brisk and conversational, building suspense:\n\n"
P2="Say in a gripping, suspenseful, warm American storyteller voice with a natural General American accent:\n\n"
J=[(k,P+'\n\n'.join(x for _,x in R[k])) for k in R]+[(f'L{i}',P2+'\n\n'.join(x for _,x in c)) for i,c in enumerate(L)]
for k,t in J:
    if not os.path.exists(k+'.wav'): print(k,tts.tts(t,k+'.wav'),flush=True)
