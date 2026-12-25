import json
A=json.load(open('/home/claude/odd/full/align.json'));W=A['W'];CHN=A['ch'];SP=1.05
START=[];t=15.05;GAP=[.45,.45,.5,.5,.5,0]
ends=[max(w[2] for l,ws in W.items() if CHN[l]==c for w in ws) for c in range(6)]
OFF=[]
for c in range(6): OFF.append(t);t+=ends[c]/SP+GAP[c]
TOTAL=round(t+1.6,2)
def T(lid,i=0,end=False):
    w=W[lid][i];return OFF[CHN[lid]]+(w[2] if end else w[1])/SP
def find(lid,word,n=0):
    k=[i for i,w in enumerate(W[lid]) if w[0].lower().strip('.,?!').startswith(word.lower())];return k[n]
def TW(lid,word,n=0): return T(lid,find(lid,word,n))
if __name__=='__main__':
    print(TOTAL,OFF)
    for l in W: print(l,round(T(l),2),round(T(l,-1,True),2))
