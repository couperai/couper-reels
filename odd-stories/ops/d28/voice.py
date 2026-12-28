from v2 import *;import time,os
PR_="Say in a lively, curious, mischievous American storyteller voice with a natural General American accent, energetic from the very first word:\n\n"
PL="Say in a gripping, playful, warm American storyteller voice with a natural General American accent:\n\n"
J=[(k,PR_,R[k]) for k in R]+[(f'L{i}',PL,c) for i,c in enumerate(L)]
for k,p,c in J:
    for n in range(4):
        if os.path.exists(k+'.wav') or go(p+'\n\n'.join(x for _,x in c),k+'.wav'): break
        time.sleep(35)
    print(k,flush=True)
