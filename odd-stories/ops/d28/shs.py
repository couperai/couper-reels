import sys,os;from PIL import Image
o,c,w,h=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);L=sys.argv[5:];S=Image.new('RGB',(c*(w+2),-(-len(L)//c)*(h+2)))
for i,n in enumerate(L):
    p=f'/home/claude/odd/d28/st_{n.replace(":","_")}.png'
    if os.path.exists(p): S.paste(Image.open(p).convert('RGB').resize((w,h),Image.LANCZOS),(i%c*(w+2),i//c*(h+2)))
S.save(o,quality=88)
