import sys,glob
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
def cover(src,l1,l2,out,s1=150,s2=150,y=300):
    f=glob.glob('/home/claude/**/fr700.ttf',recursive=True)[0]
    im=Image.open(src).convert('RGB').resize((1080,1920),Image.LANCZOS);im=ImageEnhance.Color(im).enhance(1.1);d=ImageDraw.Draw(im)
    def t(s,z,y,c):
        F=ImageFont.truetype(f,z)
        while d.textlength(s,font=F)>930: z-=4;F=ImageFont.truetype(f,z)
        d.text((546,y+8),s,font=F,fill=(4,30,30),stroke_width=22,stroke_fill=(4,30,30),anchor='mm');d.text((540,y),s,font=F,fill=c,stroke_width=20,stroke_fill=(6,38,38),anchor='mm');d.text((540,y),s,font=F,fill=c,anchor='mm')
    t(l1,s1,y,(255,243,220));t(l2,s2,y+165,(255,214,40));im.save(out,quality=92)
if __name__=='__main__': cover(*sys.argv[1:5])
