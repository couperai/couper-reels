from rcomp import *
for k,src,L,by in(('plane','raw_cover_plane.png',[("DON'T",(255,250,240)),('PULL HARD',(255,214,40))],0),('battery','raw_cover_battery3.png',[("IT'S",(255,250,240)),('6 BATTERIES',(255,214,40))],-70)):
    im=cv2.imread('../d29/'+src);s=1920/im.shape[0];im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC);o=(im.shape[1]-1080)//2;im=im[:,max(0,o):][:,:1080];im=cv2.resize(im,(1080,1920));im=cv2.convertScaleAbs(im,alpha=1.32 if k=='plane' else 1.05,beta=0);im=cv2.addWeighted(im,1.12,cv2.GaussianBlur(im,(0,0),40),-.06,4)
    p=Image.fromarray(im[...,::-1]);d=ImageDraw.Draw(p)
    for q,(t,c) in enumerate(L):
        z=250
        while F(z).getlength(t)>960: z-=4
        txt(d,(540,215+q*215),t,z,c,24,ext=12)
    p.save(f'../d29/cover_{k}.jpg',quality=93)
