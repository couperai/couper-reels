import sys
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
from cov import cover
O='/home/claude/odd/d27/';f='/home/claude/odd/full/fr700.ttf'
def line(im,t,size,cx,cy,fill,rot,sw=26):
    F=ImageFont.truetype(f,size);w,h=im.size;L=Image.new('RGBA',(w,h));d=ImageDraw.Draw(L)
    for o,c,s in((10,(4,20,22,255),sw+2),(0,(6,34,34,255),sw),(0,fill,0)): d.text((w/2+o*.6,h/2+o),t,font=F,fill=c,stroke_width=s,stroke_fill=c,anchor='mm')
    L=L.rotate(rot,Image.BICUBIC);im.paste(L,(int(cx-w/2),int(cy-h/2)),L)
def en(p): im=Image.open(p).convert('RGB');return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.15)).enhance(1.06)
if __name__=='__main__' and 'long' in sys.argv:
    im=en(O+'cv_TH.png');line(im,"WHERE'S",176,1490,120,(255,243,220,255),-3);line(im,'MY GOLD?',200,1450,300 if 0 else 296,(255,214,40,255),-3) if 0 else line(im,'MY GOLD?',178,1470,285,(255,214,40,255),-3)
    im.resize((1280,720),Image.LANCZOS).save(O+'thumb.jpg',quality=93)
    v=en(O+'cv_TV.png');v=v.crop((70,125,1080,1920)).resize((1080,1920),Image.LANCZOS);line(v,"WHERE'S",165,540,170,(255,243,220,255),0);line(v,'MY GOLD?',185,540,340,(255,214,40,255),0);v.save(O+'cover_long.jpg',quality=92)
if __name__=='__main__' and 'reels' in sys.argv:
    cover(O+'cv_HA.png','WHY IS MY','HONEY BLUE?',O+'cover_honey.jpg',150,150,250);cover(O+'cv_BA.png',"DON'T OPEN",'THIS BATTERY',O+'cover_bell.jpg',150,150,250)
