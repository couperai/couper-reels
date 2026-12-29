from rcomp import *
def mk(src,out,fn,al=1.08):
    im=cv2.resize(cv2.imread(src),(1920,1080),interpolation=cv2.INTER_CUBIC);im=cv2.convertScaleAbs(im,alpha=al,beta=2);h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(np.float32);h[...,1]=np.clip(h[...,1]*1.18,0,255);im=cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR)
    p=Image.fromarray(im[...,::-1].copy());d=ImageDraw.Draw(p);fn(p,d);p.resize((1280,720),Image.LANCZOS).save(out,quality=93);return p
def c2(p,d):
    txt(d,(395,140),'IT FLEW',165,(255,250,240),22,ext=11);txt(d,(395,320),'LIKE THIS?',128,(255,214,40),20,ext=10)
    d.ellipse((792,95,1262,520),outline=(10,24,30),width=34);d.ellipse((802,105,1252,510),outline=(235,28,34),width=16)
import math
a=mk('../d30/th_C2.png','../d30/thumb_v2.jpg',c2)
b=mk('../d30/th_C1.png','../d30/thumb_v2_alt.jpg',lambda p,d:txt(d,(1560,190),"DON'T",230,(255,214,40),26,ext=12),1.12)
S=Image.new('RGB',(1300,760),(24,24,24));S.paste(a.resize((960,540)),(0,0));S.paste(b.resize((330,186)),(965,0));S.paste(Image.open('../d30/thumb.jpg').resize((330,186)),(965,190))
for i,x in enumerate((a,b,Image.open('../d30/thumb.jpg'))): S.paste(x.resize((246,138)),(20+270*i,560));S.paste(x.resize((120,68)),(860+130*i,560))
S.save('/tmp/t.jpg',quality=92)
