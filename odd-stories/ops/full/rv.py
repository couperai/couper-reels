import sh,sys,os,json,time
sh.W_,sh.H_=720,1280
from sh import *
W_,H_=720,1280
from PIL import Image,ImageChops,ImageFilter
CAM=dict(D2=((.05,-3.3,1.15),(.30,.2,1.02),66),D3=((.5,-5.0,1.35),(.52,.8,1.12),68),D4=((-.15,-1.55,1.0),(0,0,.98),62),D5=((.15,-3.4,1.25),(.32,.1,1.12),62),D6=((.1,-3.5,1.2),(.18,.2,1.08),70),D7=((-.25,.05,1.55),(.03,2.1,1.38),60),D8=((.05,-3.2,1.2),(.17,.1,1.10),64),D9=((.05,-3.6,1.25),(.06,0,1.12),46),D10=((.12,-4.9,1.35),(.12,0,1.08),43),E1=((0,-2.8,1.30),(0,0,1.22),46))
def vsetup(n):
    d,a,b,s,f=setup(n)
    if n in CAM:
        l,t,z=CAM[n];o=s.camera;o.location=l;o.rotation_euler=(V(t)-V(l)).to_track_quat('-Z','Y').to_euler();o.data.lens=z
    s.camera.data.sensor_fit='HORIZONTAL';return d,a,b,s,f
if __name__=='__main__' and sys.argv[1]=='still':
    for x in sys.argv[2:]:
        n,t=x.split(':');d,a,b,s,f=vsetup(n);f(min(float(t),b-a));s.render.resolution_percentage=50;rend(s,f'/home/claude/odd/reel/st_{n}.png',None,4)
elif __name__=='__main__':
    O='/home/claude/odd/reel/rn/'
    FP=dict(D3=8,D10=8)
    for n in sys.argv[1:]:
        if os.path.exists(O+n+'.json'): continue
        d,a,b,s,f=vsetup(n);D=max(b-a,dict(E1=8.6,D8=7.2,D9=4).get(n,0));t0=time.time();fps=FP.get(n,10);act=getattr(f,'act',None) or d['act'];lim=act or (0,1e9);N=int(D*fps)+2
        st=[min(q/fps,D) for q in range(N)];i0=int(lim[0]*fps);i1=min(N-1,int(lim[1]*fps)+1);s.cycles.denoising_quality='HIGH';f(st[i0]);rend(s,O+n+'_plate.png',None,8)
        def tiny(q):
            s.render.use_border=False;s.cycles.use_denoising=False;s.cycles.samples=1;s.render.resolution_percentage=25;p=O+f'tiny{os.getpid()}.png';s.render.filepath=p;bpy.ops.render.render(write_still=True);s.cycles.use_denoising=True;s.render.resolution_percentage=100;return Image.open(p).convert('RGB').copy()
        base=tiny(0);bx={};ar=0
        for i in range(i0+1,i1+1):
            f(st[i]);im=tiny(i);bb=ImageChops.difference(im,base).convert('L').filter(ImageFilter.MedianFilter(3)).point(lambda v:255 if v>14 else 0).getbbox()
            if bb is None: bx[i]=None;continue
            x0=max(0,(bb[0]-4)*4);y0=max(0,(bb[1]-4)*4);x1=min(W_,(bb[2]+4)*4);y1=min(H_,(bb[3]+4)*4);bx[i]=[x0,y0,x1,y1];ar+=(x1-x0)*(y1-y0)/W_/H_
            s.cycles.denoising_quality='BALANCED';rend(s,O+f'{n}_{i:03d}.png',(x0/W_,y0/H_,x1/W_,y1/H_),3)
        json.dump(dict(fps=fps,i0=i0,i1=i1,N=N,box=bx),open(O+n+'.json','w'));print('SHOT',n,i1-i0,round(ar/max(1,i1-i0),2),round(time.time()-t0,1),flush=True)
    print('ALLDONE',flush=True)
