import sys; sys.path.insert(0,'/home/claude/couper-reels/ops')
from mk2 import *
W,H=1280,720; im=Image.new('RGB',(W,H),(255,255,255)); d=ImageDraw.Draw(im)
for i in range(H): d.line([(0,i),(W,i)],fill=(255-int(i*20/H),255-int(i*12/H),255))
mark=Image.open('/home/claude/reel/public/couper_mark.png'); mark.thumbnail((54,54)); im.paste(mark,(40,16),mark)
d.text((104,22),'COUPER',font=font(30,'Black'),fill=NAVY); d.text((250,22),'AI',font=font(30,'Black'),fill=TEAL)
def paste_rot(layer,cx,cy,deg):
    pad=Image.new('RGBA',(layer.width+90,layer.height+90),(0,0,0,0)); pad.paste(layer,(45,45)); layer=pad
    r=layer.rotate(deg,expand=True,resample=Image.BICUBIC); sh=Image.new('RGBA',r.size,(0,0,0,0)); sh.paste((10,20,50,110),(0,0),r); sh=sh.filter(ImageFilter.GaussianBlur(12))
    x,y=int(cx-r.width/2),int(cy-r.height/2); im.paste(sh,(x+10,y+14),sh); im.paste(r,(x,y),r)
c=Image.new('RGBA',(640,480),(0,0,0,0)); k=ImageDraw.Draw(c)
k.rounded_rectangle([0,0,639,479],26,fill=(122,14,40)); k.rounded_rectangle([14,14,625,465],20,outline=(255,205,80),width=8); k.rounded_rectangle([34,34,605,445],14,outline=(255,205,80),width=3)
for x,y in ((62,62),(578,62),(62,418),(578,418)): k.ellipse([x-16,y-16,x+16,y+16],fill=(255,205,80))
def mid(y,t,s,f): 
    w=k.textlength(t,font=font(s,'Black')); k.text((320-w/2,y),t,font=font(s,'Black'),fill=f)
mid(52,'SHUBH VIVAH',44,(255,205,80)); mid(118,'SHARMA JI',92,(255,255,255)); mid(236,'500 mehmaan + DJ',50,(255,225,150))
paste_rot(c,375,330,4)
s=Image.new('RGBA',(690,190),(0,0,0,0)); k2=ImageDraw.Draw(s)
k2.rounded_rectangle([0,0,689,189],26,fill=(176,0,32),outline=(255,255,255),width=9)
t='₹18,000 BAAKI!'; fs=84
w=k2.textlength(t,font=font(fs,'Black')); k2.text((345-w/2,32),t,font=font(fs,'Black'),fill='white'); print(w)
paste_rot(s,385,560,-4)
av=Image.open('/home/claude/reel/public/av_orange_half/'+(sys.argv[1] if len(sys.argv)>1 else 'think')+'.png')
import numpy as np; from scipy import ndimage as nd
a=np.array(av.convert('RGBA')); lb,n=nd.label(a[...,3]>40); big=1+np.argmax(nd.sum(a[...,3]>40,lb,range(1,n+1))); a[...,3]=np.where(nd.binary_dilation(lb==big,iterations=2),a[...,3],0); av=Image.fromarray(a)
av=av.crop(av.getbbox()); z=690/av.height; av=av.resize((int(av.width*z),690))
if av.width>560: z=560/av.width; av=av.resize((560,int(av.height*z)))
px=W-av.width+6; py=H-av.height+4
q=Image.new('RGBA',(av.width+80,av.height+40),(0,0,0,0)); q.paste(av,(40,40)); av=q; px-=40; py-=40
sh=Image.new('RGBA',av.size,(0,0,0,0)); sh.paste((0,0,0,90),(0,0),av); sh=sh.filter(ImageFilter.GaussianBlur(14)); im.paste(sh,(px+8,py+12),sh); im.paste(av,(px,py),av)
im.save('/home/claude/couper-reels/thumbs/kF29_v2.jpg',quality=92)
