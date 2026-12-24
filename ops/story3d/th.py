from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
import subprocess,glob
subprocess.run("python3 -c \"from fontTools.ttLib import TTFont;f=TTFont('node_modules/@fontsource/baloo-2/files/baloo-2-latin-800-normal.woff2');f.flavor=None;f.save('b.ttf')\"",shell=True)
im=Image.open('vt/th2.jpg').convert('RGB');im=ImageEnhance.Color(im).enhance(1.1);im=ImageEnhance.Contrast(im).enhance(1.05)
W,H=1280,720;im=im.resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.4,60,2)).convert('RGBA')
def plate(s,cx,y,z,c,bg,rot=0,pad=(34,4)):
    f=ImageFont.truetype('b.ttf',z);b=f.getbbox(s);w=b[2]-b[0]+pad[0]*2;h=b[3]-b[1]+pad[1]*2+22;l=Image.new('RGBA',(w+60,h+60));d=ImageDraw.Draw(l)
    if bg:d.rounded_rectangle((30,30,30+w,30+h),22,fill=bg)
    d.text((30+pad[0]-b[0],30+pad[1]+11-b[1]),s,font=f,fill=c,stroke_width=0 if bg else 13,stroke_fill=(12,10,14));l=l.rotate(rot,expand=1,resample=Image.BICUBIC)
    sh=Image.new('RGBA',l.size);sh.putalpha(l.split()[3].point(lambda a:int(a*.65)));sh=sh.filter(ImageFilter.GaussianBlur(9));p=(int(cx-l.width/2),int(y));im.alpha_composite(sh,(max(0,p[0]+5),max(0,p[1]+10)));im.alpha_composite(l,(max(0,p[0]),max(0,p[1])))
plate('NEELA',600,2,150,(255,255,255),(24,92,230),3)
plate('bola tha!',600,168,104,(255,226,50),None,3)
lo=Image.open('logo.png').convert('RGBA').resize((84,84),Image.LANCZOS);im.alpha_composite(lo,(18,618))
im.convert('RGB').save('thumb_S1.jpg',quality=94)
