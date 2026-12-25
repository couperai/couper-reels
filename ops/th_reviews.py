import sys; sys.path.insert(0,'/home/claude/couper-reels/ops')
from mk2 import *
import math
W,H=1280,720; im=Image.new('RGB',(W,H),(255,255,255)); d=ImageDraw.Draw(im)
for i in range(H): d.line([(0,i),(W,i)],fill=(255-int(i*20/H),255-int(i*12/H),255))
def star(x,y,r,c):
    d.polygon([(x+(r if k%2==0 else r*.45)*math.sin(k*math.pi/5),y-(r if k%2==0 else r*.45)*math.cos(k*math.pi/5)) for k in range(10)],fill=c)
def card(x,y,w,h,name,rate,rev,full,col,bad):
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([x+6,y+12,x+w+6,y+h+12],30,fill=(0,0,0,80))
    im.paste(Image.new('RGB',(W,H),(20,40,70)),(0,0),sh.filter(ImageFilter.GaussianBlur(14)).split()[3])
    d.rounded_rectangle([x,y,x+w,y+h],30,fill='white',outline=col,width=9)
    d.text((x+34,y+18),name,font=font(46,'Black'),fill=NAVY)
    for k in range(5): star(x+62+k*62,y+118,29,(251,188,4) if k<full else (210,216,224))
    d.text((x+350,y+84),rate,font=font(50,'Black'),fill=NAVY)
    d.text((x+34,y+150),rev,font=font(78,'Black'),fill=col)
mark=Image.open('/home/claude/reel/public/couper_mark.png'); mark.thumbnail((54,54)); im.paste(mark,(40,20),mark)
d.text((104,26),'COUPER',font=font(30,'Black'),fill=NAVY); d.text((250,26),'AI',font=font(30,'Black'),fill=TEAL)
card(40,92,660,268,'AAPKI DUKAAN','3.4','6 REVIEWS',3,RED,True)
card(40,392,660,268,'BAGAL WALI','4.8','212 REVIEWS',5,GREEN,False)
av=Image.open('/home/claude/reel/public/av_orange_half/angry.png' if len(sys.argv)<2 else sys.argv[1]); av=av.crop(av.getbbox()); s=700/av.height; av=av.resize((int(av.width*s),700))
if av.width>620: s=620/av.width; av=av.resize((620,int(av.height*s)))
px=W-av.width+10; py=H-av.height+4
sh=Image.new('RGBA',av.size,(0,0,0,0)); sh.paste((0,0,0,90),(0,0),av); sh=sh.filter(ImageFilter.GaussianBlur(14)); im.paste(sh,(px+10,py+12),sh); im.paste(av,(px,py),av)
im.save('/home/claude/couper-reels/thumbs/h5k_v2.jpg',quality=92)
