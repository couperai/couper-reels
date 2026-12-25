from PIL import Image,ImageDraw,ImageFont
import random
F=lambda s,w=700:ImageFont.truetype(f'fr{w}.ttf',s)
DK=(20,28,30);CR=(255,243,220);OR=(255,122,26)
def fit(d,xy,s,mw,z,fill,w=700):
    while F(z,w).getlength(s)>mw: z-=2
    d.text(xy,s,font=F(z,w),fill=fill,anchor='mm')
def card(name,W,H,lines,bg=(255,243,220),bd=OR,fg=DK):
    i=Image.new('RGB',(W,H),bg);d=ImageDraw.Draw(i);d.rounded_rectangle((12,12,W-12,H-12),36,outline=bd,width=14);n=len(lines)
    tot=sum(z for _,z in lines);y=(H-tot*1.08)/2
    for s,z in lines: fit(d,(W/2,y+z*.54),s,W-90,z,fg);y+=z*1.08
    i.save(name)
card('t_tagA.png',700,420,[('$300 - $400',150),('PER CORNER',90)])
card('t_tagB.png',700,420,[('$1 MILLION',160),('TOTAL',90)],fg=(176,24,24))
def tomb():
    i=Image.new('RGB',(700,800),(150,158,156));d=ImageDraw.Draw(i)
    for s,y,z in(('HERE LIES',130,74),('THE WALK',240,110),('BUTTON',360,120),('LATE 1980s',500,84),('nobody was told',620,60)): fit(d,(350,y),s,600,z,(44,52,54))
    i.save('t_tomb.png')
tomb()
def elev(name,lit=False):
    i=Image.new('RGB',(400,400),(236,238,234));d=ImageDraw.Draw(i);c=(255,122,26) if lit else (40,48,52)
    d.polygon([(60,110),(60,290),(175,200)],fill=c);d.polygon([(340,110),(340,290),(225,200)],fill=c);d.rectangle((192,90,208,310),fill=c);i.save(name)
elev('t_close.png');elev('t_closeL.png',True)
for k in range(1,9):
    i=Image.new('RGB',(200,200),(236,238,234));ImageDraw.Draw(i).text((100,104),str(k),font=F(130),fill=DK,anchor='mm');i.save(f't_n{k}.png')
def thermo():
    i=Image.new('RGB',(500,220),(24,34,36));d=ImageDraw.Draw(i);d.text((250,112),'72\u00b0',font=F(170),fill=(150,255,190),anchor='mm');i.save('t_72.png')
    i=Image.new('RGB',(500,220),(24,34,36));d=ImageDraw.Draw(i);d.text((250,112),'61\u00b0',font=F(170),fill=(130,210,255),anchor='mm');i.save('t_61.png')
thermo()
def mon(seed):
    r=random.Random(seed);i=Image.new('RGB',(640,400),(8,32,36));d=ImageDraw.Draw(i)
    for x in range(40,640,80): d.line((x,0,x,400),fill=(30,86,88),width=10)
    for y in range(40,400,64): d.line((0,y,640,y),fill=(30,86,88),width=7)
    for x in range(40,640,80):
        for y in range(40,400,64): d.ellipse((x-13,y-13,x+13,y+13),fill=r.choice([(70,240,130)]*3+[(255,90,40),(255,200,50)]))
    i.save(f't_mon{seed}.png')
for k in range(4): mon(k)
def aps():
    i=Image.new('RGB',(400,520),(250,206,50));d=ImageDraw.Draw(i);d.rounded_rectangle((14,14,386,506),50,outline=DK,width=12)
    d.polygon([(200,60),(330,200),(245,200),(245,300),(155,300),(155,200),(70,200)],fill=DK);d.text((200,400),'PUSH',font=F(120),fill=DK,anchor='mm');i.save('t_aps.png')
aps()
def ticket(name,n):
    i=Image.new('RGB',(400,240),(255,243,220));d=ImageDraw.Draw(i);d.rectangle((0,0,400,64),fill=(176,24,24));d.text((200,34),'LOTTERY',font=F(50),fill=CR,anchor='mm');d.text((200,150),n,font=F(110),fill=DK,anchor='mm');i.save(name)
ticket('t_tk1.png','#17');ticket('t_tk2.png','#42')
def bill():
    i=Image.new('RGB',(400,180),(126,176,122));d=ImageDraw.Draw(i);d.rectangle((14,14,386,166),outline=(52,98,60),width=8);d.ellipse((140,30,260,150),fill=(190,220,176),outline=(52,98,60),width=6);d.text((200,92),'$',font=F(100),fill=(40,84,50),anchor='mm');i.save('t_bill.png')
bill()
card('t_plate.png',900,220,[('HENRY BARNES',110),('TRAFFIC COMMISSIONER',56)],bd=(15,76,74))
card('t_ctrl.png',900,180,[('YOU ARE IN CONTROL',96)],bg=(15,76,74),bd=OR,fg=CR)
