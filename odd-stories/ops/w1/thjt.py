import cv2,numpy as np,sys
import gfx
from gfx import *
from PIL import Image,ImageDraw,ImageEnhance
Y=(255,214,40);Wt=(255,250,240);R_=(255,70,48)
def base(k,g,b,s):
    im=cv2.imread(f'../th/raw_{k}.png');im=cv2.resize(im,(1920,1080),interpolation=cv2.INTER_CUBIC)
    f=(im/255.)**g*b;im=(np.clip(f,0,1)*255).astype(np.uint8);im=cv2.addWeighted(im,1.35,cv2.GaussianBlur(im,(0,0),3),-.35,0);p=Image.fromarray(im[...,::-1]);return ImageEnhance.Color(p).enhance(s)
def out(p,n): p=p.resize((1280,720),Image.LANCZOS);p.save(f'../th/{n}.jpg',quality=92)
p=base('A',.62,1.12,1.35);d=ImageDraw.Draw(p);txt(d,(480,235),"DON'T",400,Y,40,ext=18);out(p,'A')
p=base('B',.72,1.12,1.3);d=ImageDraw.Draw(p);txt(d,(500,330),"1 BUTTON",250,Wt,30,ext=14);txt(d,(500,600),"DID THIS",250,Y,30,ext=14);out(p,'B')
p=base('C',.62,1.15,1.35);d=ImageDraw.Draw(p);txt(d,(520,170),"WHERE'S THE SKY?",200,Y,28,ext=12);out(p,'C')
S=Image.new('RGB',(1300,1000),(15,15,15))
F_=['../th/A.jpg','../th/B.jpg','../th/C.jpg','/home/claude/couper-reels/odd-stories/004-jet/thumb_v2.jpg']
for i,f in enumerate(F_):
    q=Image.open(f).convert('RGB');S.paste(q.resize((640,360),Image.LANCZOS),(i%2*650,i//2*370));S.paste(q.resize((168,94),Image.LANCZOS),(20+i*200,770));S.paste(q.resize((168,94),Image.LANCZOS).convert('L').convert('RGB'),(20+i*200,880))
S.save('../th/cmp.jpg',quality=92)
p=base('A',.60,1.14,1.4);p=p.crop((230,195,1804,1080)).resize((1920,1080),Image.LANCZOS);a=np.asarray(p).astype(np.float32)
yy,xx=np.mgrid[0:1080,0:1920];g=np.exp(-(((xx-1000)/330.)**2+((yy-860)/230.)**2))[...,None];a=a+g*np.array([95,6,4]);p=Image.fromarray(np.clip(a,0,255).astype(np.uint8));d=ImageDraw.Draw(p)
z=400
while F(z).getlength("DON'T")>830: z-=6
txt(d,(500,215),"DON'T",z,Y,38,ext=18);out(p,'final')
q=Image.open('../th/final.jpg');S=Image.new('RGB',(1300,860),(15,15,15));S.paste(q,(0,0));S.paste(q.resize((168,94),Image.LANCZOS),(20,745));S.paste(q.resize((168,94),Image.LANCZOS).convert('L').convert('RGB'),(220,745));S.save('../th/fin.jpg',quality=92)
