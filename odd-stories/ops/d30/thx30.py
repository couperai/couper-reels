from rcomp import *
im=cv2.imread('../d30/th_B.png');im=cv2.resize(im,(1920,1080),interpolation=cv2.INTER_CUBIC);im=cv2.convertScaleAbs(im,alpha=1.12,beta=4)
p=Image.fromarray(im[...,::-1]);d=ImageDraw.Draw(p)
txt(d,(450,170),'1 CLICK',235,(255,214,40),24,ext=12);txt(d,(450,410),'6 MILES',222,(255,250,240),24,ext=12)
d.polygon([(330,560),(470,560),(470,690),(560,690),(400,860),(240,690),(330,690)],fill=(224,30,36),outline=(10,24,30),width=16)
p.resize((1280,720),Image.LANCZOS).save('../d30/thumb.jpg',quality=92)
p.resize((246,138)).save('/tmp/small.png')
# IG frame (vertical) + cover
s=open('frame28.py').read().replace("t(\"DON'T\",140,310,(255,243,220));t('CHEW THAT',150,470,(255,214,40))","t('1 CLICK',170,300,(255,214,40));t('6 MILES DOWN',130,480,(255,243,220))").replace('../d28/','../d30/')
exec(s)
f=Image.open('../d30/igframe.png').convert('RGB');f.paste(p.crop((0,0,1920,1080)).resize((1080,608)),(0,650));f.save('../d30/igcover.jpg',quality=92)
