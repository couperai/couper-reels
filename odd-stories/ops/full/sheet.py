from PIL import Image,ImageDraw
import sys,glob,re
fs=sys.argv[2:] or sorted(glob.glob('st/*_0.png'),key=lambda f:(f[3],int(re.search(r'\d+',f[4:]).group())))
n=int(sys.argv[1]);fs=fs[n*20:n*20+20]
W=Image.new('RGB',(4*480,5*272))
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB').resize((478,269));ImageDraw.Draw(im).text((6,4),f[3:-4],fill='red');W.paste(im,(i%4*480,i//4*272))
W.save('sheet.png')
