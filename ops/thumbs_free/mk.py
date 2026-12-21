# Free thumbnail: Toon still (code-drawn) -> 1280x720 with big text. usage: mk.py name art look line1 line2 [line3green]
import sys,json,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter
name,art,look,l1,l2=sys.argv[1:6]; l3=sys.argv[6] if len(sys.argv)>6 else ''
props={"brand":" ","scenes":[{"art":art,"opt":{"look":look,"sign":"CLINIC"},"dur":3,"cap":" ","move":"in"}]}
json.dump(props,open(f'{name}.json','w'),ensure_ascii=False)
B='/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell'
subprocess.run(f'cd /home/claude/reel && npx remotion still src/index.ts Toon /home/claude/thumbs/free/{name}_s.png --props=/home/claude/thumbs/free/{name}.json --frame=60 --browser-executable={B} --log=error',shell=True,check=True)
im=Image.open(f'{name}_s.png').convert('RGB')  # 1080x1920
crop=im.crop((60,330,1020,1900)).resize((450,736))
W=Image.new('RGB',(1280,720),(255,214,0))
d=ImageDraw.Draw(W)
for i in range(0,1280,60): d.polygon([(640,360),(i,0),(i+30,0)],fill=(255,190,0))
W.paste(crop,(10,-10))
F=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/poppins/Poppins-Black.ttf' if __import__('os').path.exists('/usr/share/fonts/truetype/poppins/Poppins-Black.ttf') else subprocess.run('fc-match -f %{file} "Poppins:black"',shell=True,capture_output=True,text=True).stdout,s)
def box(y,t,bg,fg,size):
  f=F(size); w=d.textlength(t,font=f)
  while w>740: size-=4; f=F(size); w=d.textlength(t,font=f)
  x=1240-w-30
  d.rectangle([x-24,y-6,1240+6,y+size*1.25],fill=(0,0,0)); d.rectangle([x-30,y-12,1240,y+size*1.2],fill=bg)
  d.text((x,y-size*0.12),t,font=f,fill=fg)
box(110,l1,(255,255,255),(17,17,17),78)
box(250,l2,(176,0,32),(255,255,255),88)
if l3: box(420,l3,(18,183,106),(255,255,255),84)
W.save(f'{name}.jpg',quality=92); print('ok',name)
