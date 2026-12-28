# HOOK GATE checker: python3 hookcheck.py reel.mp4  -> prints motion per 0.5 s in the first 4 s; exit 1 = do not publish
import cv2,sys,numpy as np
c=cv2.VideoCapture(sys.argv[1]);p=None;o=[]
for i in range(121):
    ok,x=c.read()
    if not ok: break
    if i%3: continue
    g=cv2.GaussianBlur(cv2.cvtColor(cv2.resize(x,(180,320)),6),(5,5),0)[45:215]   # middle only: text and captions do not count
    if p is not None: o.append(float((cv2.absdiff(g,p)>14).mean()*100))
    p=g
h=[round(float(np.mean(o[k:k+5])),1) for k in range(0,40,5)];bad=[k*.5 for k,v in enumerate(h) if v<5]
print('motion % per half second:',h,'| dead at:',bad or 'none');sys.exit(1 if bad else 0)
