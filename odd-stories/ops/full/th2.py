from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
import glob
im=Image.open('th.png').convert('RGB');im=ImageEnhance.Color(im).enhance(1.12);im=ImageEnhance.Contrast(im).enhance(1.05)
f=[p for p in glob.glob('/home/claude/**/fr700.ttf',recursive=True)][0]
def line(t,size,cx,cy,fill,rot):
    F=ImageFont.truetype(f,size);L=Image.new('RGBA',(1280,720));d=ImageDraw.Draw(L)
    for off,c,w in (((7,9),(4,30,30,255),22),((0,0),(6,38,38,255),20),((0,0),fill,0)): d.text((640+off[0],360+off[1]),t,font=F,fill=c,stroke_width=w,stroke_fill=c,anchor='mm')
    L=L.rotate(rot,Image.BICUBIC);im.paste(L.crop((0,0,1280,720)),(cx-640,cy-360),L)
line('IT DOES',126,905,100,(255,243,220,255),3)
line('NOTHING',150,905,248,(255,214,40,255),3)
im.save('/home/claude/Odd_Stories_Thumbnail.png');im.resize((320,180),Image.LANCZOS).save('ths.png')
c=Image.new('RGB',(1280,920));c.paste(im,(0,0));c.paste(Image.open('ths.png'),(20,730));c.paste(im.resize((168,94),Image.LANCZOS),(380,730));c.save('thc.png')
