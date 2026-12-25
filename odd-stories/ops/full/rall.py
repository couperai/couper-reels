from sh import *
import json
from PIL import Image,ImageChops,ImageFilter
os.makedirs('rn',exist_ok=True)
FAST=dict(A2=10,A4=10,A5=10,A7=10,A6=10,D2=10,F1=10,F6=10,C5=10,B4=10,D7=10,E6=10,C2=10,D4=10,D6=10,D5=7.5,D3=7.5,A8=7.5,A3=7.5,F3=6,B1=7.5,D10=7.5,F2=10,F5=10)
names=sys.argv[1:] or [n for n,_,_ in SEQ if n in SH]
wd=os.getcwd()
for n in names:
    if os.path.exists(f'rn/{n}.json'): continue
    d,a,b,s,f=setup(n);D=b-a;t=time.time();fps=FAST.get(n,6)
    act=getattr(f,'act',None) or d['act'];lim=act or (0,1e9);N=int(D*fps)+2
    st=[min(q/fps,D) for q in range(N)];i0=int(lim[0]*fps);i1=min(N-1,int(lim[1]*fps)+1)
    s.cycles.denoising_quality='HIGH';f(st[i0]);rend(s,f'{wd}/rn/{n}_plate.png',None,8)
    def tiny(q):
        s.render.use_border=False;s.cycles.use_denoising=False;s.cycles.samples=1;s.render.resolution_percentage=25;s.render.filepath=f'{wd}/rn/tiny{os.getpid()}.png';bpy.ops.render.render(write_still=True);s.cycles.use_denoising=True;s.render.resolution_percentage=100
        return Image.open(f'{wd}/rn/tiny{os.getpid()}.png').convert('RGB').copy()
    base=tiny(0);bxs={};ar=0
    for i in range(i0+1,i1+1):
        f(st[i]);im=tiny(i);df=ImageChops.difference(im,base).convert('L').filter(ImageFilter.MedianFilter(3)).point(lambda v:255 if v>14 else 0);bb=df.getbbox()
        if bb is None: bxs[i]=None;continue
        w,h=im.size;x0=max(0,(bb[0]-4)*4);y0=max(0,(bb[1]-4)*4);x1=min(W_,(bb[2]+4)*4);y1=min(H_,(bb[3]+4)*4);bxs[i]=[x0,y0,x1,y1];ar+=(x1-x0)*(y1-y0)/W_/H_
        s.cycles.denoising_quality='BALANCED';rend(s,f'{wd}/rn/{n}_{i:03d}.png',(x0/W_,y0/H_,x1/W_,y1/H_),3)
    json.dump(dict(fps=fps,i0=i0,i1=i1,N=N,box=bxs),open(f'rn/{n}.json','w'))
    print('SHOT',n,i1-i0,'area',round(ar/max(1,i1-i0),2),round(time.time()-t,1),flush=True)
print('ALLDONE',flush=True)
