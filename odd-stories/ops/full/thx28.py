from PIL import Image,ImageEnhance,ImageDraw,ImageFilter,ImageFont
import numpy as np,cv2
from txt27 import line
O='/home/claude/odd/d27/th/'
def gr(p,vig=.55,ctr=(.5,.45)):
    im=Image.open(p).convert('RGB');im=ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.22)).enhance(1.08);a=np.asarray(im).astype(np.float32);h,w=a.shape[:2];y,x=np.mgrid[0:h,0:w];d=((x/w-ctr[0])/.62)**2+((y/h-ctr[1])/.62)**2;k=1-vig*np.clip(d-.45,0,1);a*=k[...,None];b=cv2.GaussianBlur(np.clip(a-190,0,255),(0,0),22);return Image.fromarray(np.clip(a+b*.5,0,255).astype(np.uint8))
Y=(255,214,40,255);C_=(255,243,220,255)
b=gr(O+'bag.png',.75);line(b,'4,000 COINS?',188,800,945,Y,-2,28);b.resize((1280,720),Image.LANCZOS).save(O+'A.jpg',quality=93)
s=gr(O+'secret.png',.35);s=s.crop((150,0,1920,996)).resize((1920,1080),Image.LANCZOS) if 0 else s
a=np.asarray(s);a=np.concatenate([a[:,150:],a[:,-150:][:,::-1]],1);s=Image.fromarray(a);line(s,"DON'T",196,1585,200,C_,-3,26);line(s,'TELL',215,1580,400,Y,-3,26);line(s,'HIM',215,1590,605,Y,-3,26);s.resize((1280,720),Image.LANCZOS).save(O+'B.jpg',quality=93)
