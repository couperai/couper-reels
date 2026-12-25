from PIL import Image,ImageDraw,ImageFont,ImageFilter
import glob
f=glob.glob('/home/claude/**/fr700.ttf',recursive=True)[0]
W,H=1080,1920
im=Image.new('RGB',(W,H),(15,76,74));d=ImageDraw.Draw(im)
g=Image.new('L',(W//4,H//4),0);ImageDraw.Draw(g).ellipse((10,110,260,370),fill=70);g=g.filter(ImageFilter.GaussianBlur(45)).resize((W,H))
im.paste(Image.new('RGB',(W,H),(40,150,140)),(0,0),g)
for y in range(30,H,60):
    for x in range(30+(y//60%2)*30,W,60): d.ellipse((x-3,y-3,x+3,y+3),fill=(24,98,94))
def t(s,z,y,c):
    F=ImageFont.truetype(f,z);d.text((W//2+5,y+7),s,font=F,fill=(4,30,30),stroke_width=12,stroke_fill=(4,30,30),anchor='mm');d.text((W//2,y),s,font=F,fill=c,stroke_width=10,stroke_fill=(6,38,38),anchor='mm')
t('THIS BUTTON',112,330,(255,243,220));t('DOES NOTHING',122,460,(255,214,40))
d.rounded_rectangle((-20,632,W+20,1276),0,fill=(6,38,38))
L=Image.open('/home/claude/Odd_Stories_Explained_Logo.png').convert('RGB').resize((190,190),Image.LANCZOS);m=Image.new('L',(760,760),0);ImageDraw.Draw(m).ellipse((0,0,759,759),fill=255);im.paste(L,(W//2-95,1330),m.resize((190,190),Image.LANCZOS))
t('Odd Stories Explained',58,1572,(255,243,220))
im.save('igframe.png')
