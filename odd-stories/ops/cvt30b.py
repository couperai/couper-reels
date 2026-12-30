from rcomp import *
Y=(255,214,40);C_=(255,250,240)
for k,L,ys,dy in(('pencil',[("HOW DID IT",C_),("GET IN THERE?",Y)],(1490,1660),0),('foil',[("WHICH SIDE",C_),("IS RIGHT?",Y)],(215,390),0)):
    im=cv2.imread(f'../d30r/raw_cover_{k}_b.png');s=1920/im.shape[0];im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC);o=(im.shape[1]-1080)//2;im=im[:,max(0,o):][:,:1080];im=cv2.resize(im,(1080,1920))
    if dy: im=cv2.copyMakeBorder(im,dy,0,0,0,cv2.BORDER_REFLECT)[:1920]
    im=cv2.addWeighted(cv2.convertScaleAbs(im,alpha=1.06,beta=2),1.12,cv2.GaussianBlur(im,(0,0),40),-.08,2);p=Image.fromarray(im[...,::-1]);d=ImageDraw.Draw(p)
    for q,(t,c) in enumerate(L):
        z=185
        while F(z).getlength(t)>930: z-=4
        txt(d,(540,ys[q]),t,z,c,24,ext=12)
    p.save(f'../d30r/cover_{k}.jpg',quality=93)
