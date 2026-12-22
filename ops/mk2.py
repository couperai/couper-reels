# 22 Dec: YouTube 16:9 thumbnail in the logo theme with the 3D avatar packs (free, code only)
import sys, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/usr/share/fonts/truetype/google-fonts/'
def font(sz, w='Bold'):
    for p in [F+f'Poppins-{w}.ttf', F+'Poppins-Bold.ttf']:
        try: return ImageFont.truetype(p, sz)
        except: pass
    return ImageFont.load_default()
NAVY=(20,58,100); TEAL=(42,178,168); RED=(176,0,32); GREEN=(18,183,106)
def make(out, pose, l1, l2, badge, tone='loss'):
    W,H=1280,720; im=Image.new('RGB',(W,H),(255,255,255)); d=ImageDraw.Draw(im)
    for i in range(H): d.line([(0,i),(W,i)], fill=(255-int(i*13/H),255-int(i*9/H),255-int(i*5/H)))
    for k,r in enumerate([250,330,410]): d.ellipse([980-r,430-r,980+r,430+r], outline=TEAL if k==0 else (201,212,224), width=8 if k==0 else 4)
    mark=Image.open('/home/claude/reel/public/couper_mark.png'); mark.thumbnail((70,70)); im.paste(mark,(40,30),mark)
    d.text((40+mark.width+12,44),'COUPER ',font=font(34,'Black'),fill=NAVY); x=40+mark.width+12+d.textlength('COUPER ',font=font(34,'Black')); d.text((x,44),'AI',font=font(34,'Black'),fill=TEAL)
    # text block (left 60%)
    def fit(t,mx,start):
        s=start
        while d.textlength(t,font=font(s,'Black'))>mx and s>40: s-=4
        return font(s,'Black')
    f1=fit(l1,720,124); d.text((40,130),l1,font=f1,fill=NAVY)
    f2=fit(l2,700,110); tw=d.textlength(l2,font=f2); th=f2.size+30
    d.rounded_rectangle([34,270,34+tw+40,270+th],radius=22,fill=TEAL); d.text((54,280),l2,font=f2,fill='white')
    bc=RED if tone=='loss' else GREEN; f3=fit(badge,600,66); bw=d.textlength(badge,font=f3)
    d.rounded_rectangle([40,450,40+bw+44,450+f3.size+34],radius=20,fill=bc,outline='white',width=6); d.text((62,462),badge,font=f3,fill='white')
    av=Image.open(f'/home/claude/reel/public/{pose}.png'); av.thumbnail((560,720))
    sh=Image.new('RGBA',av.size,(0,0,0,0)); sh.paste((0,0,0,90),(0,0),av); sh=sh.filter(ImageFilter.GaussianBlur(14))
    px=W-av.width-30; py=H-av.height
    im.paste(sh,(px+10,py+14),sh); im.paste(av,(px,py),av)
    im.save(out,quality=92)
if __name__=='__main__':
    a=json.loads(sys.argv[1]); make(**a)
