from PIL import Image,ImageDraw,ImageFont
F=lambda s,w=700:ImageFont.truetype(f'fr{w}.ttf',s)
def sig(kind):
    i=Image.new('RGB',(512,512),(10,12,14));d=ImageDraw.Draw(i)
    if kind=='hand':
        c=(255,96,20)
        d.rounded_rectangle((160,230,350,440),60,fill=c)
        for k,(x,t) in enumerate([(160,130),(210,85),(260,80),(310,115)]): d.rounded_rectangle((x,t,x+40,300),20,fill=c)
        d.line((345,380,415,270),fill=c,width=46);d.ellipse((392,247,438,293),fill=c)
    elif kind=='walk':
        c=(245,250,255)
        d.ellipse((235,50,305,120),fill=c)
        L=lambda *p,w=44:(d.line(p,fill=c,width=w,joint='curve'),[d.ellipse((p[j]-w//2,p[j+1]-w//2,p[j]+w//2,p[j+1]+w//2),fill=c) for j in range(0,len(p),2)])
        L(262,155,250,290,w=66);L(270,160,340,225,385,200,w=30);L(245,165,185,220,170,285,w=30)
        L(255,300,310,370,330,460,w=42);L(240,300,215,380,150,445,w=42)
    i.save(f't_{kind}.png')
sig('hand');sig('walk');sig('off')
def sign():
    i=Image.new('RGB',(600,800),(250,246,235));d=ImageDraw.Draw(i)
    d.rounded_rectangle((18,18,582,782),40,outline=(20,28,30),width=14)
    y=70
    for s,z in (('TO CROSS',92),('STREET',110)): d.text((300,y),s,font=F(z),fill=(20,28,30),anchor='mt');y+=z+8
    d.rectangle((60,y+16,540,y+190),fill=(20,28,30));d.text((300,y+103),'PUSH BUTTON',font=F(74),fill=(255,243,220),anchor='mm')
    y+=225
    for s,z in (('WAIT FOR',84),('WALK SIGNAL',78)): d.text((300,y),s,font=F(z),fill=(20,28,30),anchor='mt');y+=z+10
    i.save('t_sign.png')
sign()
def paper():
    i=Image.new('RGB',(900,1160),(255,247,228));d=ImageDraw.Draw(i)
    d.rectangle((0,0,900,170),fill=(15,76,74));d.text((450,88),'CITY COUNT, 2004',font=F(82),fill=(255,243,220),anchor='mm')
    d.text((70,250),'WALK BUTTONS',font=F(64),fill=(20,28,30));d.text((830,235),'3,250',font=F(96),fill=(20,28,30),anchor='ra')
    d.line((70,400,830,400),fill=(150,140,120),width=6)
    d.text((70,470),'DO NOTHING',font=F(64),fill=(176,24,24))
    d.text((450,720),'2,500+',font=F(250),fill=(176,24,24),anchor='mm')
    for k in range(3): d.rounded_rectangle((70,930+k*62,830-k*160,958+k*62),14,fill=(222,210,186))
    i.save('t_paper.png')
paper()
def tag():
    i=Image.new('RGB',(700,420),(255,243,220));d=ImageDraw.Draw(i)
    d.rounded_rectangle((14,14,686,406),40,outline=(255,122,26),width=16)
    d.text((370,212),'$?,???',font=F(190),fill=(20,28,30),anchor='mm');i.save('t_tag.png')
tag()
i=Image.new('RGB',(512,200),(255,190,30));d=ImageDraw.Draw(i);d.text((256,100),'TAXI',font=F(150),fill=(20,28,30),anchor='mm');i.save('t_taxi.png')
