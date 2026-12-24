from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
import subprocess,glob
subprocess.run("python3 -c \"from fontTools.ttLib import TTFont;f=TTFont('node_modules/@fontsource/baloo-2/files/baloo-2-latin-800-normal.woff2');f.flavor=None;f.save('b.ttf')\"",shell=True)
im=Image.open('vt/th1.jpg').convert('RGB');im=ImageEnhance.Color(im).enhance(1.12);im=ImageEnhance.Contrast(im).enhance(1.08)
W,H=1280,720;im=im.resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6,70,2)).convert('RGBA')
g=Image.new('L',(W,1));[g.putpixel((x,0),int(185*max(0,1-x/760)**1.1)) for x in range(W)]
im.paste((8,10,18),(0,0,W,H),g.resize((W,H)))
def t(s,x,y,z,c,sw=12):
    f=ImageFont.truetype('b.ttf',z);l=Image.new('RGBA',(W,H));d=ImageDraw.Draw(l);d.text((x+5,y+9),s,font=f,fill=(0,0,0,190),stroke_width=sw,stroke_fill=(0,0,0,190));l=l.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l);d=ImageDraw.Draw(im);d.text((x,y),s,font=f,fill=c,stroke_width=sw,stroke_fill=(10,10,14));return d.textlength(s,font=f)
t('NEELA',44,14,196,(74,150,255));t('bola tha!',50,186,128,(255,255,255))
lo=Image.open('logo.png').convert('RGBA').resize((92,92),Image.LANCZOS);im.alpha_composite(lo,(26,604))
im.convert('RGB').save('thumb_S1.jpg',quality=93)
